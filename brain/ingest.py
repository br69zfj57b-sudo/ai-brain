"""Incremental read-only ingester for tracker.db, markdown reports, and desktop projects."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from brain.config import BrainConfig
from brain.markdown_io import safe_read_text, write_note
from brain.models import Fact, FactStatus, Note, make_fact_id
from brain.secrets import is_forbidden_path, redact_text, scan_text
from brain.store import BrainStore
from brain.timeutil import ms_to_berlin, mtime_to_berlin, now_berlin

BT = chr(96)
FENCE = BT * 3
SOLANA_ADDR_RE = re.compile(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b")
SKIP_DIR_PREFIXES = ("app-backup-", "backup-", "._")
SKIP_DIRS = {".git", ".cursor", "node_modules", "__pycache__", "dist", "build", "out", "coverage", "target", ".next"}


@dataclass
class IngestSummary:
    sources_checked: int = 0
    sources_ingested: int = 0
    sources_skipped_unchanged: int = 0
    sources_missing: int = 0
    notes_written: int = 0
    facts_written: int = 0
    secrets_skipped_or_redacted: int = 0
    details: list[str] = field(default_factory=list)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _slugify(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-") or "item"


def _fmt_usd(val: float | None) -> str:
    if val is None:
        return "$0"
    if abs(val) >= 1000:
        return "$" + f"{val:,.0f}"
    return "$" + f"{val:,.2f}"


def _short_addr(addr: str) -> str:
    if len(addr) <= 12:
        return addr
    return f"{addr[:6]}...{addr[-4:]}"


def _verdict_to_status(verdict: str | None, is_seed: bool) -> FactStatus:
    if is_seed or verdict == "proven":
        return "proven"
    return "unproven"


def _write_and_index(store: BrainStore, rel_path: str, note: Note, summary: IngestSummary) -> None:
    out_path = store.root / rel_path
    raw = write_note(out_path, note)
    store.index_note(out_path, note, raw)
    summary.notes_written += 1
    summary.facts_written += len(note.facts)


def ingest_tracker_db(config: BrainConfig, store: BrainStore, summary: IngestSummary, force: bool = False) -> None:
    db_path = config.tracker_db
    if db_path is None:
        return
    summary.sources_checked += 1
    if not db_path.exists():
        summary.sources_missing += 1
        summary.details.append(f"MISSING tracker_db: {db_path}")
        return

    src_key = str(db_path)
    content_hash = _sha256_file(db_path)
    if not force and store.get_source_hash(src_key) == content_hash:
        summary.sources_skipped_unchanged += 1
        summary.details.append(f"SKIP unchanged: {db_path.name}")
        return

    saved_at = now_berlin()
    ro_uri = f"file:{db_path.resolve()}?mode=ro"
    conn = sqlite3.connect(ro_uri, uri=True)
    conn.row_factory = sqlite3.Row
    try:
        groups = [dict(r) for r in conn.execute("SELECT * FROM tracked_groups ORDER BY display_name")]
        nodes = [dict(r) for r in conn.execute("SELECT * FROM wallet_nodes ORDER BY group_id, wallet_seq, address")]
        edges = [dict(r) for r in conn.execute("SELECT * FROM wallet_edges ORDER BY group_id, confidence, id")]
        trades = [dict(r) for r in conn.execute("SELECT * FROM trade_activities ORDER BY block_time_ms DESC")]
    finally:
        conn.close()

    group_by_id: dict[str, dict] = {g["id"]: g for g in groups}
    seed_set_by_group: dict[str, set[str]] = {}
    for g in groups:
        try:
            seeds = set(json.loads(g.get("seed_wallets_json") or "[]"))
        except json.JSONDecodeError:
            seeds = set()
        seed_set_by_group[g["id"]] = seeds

    nodes_by_addr: dict[str, list[dict]] = defaultdict(list)
    nodes_by_group: dict[str, list[dict]] = defaultdict(list)
    for n in nodes:
        nodes_by_addr[n["address"]].append(n)
        nodes_by_group[n["group_id"]].append(n)

    edges_by_addr: dict[str, list[dict]] = defaultdict(list)
    edges_by_group: dict[str, list[dict]] = defaultdict(list)
    for e in edges:
        edges_by_addr[e["from_address"]].append(e)
        edges_by_addr[e["to_address"]].append(e)
        edges_by_group[e["group_id"]].append(e)

    notes_for_source = 0

    for g in groups:
        gid = g["id"]
        trader_name = g["display_name"]
        slug = _slugify(trader_name)
        g_nodes = nodes_by_group[gid]
        g_edges = edges_by_group[gid]
        seeds = sorted(seed_set_by_group[gid])

        proven_nodes = [n for n in g_nodes if n["ownership_verdict"] == "proven" or n["address"] in seeds]
        unproven_nodes = [n for n in g_nodes if n not in proven_nodes]
        proven_edges = [e for e in g_edges if e["confidence"] == "proven"]
        trading_30d = [n for n in proven_nodes if (n.get("trade_volume_usd_30d") or 0) >= 5000]
        trading_30d.sort(key=lambda x: float(x.get("trade_volume_usd_30d") or 0), reverse=True)

        valid_from = ms_to_berlin(g.get("updated_at_ms") or g.get("created_at_ms"))
        facts: list[Fact] = []
        for s_addr in seeds:
            stmt = f"Main (seed) wallet for trader {trader_name} is {s_addr}."
            src = f"tracker.db:tracked_groups#{gid}"
            facts.append(Fact(make_fact_id(stmt, src), stmt, src, valid_from, saved_at, "proven", "source_fact"))

        stmt_counts = (
            f"Tracker database lists {len(g_nodes)} wallets linked to {trader_name}: "
            f"{len(proven_nodes)} proven (including main wallet) and {len(unproven_nodes)} not proven."
        )
        src_counts = f"tracker.db:wallet_nodes#group={gid}"
        facts.append(Fact(make_fact_id(stmt_counts, src_counts), stmt_counts, src_counts, valid_from, saved_at, "proven", "source_fact"))

        stmt_edges = (
            f"Tracker database stores {len(g_edges)} wallet links for {trader_name}, "
            f"of which {len(proven_edges)} are proven links."
        )
        src_edges = f"tracker.db:wallet_edges#group={gid}"
        facts.append(Fact(make_fact_id(stmt_edges, src_edges), stmt_edges, src_edges, valid_from, saved_at, "proven", "source_fact"))

        stmt_tw = (
            f"{len(trading_30d)} proven wallet(s) for {trader_name} show at least $5,000 in 30-day trade volume in tracker.db."
        )
        facts.append(Fact(make_fact_id(stmt_tw, src_counts), stmt_tw, src_counts, valid_from, saved_at, "proven", "conclusion"))

        links = ["axiom-wallet-tracker"] + seeds + [n["address"] for n in trading_30d[:10]]
        dedup_links = list(dict.fromkeys(links))

        extra_lines = ["### Proven Wallets with Highest 30-Day Volume", ""]
        if trading_30d:
            for n in trading_30d[:15]:
                lbl = n.get("plain_english_label") or n.get("role") or "Wallet"
                vol = _fmt_usd(n.get("trade_volume_usd_30d"))
                extra_lines.append(f"- [[{n['address']}]] ({lbl}) — 30d volume {vol}")
        else:
            extra_lines.append("- None currently over $5,000 in tracker.db (check interim relay findings for relayed volume).")

        note = Note(
            note_id=slug,
            title=f"Trader: {trader_name}",
            category="people",
            summary=(
                f"Plain-English profile of tracked Solana trader {trader_name}. "
                f"Has {len(proven_nodes)} proven wallets, {len(unproven_nodes)} unproven wallets, "
                f"and {len(proven_edges)} proven wallet-to-wallet links."
            ),
            created_at=valid_from,
            updated_at=saved_at,
            status="proven",
            trust="reviewed",
            tags=["trader", slug],
            links=dedup_links,
            meta={
                "group_id": gid,
                "display_name": trader_name,
                "seed_wallets": ",".join(seeds),
                "proven_wallets": str(len(proven_nodes)),
                "unproven_wallets": str(len(unproven_nodes)),
            },
            facts=facts,
            body_extra="\n".join(extra_lines),
        )
        _write_and_index(store, f"notes/people/{slug}.md", note, summary)
        notes_for_source += 1

    for addr, addr_nodes in sorted(nodes_by_addr.items()):
        trader_slugs = sorted({_slugify(group_by_id[n["group_id"]]["display_name"]) for n in addr_nodes if n["group_id"] in group_by_id})
        is_shared = len(trader_slugs) > 1
        any_proven = any(
            (n["ownership_verdict"] == "proven") or (addr in seed_set_by_group.get(n["group_id"], set()))
            for n in addr_nodes
        )
        note_status: FactStatus = "proven" if any_proven else "unproven"

        primary = addr_nodes[0]
        label = primary.get("plain_english_label") or primary.get("role") or "Wallet"
        seq_val = primary.get("wallet_seq")
        seq_str = f" #{seq_val}" if (seq_val is not None and f"#{seq_val}" not in str(label)) else ""
        title = f"Wallet {_short_addr(addr)} ({label}{seq_str})"

        facts = []
        links = list(trader_slugs)
        latest_ms = 0

        for n in addr_nodes:
            gid = n["group_id"]
            tname = group_by_id[gid]["display_name"] if gid in group_by_id else gid
            is_seed = addr in seed_set_by_group.get(gid, set())
            st = _verdict_to_status(n.get("ownership_verdict"), is_seed)
            vf_ms = n.get("ownership_checked_at_ms") or n.get("trade_stats_checked_at_ms") or n.get("first_seen_at_ms")
            if vf_ms and vf_ms > latest_ms:
                latest_ms = int(vf_ms)
            vf = ms_to_berlin(vf_ms)
            src = f"tracker.db:wallet_nodes#{gid}:{addr}"

            role = n.get("role") or "unknown"
            lbl = n.get("plain_english_label") or role
            verdict = "main_seed_wallet" if is_seed else (n.get("ownership_verdict") or "not_checked")
            reason = n.get("ownership_reason") or "no ownership reason recorded"

            stmt_own = (
                f"Under trader {tname}, wallet {addr} is labeled '{lbl}' (role: {role}) "
                f"with ownership verdict '{verdict}' ({reason})."
            )
            facts.append(Fact(make_fact_id(stmt_own, src), stmt_own, src, vf, saved_at, st, "source_fact"))

            buys_30 = n.get("trade_buys_30d") or 0
            sells_30 = n.get("trade_sells_30d") or 0
            vol_30 = float(n.get("trade_volume_usd_30d") or 0)
            pnl_30 = n.get("trade_realized_pnl_usd_30d")
            stats_status = n.get("trade_stats_status") or "not_checked"
            if buys_30 or sells_30 or vol_30 > 0 or stats_status != "not_checked":
                pnl_txt = f", realized PnL {_fmt_usd(pnl_30)}" if pnl_30 is not None else ""
                stmt_stats = (
                    f"30-day trade stats for {addr} ({tname}): {buys_30} buys, {sells_30} sells, "
                    f"volume {_fmt_usd(vol_30)}{pnl_txt} (stats status: {stats_status})."
                )
                stat_vf = ms_to_berlin(n.get("trade_stats_checked_at_ms") or vf_ms)
                stat_st: FactStatus = "proven" if stats_status in ("ok", "complete", "done") else "partial"
                facts.append(Fact(make_fact_id(stmt_stats, src), stmt_stats, src, stat_vf, saved_at, stat_st, "source_fact"))

        if is_shared:
            stmt_shared = (
                f"Wallet {addr} appears under multiple traders ({', '.join(trader_slugs)}). "
                f"Owners are kept separate and not merged without proof."
            )
            facts.append(
                Fact(
                    make_fact_id(stmt_shared, f"tracker.db:wallet_nodes#{addr}"),
                    stmt_shared,
                    f"tracker.db:wallet_nodes#{addr}",
                    saved_at,
                    saved_at,
                    "unproven",
                    "conclusion",
                )
            )

        w_edges = edges_by_addr.get(addr, [])
        proven_e = [e for e in w_edges if e["confidence"] == "proven"]
        other_e = [e for e in w_edges if e["confidence"] != "proven"]
        for e in proven_e[:15]:
            peer = e["to_address"] if e["from_address"] == addr else e["from_address"]
            if peer not in links:
                links.append(peer)
            ev_tx = ""
            try:
                ev = json.loads(e.get("evidence_json") or "{}")
                stxs = ev.get("sampleTxs") or []
                if stxs:
                    ev_tx = f" Sample tx: {stxs[0]}"
            except json.JSONDecodeError:
                pass
            direction = "to" if e["from_address"] == addr else "from"
            reason_txt = e.get("plain_english_reason") or "Direct on-chain link"
            stmt_edge = f"Proven link {direction} {peer}: {reason_txt}.{ev_tx}"
            src_edge = f"tracker.db:wallet_edges#{e['id']}"
            edge_vf = ms_to_berlin(e.get("last_seen_at_ms") or e.get("first_seen_at_ms"))
            facts.append(Fact(make_fact_id(stmt_edge, src_edge), stmt_edge, src_edge, edge_vf, saved_at, "proven", "source_fact"))

        if other_e:
            stmt_other = f"Also has {len(other_e)} non-proven (strong/possible) link(s) in tracker.db."
            src_other = f"tracker.db:wallet_edges#wallet={addr}"
            facts.append(Fact(make_fact_id(stmt_other, src_other), stmt_other, src_other, saved_at, saved_at, "unproven", "source_fact"))

        created_str = ms_to_berlin(latest_ms or primary.get("first_seen_at_ms"))
        summary_txt = (
            f"Full Solana address: {BT}{addr}{BT}. Linked to trader(s): {', '.join(trader_slugs)}. "
            f"Ownership status: {note_status}. Proven on-chain links: {len(proven_e)}."
        )

        wallet_note = Note(
            note_id=addr,
            title=title,
            category="wallets",
            summary=summary_txt,
            created_at=created_str,
            updated_at=saved_at,
            status=note_status,
            trust="reviewed",
            tags=["wallet", note_status] + trader_slugs,
            links=list(dict.fromkeys(links)),
            meta={
                "address": addr,
                "traders": ",".join(trader_slugs),
                "role": str(primary.get("role") or ""),
                "label": str(label),
                "wallet_seq": str(primary.get("wallet_seq") if primary.get("wallet_seq") is not None else ""),
                "vol_30d_usd": f"{float(primary.get('trade_volume_usd_30d') or 0):.2f}",
                "proven_links": str(len(proven_e)),
            },
            facts=facts,
        )
        _write_and_index(store, f"notes/wallets/{addr}.md", wallet_note, summary)
        notes_for_source += 1

    coins_by_mint: dict[str, list[dict]] = defaultdict(list)
    for t in trades:
        coins_by_mint[t["mint"]].append(t)

    known_coins = {
        "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v": ("USDC", "USD Coin (Solana SPL stablecoin)"),
        "So11111111111111111111111111111111111111112": ("WSOL", "Wrapped Solana (SOL)"),
    }
    for mint, t_list in sorted(coins_by_mint.items()):
        sym, desc = known_coins.get(mint, (t_list[0].get("token_symbol") or _short_addr(mint), f"Solana token {mint}"))
        traders_touching = sorted({_slugify(group_by_id[t["group_id"]]["display_name"]) for t in t_list if t["group_id"] in group_by_id})
        wallets_touching = sorted({t["wallet_address"] for t in t_list})
        latest_t = max((t.get("block_time_ms") or 0) for t in t_list)
        vf = ms_to_berlin(latest_t)
        sample_sig = t_list[0]["tx_signature"]
        stmt = (
            f"Token {sym} (mint {mint}) appears in {len(t_list)} recorded trade activity row(s) "
            f"across {len(wallets_touching)} wallet(s). Sample tx: {sample_sig}."
        )
        src = f"tracker.db:trade_activities#mint={mint}"
        coin_note = Note(
            note_id=f"coin-{mint}",
            title=f"Coin: {sym} ({_short_addr(mint)})",
            category="coins",
            summary=f"{desc}. Mint address: {BT}{mint}{BT}.",
            created_at=vf,
            updated_at=saved_at,
            status="proven",
            trust="reviewed",
            tags=["coin", sym.lower()],
            links=traders_touching + wallets_touching[:10],
            meta={"mint": mint, "symbol": sym, "trade_rows": str(len(t_list))},
            facts=[Fact(make_fact_id(stmt, src), stmt, src, vf, saved_at, "proven", "source_fact")],
        )
        _write_and_index(store, f"notes/coins/{mint}.md", coin_note, summary)
        notes_for_source += 1

    src_note = Note(
        note_id="source-tracker-db",
        title="Source: Wallet Tracker SQLite Database (Read-Only)",
        category="sources",
        summary=f"Read-only snapshot ingested from {BT}{db_path}{BT} (SHA-256: {BT}{content_hash[:16]}...{BT}).",
        created_at=saved_at,
        updated_at=saved_at,
        status="proven",
        trust="reviewed",
        tags=["source", "database", "read-only"],
        links=["axiom-wallet-tracker"] + [_slugify(g["display_name"]) for g in groups],
        meta={"source_path": str(db_path), "sha256": content_hash},
        facts=[
            Fact(
                make_fact_id(f"Ingested {len(groups)} traders, {len(nodes_by_addr)} unique wallets, {len(edges)} links, {len(coins_by_mint)} coins from tracker.db.", str(db_path)),
                f"Ingested {len(groups)} traders, {len(nodes_by_addr)} unique wallets, {len(edges)} links, and {len(coins_by_mint)} coin(s) in read-only mode.",
                f"{db_path}#sqlite_master",
                mtime_to_berlin(db_path.stat().st_mtime),
                saved_at,
                "proven",
                "source_fact",
            )
        ],
    )
    _write_and_index(store, "notes/sources/source-tracker-db.md", src_note, summary)
    notes_for_source += 1

    store.record_source_hash(src_key, content_hash, saved_at, notes_for_source)
    store.conn.commit()
    summary.sources_ingested += 1
    summary.details.append(f"INGESTED tracker.db -> {notes_for_source} notes")


def _extract_markdown_sections(text: str) -> list[tuple[str, int, str]]:
    sections: list[tuple[str, int, list[str]]] = []
    cur_heading = "Overview"
    cur_line = 1
    cur_buf: list[str] = []

    for idx, line in enumerate(text.splitlines(), start=1):
        if line.startswith("#"):
            if cur_buf:
                sections.append((cur_heading, cur_line, cur_buf))
            cur_heading = line.lstrip("#").strip() or "Section"
            cur_line = idx
            cur_buf = []
        else:
            cur_buf.append(line)
    if cur_buf:
        sections.append((cur_heading, cur_line, cur_buf))

    out: list[tuple[str, int, str]] = []
    for heading, start_line, buf in sections:
        cleaned_lines = [
            ln.strip()
            for ln in buf
            if ln.strip() and not ln.strip().startswith(FENCE) and not ln.strip().startswith("|---")
        ]
        if not cleaned_lines:
            continue
        joined = " ".join(cleaned_lines)
        joined = re.sub(r"\s+", " ", joined).strip()
        if len(joined) > 360:
            joined = joined[:357].rstrip() + "..."
        out.append((heading, start_line, joined))
    return out


def _detect_concept_links(text: str, project: str) -> list[str]:
    low = text.lower()
    links = [project]
    for kw, target in (
        ("decu", "decu"),
        ("cented", "cented"),
        ("megga", "megga"),
        ("relay", "relay-detector"),
        ("tracker", "axiom-wallet-tracker"),
        ("bundle", "memescope-bundle-radar"),
        ("block 0", "block-0-desk"),
        ("block-0", "block-0-desk"),
        ("pumpfun", "pumpfun-launch-system"),
        ("pump.fun", "pumpfun-launch-system"),
    ):
        if kw in low and target not in links:
            links.append(target)
    return links


def ingest_markdown_docs(config: BrainConfig, store: BrainStore, summary: IngestSummary, force: bool = False) -> None:
    saved_at = now_berlin()
    for doc in config.markdown_docs:
        summary.sources_checked += 1
        if is_forbidden_path(doc.path):
            summary.secrets_skipped_or_redacted += 1
            summary.details.append(f"BLOCKED forbidden path: {doc.path}")
            continue
        if not doc.path.exists():
            if not doc.optional:
                summary.sources_missing += 1
                summary.details.append(f"MISSING doc: {doc.path}")
            continue

        src_key = str(doc.path)
        content_hash = _sha256_file(doc.path)
        if not force and store.get_source_hash(src_key) == content_hash:
            summary.sources_skipped_unchanged += 1
            summary.details.append(f"SKIP unchanged: {doc.path.name}")
            continue

        raw_text = safe_read_text(doc.path)
        if scan_text(raw_text, location=str(doc.path)):
            raw_text = redact_text(raw_text)
            summary.secrets_skipped_or_redacted += 1

        valid_from = mtime_to_berlin(doc.path.stat().st_mtime)
        sections = _extract_markdown_sections(raw_text)
        status: FactStatus = "partial" if doc.interim else doc.default_status  # type: ignore[assignment]
        slug = _slugify(f"{doc.project}-{doc.path.stem}")

        facts: list[Fact] = []
        for heading, start_line, excerpt in sections[:20]:
            stmt = f"[{heading}] {excerpt}"
            if doc.interim and "INTERIM" not in stmt:
                stmt = f"INTERIM: {stmt}"
            src_ref = f"{doc.path}:L{start_line}#{heading}"
            facts.append(Fact(make_fact_id(stmt, src_ref), stmt, src_ref, valid_from, saved_at, status, "source_fact"))

        if doc.interim:
            conc_stmt = f"This report ({doc.label}) is INTERIM / paused and must not be treated as final numbers."
            facts.append(
                Fact(
                    make_fact_id(conc_stmt, str(doc.path)),
                    conc_stmt,
                    f"{doc.path}:L1",
                    valid_from,
                    saved_at,
                    "partial",
                    "conclusion",
                )
            )

        links = _detect_concept_links(raw_text, doc.project)
        for addr in SOLANA_ADDR_RE.findall(raw_text)[:10]:
            if (store.root / "notes" / "wallets" / f"{addr}.md").exists() and addr not in links:
                links.append(addr)

        title = doc.label or doc.path.stem
        if doc.interim and "INTERIM" not in title.upper():
            title = f"{title} (INTERIM)"

        prefix = "INTERIM / PARTIAL REPORT — " if doc.interim else ""
        summary_txt = f"{prefix}Plain-English summary extracted from {BT}{doc.path}{BT} ({len(sections)} sections)."
        note = Note(
            note_id=slug,
            title=title,
            category=doc.category,
            summary=summary_txt,
            created_at=valid_from,
            updated_at=saved_at,
            status=status,
            trust="reviewed",
            tags=[doc.category, doc.project] + (["interim"] if doc.interim else []),
            links=links,
            meta={"source_path": str(doc.path), "sha256": content_hash, "interim": str(doc.interim).lower()},
            facts=facts,
        )
        _write_and_index(store, f"notes/{doc.category}/{slug}.md", note, summary)

        src_note_id = f"source-{slug}"
        src_note = Note(
            note_id=src_note_id,
            title=f"Source: {title}",
            category="sources",
            summary=f"Original markdown report at {BT}{doc.path}{BT} (SHA-256: {BT}{content_hash[:16]}...{BT}).",
            created_at=valid_from,
            updated_at=saved_at,
            status=status,
            trust="reviewed",
            tags=["source", doc.project],
            links=[slug, doc.project],
            meta={"source_path": str(doc.path), "sha256": content_hash},
            facts=[
                Fact(
                    make_fact_id(f"Source file {doc.path} ingested into {slug}.", str(doc.path)),
                    f"Source file {BT}{doc.path}{BT} has {len(raw_text.splitlines())} lines and was ingested into [[{slug}]].",
                    f"{doc.path}:L1",
                    valid_from,
                    saved_at,
                    status,
                    "source_fact",
                )
            ],
        )
        _write_and_index(store, f"notes/sources/{src_note_id}.md", src_note, summary)

        store.record_source_hash(src_key, content_hash, saved_at, 2)
        store.conn.commit()
        summary.sources_ingested += 1
        summary.details.append(f"INGESTED doc {doc.path.name} -> {slug}")


def _hash_desktop_project(proj_path: Path) -> str:
    h = hashlib.sha256()
    for dp, dns, fns in os.walk(proj_path, followlinks=False):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS and not d.startswith(SKIP_DIR_PREFIXES))
        for fn in sorted(fns):
            if fn.startswith("._"):
                continue
            p = Path(dp) / fn
            if p.is_symlink() or is_forbidden_path(p):
                continue
            rel = str(p.relative_to(proj_path))
            st = p.stat()
            h.update(f"{rel}:{st.st_size}:{int(st.st_mtime)}\n".encode("utf-8"))
    return h.hexdigest()


def ingest_desktop_projects(config: BrainConfig, store: BrainStore, summary: IngestSummary, force: bool = False) -> None:
    saved_at = now_berlin()
    for proj in config.desktop_projects:
        summary.sources_checked += 1
        if not proj.path.exists():
            summary.sources_missing += 1
            summary.details.append(f"MISSING desktop project: {proj.path}")
            continue

        src_key = proj.source_prefix
        content_hash = _hash_desktop_project(proj.path)
        if not force and store.get_source_hash(src_key) == content_hash:
            summary.sources_skipped_unchanged += 1
            summary.details.append(f"SKIP unchanged desktop project: {proj.name}")
            continue

        doc_files: list[Path] = []
        pkg_files: list[Path] = []
        module_counts: dict[str, int] = defaultdict(int)
        all_text_for_links: list[str] = []
        skipped_secret_files: list[str] = []

        for dp, dns, fns in os.walk(proj.path, followlinks=False):
            dns[:] = sorted(d for d in dns if d not in SKIP_DIRS and not d.startswith(SKIP_DIR_PREFIXES))
            for fn in sorted(fns):
                if fn.startswith("._"):
                    continue
                p = Path(dp) / fn
                if p.is_symlink() or is_forbidden_path(p):
                    skipped_secret_files.append(str(p.relative_to(proj.path)))
                    summary.secrets_skipped_or_redacted += 1
                    continue
                rel = str(p.relative_to(proj.path))
                parts = rel.split("/")
                mod_key = "/".join(parts[:2]) if len(parts) > 2 else (parts[0] if len(parts) > 1 else "(root)")
                if fn.endswith((".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py")):
                    module_counts[mod_key] += 1
                if fn.lower().endswith(".md"):
                    doc_files.append(p)
                elif fn == "package.json":
                    pkg_files.append(p)

        facts: list[Fact] = []
        key_files_lines: list[str] = []

        for pkg in pkg_files[:5]:
            rel = str(pkg.relative_to(proj.path))
            raw = safe_read_text(pkg)
            if scan_text(raw, location=rel):
                skipped_secret_files.append(rel)
                summary.secrets_skipped_or_redacted += 1
                continue
            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                continue
            name = data.get("name") or proj.name
            desc = data.get("description") or ""
            scripts = sorted((data.get("scripts") or {}).keys())[:8]
            deps = sorted((data.get("dependencies") or {}).keys())[:10]
            stmt = (
                f"Package '{name}' ({rel}): {desc + ' ' if desc else ''}"
                f"scripts={', '.join(scripts) or 'none'}; key deps={', '.join(deps) or 'none'}."
            )
            src_ref = f"{proj.source_prefix}/{rel}"
            vf = mtime_to_berlin(pkg.stat().st_mtime)
            facts.append(Fact(make_fact_id(stmt, src_ref), stmt, src_ref, vf, saved_at, "proven", "source_fact"))
            key_files_lines.append(f"- {BT}{src_ref}{BT}")
            all_text_for_links.append(stmt)

        def _doc_priority(p: Path) -> tuple[int, str]:
            n = p.name.lower()
            if n == "readme.md":
                return (0, str(p))
            if n == "agents.md":
                return (1, str(p))
            if any(k in n for k in ("decision", "roadmap", "plan", "module", "spec", "audit")):
                return (2, str(p))
            return (3, str(p))

        doc_files.sort(key=_doc_priority)
        for md_p in doc_files[:12]:
            rel = str(md_p.relative_to(proj.path))
            raw = safe_read_text(md_p)
            if scan_text(raw, location=rel):
                raw = redact_text(raw)
                skipped_secret_files.append(f"{rel} (redacted)")
                summary.secrets_skipped_or_redacted += 1
            vf = mtime_to_berlin(md_p.stat().st_mtime)
            secs = _extract_markdown_sections(raw)
            key_files_lines.append(f"- {BT}{proj.source_prefix}/{rel}{BT} ({len(raw.splitlines())} lines)")
            all_text_for_links.append(raw[:2000])
            for heading, start_line, excerpt in secs[:3]:
                stmt = f"{rel} — [{heading}] {excerpt}"
                src_ref = f"{proj.source_prefix}/{rel}:L{start_line}"
                facts.append(Fact(make_fact_id(stmt, src_ref), stmt, src_ref, vf, saved_at, "proven", "source_fact"))

        if module_counts:
            top_mods = sorted(module_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:12]
            mod_str = ", ".join(f"{k} ({v} files)" for k, v in top_mods)
            stmt_mod = f"Code modules in {proj.name}: {mod_str}."
            src_mod = f"{proj.source_prefix}/"
            facts.append(Fact(make_fact_id(stmt_mod, src_mod), stmt_mod, src_mod, saved_at, saved_at, "proven", "source_fact"))

        joined_all = "\n".join(all_text_for_links)
        links = _detect_concept_links(joined_all, proj.slug)
        links = [lnk for lnk in links if lnk != proj.slug]
        if "axiom-wallet-tracker" not in links and any(w in joined_all.lower() for w in ("wallet", "axiom", "helius", "solana")):
            links.append("axiom-wallet-tracker")

        extra_parts = ["### Key Source Files", ""] + (key_files_lines or ["- (no docs found)"])
        if skipped_secret_files:
            extra_parts += ["", "### Secret Scanner Actions", ""]
            extra_parts += [f"- Skipped or redacted: {BT}{f}{BT}" for f in skipped_secret_files[:10]]

        proj_note = Note(
            note_id=proj.slug,
            title=f"Project: {proj.name}",
            category="projects",
            summary=(
                f"Mac Desktop project {BT}{proj.name}{BT} ingested read-only from {BT}{proj.source_prefix}/{BT} "
                f"({len(doc_files)} docs, {sum(module_counts.values())} code files across {len(module_counts)} module folders)."
            ),
            created_at=saved_at,
            updated_at=saved_at,
            status="proven",
            trust="reviewed",
            tags=["project", "desktop", proj.slug],
            links=list(dict.fromkeys(links)),
            meta={"source_prefix": proj.source_prefix, "sha256": content_hash},
            facts=facts,
            body_extra="\n".join(extra_parts),
        )
        _write_and_index(store, f"notes/projects/{proj.slug}.md", proj_note, summary)

        src_note_id = f"source-desktop-{proj.slug}"
        src_note = Note(
            note_id=src_note_id,
            title=f"Source: Desktop Project {proj.name}",
            category="sources",
            summary=f"Read-only copy of Mac Desktop project at {BT}{proj.source_prefix}/{BT}.",
            created_at=saved_at,
            updated_at=saved_at,
            status="proven",
            trust="reviewed",
            tags=["source", "desktop", proj.slug],
            links=[proj.slug],
            meta={"source_prefix": proj.source_prefix, "sha256": content_hash},
            facts=[
                Fact(
                    make_fact_id(f"Ingested desktop project {proj.name} from {proj.source_prefix}.", proj.source_prefix),
                    f"Ingested read-only copy of {proj.name} ({len(doc_files)} markdown docs, {sum(module_counts.values())} code files).",
                    f"{proj.source_prefix}/",
                    saved_at,
                    saved_at,
                    "proven",
                    "source_fact",
                )
            ],
        )
        _write_and_index(store, f"notes/sources/{src_note_id}.md", src_note, summary)

        store.record_source_hash(src_key, content_hash, saved_at, 2)
        store.conn.commit()
        summary.sources_ingested += 1
        summary.details.append(f"INGESTED desktop project {proj.name} -> notes/projects/{proj.slug}.md")


def seed_core_project_and_preference_notes(store: BrainStore, summary: IngestSummary) -> None:
    saved_at = now_berlin()

    core_projects = [
        (
            "axiom-wallet-tracker",
            "Project: Axiom Wallet Network Tracker",
            "Tracks Solana traders (decu, cented, megga), proves which side wallets belong to each trader, and measures 30-day trading activity.",
            ["decu", "cented", "megga", "relay-detector", "brain"],
            [
                Fact(
                    make_fact_id("Tracks three Solana traders: decu, cented, and megga in tracker.db.", "tracker.db:tracked_groups"),
                    "Tracks three Solana traders: decu, cented, and megga in tracker.db.",
                    "tracker.db:tracked_groups",
                    saved_at,
                    saved_at,
                    "proven",
                    "source_fact",
                ),
                Fact(
                    make_fact_id("Ownership proof requires direct transfer, private shared funder, or co-signing — never rent or co-trading alone.", "/workspace/wallet-network-tracker/MASTER-PLAN.md:L12"),
                    "Ownership proof requires a direct transfer, a private shared funder, or co-signing — never rent payments or co-trading alone.",
                    "/workspace/wallet-network-tracker/MASTER-PLAN.md:L12",
                    saved_at,
                    saved_at,
                    "proven",
                    "source_fact",
                ),
            ],
        ),
        (
            "relay-detector",
            "Project: decu Side-Wallet Relay Detector (INTERIM)",
            "Measures how decu's main wallet buys coins, sends them to side wallets (#16, #35, #26), receives them back, and sells them.",
            ["decu", "axiom-wallet-tracker", "brain"],
            [
                Fact(
                    make_fact_id("INTERIM relay scan paused at 52,200 of 58,048 blocks (~90%) with $244,550 deduplicated relayed volume.", "/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L3"),
                    "INTERIM: Relay scan paused at 52,200 of 58,048 blocks (~90%), showing $244,550 in deduplicated relayed volume across #16 ($229,006), #35 ($38,121), and #26 ($5,093).",
                    "/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L3",
                    saved_at,
                    saved_at,
                    "partial",
                    "source_fact",
                ),
            ],
        ),
        (
            "brain",
            "Project: Local AI Brain",
            "Local, free, plain-text Obsidian-compatible knowledge base with a rebuildable SQLite FTS5 search index, secret blocker, and trader-wallet bubble map.",
            ["axiom-wallet-tracker", "relay-detector", "user-preferences"],
            [
                Fact(
                    make_fact_id("Markdown files in notes/ and inbox/ are the source of truth; SQLite FTS5 index is rebuildable.", "/workspace/brain-research/REPORT.md:L110"),
                    "Markdown files in notes/ and inbox/ are the master copy; the SQLite FTS5 database in index/ is a rebuildable lookup index.",
                    "/workspace/brain-research/REPORT.md:L110",
                    saved_at,
                    saved_at,
                    "proven",
                    "source_fact",
                ),
            ],
        ),
    ]

    for nid, title, summ, links, facts in core_projects:
        note = Note(
            note_id=nid,
            title=title,
            category="projects",
            summary=summ,
            created_at=saved_at,
            updated_at=saved_at,
            status="partial" if nid == "relay-detector" else "proven",
            trust="reviewed",
            tags=["project", nid],
            links=links,
            facts=facts,
        )
        _write_and_index(store, f"notes/projects/{nid}.md", note, summary)

    prefs_note = Note(
        note_id="user-preferences",
        title="Working Preferences",
        category="preferences",
        summary="Core working rules and preferences applied across every project and brain note.",
        created_at=saved_at,
        updated_at=saved_at,
        status="proven",
        trust="reviewed",
        tags=["preferences", "rules"],
        links=["brain", "axiom-wallet-tracker"],
        facts=[
            Fact(
                make_fact_id("Use plain English (ELI5) everywhere in chat, notes, and UI.", "START-HERE.md"),
                "Use plain English (ELI5) everywhere in chat, notes, and UI — replace crypto jargon and cryptic labels.",
                "START-HERE.md",
                saved_at,
                saved_at,
                "proven",
                "source_fact",
            ),
            Fact(
                make_fact_id("Report all timestamps in Europe/Berlin (CET/CEST).", "START-HERE.md"),
                "Report all timestamps in Europe/Berlin (CET/CEST).",
                "START-HERE.md",
                saved_at,
                saved_at,
                "proven",
                "source_fact",
            ),
            Fact(
                make_fact_id("Desktop-only UI: skip mobile layouts and mobile screenshot checks unless asked.", "START-HERE.md"),
                "Desktop-only UI: skip mobile layouts, breakpoints, and mobile screenshot checks unless asked.",
                "START-HERE.md",
                saved_at,
                saved_at,
                "proven",
                "source_fact",
            ),
            Fact(
                make_fact_id("Never ingest or write .env files, keys, tokens, or HELIUS_API_KEY values.", "START-HERE.md"),
                "Never ingest, log, commit, or write .env files, keys, tokens, or HELIUS_API_KEY / HELIUS_API_KEY_2 values.",
                "START-HERE.md",
                saved_at,
                saved_at,
                "proven",
                "source_fact",
            ),
            Fact(
                make_fact_id("Stay read-only on source data and never invent numbers or mark partial checks as final.", "START-HERE.md"),
                "Stay read-only on source data, never invent facts, and clearly mark interim or partial results.",
                "START-HERE.md",
                saved_at,
                saved_at,
                "proven",
                "source_fact",
            ),
        ],
    )
    _write_and_index(store, "notes/preferences/user-preferences.md", prefs_note, summary)
    store.conn.commit()


def run_ingest(config: BrainConfig, store: BrainStore, force: bool = False) -> IngestSummary:
    summary = IngestSummary()
    seed_core_project_and_preference_notes(store, summary)
    ingest_tracker_db(config, store, summary, force=force)
    ingest_markdown_docs(config, store, summary, force=force)
    ingest_desktop_projects(config, store, summary, force=force)
    return summary
