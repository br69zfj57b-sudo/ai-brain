"""Behavior tests for the Local AI Brain."""

from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path

from brain.cli import main as cli_main
from brain.config import load_config
from brain.ingest import run_ingest
from brain.markdown_io import parse_note, safe_read_text
from brain.models import Fact, ValidationError
from brain.ops import add_fact, supersede_fact
from brain.secrets import SecretDetectedError, assert_clean_write, scan_text
from brain.store import BrainStore

SAMPLE_WALLET = "4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9"
SAMPLE_PEER = "4hQZ1GtLTvAzetszCcWrb8zxiuVvEt85Bb7y6VNzA2ve"
SAMPLE_SIG = "5xArT9D9y9PXEUsiXcCaF3je6YVeRByV2QfaVhtx9pbh8y7SbRzbBH1DSiddLEFEUehzYNLKCEf6W5W3RWDctKjE"


def _make_fixture_tracker_db(path: Path) -> None:
    conn = sqlite3.connect(str(path))
    conn.executescript(
        """
        CREATE TABLE tracked_groups (
            id TEXT PRIMARY KEY, display_name TEXT, notes TEXT,
            seed_wallets_json TEXT, created_at_ms INTEGER, updated_at_ms INTEGER
        );
        CREATE TABLE wallet_nodes (
            group_id TEXT, address TEXT, role TEXT, plain_english_label TEXT,
            hop_distance INTEGER, user_status TEXT, first_seen_at_ms INTEGER,
            last_active_at_ms INTEGER, consecutive_scans INTEGER, swap_count_14d INTEGER,
            last_swap_at_ms INTEGER, money_mover INTEGER, volume_sol_14d REAL,
            volume_status TEXT, volume_checked_at_ms INTEGER, volume_sol_usd REAL,
            trade_buys_7d INTEGER, trade_sells_7d INTEGER, trade_volume_usd_7d REAL,
            trade_buys_30d INTEGER, trade_sells_30d INTEGER, trade_volume_usd_30d REAL,
            trade_realized_pnl_usd_30d REAL, trade_buys_lifetime INTEGER,
            trade_sells_lifetime INTEGER, trade_volume_usd_lifetime REAL,
            trade_realized_pnl_usd_lifetime REAL, trade_stats_status TEXT,
            trade_stats_checked_at_ms INTEGER, ownership_verdict TEXT,
            ownership_reason TEXT, ownership_checked_at_ms INTEGER,
            trade_newest_tx_at_ms INTEGER, wallet_seq INTEGER, previous_label TEXT
        );
        CREATE TABLE wallet_edges (
            id TEXT PRIMARY KEY, group_id TEXT, from_address TEXT, to_address TEXT,
            confidence TEXT, plain_english_reason TEXT, evidence_json TEXT,
            user_status TEXT, first_seen_at_ms INTEGER, last_seen_at_ms INTEGER
        );
        CREATE TABLE trade_activities (
            tx_signature TEXT, group_id TEXT, wallet_address TEXT, mint TEXT,
            token_symbol TEXT, side TEXT, sol_amount REAL, token_amount REAL,
            block_time_ms INTEGER, axiom_url TEXT, solscan_url TEXT
        );
        """
    )
    conn.execute(
        "INSERT INTO tracked_groups VALUES (?, ?, '', ?, 1798484431000, 1798484431000)",
        ("grp_test", "decu", json.dumps([SAMPLE_WALLET])),
    )
    conn.execute(
        """
        INSERT INTO wallet_nodes (
            group_id, address, role, plain_english_label, first_seen_at_ms,
            trade_buys_30d, trade_sells_30d, trade_volume_usd_30d, trade_stats_status,
            ownership_verdict, ownership_reason, ownership_checked_at_ms, wallet_seq
        ) VALUES (?, ?, 'main', 'Main Wallet', 1798484431000, 12, 10, 25000.0, 'ok', 'proven', 'seed', 1798484431000, 0)
        """,
        ("grp_test", SAMPLE_WALLET),
    )
    conn.execute(
        """
        INSERT INTO wallet_nodes (
            group_id, address, role, plain_english_label, first_seen_at_ms,
            trade_buys_30d, trade_sells_30d, trade_volume_usd_30d, trade_stats_status,
            ownership_verdict, ownership_reason, ownership_checked_at_ms, wallet_seq
        ) VALUES (?, ?, 'trading', 'Trading Wallet #16', 1798484431000, 0, 0, 0.0, 'ok', 'proven', 'direct transfer', 1798484431000, 16)
        """,
        ("grp_test", SAMPLE_PEER),
    )
    conn.execute(
        """
        INSERT INTO wallet_edges VALUES (
            ?, 'grp_test', ?, ?, 'proven', 'Transferred tokens directly (570 transfers)', ?, '', 1798484431000, 1798484431000
        )
        """,
        ("edge_1", SAMPLE_WALLET, SAMPLE_PEER, json.dumps({"sampleTxs": [SAMPLE_SIG]})),
    )
    conn.commit()
    conn.close()


