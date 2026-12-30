# Local AI Brain

A free, local, plain-text knowledge base where your traders, wallets, projects, decisions, and findings are saved as linked Markdown notes (compatible with Obsidian) and searched with a fast, rebuildable SQLite FTS5 index.

## How It Works
- **Plain-text notes are the master copy.** Everything lives in `notes/` and `inbox/` as readable Markdown files with YAML frontmatter and `[[wikilinks]]`.
- **Every fact carries its proof.** Each fact records its `source`, `valid_from` time (Europe/Berlin), `saved_at` time, and `status` (`proven`, `unproven`, `partial`, or `superseded`). Facts copied from sources are kept separate from conclusions.
- **Nothing gets silently overwritten.** New notes from `brain add` land in `inbox/` as `trust: unreviewed`. Updating an old fact with `brain supersede` marks the old fact `superseded` and links to the new one, keeping full history.
- **Read-only on sources.** External source paths live in `config.json` (never hard-coded). The wallet tracker database is opened strictly in SQLite `mode=ro`.
- **Built-in secret blocker.** Writes, git pre-commit hooks, and export checks block `.env` files, private keys, API tokens, and `HELIUS_API_KEY` / `HELIUS_API_KEY_2`.

## Quick Start
Requires Python 3.11+ (standard library only, zero paid services or extra packages).

```bash
# 1. Ingest configured sources (skips unchanged files automatically)
./bin/brain ingest

# 2. Search by exact wallet address, transaction signature, or topic
./bin/brain search "4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9"
./bin/brain search "decu relay"

# 3. Add a new unchecked fact to inbox/
./bin/brain add \
  --title "decu wallet note" \
  --statement "Wallet #16 relayed coins within seconds." \
  --source "relay-proto/RELAY-REPORT.md:L12" \
  --status partial

# 4. Replace an outdated fact without erasing history
./bin/brain supersede \
  --old-fact-id f_123456789abc \
  --statement "Updated figure from completed scan." \
  --source "relay-proto/RELAY-REPORT.md:L15"

# 5. Review conflicts, unproven wallets, interim facts, and inbox items
./bin/brain review

# 6. Build the desktop bubble map (map/graph.json + map/bubble-map.html)
./bin/brain map

# 7. Rebuild the search index from Markdown alone (after cloning on another computer)
./bin/brain rebuild
```

## Adding Lessons from Other Project Chats
Paste `prompts/chat-handoff.md` into any chat where you built a project. It produces a ready-to-save `inbox/` note (unchecked, with sources) that you can drop into `inbox/` and index with `./bin/brain rebuild`.

## Running Tests & Secret Scan
```bash
python3 -m unittest discover -s brain/tests -p "test_*.py" -v
./bin/brain scan-secrets --path .
```

## How to Back It Up
1. **Git backup (recommended):** Commit `notes/`, `inbox/`, `brain/`, `bin/`, `prompts/`, `START-HERE.md`, `README.md`, and `config.json` to your private GitHub repo. The `index/` folder is gitignored because `./bin/brain rebuild` recreates it in under a second from the Markdown notes.
2. **Offline archive backup:** Create a clean tarball excluding `.git`, `__pycache__`, and `index/`, then verify it with `./bin/brain scan-secrets --tarball <file>.tar.gz`.
3. **Browsing in Obsidian (later):** Open the `notes/` folder (or the repo root) as a local Obsidian vault on your Mac mini to read and explore the `[[links]]`.
