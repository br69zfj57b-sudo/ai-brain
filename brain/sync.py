"""Event-driven, locked sync of the local brain to the private GitHub repo."""

from __future__ import annotations

import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlsplit

from brain.config import BrainConfig
from brain.graph import write_map_outputs
from brain.ingest import SKIP_DIRS, run_ingest
from brain.secrets import SecretFinding, is_forbidden_path, redact_text, scan_directory, scan_text
from brain.store import BrainStore
from brain.timeutil import now_berlin

CREDENTIAL_HELPER = (
    '!f() { if [ "$1" = get ] && [ -n "$BRAIN_GITHUB_TOKEN" ]; then '
    'echo username=x-access-token; echo "password=$BRAIN_GITHUB_TOKEN"; fi; }; f'
)


class SyncError(RuntimeError):
    pass


class Git:
    def __init__(self, root: Path):
        self.root = root

    def proc(self, *args: str, check: bool = True, network: bool = False, input: bytes | None = None):
        cmd = ["git", "-c", "core.quotepath=false"]
        env = os.environ.copy()
        env["GIT_TERMINAL_PROMPT"] = "0"
        if network:
            cmd += ["-c", "credential.helper=", "-c", f"credential.helper={CREDENTIAL_HELPER}"]
        cmd += list(args)
        try:
            p = subprocess.run(cmd, cwd=self.root, env=env, input=input, capture_output=True,
                               timeout=120 if network else None)
        except subprocess.TimeoutExpired:
            raise SyncError(f"git {args[0]} timed out.") from None
        if check and p.returncode:
            detail = redact_text((p.stderr or p.stdout).decode("utf-8", errors="replace").strip())
            raise SyncError(f"git {args[0]} failed ({p.returncode}): {detail}")
        return p

    def run(self, *args: str, **kw) -> bytes:
        return self.proc(*args, **kw).stdout

    def text(self, *args: str, **kw) -> str:
        return self.run(*args, **kw).decode("utf-8", errors="surrogateescape").strip()

    def ok(self, *args: str) -> bool:
        return self.proc(*args, check=False).returncode == 0


def git_dir(root: Path) -> Path:
    return Path(Git(root).text("rev-parse", "--absolute-git-dir"))


@contextmanager
def sync_lock(root: Path):
    """OS lock released automatically even if the process is killed."""
    path = git_dir(root) / "brain-sync.lock"
    inherited = os.environ.get("BRAIN_SYNC_LOCK_FD")
    if inherited:
        fd = int(inherited)
        a, b = os.fstat(fd), path.stat()
        if (a.st_dev, a.st_ino) != (b.st_dev, b.st_ino):
            raise SyncError("Invalid inherited sync lock.")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield fd
        return
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SyncError("Another brain sync is already running; skipped this run.") from None
        os.ftruncate(fd, 0)
        os.write(fd, f"{os.getpid()} {now_berlin()}\n".encode())
        yield fd
    finally:
        os.close(fd)


def split_z(data: bytes) -> list[str]:
    return [x.decode("utf-8", errors="surrogateescape") for x in data.split(b"\0") if x]


def changed_files(g: Git) -> list[str]:
    staged = split_z(g.run("diff", "--cached", "--name-only", "--no-renames", "-z"))
    unstaged = split_z(g.run("diff", "--name-only", "--no-renames", "-z"))
    untracked = split_z(g.run("ls-files", "--others", "--exclude-standard", "-z"))
    return sorted(set(staged + unstaged + untracked))


def _check_findings(findings) -> None:
    if findings:
        details = "; ".join(f"{f.rule} ({f.location})" for f in findings[:10])
        raise SyncError(f"Secret scan blocked sync ({len(findings)} finding(s)): {details}")


