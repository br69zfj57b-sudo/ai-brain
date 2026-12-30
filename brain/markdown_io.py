"""Obsidian-compatible Markdown + YAML frontmatter reader/writer with atomic writes."""

from __future__ import annotations

import os
import re
import tempfile
from pathlib import Path

from brain.models import Fact, Note, ValidationError
from brain.secrets import assert_clean_write

BT = chr(96)
WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")
FACT_HEAD_RE = re.compile(r"^- \*\*\[([a-z_]+)\]\*\* " + BT + r"([^" + BT + r"]+)" + BT + r": (.+)$")
FACT_FIELD_RE = re.compile(r"^  - ([a-z_]+): " + BT + r"(.*)" + BT + r"$")


def _yaml_escape(val: str) -> str:
    s = str(val).replace("\n", " ").strip()
    if any(ch in s for ch in (":", "#", '"', "'", "[", "]", "{", "}", ",", "&", "*", "!", "|", ">", "%", "@")) or not s:
        escaped = s.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return s


def _yaml_unescape(val: str) -> str:
    s = val.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return s[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(s) >= 2 and s[0] == "'" and s[-1] == "'":
        return s[1:-1]
    return s


def extract_wikilinks(text: str) -> list[str]:
    seen: list[str] = []
    for m in WIKILINK_RE.finditer(text):
        target = m.group(1).strip()
        if target and target not in seen:
            seen.append(target)
    return seen


def render_note(note: Note) -> str:
    """Serialize a Note to Obsidian-compatible Markdown with YAML frontmatter."""
    lines: list[str] = ["---"]
    lines.append(f"id: {_yaml_escape(note.note_id)}")
    lines.append(f"title: {_yaml_escape(note.title)}")
    lines.append(f"category: {_yaml_escape(note.category)}")
    lines.append(f"status: {_yaml_escape(note.status)}")
    lines.append(f"trust: {_yaml_escape(note.trust)}")
    lines.append(f"created_at: {_yaml_escape(note.created_at)}")
    lines.append(f"updated_at: {_yaml_escape(note.updated_at)}")
    if note.tags:
        tag_str = ", ".join(_yaml_escape(t) for t in note.tags)
        lines.append(f"tags: [{tag_str}]")
    else:
        lines.append("tags: []")
    for k, v in sorted(note.meta.items()):
        lines.append(f"meta_{k}: {_yaml_escape(v)}")
    lines.append("---")
    lines.append("")
    lines.append(f"# {note.title}")
    lines.append("")
    if note.summary:
        lines.append(note.summary.strip())
        lines.append("")

    if note.links:
        link_str = " · ".join(f"[[{lnk}]]" for lnk in note.links)
        lines.append(f"**Related:** {link_str}")
        lines.append("")

    def _emit_facts(heading: str, items: list[Fact]) -> None:
        lines.append(f"## {heading}")
        lines.append("")
        if not items:
            lines.append("_None recorded yet._")
            lines.append("")
            return
        for f in items:
            stmt = f.statement.replace("\n", " ").strip()
            lines.append(f"- **[{f.status}]** {BT}{f.fact_id}{BT}: {stmt}")
            lines.append(f"  - source: {BT}{f.source}{BT}")
            lines.append(f"  - valid_from: {BT}{f.valid_from}{BT}")
            lines.append(f"  - saved_at: {BT}{f.saved_at}{BT}")
            if f.supersedes:
                lines.append(f"  - supersedes: {BT}{f.supersedes}{BT}")
            if f.superseded_by:
                lines.append(f"  - superseded_by: {BT}{f.superseded_by}{BT}")
        lines.append("")

    _emit_facts("Facts from Sources", note.source_facts)
    _emit_facts("Conclusions", note.conclusions)

    if note.body_extra.strip():
        lines.append("## Details")
        lines.append("")
        lines.append(note.body_extra.strip())
        lines.append("")

    return "\n".join(lines)


def parse_note(text: str, path_hint: str = "<memory>") -> Note:
    """Parse an Obsidian Markdown note written by render_note back into a Note object."""
    if not text.startswith("---\n"):
        raise ValidationError(f"Note missing YAML frontmatter: {path_hint}")
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        raise ValidationError(f"Note has unterminated YAML frontmatter: {path_hint}")

    fm_block = text[4:end_idx]
    body = text[end_idx + 5 :]

    fm: dict[str, str] = {}
    tags: list[str] = []
    meta: dict[str, str] = {}
    for raw_line in fm_block.splitlines():
        if not raw_line.strip() or ":" not in raw_line:
            continue
        k, v = raw_line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if k == "tags":
            inner = v.strip()
            if inner.startswith("[") and inner.endswith("]"):
                inner = inner[1:-1].strip()
                if inner:
                    tags = [_yaml_unescape(part) for part in inner.split(",") if part.strip()]
        elif k.startswith("meta_"):
            meta[k[5:]] = _yaml_unescape(v)
        else:
            fm[k] = _yaml_unescape(v)

    lines = body.splitlines()
    summary_lines: list[str] = []
    facts: list[Fact] = []
    extra_lines: list[str] = []
    section = "preamble"

    cur_fact_head: tuple[str, str, str, str] | None = None
    cur_fields: dict[str, str] = {}

    def _flush_fact() -> None:
        nonlocal cur_fact_head, cur_fields
        if cur_fact_head is None:
            return
        status, fact_id, stmt, kind = cur_fact_head
        facts.append(
            Fact(
                fact_id=fact_id,
                statement=stmt,
                source=cur_fields.get("source", ""),
                valid_from=cur_fields.get("valid_from", ""),
                saved_at=cur_fields.get("saved_at", ""),
                status=status,  # type: ignore[arg-type]
                kind=kind,  # type: ignore[arg-type]
                supersedes=cur_fields.get("supersedes") or None,
                superseded_by=cur_fields.get("superseded_by") or None,
            )
        )
        cur_fact_head = None
        cur_fields = {}

    for line in lines:
        if line.startswith("## Facts from Sources"):
            _flush_fact()
            section = "source_fact"
            continue
        if line.startswith("## Conclusions"):
            _flush_fact()
            section = "conclusion"
            continue
        if line.startswith("## Details"):
            _flush_fact()
            section = "details"
            continue

        if section == "preamble":
            if line.startswith("# ") or line.startswith("**Related:**"):
                continue
            summary_lines.append(line)
        elif section in ("source_fact", "conclusion"):
            m_head = FACT_HEAD_RE.match(line)
            if m_head:
                _flush_fact()
                cur_fact_head = (m_head.group(1), m_head.group(2), m_head.group(3), section)
                continue
            m_field = FACT_FIELD_RE.match(line)
            if m_field and cur_fact_head is not None:
                cur_fields[m_field.group(1)] = m_field.group(2)
                continue
        elif section == "details":
            extra_lines.append(line)

    _flush_fact()

    links = extract_wikilinks(body)
    return Note(
        note_id=fm.get("id", ""),
        title=fm.get("title", ""),
        category=fm.get("category", ""),
        summary="\n".join(summary_lines).strip(),
        created_at=fm.get("created_at", ""),
        updated_at=fm.get("updated_at", ""),
        status=fm.get("status", "proven"),  # type: ignore[arg-type]
        trust=fm.get("trust", "reviewed"),  # type: ignore[arg-type]
        tags=tags,
        links=links,
        meta=meta,
        facts=facts,
        body_extra="\n".join(extra_lines).strip(),
    )


def safe_read_text(path: Path) -> str:
    """Read a text file, refusing symlinks (ECC vault constraint)."""
    if path.is_symlink():
        raise ValidationError(f"Refusing to read symlink: {path}")
    return path.read_text(encoding="utf-8")


def atomic_write_text(path: Path, text: str) -> None:
    """Secret-scan and atomically write text to path via temp file + rename."""
    if path.is_symlink():
        raise ValidationError(f"Refusing to write symlink: {path}")
    assert_clean_write(path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".brain_tmp_", dir=str(path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise


def write_note(path: Path, note: Note) -> str:
    """Render, secret-scan, and atomically write a Note. Returns rendered markdown."""
    text = render_note(note)
    atomic_write_text(path, text)
    return text