class TestLocalAIBrain(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "brain_repo"
        for sub in ("notes/people", "notes/wallets", "notes/coins", "notes/decisions", "notes/findings", "notes/projects", "notes/preferences", "notes/sources", "inbox", "index", "map"):
            (self.root / sub).mkdir(parents=True, exist_ok=True)
        self.db_path = Path(self.tmp.name) / "tracker.db"
        _make_fixture_tracker_db(self.db_path)

        self.doc_path = Path(self.tmp.name) / "REPORT.md"
        self.doc_path.write_text("# Sample Decision\n\n## Stage 2\nDrop weak rent-only links.\n", encoding="utf-8")

        self.desktop_dir = Path(self.tmp.name) / "desktop_proj"
        self.desktop_dir.mkdir(parents=True, exist_ok=True)
        (self.desktop_dir / "README.md").write_text("# Demo Desk\nTracks Solana wallets and bundles.\n", encoding="utf-8")
        (self.desktop_dir / "._README.md").write_text("appledouble junk", encoding="utf-8")

        self.cfg_path = self.root / "config.json"
        self.cfg_path.write_text(
            json.dumps(
                {
                    "timezone": "Europe/Berlin",
                    "sources": {
                        "tracker_db": str(self.db_path),
                        "markdown_docs": [
                            {
                                "path": str(self.doc_path),
                                "project": "axiom-wallet-tracker",
                                "default_status": "proven",
                                "category": "decisions",
                                "label": "Sample Decision Doc",
                            }
                        ],
                        "desktop_projects": [
                            {
                                "name": "Demo-Desk",
                                "slug": "demo-desk",
                                "path": str(self.desktop_dir),
                                "source_prefix": "desktop/Demo-Desk",
                            }
                        ],
                    },
                }
            ),
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_source_required_on_every_fact(self) -> None:
        with self.assertRaises(ValidationError):
            Fact("f_1", "Some statement", "", "2026-12-30 12:00 CET", "2026-12-30 12:00 CET", "proven")
        with self.assertRaises(ValidationError):
            Fact("f_2", "Some statement", "file.md:L1", "", "2026-12-30 12:00 CET", "proven")
        with self.assertRaises(ValidationError):
            Fact("f_3", "Some statement", "file.md:L1", "2026-12-30 12:00 CET", "2026-12-30 12:00 CET", "invalid_status")  # type: ignore[arg-type]

    def test_secret_blocker_and_solana_allowlist(self) -> None:
        # Must allow valid Solana addresses and transaction signatures
        self.assertEqual(scan_text(f"Wallet {SAMPLE_WALLET} tx {SAMPLE_SIG}"), [])

        # Must block HELIUS_API_KEY assignments, .env files, OpenAI/Anthropic keys, private keys
        with self.assertRaises(SecretDetectedError):
            assert_clean_write(self.root / "notes/test.md", "HELIUS_" + "API_KEY=" + "abcd1234efgh5678")
        with self.assertRaises(SecretDetectedError):
            assert_clean_write(self.root / "notes/test.md", "HELIUS_" + "API_KEY_2: " + "zzzz9999yyyy8888")
        with self.assertRaises(SecretDetectedError):
            assert_clean_write(self.root / ".env", "FOO=bar")
        with self.assertRaises(SecretDetectedError):
            assert_clean_write(self.root / "notes/test.md", "token " + "sk-" + "ant-" + "1234567890abcdefghijklmno")
        with self.assertRaises(SecretDetectedError):
            assert_clean_write(self.root / "notes/test.md", "-----BEGIN " + "RSA PRIVATE KEY-----\nabc")

        # Must block live env var value if set
        os.environ["HELIUS_API_KEY"] = "live_test_helius_secret_987654"
        try:
            with self.assertRaises(SecretDetectedError):
                assert_clean_write(self.root / "notes/test.md", "leaked live_test_helius_secret_987654 here")
        finally:
            os.environ.pop("HELIUS_API_KEY", None)

    def test_read_only_source_access_and_incremental_ingest(self) -> None:
        before_bytes = self.db_path.read_bytes()
        before_hash = hashlib.sha256(before_bytes).hexdigest()
        before_mtime = self.db_path.stat().st_mtime_ns

        cfg = load_config(self.cfg_path, root_override=self.root)
        with BrainStore(self.root) as store:
            s1 = run_ingest(cfg, store)
            self.assertEqual(s1.sources_ingested, 3)
            self.assertEqual(s1.sources_skipped_unchanged, 0)

            # Second ingest must skip all unchanged sources by content hash
            s2 = run_ingest(cfg, store)
            self.assertEqual(s2.sources_ingested, 0)
            self.assertEqual(s2.sources_skipped_unchanged, 3)

        after_hash = hashlib.sha256(self.db_path.read_bytes()).hexdigest()
        self.assertEqual(before_hash, after_hash)
        self.assertEqual(before_mtime, self.db_path.stat().st_mtime_ns)

        # Verify desktop project note used desktop/<project>/<path> and ignored ._README.md
        proj_note = safe_read_text(self.root / "notes/projects/demo-desk.md")
        self.assertIn("desktop/Demo-Desk/README.md", proj_note)
        self.assertNotIn("._README.md", proj_note)

    def test_exact_wallet_address_search_with_source(self) -> None:
        cfg = load_config(self.cfg_path, root_override=self.root)
        with BrainStore(self.root) as store:
            run_ingest(cfg, store)
            hits = store.search(SAMPLE_WALLET)
            self.assertGreaterEqual(len(hits), 1)
            self.assertTrue(any(SAMPLE_WALLET in h.text and h.source.startswith("tracker.db:") for h in hits))

            # Rebuild index from scratch (markdown is source of truth) and search again
            n_cnt, f_cnt = store.rebuild()
            self.assertGreater(n_cnt, 0)
            self.assertGreater(f_cnt, 0)
            hits_after = store.search(SAMPLE_SIG)
            self.assertGreaterEqual(len(hits_after), 1)
            self.assertTrue(any(SAMPLE_SIG in h.text for h in hits_after))

    def test_add_dedupes_and_writes_unchecked_inbox(self) -> None:
        with BrainStore(self.root) as store:
            r1 = add_fact(
                store,
                title="decu test note",
                statement="Wallet #16 relayed coins within 3 seconds.",
                source="relay-proto/RELAY-REPORT.md:L12",
                status="partial",
            )
            self.assertTrue(r1.created)
            self.assertIn("/inbox/", str(r1.path))
            note = parse_note(safe_read_text(r1.path))
            self.assertEqual(note.trust, "unreviewed")

            # Adding the exact same fact again must dedupe and never overwrite
            r2 = add_fact(
                store,
                title="decu test note",
                statement="Wallet #16 relayed coins within 3 seconds.",
                source="relay-proto/RELAY-REPORT.md:L12",
                status="partial",
            )
            self.assertFalse(r2.created)
            self.assertEqual(r2.reason, "duplicate_exists")
            self.assertEqual(r2.fact_id, r1.fact_id)

    def test_supersede_keeps_history(self) -> None:
        with BrainStore(self.root) as store:
            r1 = add_fact(
                store,
                title="decu interim volume",
                statement="Relayed volume is $170,000 at 50% scan.",
                source="relay-proto/RELAY-REPORT.md:L3",
                status="partial",
            )
            sup = supersede_fact(
                store,
                old_fact_id=r1.fact_id,
                new_statement="Relayed volume is $244,550 at 90% scan.",
                new_source="relay-proto/RELAY-REPORT.md:L15",
                new_status="partial",
            )
            # Old note still preserves the original text and marks it superseded
            old_note = parse_note(safe_read_text(sup.old_note_path))
            self.assertEqual(old_note.facts[0].status, "superseded")
            self.assertEqual(old_note.facts[0].superseded_by, sup.new_fact_id)
            self.assertIn("$170,000", old_note.facts[0].statement)

            # New note links back to the old fact
            new_note = parse_note(safe_read_text(sup.new_note_path))
            self.assertEqual(new_note.facts[0].supersedes, r1.fact_id)
            self.assertIn("$244,550", new_note.facts[0].statement)

            # Default search hides superseded; --include-superseded finds both
            default_hits = store.search("$170,000")
            self.assertEqual(len(default_hits), 0)
            history_hits = store.search("$170,000", include_superseded=True)
            self.assertEqual(len(history_hits), 1)
            self.assertEqual(history_hits[0].status, "superseded")

    def test_cli_end_to_end(self) -> None:
        rc = cli_main(["--config", str(self.cfg_path), "--root", str(self.root), "ingest"])
        self.assertEqual(rc, 0)
        rc_s = cli_main(["--config", str(self.cfg_path), "--root", str(self.root), "search", SAMPLE_WALLET])
        self.assertEqual(rc_s, 0)
        rc_m = cli_main(["--config", str(self.cfg_path), "--root", str(self.root), "map"])
        self.assertEqual(rc_m, 0)
        self.assertTrue((self.root / "map/graph.json").exists())
        self.assertTrue((self.root / "map/bubble-map.html").exists())


if __name__ == "__main__":
    unittest.main()
