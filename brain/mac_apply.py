"""Safely apply an incremental Mac archive to the box's source copies."""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

from brain.secrets import scan_text
from brain.sync import sync_lock

PROJECTS = {"PumpFun-Launch-System", "Block-0-Desk", "Memescope-Bundle-Radar"}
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
MAX_TOTAL = 500 * 1024 * 1024


def atomic_write(path: Path, data: bytes, mtime: float | None = None):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".brain-refresh-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        if mtime is not None:
            os.utime(tmp, (mtime, mtime))
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def check_target(dest: Path, parts: tuple[str, ...]) -> Path:
    current = dest
    if current.is_symlink():
        raise RuntimeError(f"Destination is a symlink: {current}")
    for i, part in enumerate(parts):
        current = current / part
        if current.is_symlink():
            raise RuntimeError(f"Refusing symlink in destination: {current}")
        if i < len(parts) - 1 and current.exists() and not current.is_dir():
            raise RuntimeError(f"Destination parent is not a folder: {current}")
    return current


def validate(name: str, directory: bool = False) -> tuple[str, ...]:
    if directory:
        name = name.rstrip("/")
    parts = tuple(name.split("/"))
    if (
        not name or name.startswith("/") or "\\" in name or "\x00" in name
        or any(p in ("", ".", "..") for p in parts)
        or parts[0] not in PROJECTS
    ):
        raise RuntimeError(f"Unsafe or unexpected archive path: {name!r}")
    if not directory and len(parts) < 2:
        raise RuntimeError(f"Archive file is not inside a project: {name!r}")
    for i, part in enumerate(parts[1:], 1):
        low = part.lower()
        is_dir = directory or i < len(parts) - 1
        if low.startswith(".env") or part.startswith("._"):
            raise RuntimeError(f"Excluded file in archive: {name}")
        if is_dir and part in SKIP_DIRS:
            raise RuntimeError(f"Excluded folder in archive: {name}")
        if not is_dir and (
            low in LOCK_NAMES
            or low.endswith((".lock", "-lock.json", ".lockb", ".pem", ".key", ".p12", ".pfx", ".keystore", ".jks", ".token"))
            or low in ("credentials.json", "id_rsa", "id_ed25519", "id_ecdsa")
        ):
            raise RuntimeError(f"Excluded file in archive: {name}")
    return parts


def main() -> int:
    default_root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(
        prog="apply-mac-refresh.sh",
        description="Apply changed Mac files to the box copies under /workspace/brain-sources/desktop and run brain sync. Missing files are never deleted.",
    )
    ap.add_argument("archive", help="Path to the .tar.gz created by mac-refresh.sh")
    ap.add_argument("--root", default=str(default_root), help=argparse.SUPPRESS)
    ap.add_argument("--dest", default=os.environ.get("BRAIN_MAC_DEST", "/workspace/brain-sources/desktop"), help=argparse.SUPPRESS)
    args = ap.parse_args()

    root = Path(args.root).resolve()
    raw_dest = Path(args.dest).expanduser()
    if raw_dest.is_symlink():
        raise RuntimeError("Refusing symlink destination.")
    dest = raw_dest.resolve()
    mac = Path("/Users/nardok/Desktop").resolve()
    if dest == mac or mac in dest.parents or dest == root or root in dest.parents:
        raise RuntimeError("Refusing to write refresh files into protected Mac folders or the brain repo.")

    archive = Path(args.archive).expanduser().resolve()
    with sync_lock(root) as fd:
        incoming = []
        seen = set()
        total = 0
        with tarfile.open(archive, "r:gz") as tf:
            for member in tf:
                if member.isdir():
                    parts = validate(member.name, directory=True)
                    check_target(dest, parts)
                    continue
                if not member.isfile():
                    raise RuntimeError(f"Archive contains a link or special file: {member.name}")
                parts = validate(member.name)
                if parts in seen:
                    raise RuntimeError(f"Duplicate archive path: {member.name}")
                seen.add(parts)
                total += member.size
                if total > MAX_TOTAL:
                    raise RuntimeError("Archive is larger than 500 MB after unpacking.")
                stream = tf.extractfile(member)
                if stream is None:
                    raise RuntimeError(f"Could not read archive file: {member.name}")
                data = stream.read()
                try:
                    text = data.decode("utf-8")
                except UnicodeDecodeError:
                    raise RuntimeError(f"Archive contains a binary file: {member.name}") from None
                if "\x00" in text or re.search(r"[\x01-\x08\x0e-\x1f]", text):
                    raise RuntimeError(f"Archive contains a binary file: {member.name}")
                findings = scan_text(text, location=member.name)
                if findings:
                    raise RuntimeError(f"Secret scan blocked archive: {member.name} ({findings[0].rule})")
                target = check_target(dest, parts)
                if target.exists() and not target.is_file():
                    raise RuntimeError(f"Destination is not a regular file: {target}")
                incoming.append((parts, target, data, float(member.mtime)))

        for parts in seen:
            for i in range(1, len(parts)):
                if parts[:i] in seen:
                    raise RuntimeError("Archive contains conflicting file and folder paths.")

        changes = []
        unchanged = 0
        for parts, target, data, mtime in incoming:
            if target.exists():
                old = target.read_bytes()
                if old == data:
                    unchanged += 1
                    continue
                st = target.stat()
                if st.st_mtime > mtime + 1:
                    raise RuntimeError(f"Archive is older than the existing copy: {'/'.join(parts)}. Nothing was changed.")
                changes.append((parts, target, data, mtime, old, st.st_mtime))
            else:
                changes.append((parts, target, data, mtime, None, None))

        backup = None
        if any(old is not None for _, _, _, _, old, _ in changes):
            backup = dest.parent / "mac-refresh-backups" / str(time.time_ns())
            if backup.parent.is_symlink():
                raise RuntimeError("Refusing symlink backup folder.")
            backup.mkdir(parents=True, mode=0o700)
            for parts, _, _, _, old, old_mtime in changes:
                if old is not None:
                    atomic_write(backup.joinpath(*parts), old, old_mtime)

        applied = []
        try:
            dest.mkdir(parents=True, exist_ok=True)
            for change in changes:
                parts, target, data, mtime, old, old_mtime = change
                check_target(dest, parts)
                atomic_write(target, data, mtime)
                applied.append(change)
        except BaseException:
            for parts, target, data, mtime, old, old_mtime in reversed(applied):
                if old is None:
                    target.unlink()
                else:
                    atomic_write(target, old, old_mtime)
            raise

        print(f"Mac refresh applied: changed={len(changes)}, unchanged={unchanged}.", flush=True)
        if backup:
            print(f"Previous copies saved in {backup}", flush=True)

        env = os.environ.copy()
        env["BRAIN_SYNC_LOCK_FD"] = str(fd)
        p = subprocess.run(
            [str(root / "bin" / "brain"), "--root", str(root), "sync", "--sources-only-changed"],
            cwd=root, env=env, pass_fds=(fd,),
        )
        if p.returncode:
            print("Files were applied, but brain sync failed. Fix the reported problem and rerun bin/brain sync.", file=sys.stderr)
        return p.returncode


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        from brain.secrets import redact_text
        print(f"ERROR: {redact_text(str(exc))}", file=sys.stderr)
        raise SystemExit(1)