def scan_git_objects(g: Git, entries: list[tuple[str, str, str]]) -> None:
    """Scan exact git blobs, not just working-tree copies."""
    unique = list(dict.fromkeys(entries))
    if not unique:
        return
    for path, mode, _ in unique:
        if mode in ("120000", "160000"):
            raise SyncError(f"Secret scan blocked sync: unsupported link or submodule: {path}")
    payload = "".join(f"{sha}\n" for _, _, sha in unique).encode()
    out = g.run("cat-file", "--batch", input=payload)
    pos = 0
    findings = []
    for location, mode, sha in unique:
        end = out.index(b"\n", pos)
        header = out[pos:end].decode().split()
        pos = end + 1
        if len(header) != 3:
            raise SyncError(f"Could not read git object for {location}.")
        size = int(header[2])
        data = out[pos:pos + size]
        pos += size + 1
        if any(p.lower().startswith(".env") for p in Path(location).parts):
            findings.append(SecretFinding("forbidden_secret_file", location, "[forbidden filename]"))
        findings.extend(scan_text(data.decode("utf-8", errors="replace"), location=location))
    _check_findings(findings)


def scan_index(g: Git) -> None:
    entries = []
    for line in split_z(g.run("ls-files", "--stage", "-z")):
        meta, path = line.split("\t", 1)
        mode, sha, stage = meta.split()
        if stage != "0":
            raise SyncError(f"Unresolved merge conflict: {path}")
        entries.append((path, mode, sha))
    scan_git_objects(g, entries)


def scan_outgoing(g: Git, head: str, remote: str | None) -> None:
    args = ["rev-list", "--reverse", head]
    if remote:
        args += ["--not", remote]
    entries = []
    seen = set()
    for commit in g.text(*args).splitlines():
        message = g.run("cat-file", "commit", commit).decode("utf-8", errors="replace")
        _check_findings(scan_text(message, location=f"commit {commit[:12]} message"))
        parents = g.text("rev-list", "--parents", "-n", "1", commit).split()[1:]
        for parent in (parents or [None]):
            common = ("diff-tree", "-r", "--no-commit-id", "--no-renames", "-z")
            if parent:
                raw = g.run(*common, parent, commit)
            else:
                raw = g.run(*common, "--root", commit)
            tokens = split_z(raw)
            for i in range(0, len(tokens), 2):
                meta = tokens[i].split()
                path = tokens[i + 1]
                if meta[4] == "D":
                    continue
                e = (path, meta[1], meta[3])
                if e not in seen:
                    seen.add(e)
                    entries.append(e)
    scan_git_objects(g, entries)


def scan_working_tree(g: Git) -> None:
    _check_findings(scan_directory(g.root))
    # Tracked files are scanned even if a directory would otherwise be skipped.
    findings = []
    for rel in split_z(g.run("ls-files", "--cached", "--others", "--exclude-standard", "-z")):
        p = g.root / rel
        if p.is_symlink():
            raise SyncError(f"Secret scan blocked sync: symlink in brain: {rel}")
        if any(part.lower().startswith(".env") for part in Path(rel).parts) or is_forbidden_path(rel):
            findings.append(SecretFinding("forbidden_secret_file", rel, "[forbidden filename]"))
        elif p.is_file() and rel.split("/")[0] in ("index", "node_modules", "__pycache__"):
            findings.extend(scan_text(p.read_text(encoding="utf-8", errors="replace"), location=rel))
    _check_findings(findings)
    scan_index(g)


def check_remote(g: Git) -> None:
    urls = g.text("remote", "get-url", "--all", "origin", check=False)
    push_urls = g.text("remote", "get-url", "--push", "--all", "origin", check=False)
    if not urls or not push_urls:
        raise SyncError("Git remote 'origin' is not configured.")
    for url in (urls + "\n" + push_urls).splitlines():
        parsed = urlsplit(url)
        if parsed.scheme in ("http", "https") and (parsed.username or parsed.password or parsed.query):
            raise SyncError("origin must be a plain URL without credentials or query parameters.")
        _check_findings(scan_text(url, location="origin URL"))


def run_tests(root: Path) -> int:
    env = os.environ.copy()
    for name in ("BRAIN_GITHUB_TOKEN", "HELIUS_API_KEY", "HELIUS_API_KEY_2", "HELIUS_API_KEY_3", "HELIUS_API_KEY_4", "BRAIN_CONFIG", "BRAIN_SYNC_LOCK_FD"):
        env.pop(name, None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    p = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "brain/tests", "-p", "test_*.py"],
        cwd=root, env=env, capture_output=True, text=True, timeout=120,
    )
    output = p.stdout + "\n" + p.stderr
    m = re.search(r"Ran (\d+) tests?", output)
    count = int(m.group(1)) if m else 0
    if p.returncode or count == 0:
        tail = "\n".join(output.strip().splitlines()[-25:])
        raise SyncError("Tests failed; sync stopped before committing or pushing.\n" + redact_text(tail))
    return count


