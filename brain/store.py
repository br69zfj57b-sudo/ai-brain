"""Rebuildable SQLite FTS5 search and graph index built from Markdown notes."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path

from brain.markdown_io import parse_note, safe_read_text
from brain.models import Note


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS notes (
    note_id TEXT PRIMARY KEY,
    rel_path TEXT NOT NULL,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    status TEXT NOT NULL,
    trust TEXT NOT NULL,
    summary TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    tags_json TEXT NOT NULL,
    meta_json TEXT NOT NULL,
    content_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS facts (
    fact_id TEXT PRIMARY KEY,
    note_id TEXT NOT NULL,
    rel_path TEXT NOT NULL,
    title TEXT NOT NULL,
    statement TEXT NOT NULL,
    source TEXT NOT NULL,
    valid_from TEXT NOT NULL,
    saved_at TEXT NOT NULL,
    status TEXT NOT NULL,
    kind TEXT NOT NULL,
    supersedes TEXT,
    superseded_by TEXT,
    FOREIGN KEY (note_id) REFERENCES notes(note_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS links (
    from_note_id TEXT NOT NULL,
    to_target TEXT NOT NULL,
    PRIMARY KEY (from_note_id, to_target)
);

CREATE TABLE IF NOT EXISTS ingested_sources (
    source_path TEXT PRIMARY KEY,
    content_hash TEXT NOT NULL,
    ingested_at TEXT NOT NULL,
    note_count INTEGER NOT NULL DEFAULT 0
);

CREATE VIRTUAL TABLE IF NOT EXISTS facts_fts USING fts5(
    fact_id UNINDEXED,
    note_id,
    title,
    statement,
    source,
    status UNINDEXED,
    kind UNINDEXED,
    rel_path UNINDEXED,
    tokenize="unicode61 tokenchars '_-.'"
);

CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(
    note_id,
    title,
    category UNINDEXED,
    summary,
    body,
    rel_path UNINDEXED,
    tokenize="unicode61 tokenchars '_-.'"
);
"""


@dataclass(frozen=True)
class SearchHit:
    hit_type: str  # "fact" or "note"
    note_id: str
    title: str
    rel_path: str
    text: str
    source: str
    status: str
    kind: str
    valid_from: str
    fact_id: str | None = None
    match_mode: str = "fts"


def _fts_query(raw: str) -> str:
    """Build a safe FTS5 query string from arbitrary user input."""
    cleaned = raw.strip()
    if not cleaned:
        return ""
    # Split on whitespace and quote each token so special characters never break FTS5 syntax.
    tokens = [t.replace('"', "") for t in re.split(r"\s+", cleaned) if t.strip()]
    if not tokens:
        return ""
    return " AND ".join(f'"{t}"' for t in tokens)


