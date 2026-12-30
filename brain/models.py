"""Core domain types and boundary validation for the AI Brain."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Literal

FactStatus = Literal["proven", "unproven", "partial", "superseded"]
FactKind = Literal["source_fact", "conclusion"]
TrustLevel = Literal["reviewed", "unreviewed"]

VALID_STATUSES: frozenset[str] = frozenset({"proven", "unproven", "partial", "superseded"})
VALID_KINDS: frozenset[str] = frozenset({"source_fact", "conclusion"})
VALID_TRUST: frozenset[str] = frozenset({"reviewed", "unreviewed"})
VALID_CATEGORIES: frozenset[str] = frozenset(
    {"people", "wallets", "coins", "decisions", "findings", "projects", "preferences", "sources", "inbox"}
)


class ValidationError(ValueError):
    """Raised when a fact or note fails boundary validation."""


def make_fact_id(statement: str, source: str) -> str:
    """Deterministic short ID from normalized statement + source for deduplication."""
    norm = f"{statement.strip().lower()}|{source.strip().lower()}"
    return "f_" + hashlib.sha256(norm.encode("utf-8")).hexdigest()[:12]


@dataclass(frozen=True)
class Fact:
    fact_id: str
    statement: str
    source: str
    valid_from: str
    saved_at: str
    status: FactStatus
    kind: FactKind = "source_fact"
    superseded_by: str | None = None
    supersedes: str | None = None

    def __post_init__(self) -> None:
        if not self.statement or not self.statement.strip():
            raise ValidationError("Fact statement is required.")
        if not self.source or not self.source.strip():
            raise ValidationError("Every fact must have a non-empty source.")
        if not self.valid_from or not self.valid_from.strip():
            raise ValidationError("Every fact must have a valid_from timestamp.")
        if not self.saved_at or not self.saved_at.strip():
            raise ValidationError("Every fact must have a saved_at timestamp.")
        if self.status not in VALID_STATUSES:
            raise ValidationError(f"Invalid fact status: {self.status!r}. Must be one of {sorted(VALID_STATUSES)}.")
        if self.kind not in VALID_KINDS:
            raise ValidationError(f"Invalid fact kind: {self.kind!r}. Must be one of {sorted(VALID_KINDS)}.")
        if not self.fact_id or not self.fact_id.strip():
            raise ValidationError("fact_id is required.")


@dataclass
class Note:
    note_id: str
    title: str
    category: str
    summary: str
    created_at: str
    updated_at: str
    status: FactStatus = "proven"
    trust: TrustLevel = "reviewed"
    tags: list[str] = field(default_factory=list)
    links: list[str] = field(default_factory=list)
    meta: dict[str, str] = field(default_factory=dict)
    facts: list[Fact] = field(default_factory=list)
    body_extra: str = ""

    def __post_init__(self) -> None:
        if not self.note_id or not self.note_id.strip():
            raise ValidationError("note_id is required.")
        if not self.title or not self.title.strip():
            raise ValidationError("title is required.")
        if self.category not in VALID_CATEGORIES:
            raise ValidationError(f"Invalid category: {self.category!r}.")
        if self.status not in VALID_STATUSES:
            raise ValidationError(f"Invalid note status: {self.status!r}.")
        if self.trust not in VALID_TRUST:
            raise ValidationError(f"Invalid trust level: {self.trust!r}.")

    @property
    def source_facts(self) -> list[Fact]:
        return [f for f in self.facts if f.kind == "source_fact"]

    @property
    def conclusions(self) -> list[Fact]:
        return [f for f in self.facts if f.kind == "conclusion"]
