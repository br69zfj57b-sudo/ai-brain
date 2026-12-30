"""Behavior tests for local sync and Mac refresh, using temporary repositories."""

from __future__ import annotations

import fcntl
import io
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2]
PROJECTS = ("PumpFun-Launch-System", "Block-0-Desk", "Memescope-Bundle-Radar")


class TestSyncAndMacRefresh(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / "brain"
        self.remote = self.base / "remote.git"
        self.root.mkdir()
        self.env = os.environ.copy()
        for k in ("BRAIN_CONFIG", "BRAIN_SYNC_LOCK_FD", "BRAIN_GITHUB_TOKEN", "HELIUS_API_KEY", "HELIUS_API_KEY_2"):
            self.env.pop(k, None)
        for name in ("brain", "bin", ".githooks"):
            shutil.copytree(SOURCE / name, self.root / name, ignore=shutil.ignore_patterns("__pycache__", "tests"))
        shutil.copy2(SOURCE / ".gitignore", self.root / ".gitignore")
        (self.root / "notes").mkdir()
        (self.root / "inbox").mkdir()
        tests = self.root / "brain" / "tests"
        tests.mkdir()
        (tests / "__init__.py").write_text("")
        (tests / "test_ok.py").write_text(
            "import unittest\nfrom pathlib import Path\n"
            "class T(unittest.TestCase):\n"
            " def test_ok(self):\n"
            "  self.assertFalse(Path('fail-tests').exists())\n"
        )
        self.mac = self.base / "mac"
        self.dest = self.base / "copies" / "desktop"
        for p in PROJECTS:
            (self.mac / p).mkdir(parents=True)
            (self.dest / p).mkdir(parents=True)
        self.doc = self.base / "report.md"
        self.doc.write_text("# Report\n\nInitial report content.\n")
        config = {
            "timezone": "Europe/Berlin",
            "sources": {
                "markdown_docs": [{"path": str(self.doc), "project": "brain", "label": "Report"}],
                "desktop_projects": [
                    {"name": p, "slug": p.lower(), "path": str(self.dest / p), "source_prefix": f"desktop/{p}"}
                    for p in PROJECTS
                ],
            },
        }
        (self.root / "config.json").write_text(json.dumps(config))
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@localhost")
        self.git("config", "core.hooksPath", ".githooks")
        self.git("add", "-A")
        self.git("commit", "-qm", "initial")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remote)], check=True, env=self.env)
        self.git("remote", "add", "origin", str(self.remote))
        self.git("push", "-q", "-u", "origin", "main")
        self.pushes = self.base / "pushes.txt"
        hook = self.remote / "hooks" / "post-receive"
        hook.write_text(f"#!/bin/sh\ncat >> '{self.pushes}'\n")
        hook.chmod(0o755)

    def run_cmd(self, args, check=True, env=None):
        p = subprocess.run(args, cwd=self.root, env=env or self.env, capture_output=True, text=True)
        if check and p.returncode:
            self.fail(f"Command failed: {args}\n{p.stdout}\n{p.stderr}")
        return p

    def git(self, *args):
        return self.run_cmd(["git", *args]).stdout.strip()

    def sync(self, *args, check=True):
        return self.run_cmd([str(self.root / "bin" / "brain"), "sync", *args], check=check)

    def push_count(self):
        return len(self.pushes.read_text().splitlines()) if self.pushes.exists() else 0

    def test_sync_commits_and_pushes_only_on_change(self):
        self.sync()
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.git("--git-dir", str(self.remote), "rev-parse", "main"), head)
        self.assertEqual(self.push_count(), 1)
        self.assertIn("file(s) changed", self.git("log", "-1", "--format=%s"))
        self.sync()
        self.sync("--sources-only-changed")
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.push_count(), 1)

        self.doc.write_text("# Report\n\nChanged report content.\n")
        self.sync("--sources-only-changed")
        self.assertNotEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.push_count(), 2)
        self.assertTrue((self.root / "logs" / "sync.log").is_file())
        self.assertEqual(self.git("ls-files", "logs"), "")

    def test_secrets_and_failed_tests_block_commit(self):
        self.sync()
        head = self.git("rev-parse", "HEAD")
        secret = "github_" + "pat_" + "A" * 30
        path = self.root / "inbox" / "bad.md"
        path.write_text(secret)
        env = dict(self.env, BRAIN_GITHUB_TOKEN=secret)
        p = self.run_cmd([str(self.root / "bin" / "brain"), "sync"], check=False, env=env)
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertNotIn(secret, p.stdout + p.stderr + (self.root / "logs" / "sync.log").read_text())
        path.unlink()

        (self.root / "fail-tests").write_text("fail")
        p = self.sync(check=False)
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.push_count(), 1)

    def test_lock_and_retry_after_failed_push(self):
        lock = self.root / ".git" / "brain-sync.lock"
        with lock.open("w") as f:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            p = self.sync(check=False)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("already running", p.stderr)

        hook = self.remote / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        p = self.sync(check=False)
        self.assertNotEqual(p.returncode, 0)
        head = self.git("rev-parse", "HEAD")
        hook.unlink()
        self.sync()
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.git("--git-dir", str(self.remote), "rev-parse", "main"), head)

    def test_diverged_remote_is_merged(self):
        self.sync()
        other = self.base / "other"
        subprocess.run(["git", "clone", "-q", str(self.remote), str(other)], check=True, env=self.env)
        (other / "remote-note.txt").write_text("From another computer.\n")
        for args in [
            ["-c", "user.name=Test", "-c", "user.email=test@localhost", "add", "remote-note.txt"],
            ["-c", "user.name=Test", "-c", "user.email=test@localhost", "commit", "-qm", "remote change"],
            ["push", "-q", "origin", "main"],
        ]:
            subprocess.run(["git", *args], cwd=other, check=True, env=self.env, capture_output=True)
        (self.root / "local-note.txt").write_text("Local change.\n")
        self.sync()
        self.assertEqual((self.root / "remote-note.txt").read_text(), "From another computer.\n")
        self.assertEqual((self.root / "local-note.txt").read_text(), "Local change.\n")
        self.assertEqual(self.git("--git-dir", str(self.remote), "rev-parse", "main"), self.git("rev-parse", "HEAD"))

    def mac_refresh(self, *args):
        env = dict(self.env, BRAIN_MAC_DESKTOP=str(self.mac), BRAIN_MAC_OUTPUT=str(self.base / "mac-output"))
        p = self.run_cmd(["bash", str(self.root / "bin" / "mac-refresh.sh"), *args], env=env)
        return Path(p.stdout.strip())

    def write_mac(self, rel, content, timestamp):
        p = self.mac / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            p.write_bytes(content)
        else:
            p.write_text(content)
        os.utime(p, (timestamp, timestamp))
        return p

    def test_mac_refresh_filters_and_applies_changes(self):
        import time
        p0, p1, p2 = PROJECTS
        old = 1000000000
        self.write_mac(f"{p0}/README.md", "# Old report\n", old)
        self.write_mac(f"{p0}/new file.md", "# New report\n\nA new decision.\n", old)
        for name in (".env", ".env.local", "node_modules/a.js", ".git/config", "package-lock.json", "yarn.lock", "image.png"):
            self.write_mac(f"{p1}/{name}", "excluded\n", old)
        self.write_mac(f"{p1}/unknown.data", b"\x00\x01binary", old)
        self.write_mac(f"{p2}/leak.md", "github_" + "pat_" + "B" * 30, old)
        self.write_mac(f"{p2}/notes.txt", "Text from the third project.\n", old)
        os.symlink(self.mac / p0 / "README.md", self.mac / p0 / "link.md")

        before = {str(p.relative_to(self.mac)): p.read_bytes() for p in self.mac.rglob("*") if p.is_file() and not p.is_symlink()}
        archive = self.mac_refresh("--since", "200000000")
        with tarfile.open(archive) as tf:
            names = sorted(tf.getnames())
        self.assertEqual(names, sorted([f"{p0}/README.md", f"{p0}/new file.md", f"{p2}/notes.txt"]))
        after = {str(p.relative_to(self.mac)): p.read_bytes() for p in self.mac.rglob("*") if p.is_file() and not p.is_symlink()}
        self.assertEqual(before, after)

        now = f"{time.time() + 0:.6f}"
        time.sleep(0.02)
        (self.dest / p0 / "README.md").write_text("# Previous copy\n")
        os.utime(self.dest / p0 / "README.md", (old - 10, old - 10))
        (self.dest / p1 / "keep.md").write_text("# Keep this file\n")
        apply = ["bash", str(self.root / "bin" / "apply-mac-refresh.sh"), str(archive), "--dest", str(self.dest)]
        self.run_cmd(apply)
        self.assertEqual((self.dest / p0 / "README.md").read_text(), "# Old report\n")
        self.assertTrue((self.dest / p1 / "keep.md").exists())
        self.assertEqual(self.git("--git-dir", str(self.remote), "rev-parse", "main"), self.git("rev-parse", "HEAD"))

        head = self.git("rev-parse", "HEAD")
        self.run_cmd(apply)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

        empty = self.mac_refresh("--since", f"{time.time():.6f}")
        with tarfile.open(empty) as tf:
            self.assertEqual(tf.getnames(), [])

        time.sleep(0.02)
        self.write_mac(f"{p2}/notes.txt", "Updated text.\n", time.time())
        incremental = self.mac_refresh()
        with tarfile.open(incremental) as tf:
            self.assertEqual(tf.getnames(), [f"{p2}/notes.txt"])

    def test_apply_rejects_unsafe_archive_before_writing(self):
        for bad in ("../outside.md", f"{PROJECTS[0]}/.env", f"{PROJECTS[0]}/link.md"):
            archive = self.base / "bad.tar.gz"
            with tarfile.open(archive, "w:gz") as tf:
                data = b"safe\n"
                info = tarfile.TarInfo(f"{PROJECTS[0]}/good.md")
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
                info = tarfile.TarInfo(bad)
                if bad.endswith("link.md"):
                    info.type = tarfile.SYMTYPE
                    info.linkname = "/tmp"
                    tf.addfile(info)
                else:
                    info.size = len(data)
                    tf.addfile(info, io.BytesIO(data))
            p = self.run_cmd(
                ["bash", str(self.root / "bin" / "apply-mac-refresh.sh"), str(archive), "--dest", str(self.dest)],
                check=False,
            )
            self.assertNotEqual(p.returncode, 0)
            self.assertFalse((self.dest / PROJECTS[0] / "good.md").exists())
