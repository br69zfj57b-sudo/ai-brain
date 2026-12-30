"""Core Brain operations: add (via inbox, deduped, create-only), supersede, review, stats."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from brain.markdown_io import parse_note, safe_read_text, write_note
from brain.models import Fact, FactKind, FactStatus, Note, ValidationError, make_fact_id
from brain.store import BrainStore
from brain.timeutil import BERLIN_TZ, now_berlin


def _slugify(text: str, max_len: int = 48) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return (slug[:max_len].strip("-")) or "note"


@dataclass(frozen=True)
class AddResult:
    created: bool
    fact_id: str
    note_id: str
    path: Path
    reason: str


def add_fact(
    store: BrainStore,
    *,
    title: str,
    statement: str,
    source: str,
    valid_from: str | None = None,
    status: FactStatus = "unproven",
    kind: FactKind = "source_fact",
    links: list[str] | None = None,
    tags: list[str] | None = None,
) -> AddResult:
    """
    Add a new fact through inbox/ with trust='unreviewed'.
    Checks for an existing duplicate first; never overwrites an existing note or fact.
    """
    saved_at = now_berlin()
    vf = (valid_from or saved_at).strip()
    fact_id = make_fact_id(statement, source)

    # Validate boundary constraints via Fact constructor before touching disk.
    fact = Fact(
        fact_id=fact_id,
        statement=statement.strip(),
        source=source.strip(),
        valid_from=vf,
        saved_at=saved_at,
        status=status,
        kind=kind,
    )

    existing = store.find_fact(fact_id)
    if existing is not None:
        return AddResult(
            created=False,
            fact_id=fact_id,
            note_id=str(existing["note_id"]),
            path=store.root / str(existing["rel_path"]),
            reason="duplicate_exists",
        )

    slug = _slugify(title)
    note_id = f"inbox-{slug}-{fact_id[2:8]}"
    out_path = store.root / "inbox" / f"{note_id}.md"

    # Never overwrite an existing file (ECC create-only rule).
    if out_path.exists():
        return AddResult(
            created=False,
            fact_id=fact_id,
            note_id=note_id,
            path=out_path,
            reason="note_already_exists",
        )

    note = Note(
        note_id=note_id,
        title=title.strip(),
        category="inbox",
        summary=f"Unchecked incoming note added on {saved_at}.",
        created_at=saved_at,
        updated_at=saved_at,
        status=status,
        trust="unreviewed",
        tags=list(tags or ["inbox", "unreviewed"]),
        links=list(links or []),
        facts=[fact],
    )

    raw = write_note(out_path, note)
    store.index_note(out_path, note, raw)
    store.conn.commit()
    return AddResult(created=True, fact_id=fact_id, note_id=note_id, path=out_path, reason="created_in_inbox")


@dataclass(frozen=True)
class SupersedeResult:
    old_fact_id: str
    new_fact_id: str
    old_note_path: Path
    new_note_path: Path


def supersede_fact(
    store: BrainStore,
    *,
    old_fact_id: str,
    new_statement: str,
    new_source: str,
    valid_from: str | None = None,
    new_status: FactStatus = "proven",
    kind: FactKind | None = None,
) -> SupersedeResult:
    """
    Replace an old fact by creating a new note in inbox/ that supersedes it,
    and marking the old fact's status='superseded' with a pointer to the new fact.
    History is never erased.
    """
    old_row = store.find_fact(old_fact_id)
    if old_row is None:
        raise ValidationError(f"Cannot supersede unknown fact_id: {old_fact_id}")
    if old_row["status"] == "superseded":
        raise ValidationError(f"Fact {old_fact_id} is already superseded by {old_row['superseded_by']}.")

    saved_at = now_berlin()
    vf = (valid_from or saved_at).strip()
    new_kind: FactKind = kind or old_row["kind"]  # type: ignore[assignment]
    new_fact_id = make_fact_id(new_statement, new_source)
    if new_fact_id == old_fact_id:
        raise ValidationError("New fact is identical to the old fact.")

    # 1. Create the new superseding note in inbox/ (create-only, never overwrites)
    new_note_id = f"inbox-supersedes-{old_fact_id}-{new_fact_id[2:8]}"
    new_note_path = store.root / "inbox" / f"{new_note_id}.md"
    if new_note_path.exists():
        raise ValidationError(f"Superseding note already exists: {new_note_path}")

    new_fact = Fact(
        fact_id=new_fact_id,
        statement=new_statement.strip(),
        source=new_source.strip(),
        valid_from=vf,
        saved_at=saved_at,
        status=new_status,
        kind=new_kind,
        supersedes=old_fact_id,
    )

    new_note = Note(
        note_id=new_note_id,
        title=f"Update replacing {old_fact_id}",
        category="inbox",
        summary=f"Supersedes fact {old_fact_id} from [[{old_row['note_id']}]].",
        created_at=saved_at,
        updated_at=saved_at,
        status=new_status,
        trust="unreviewed",
        tags=["inbox", "supersedes"],
        links=[str(old_row["note_id"])],
        facts=[new_fact],
    )

    # 2. Update the old note's fact status to 'superseded' while keeping the old statement intact.
    old_note_path = store.root / str(old_row["rel_path"])
    old_note = parse_note(safe_read_text(old_note_path), path_hint=str(old_note_path))
    updated_facts: list[Fact] = []
    for f in old_note.facts:
        if f.fact_id == old_fact_id:
            updated_facts.append(
                Fact(
                    fact_id=f.fact_id,
                    statement=f.statement,
                    source=f.source,
                    valid_from=f.valid_from,
                    saved_at=f.saved_at,
                    status="superseded",
                    kind=f.kind,
                    supersedes=f.supersedes,
                    superseded_by=new_fact_id,
                )
            )
        else:
            updated_facts.append(f)
    old_note.facts = updated_facts
    old_note.updated_at = saved_at
    if new_note_id not in old_note.links:
        old_note.links.append(new_note_id)

    raw_new = write_note(new_note_path, new_note)
    raw_old = write_note(old_note_path, old_note)
    store.index_note(new_note_path, new_note, raw_new)
    store.index_note(old_note_path, old_note, raw_old)
    store.conn.commit()

    return SupersedeResult(
        old_fact_id=old_fact_id,
        new_fact_id=new_fact_id,
        old_note_path=old_note_path,
        new_note_path=new_note_path,
    )


def review_brain(store: BrainStore, stale_days: int = 30) -> dict[str, list[dict[str, str]]]:
    """List conflicts, unproven ownership, interim/partial facts, unreviewed inbox items, and stale facts."""
    conflicts: list[dict[str, str]] = []
    unproven_wallets: list[dict[str, str]] = []
    partial_facts: list[dict[str, str]] = []
    unreviewed_notes: list[dict[str, str]] = []
    stale_facts: list[dict[str, str]] = []

    # 1. Shared wallets across multiple traders (potential ownership conflicts)
    for row in store.conn.execute("SELECT note_id, title, rel_path, meta_json, status FROM notes WHERE category = 'wallets'"):
        meta = json.loads(row["meta_json"])
        groups = [g for g in meta.get("traders", "").split(",") if g]
        if len(groups) > 1:
            conflicts.append(
                {
                    "kind": "shared_wallet_across_traders",
                    "note_id": row["note_id"],
                    "detail": f"Wallet {meta.get('address', row['note_id'])} appears under multiple traders: {', '.join(groups)} (never auto-merged).",
                    "path": row["rel_path"],
                }
            )
        if row["status"] == "unproven":
            unproven_wallets.append(
                {
                    "note_id": row["note_id"],
                    "title": row["title"],
                    "trader": meta.get("traders", "unknown"),
                    "path": row["rel_path"],
                }
            )

    # 2. Partial / interim facts
    for row in store.conn.execute(
        "SELECT fact_id, note_id, statement, source, valid_from FROM facts WHERE status = 'partial' ORDER BY note_id, fact_id LIMIT 50"
    ):
        partial_facts.append(
            {
                "fact_id": row["fact_id"],
                "note_id": row["note_id"],
                "statement": row["statement"],
                "source": row["source"],
                "valid_from": row["valid_from"],
            }
        )

    # 3. Unreviewed inbox notes
    for row in store.conn.execute("SELECT note_id, title, rel_path, created_at FROM notes WHERE trust = 'unreviewed' ORDER BY created_at DESC"):
        unreviewed_notes.append(
            {
                "note_id": row["note_id"],
                "title": row["title"],
                "path": row["rel_path"],
                "created_at": row["created_at"],
            }
        )

    # 4. Stale facts (valid_from older than stale_days)
    now_dt = datetime.now(BERLIN_TZ)
    for row in store.conn.execute("SELECT fact_id, note_id, statement, valid_from, source FROM facts WHERE status != 'superseded'"):
        vf = str(row["valid_from"]).strip()
        try:
            # Parse "YYYY-MM-DD HH:MM CET/CEST" or "YYYY-MM-DD"
            date_part = vf[:10]
            dt = datetime.strptime(date_part, "%Y-%m-%d").replace(tzinfo=BERLIN_TZ)
            age_days = (now_dt - dt).days
            if age_days > stale_days:
                stale_facts.append(
                    {
                        "fact_id": row["fact_id"],
                        "note_id": row["note_id"],
                        "valid_from": vf,
                        "age_days": str(age_days),
                        "statement": row["statement"][:120],
                    }
                )
        except ValueError:
            continue

    return {
        "conflicts": conflicts,
        "unproven_wallets": unproven_wallets,
        "partial_facts": partial_facts,
        "unreviewed_notes": unreviewed_notes,
        "stale_facts": stale_facts[:50],
    }


def get_stats(store: BrainStore) -> dict[str, object]:
    """Compute counts of notes, facts, wallets, links, and sources."""
    notes_by_cat = {
        r["category"]: r["cnt"]
        for r in store.conn.execute("SELECT category, COUNT(*) AS cnt FROM notes GROUP BY category ORDER BY category")
    }
    facts_by_status = {
        r["status"]: r["cnt"]
        for r in store.conn.execute("SELECT status, COUNT(*) AS cnt FROM facts GROUP BY status ORDER BY status")
    }
    facts_by_kind = {
        r["kind"]: r["cnt"]
        for r in store.conn.execute("SELECT kind, COUNT(*) AS cnt FROM facts GROUP BY kind ORDER BY kind")
    }
    total_notes = sum(notes_by_cat.values())
    total_facts = sum(facts_by_status.values())
    total_links = store.conn.execute("SELECT COUNT(*) FROM links").fetchone()[0]
    total_sources = store.conn.execute("SELECT COUNT(*) FROM ingested_sources").fetchone()[0]
    wallets_by_status = {
        r["status"]: r["cnt"]
        for r in store.conn.execute(
            "SELECT status, COUNT(*) AS cnt FROM notes WHERE category = 'wallets' GROUP BY status ORDER BY status"
        )
    }

    return {
        "total_notes": total_notes,
        "notes_by_category": notes_by_cat,
        "total_facts": total_facts,
        "facts_by_status": facts_by_status,
        "facts_by_kind": facts_by_kind,
        "wallets_total": notes_by_cat.get("wallets", 0),
        "wallets_by_status": wallets_by_status,
        "total_links": total_links,
        "ingested_sources": total_sources,
    }