def source_signature(config: BrainConfig, config_arg: str | None = None) -> str:
    """Cheap metadata check; content is still checked by SHA-256 when ingesting."""
    h = hashlib.sha256()

    def add(p: Path) -> None:
        try:
            st = p.lstat()
            value = f"{p}\0{st.st_mode}\0{st.st_size}\0{st.st_mtime_ns}\0{st.st_ctime_ns}\0{st.st_ino}\n"
        except FileNotFoundError:
            value = f"{p}\0missing\n"
        h.update(value.encode("utf-8", errors="surrogateescape"))

    add(config.root / "config.json")
    custom = config_arg or os.environ.get("BRAIN_CONFIG")
    if custom:
        add(Path(custom).expanduser().resolve())
    if config.tracker_db:
        add(config.tracker_db)
        add(Path(str(config.tracker_db) + "-wal"))
    for d in config.markdown_docs:
        add(d.path)
    for proj in config.desktop_projects:
        add(proj.path)
        if not proj.path.is_dir():
            continue
        for dp, dns, fns in os.walk(proj.path, followlinks=False):
            dns[:] = sorted(
                d for d in dns
                if d not in SKIP_DIRS and not d.lower().startswith(".env")
                and not d.startswith(("app-backup-", "backup-", "._"))
            )
            for fn in sorted(fns):
                if fn.lower().startswith(".env") or fn.startswith("._"):
                    continue
                add(Path(dp) / fn)
    return h.hexdigest()


def local_signature(g: Git) -> str:
    h = hashlib.sha256()
    files = set(split_z(g.run("ls-files", "--cached", "--others", "--exclude-standard", "-z")))
    for rel in sorted(files):
        p = g.root / rel
        h.update(rel.encode("utf-8", errors="surrogateescape") + b"\0")
        if p.is_symlink():
            h.update(os.readlink(p).encode("utf-8", errors="surrogateescape"))
        elif p.is_file():
            h.update(str(p.stat().st_mode & 0o111).encode())
            h.update(hashlib.sha256(p.read_bytes()).digest())
    h.update(g.run("diff", "--cached", "--binary"))
    return h.hexdigest()


def commit_state(g: Git) -> tuple[str, str | None, list[str]]:
    head = g.text("rev-parse", "HEAD")
    remote = g.text("rev-parse", "--verify", "--quiet", "refs/remotes/origin/main", check=False) or None
    args = ["rev-list", head]
    if remote:
        args += ["--not", remote]
    return head, remote, g.text(*args).splitlines()


