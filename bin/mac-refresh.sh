#!/usr/bin/env bash
# Run on the Mac. Reads the three Desktop projects; never changes them.
set -euo pipefail
exec python3 - "$@" <<'PY'
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import io
import json
import os
import re
import stat
import sys
import tarfile
import tempfile
import time
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
    BERLIN = ZoneInfo("Europe/Berlin")
except Exception:
    BERLIN = None

PROJECTS = ("PumpFun-Launch-System", "Block-0-Desk", "Memescope-Bundle-Radar")
SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv",
    "dist", "build", "out", "coverage", "target", ".next", ".cache",
}
LOCK_NAMES = {
    "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
    "bun.lock", "bun.lockb", "cargo.lock", "poetry.lock", "pipfile.lock",
    "gemfile.lock", "composer.lock", "uv.lock", "go.sum", "podfile.lock",
    "packages.lock.json", "pubspec.lock", "pdm.lock", "mix.lock", "flake.lock",
    "deno.lock", "yarn-error.log",
}
SECRET_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".keystore", ".jks", ".token")
BINARY_SUFFIXES = (
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz",
    ".tgz", ".bz2", ".xz", ".7z", ".tar", ".mp3", ".mp4", ".mov", ".wav",
    ".woff", ".woff2", ".ttf", ".otf", ".so", ".dylib", ".dll", ".exe",
    ".pyc", ".pyo", ".class", ".jar", ".db", ".sqlite", ".sqlite3", ".wasm",
)
SECRET_RE = re.compile(
    r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"
    r"|\bHELIUS_API_KEY(?:_[234])?\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}"
    r"|helius-rpc\.com[^\s\"']*[?&]api-key=[A-Za-z0-9_\-]{8,}"
    r"|\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|private[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"
    r"|\bsk-(?:ant-)?[A-Za-z0-9_\-]{20,}\b"
    r"|\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b"
    r"|\bAKIA[0-9A-Z]{16}\b"
    r"|\bBearer\s+[A-Za-z0-9_\-.=]{20,}"
    r"|\[\s*(?:\d{1,3}\s*,\s*){63}\d{1,3}\s*\]",
    re.IGNORECASE,
)

def berlin(ts):
    if BERLIN is not None:
        return dt.datetime.fromtimestamp(ts, BERLIN).strftime("%Y-%m-%d %H:%M:%S %Z")
    return dt.datetime.fromtimestamp(ts).astimezone().isoformat(timespec="seconds")

def parse_since(value):
    if re.fullmatch(r"\d+(?:\.\d+)?", value):
        return float(value)
    try:
        d = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("Use Unix seconds or an ISO date/time, for example 2026-12-30T17:38:00+01:00.")
    if d.tzinfo is None:
        if BERLIN is None:
            raise ValueError("This Python has no time-zone data; include a UTC offset or use Unix seconds.")
        d = d.replace(tzinfo=BERLIN)
    return d.timestamp()

def excluded(name, is_dir=False):
    low = name.lower()
    if low.startswith(".env") or name.startswith("._"):
        return True
    if is_dir:
        return name in SKIP_DIRS
    if low in LOCK_NAMES or low.endswith((".lock", "-lock.json", ".lockb")):
        return True
    if low in (".ds_store", "credentials.json", "id_rsa", "id_ed25519", "id_ecdsa") or low.endswith(SECRET_SUFFIXES):
        return True
    if low.endswith(BINARY_SUFFIXES) or low.endswith((".db-wal", ".db-shm")):
        return True
    return False

def is_text(data):
    if b"\0" in data:
        return None
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if re.search(r"[\x01-\x08\x0e-\x1f]", text):
        return None
    return text