class BrainStore:
    def __init__(self, root: Path, db_path: Path | None = None) -> None:
        self.root = root.resolve()
        self.db_path = (db_path or (self.root / "index" / "brain.sqlite")).resolve()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript(SCHEMA_SQL)

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> "BrainStore":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def get_source_hash(self, source_path: str) -> str | None:
        row = self.conn.execute(
            "SELECT content_hash FROM ingested_sources WHERE source_path = ?",
            (source_path,),
        ).fetchone()
        return str(row["content_hash"]) if row else None

    def record_source_hash(self, source_path: str, content_hash: str, ingested_at: str, note_count: int) -> None:
        self.conn.execute(
            """
            INSERT INTO ingested_sources (source_path, content_hash, ingested_at, note_count)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(source_path) DO UPDATE SET
                content_hash = excluded.content_hash,
                ingested_at = excluded.ingested_at,
                note_count = excluded.note_count
            """,
            (source_path, content_hash, ingested_at, note_count),
        )
        self.conn.commit()

    def index_note(self, path: Path, note: Note, raw_text: str) -> None:
        rel_path = str(path.resolve().relative_to(self.root))
        content_hash = hashlib.sha256(raw_text.encode("utf-8")).hexdigest()

        # Remove old entries for this note_id before re-inserting (idempotent).
        self.conn.execute("DELETE FROM facts_fts WHERE note_id = ?", (note.note_id,))
        self.conn.execute("DELETE FROM notes_fts WHERE note_id = ?", (note.note_id,))
        self.conn.execute("DELETE FROM facts WHERE note_id = ?", (note.note_id,))
        self.conn.execute("DELETE FROM links WHERE from_note_id = ?", (note.note_id,))
        self.conn.execute("DELETE FROM notes WHERE note_id = ?", (note.note_id,))

        self.conn.execute(
            """
            INSERT INTO notes (
                note_id, rel_path, title, category, status, trust, summary,
                created_at, updated_at, tags_json, meta_json, content_hash
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                note.note_id,
                rel_path,
                note.title,
                note.category,
                note.status,
                note.trust,
                note.summary,
                note.created_at,
                note.updated_at,
                json.dumps(note.tags),
                json.dumps(note.meta),
                content_hash,
            ),
        )

        self.conn.execute(
            "INSERT INTO notes_fts (note_id, title, category, summary, body, rel_path) VALUES (?, ?, ?, ?, ?, ?)",
            (note.note_id, note.title, note.category, note.summary, note.body_extra, rel_path),
        )

        for f in note.facts:
            self.conn.execute(
                """
                INSERT OR REPLACE INTO facts (
                    fact_id, note_id, rel_path, title, statement, source,
                    valid_from, saved_at, status, kind, supersedes, superseded_by
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    f.fact_id,
                    note.note_id,
                    rel_path,
                    note.title,
                    f.statement,
                    f.source,
                    f.valid_from,
                    f.saved_at,
                    f.status,
                    f.kind,
                    f.supersedes,
                    f.superseded_by,
                ),
            )
            self.conn.execute(
                """
                INSERT INTO facts_fts (fact_id, note_id, title, statement, source, status, kind, rel_path)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (f.fact_id, note.note_id, note.title, f.statement, f.source, f.status, f.kind, rel_path),
            )

        for target in note.links:
            self.conn.execute(
                "INSERT OR IGNORE INTO links (from_note_id, to_target) VALUES (?, ?)",
                (note.note_id, target),
            )

    def rebuild(self) -> tuple[int, int]:
        """Rebuild the entire SQLite index from notes/ and inbox/ markdown files."""
        self.conn.execute("DELETE FROM facts_fts")
        self.conn.execute("DELETE FROM notes_fts")
        self.conn.execute("DELETE FROM facts")
        self.conn.execute("DELETE FROM links")
        self.conn.execute("DELETE FROM notes")

        note_count = 0
        fact_count = 0
        for base in (self.root / "notes", self.root / "inbox"):
            if not base.exists():
                continue
            for md_path in sorted(base.rglob("*.md")):
                if md_path.is_symlink():
                    continue
                raw = safe_read_text(md_path)
                note = parse_note(raw, path_hint=str(md_path))
                self.index_note(md_path, note, raw)
                note_count += 1
                fact_count += len(note.facts)
        self.conn.commit()
        return note_count, fact_count

    def search(self, query: str, limit: int = 20, include_superseded: bool = False) -> list[SearchHit]:
        """Exact + FTS5 search over facts and notes. Always includes source for each hit."""
        q = query.strip()
        if not q:
            return []

        hits: list[SearchHit] = []
        seen_keys: set[tuple[str, str]] = set()
        like_pat = f"%{q}%"

        # 1. Exact substring match on facts (guarantees exact wallet addresses & tx signatures hit first)
        exact_fact_rows = self.conn.execute(
            """
            SELECT fact_id, note_id, rel_path, title, statement, source, valid_from, status, kind
            FROM facts
            WHERE (statement LIKE ? OR source LIKE ? OR note_id LIKE ? OR title LIKE ? OR fact_id = ?)
            ORDER BY CASE status WHEN 'proven' THEN 0 WHEN 'partial' THEN 1 WHEN 'unproven' THEN 2 ELSE 3 END,
                     saved_at DESC
            LIMIT ?
            """,
            (like_pat, like_pat, like_pat, like_pat, q, limit * 2),
        ).fetchall()

        for r in exact_fact_rows:
            if not include_superseded and r["status"] == "superseded":
                continue
            key = ("fact", r["fact_id"])
            if key in seen_keys:
                continue
            seen_keys.add(key)
            hits.append(
                SearchHit(
                    hit_type="fact",
                    fact_id=r["fact_id"],
                    note_id=r["note_id"],
                    title=r["title"],
                    rel_path=r["rel_path"],
                    text=r["statement"],
                    source=r["source"],
                    status=r["status"],
                    kind=r["kind"],
                    valid_from=r["valid_from"],
                    match_mode="exact",
                )
            )
            if len(hits) >= limit:
                return hits

        # 2. FTS5 ranked search on facts
        fts_q = _fts_query(q)
        if fts_q:
            try:
                fts_fact_rows = self.conn.execute(
                    """
                    SELECT f.fact_id, f.note_id, f.rel_path, f.title, f.statement, f.source, f.valid_from, f.status, f.kind
                    FROM facts_fts
                    JOIN facts f ON f.fact_id = facts_fts.fact_id
                    WHERE facts_fts MATCH ?
                    ORDER BY bm25(facts_fts)
                    LIMIT ?
                    """,
                    (fts_q, limit * 2),
                ).fetchall()
            except sqlite3.OperationalError:
                fts_fact_rows = []

            for r in fts_fact_rows:
                if not include_superseded and r["status"] == "superseded":
                    continue
                key = ("fact", r["fact_id"])
                if key in seen_keys:
                    continue
                seen_keys.add(key)
                hits.append(
                    SearchHit(
                        hit_type="fact",
                        fact_id=r["fact_id"],
                        note_id=r["note_id"],
                        title=r["title"],
                        rel_path=r["rel_path"],
                        text=r["statement"],
                        source=r["source"],
                        status=r["status"],
                        kind=r["kind"],
                        valid_from=r["valid_from"],
                        match_mode="fts",
                    )
                )
                if len(hits) >= limit:
                    return hits

        # 3. Note-level match if we still have room
        note_rows = self.conn.execute(
            """
            SELECT note_id, rel_path, title, summary, status, updated_at
            FROM notes
            WHERE (note_id LIKE ? OR title LIKE ? OR summary LIKE ?)
            LIMIT ?
            """,
            (like_pat, like_pat, like_pat, limit),
        ).fetchall()
        for r in note_rows:
            if not include_superseded and r["status"] == "superseded":
                continue
            key = ("note", r["note_id"])
            if key in seen_keys:
                continue
            seen_keys.add(key)
            hits.append(
                SearchHit(
                    hit_type="note",
                    note_id=r["note_id"],
                    title=r["title"],
                    rel_path=r["rel_path"],
                    text=r["summary"],
                    source=r["rel_path"],
                    status=r["status"],
                    kind="note_summary",
                    valid_from=r["updated_at"],
                    match_mode="exact",
                )
            )
            if len(hits) >= limit:
                break

        return hits

    def find_fact(self, fact_id: str) -> sqlite3.Row | None:
        return self.conn.execute("SELECT * FROM facts WHERE fact_id = ?", (fact_id,)).fetchone()
