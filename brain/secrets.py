"""Secret scanner that blocks credentials, private keys, and .env leaks before writes."""

from __future__ import annotations

import os
import re
import tarfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


class SecretDetectedError(ValueError):
    """Raised when a secret or forbidden path is detected before writing or exporting."""

    def __init__(self, findings: list[SecretFinding]) -> None:
        self.findings = findings
        summary = "; ".join(f"{f.rule} ({f.location})" for f in findings[:5])
        super().__init__(f"Secret scan blocked operation: {summary}")


@dataclass(frozen=True)
class SecretFinding:
    rule: str
    location: str
    snippet: str


FORBIDDEN_PATH_RE = re.compile(
    r"(^|/)\.env(\.[^/]+)?$|(^|/)[^/]*\.(key|pem|p12|pfx)$",
    re.IGNORECASE,
)

SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private_key_block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("helius_env_assignment", re.compile(r"\bHELIUS_API_KEY(?:_[234])?\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}", re.IGNORECASE)),
    ("helius_url_key", re.compile(r"helius-rpc\.com[^\s\"']*[?&]api-key=[A-Za-z0-9_\-]{8,}", re.IGNORECASE)),
    ("generic_api_key_assignment", re.compile(r"\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|private[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}['\"]?", re.IGNORECASE)),
    ("openai_or_anthropic_key", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_\-]{20,}\b")),
    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("bearer_token", re.compile(r"\bBearer\s+[A-Za-z0-9_\-\.=]{20,}")),
    ("solana_keypair_json", re.compile(r"\[\s*(?:\d{1,3}\s*,\s*){63}\d{1,3}\s*\]")),
]

WATCHED_ENV_VARS = (
    "BRAIN_GITHUB_TOKEN",
    "HELIUS_API_KEY",
    "HELIUS_API_KEY_2",
    "HELIUS_API_KEY_3",
    "HELIUS_API_KEY_4",
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "GITHUB_TOKEN",
    "GH_TOKEN",
)


def is_forbidden_path(path: str | Path) -> bool:
    norm = str(path).replace("\\", "/")
    return bool(FORBIDDEN_PATH_RE.search(norm))


def scan_text(text: str, location: str = "<memory>") -> list[SecretFinding]:
    """Return all secret findings in text. Never returns the raw secret value in snippets."""
    findings: list[SecretFinding] = []

    if is_forbidden_path(location):
        findings.append(SecretFinding("forbidden_secret_file", location, "[forbidden filename]"))

    for env_name in WATCHED_ENV_VARS:
        val = os.environ.get(env_name, "")
        if len(val) >= 8 and val in text:
            findings.append(SecretFinding(f"live_env_{env_name.lower()}", location, "[REDACTED]"))

    for rule, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            findings.append(SecretFinding(rule, location, "[REDACTED]"))

    return findings


def redact_text(text: str) -> str:
    """Replace any matched secret pattern or live env value with [REDACTED]."""
    out = text
    for env_name in WATCHED_ENV_VARS:
        val = os.environ.get(env_name, "")
        if len(val) >= 8 and val in out:
            out = out.replace(val, "[REDACTED]")
    for _rule, pattern in SECRET_PATTERNS:
        out = pattern.sub("[REDACTED]", out)
    return out


def assert_clean_write(path: str | Path, text: str) -> None:
    """Block a write if path is forbidden or text contains any secret pattern."""
    findings = scan_text(text, location=str(path))
    if findings:
        raise SecretDetectedError(findings)


def scan_paths(paths: Iterable[Path], root: Path | None = None) -> list[SecretFinding]:
    """Scan a list of files for forbidden paths or secret content."""
    findings: list[SecretFinding] = []
    for p in paths:
        if p.is_symlink() or not p.is_file():
            continue
        rel = str(p.relative_to(root)) if root and p.is_relative_to(root) else str(p)
        if is_forbidden_path(rel):
            findings.append(SecretFinding("forbidden_secret_file", rel, "[forbidden filename]"))
            continue
        try:
            raw = p.read_bytes()
        except OSError:
            continue
        if b"\x00" in raw[:4096]:
            continue
        text = raw.decode("utf-8", errors="replace")
        findings.extend(scan_text(text, location=rel))
    return findings


def scan_directory(root: Path, ignore_dirs: set[str] | None = None) -> list[SecretFinding]:
    """Walk a directory tree and scan all text files."""
    skip = ignore_dirs if ignore_dirs is not None else {".git", "__pycache__", "index", "node_modules"}
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = [d for d in dirnames if d not in skip]
        for fname in filenames:
            files.append(Path(dirpath) / fname)
    return scan_paths(files, root=root)


def scan_tarball(tar_path: Path) -> list[SecretFinding]:
    """Scan every member of a .tar.gz archive for forbidden filenames or secrets."""
    findings: list[SecretFinding] = []
    with tarfile.open(tar_path, "r:gz") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            name = member.name
            if is_forbidden_path(name):
                findings.append(SecretFinding("forbidden_secret_file", name, "[forbidden filename]"))
                continue
            f = tf.extractfile(member)
            if f is None:
                continue
            raw = f.read()
            if b"\x00" in raw[:4096]:
                continue
            text = raw.decode("utf-8", errors="replace")
            findings.extend(scan_text(text, location=name))
    return findings