def main():
    ap = argparse.ArgumentParser(
        prog="mac-refresh.sh",
        description="Pack changed text files from the three Mac projects into /Users/nardok/.brain-refresh/. Read-only on the projects.",
    )
    ap.add_argument("timestamp", nargs="?", help="Only include files changed after this Unix time or ISO date/time")
    ap.add_argument("--since", help="Same as the positional timestamp; times without a zone are Europe/Berlin")
    args = ap.parse_args()
    if args.timestamp and args.since:
        ap.error("Give the timestamp only once.")

    desktop = Path(os.environ.get("BRAIN_MAC_DESKTOP", "/Users/nardok/Desktop")).expanduser()
    output = Path(os.environ.get("BRAIN_MAC_OUTPUT", "/Users/nardok/.brain-refresh")).expanduser()
    started = time.time()

    for name in PROJECTS:
        p = desktop / name
        if p.is_symlink() or not p.is_dir():
            raise RuntimeError(f"Project folder is missing or is a symlink: {p}")
    if output.is_symlink():
        raise RuntimeError(f"Refusing symlink output folder: {output}")
    resolved_out = output.resolve()
    for name in PROJECTS:
        src = (desktop / name).resolve()
        if resolved_out == src or src in resolved_out.parents:
            raise RuntimeError("Output folder must not be inside a Mac project.")
    if resolved_out == desktop.resolve():
        raise RuntimeError("Output folder must not be the Desktop folder.")

    os.umask(0o077)
    output.mkdir(parents=True, exist_ok=True)
    state_path = output / "last-export.json"
    raw_since = args.since or args.timestamp
    if raw_since is not None:
        since = parse_since(raw_since)
    elif state_path.exists():
        if state_path.is_symlink():
            raise RuntimeError("Refusing symlink checkpoint.")
        since = float(json.loads(state_path.read_text())["created_at"])
    else:
        since = 0.0
    if since > started:
        raise RuntimeError("The timestamp is in the future.")

    archive = output / ("mac-refresh-" + dt.datetime.fromtimestamp(started, dt.timezone.utc).strftime("%Y%m%dT%H%M%S") + f"-{time.time_ns() % 1000000000:09d}.tar.gz")
    count = 0
    secret_count = 0
    fd, tmp_name = tempfile.mkstemp(prefix=".mac-refresh-", suffix=".tmp", dir=str(output))
    os.close(fd)
    try:
        with tarfile.open(tmp_name, "w:gz", format=tarfile.PAX_FORMAT) as tf:
            def walk_error(err):
                raise err

            for project in PROJECTS:
                base = desktop / project
                for dp, dns, fns in os.walk(str(base), topdown=True, onerror=walk_error, followlinks=False):
                    dns[:] = sorted(
                        d for d in dns
                        if not excluded(d, is_dir=True) and not (Path(dp) / d).is_symlink()
                    )
                    for fn in sorted(fns):
                        if excluded(fn):
                            continue
                        p = Path(dp) / fn
                        st = p.lstat()
                        if not stat.S_ISREG(st.st_mode):
                            continue
                        if st.st_mtime <= since and st.st_ctime <= since:
                            continue
                        flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
                        with os.fdopen(os.open(str(p), flags), "rb") as fh:
                            before = os.fstat(fh.fileno())
                            if not stat.S_ISREG(before.st_mode):
                                raise RuntimeError(f"File changed type while reading: {p}")
                            data = fh.read()
                            after = os.fstat(fh.fileno())
                        if (before.st_size, before.st_mtime_ns, before.st_ctime_ns) != (after.st_size, after.st_mtime_ns, after.st_ctime_ns):
                            raise RuntimeError(f"File changed while being read; run again: {p}")
                        text = is_text(data)
                        if text is None:
                            continue
                        rel = project + "/" + p.relative_to(base).as_posix()
                        live = any(
                            len(os.environ.get(k, "")) >= 8 and os.environ[k] in text
                            for k in ("HELIUS_API_KEY", "HELIUS_API_KEY_2", "HELIUS_API_KEY_3", "HELIUS_API_KEY_4", "BRAIN_GITHUB_TOKEN")
                        )
                        if live or SECRET_RE.search(text):
                            secret_count += 1
                            print(f"Skipped possible secret: {rel}", file=sys.stderr)
                            continue
                        info = tarfile.TarInfo(rel)
                        info.size = len(data)
                        info.mtime = after.st_mtime
                        info.mode = 0o644
                        tf.addfile(info, io.BytesIO(data))
                        count += 1
        os.replace(tmp_name, str(archive))
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)

    fd, state_tmp = tempfile.mkstemp(prefix=".checkpoint-", suffix=".tmp", dir=str(output))
    try:
        with os.fdopen(fd, "w") as fh:
            json.dump({"created_at": started, "archive": str(archive)}, fh)
        os.replace(state_tmp, str(state_path))
    finally:
        if os.path.exists(state_tmp):
            os.unlink(state_tmp)

    print(str(archive))
    print(
        f"Packed {count} changed text file(s) since {berlin(since) if since else 'the beginning'}; "
        f"skipped {secret_count} file(s) with possible secrets. "
        f"Next check: --since {started:.6f} ({berlin(started)}).",
        file=sys.stderr,
    )

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
PY