def _sync(config: BrainConfig, lightweight: bool, config_arg: str | None, log) -> dict:
    root = config.root
    g = Git(root)
    gd = git_dir(root)
    result = {"committed": False, "pushed": False, "skipped": False}

    if g.text("symbolic-ref", "--quiet", "--short", "HEAD", check=False) != "main":
        raise SyncError("brain sync only runs on the main branch.")
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply"):
        if (gd / marker).exists():
            raise SyncError(f"A git operation is already in progress ({marker}); finish it before syncing.")
    check_remote(g)

    state_path = gd / "brain-sync-state.json"
    signature = source_signature(config, config_arg)
    state = {}
    try:
        state = json.loads(state_path.read_text())
    except (FileNotFoundError, ValueError):
        pass

    head, _, pending = commit_state(g)
    clean = not changed_files(g)
    if lightweight and state.get("signature") == signature and state.get("head") == head and clean and not pending:
        result["skipped"] = True
        log("No source or brain changes. No commit, no push.")
        return result

    initial_changes = changed_files(g)
    with BrainStore(root, config.index_db) as store:
        s = run_ingest(config, store)
        changes = changed_files(g)
        note_changes = [p for p in initial_changes + changes if p.startswith(("notes/", "inbox/"))]
        if note_changes:
            store.rebuild()
            if any(p.startswith("notes/") for p in note_changes):
                write_map_outputs(store, config.map_dir)

    counts = (
        f"sources ingested={s.sources_ingested}, unchanged={s.sources_skipped_unchanged}, "
        f"missing={s.sources_missing}, notes written={s.notes_written}"
    )

    # Stage nothing before scanning; even already-staged content is checked.
    scan_working_tree(g)
    before_tests = local_signature(g)
    tests = run_tests(root)
    if local_signature(g) != before_tests:
        scan_working_tree(g)
        raise SyncError("Brain files changed while tests were running; sync stopped. Run again.")

    if changed_files(g):
        previous_index = g.text("write-tree")
        try:
            g.run("add", "-A")
            scan_index(g)
            staged = split_z(g.run("diff", "--cached", "--name-only", "--no-renames", "-z"))
            if staged:
                message = f"Sync AI brain: {len(staged)} file(s) changed\n\n{counts}; tests passed={tests}; secret findings=0\n"
                _check_findings(scan_text(message, location="commit message"))
                p = g.proc("-c", "core.hooksPath=.githooks", "commit", "-m", message, check=False)
                if p.returncode:
                    raise SyncError("git commit failed: " + redact_text((p.stderr or p.stdout).decode(errors="replace")))
                result["committed"] = True
        except BaseException:
            if not result["committed"]:
                g.run("read-tree", previous_index)
            raise

    head, remote, pending = commit_state(g)
    if pending:
        if changed_files(g):
            raise SyncError("Brain files changed before pushing; sync stopped. Run again.")
        g.run("fetch", "--no-tags", "origin", "+refs/heads/main:refs/remotes/origin/main", network=True)
        remote = g.text("rev-parse", "refs/remotes/origin/main")
        if not g.ok("merge-base", "--is-ancestor", remote, head):
            p = g.proc("-c", "core.hooksPath=.githooks", "merge", "--no-ff", "--no-commit", remote, check=False)
            if p.returncode:
                if (gd / "MERGE_HEAD").exists():
                    g.run("merge", "--abort")
                raise SyncError("GitHub has changes that could not be merged automatically. Local notes were kept; no push was made.")
            try:
                scan_working_tree(g)
                run_tests(root)
                if (gd / "MERGE_HEAD").exists():
                    scan_index(g)
                    g.run("-c", "core.hooksPath=.githooks", "commit", "-m", "Merge GitHub main into local AI brain")
            except BaseException:
                if (gd / "MERGE_HEAD").exists():
                    g.run("merge", "--abort")
                raise
            head = g.text("rev-parse", "HEAD")
            with BrainStore(root, config.index_db) as store:
                store.rebuild()

        if head != remote:
            if changed_files(g):
                raise SyncError("Brain files changed before pushing; sync stopped. Run again.")
            scan_outgoing(g, head, remote)
            g.run("push", "origin", f"{head}:refs/heads/main", network=True)
            g.run("update-ref", "refs/remotes/origin/main", head)
            result["pushed"] = True

    head = g.text("rev-parse", "HEAD")
    tmp = state_path.with_suffix(".tmp")
    tmp.write_text(json.dumps({"signature": signature, "head": head}))
    os.replace(tmp, state_path)
    c = "created commit" if result["committed"] else "no commit"
    pmsg = f"pushed {head[:12]}" if result["pushed"] else "no push"
    log(f"Sync complete: {counts}; tests passed={tests}; {c}; {pmsg}.")
    return result


def run_sync(config: BrainConfig, lightweight: bool = False, config_arg: str | None = None) -> int:
    start = time.monotonic()
    log_dir = config.root / "logs"
    log_path = log_dir / "sync.log"
    code = 0

    def log(message: str, error: bool = False) -> None:
        safe = redact_text(message)
        print(safe, file=sys.stderr if error else sys.stdout)
        if log_dir.is_symlink() or log_path.is_symlink():
            raise SyncError("Refusing to write sync log through a symlink.")
        log_dir.mkdir(parents=True, exist_ok=True)
        stamp = now_berlin()
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(f"{stamp} [pid={os.getpid()}] {safe}\n")

    try:
        with sync_lock(config.root):
            try:
                _sync(config, lightweight, config_arg, log)
                log(f"Finished in {time.monotonic() - start:.2f}s.")
            except BaseException as exc:
                log(f"SYNC FAILED: {exc}", error=True)
                if isinstance(exc, (KeyboardInterrupt, SystemExit)):
                    raise
                code = 1
    except SyncError as exc:
        log(f"SYNC FAILED: {exc}", error=True)
        code = 1
    return code
