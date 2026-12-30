"""Command-line interface for the Local AI Brain."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from brain.config import load_config
from brain.graph import write_map_outputs
from brain.ingest import run_ingest
from brain.models import VALID_KINDS, VALID_STATUSES, ValidationError
from brain.ops import add_fact, get_stats, review_brain, supersede_fact
from brain.secrets import SecretDetectedError, scan_directory, scan_paths, scan_tarball
from brain.store import BrainStore


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="brain", description="Local AI Brain CLI (plain-text notes + SQLite FTS5)")
    p.add_argument("--config", help="Path to config.json (or set BRAIN_CONFIG)")
    p.add_argument("--root", help="Override brain repository root directory")
    sub = p.add_subparsers(dest="command", required=True)

    p_ing = sub.add_parser("ingest", help="Incrementally ingest configured read-only sources")
    p_ing.add_argument("--force", action="store_true", help="Re-ingest even if source hash is unchanged")

    p_sync = sub.add_parser("sync", help="Refresh, check for secrets, test, and save changes to GitHub")
    p_sync.add_argument("--sources-only-changed", action="store_true",
                        help="Quick check: do a full sync only if sources, brain files, or unsent commits changed")

    sub.add_parser("rebuild", help="Rebuild SQLite FTS5 index from notes/ and inbox/")

    p_s = sub.add_parser("search", help="Exact + FTS5 search showing sources for every hit")
    p_s.add_argument("query", help="Search text, exact wallet address, or transaction signature")
    p_s.add_argument("--limit", type=int, default=15)
    p_s.add_argument("--include-superseded", action="store_true")
    p_s.add_argument("--json", action="store_true", dest="as_json")

    p_a = sub.add_parser("add", help="Add a new unchecked fact through inbox/ (dedupes, never overwrites)")
    p_a.add_argument("--title", required=True)
    p_a.add_argument("--statement", required=True)
    p_a.add_argument("--source", required=True)
    p_a.add_argument("--valid-from")
    p_a.add_argument("--status", choices=sorted(VALID_STATUSES), default="unproven")
    p_a.add_argument("--kind", choices=sorted(VALID_KINDS), default="source_fact")
    p_a.add_argument("--link", action="append", default=[])
    p_a.add_argument("--tag", action="append", default=[])

    p_sup = sub.add_parser("supersede", help="Replace an existing fact without erasing history")
    p_sup.add_argument("--old-fact-id", required=True)
    p_sup.add_argument("--statement", required=True)
    p_sup.add_argument("--source", required=True)
    p_sup.add_argument("--valid-from")
    p_sup.add_argument("--status", choices=sorted(VALID_STATUSES), default="proven")

    p_rev = sub.add_parser("review", help="List conflicts, unproven ownership, partial/interim, and stale facts")
    p_rev.add_argument("--stale-days", type=int, default=30)
    p_rev.add_argument("--json", action="store_true", dest="as_json")

    p_st = sub.add_parser("stats", help="Show note, fact, wallet, link, and source counts")
    p_st.add_argument("--json", action="store_true", dest="as_json")

    sub.add_parser("map", help="Generate graph JSON and local desktop HTML bubble map")

    p_sc = sub.add_parser("scan-secrets", help="Scan a directory, staged git files, or a .tar.gz archive for secrets")
    p_sc.add_argument("path_arg", nargs="?", help="Directory or file to scan")
    p_sc.add_argument("--path", help="Directory or file to scan")
    p_sc.add_argument("--staged", action="store_true", help="Scan git staged files (used by pre-commit hook)")
    p_sc.add_argument("--tarball", help="Scan a .tar.gz archive")

    return p


def _cmd_scan_secrets(args: argparse.Namespace, root: Path) -> int:
    if args.tarball:
        tar_p = Path(args.tarball).resolve()
        findings = scan_tarball(tar_p)
        target_label = str(tar_p)
    elif args.staged:
        proc = subprocess.run(
            ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        paths = [root / ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
        findings = scan_paths(paths, root=root)
        target_label = f"{len(paths)} staged file(s)"
    else:
        raw_path = args.path or args.path_arg
        target = Path(raw_path).resolve() if raw_path else root
        findings = scan_directory(target) if target.is_dir() else scan_paths([target], root=root)
        target_label = str(target)

    if findings:
        print(f"SECRET SCAN FAILED ({len(findings)} finding(s)) on {target_label}:", file=sys.stderr)
        for f in findings:
            print(f"  - [{f.rule}] {f.location}", file=sys.stderr)
        return 1
    print(f"SECRET SCAN PASSED (0 findings) on {target_label}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    config = load_config(config_path=args.config, root_override=args.root)

    try:
        if args.command == "sync":
            from brain.sync import run_sync
            return run_sync(config, lightweight=args.sources_only_changed, config_arg=args.config)

        if args.command == "scan-secrets":
            return _cmd_scan_secrets(args, config.root)

        with BrainStore(config.root, config.index_db) as store:
            if args.command == "ingest":
                s = run_ingest(config, store, force=args.force)
                print(
                    f"Ingest complete: checked={s.sources_checked}, ingested={s.sources_ingested}, "
                    f"skipped_unchanged={s.sources_skipped_unchanged}, missing={s.sources_missing}, "
                    f"notes_written={s.notes_written}, facts_written={s.facts_written}, "
                    f"secrets_skipped_or_redacted={s.secrets_skipped_or_redacted}"
                )
                for d in s.details:
                    print(f"  - {d}")
                return 0

            if args.command == "rebuild":
                n_cnt, f_cnt = store.rebuild()
                print(f"Rebuilt index from markdown: {n_cnt} notes, {f_cnt} facts -> {config.index_db}")
                return 0

            if args.command == "search":
                hits = store.search(args.query, limit=args.limit, include_superseded=args.include_superseded)
                if args.as_json:
                    print(json.dumps([h.__dict__ for h in hits], indent=2))
                    return 0
                if not hits:
                    print(f"No matches for: {args.query}")
                    return 0
                print(f"Found {len(hits)} match(es) for '{args.query}':")
                for i, h in enumerate(hits, start=1):
                    fid = f" ({h.fact_id})" if h.fact_id else ""
                    print(f"{i}. [{h.status} | {h.kind} | {h.match_mode}] {h.title}{fid}")
                    print(f"   {h.text}")
                    print(f"   Source: {h.source} | Valid from: {h.valid_from} | Note: {h.rel_path}")
                return 0

            if args.command == "add":
                res = add_fact(
                    store,
                    title=args.title,
                    statement=args.statement,
                    source=args.source,
                    valid_from=args.valid_from,
                    status=args.status,
                    kind=args.kind,
                    links=args.link,
                    tags=args.tag or None,
                )
                if res.created:
                    print(f"Added unchecked note to inbox: {res.path} (fact_id={res.fact_id})")
                else:
                    print(f"Skipped ({res.reason}): existing fact_id={res.fact_id} at {res.path}")
                return 0

            if args.command == "supersede":
                res = supersede_fact(
                    store,
                    old_fact_id=args.old_fact_id,
                    new_statement=args.statement,
                    new_source=args.source,
                    valid_from=args.valid_from,
                    new_status=args.status,
                )
                print(
                    f"Superseded {res.old_fact_id} -> {res.new_fact_id}\n"
                    f"  Old note (history kept): {res.old_note_path}\n"
                    f"  New note (in inbox):     {res.new_note_path}"
                )
                return 0

            if args.command == "review":
                rep = review_brain(store, stale_days=args.stale_days)
                if args.as_json:
                    print(json.dumps(rep, indent=2))
                    return 0
                print("=== Brain Review ===")
                print(f"Conflicts (shared across traders): {len(rep['conflicts'])}")
                for c in rep["conflicts"]:
                    print(f"  - {c['detail']} ({c['path']})")
                print(f"Unproven wallets: {len(rep['unproven_wallets'])}")
                for w in rep["unproven_wallets"][:10]:
                    print(f"  - {w['title']} [{w['trader']}] ({w['path']})")
                if len(rep["unproven_wallets"]) > 10:
                    print(f"  ... and {len(rep['unproven_wallets']) - 10} more")
                print(f"Interim / partial facts: {len(rep['partial_facts'])}")
                for pf in rep["partial_facts"][:8]:
                    print(f"  - [{pf['note_id']}] {pf['statement'][:100]} (source: {pf['source']})")
                print(f"Unreviewed inbox notes: {len(rep['unreviewed_notes'])}")
                for u in rep["unreviewed_notes"]:
                    print(f"  - {u['title']} ({u['path']})")
                print(f"Stale facts (>{args.stale_days}d): {len(rep['stale_facts'])}")
                return 0

            if args.command == "stats":
                st = get_stats(store)
                if args.as_json:
                    print(json.dumps(st, indent=2))
                    return 0
                print("=== AI Brain Stats ===")
                print(f"Notes:   {st['total_notes']} {st['notes_by_category']}")
                print(f"Facts:   {st['total_facts']} by status={st['facts_by_status']} by kind={st['facts_by_kind']}")
                print(f"Wallets: {st['wallets_total']} {st['wallets_by_status']}")
                print(f"Links:   {st['total_links']}")
                print(f"Sources: {st['ingested_sources']}")
                return 0

            if args.command == "map":
                jp, hp, g = write_map_outputs(store, config.map_dir)
                print(f"Map written:\n  JSON: {jp}\n  HTML: {hp}\n  Counts: {g['counts']}")
                return 0

    except (ValidationError, SecretDetectedError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0
