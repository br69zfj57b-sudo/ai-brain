# START HERE — Your Local AI Brain

Read this short note first at the start of any session. Keep it under 200 lines.

## Latest Handoff (read first)
- Updated 2026-12-31 16:25 CET. The user is moving to a different model. Start with the handoff note `inbox/inbox-user-goal-switch-model-without-losing-data-hando-9e011f.md`, which lists where everything lives, the open decisions and the standing rules.
- Current results: `inbox/inbox-container-wallet-check-cented-and-megga-final-20-88aacd.md` (final cented and megga lists), `inbox/inbox-megga-ownership-review-and-solpump-casino-findin-a7a5f6.md` and `inbox/inbox-cented-vs-megga-how-their-wallet-networks-differ-3a3156.md`.
- Next build: `inbox/inbox-one-paste-wallet-pipeline-plan-deferred-for-usag-c9a25a.md`, which waits for the usage reset on Monday 2027-01-04 at 14:15 CET and the user's go-ahead.
- Code and data backup of the tracker app: `archive/2026-12-31/` (see its README).
- Later update, saved 2026-12-31 17:11 CET: the user confirmed the final 18-wallet Axiom import worked, and the Mac copy was synced at 16:39 CET. The final import files and the script that created them are in `archive/2026-12-31/final-import/` (see its README). Restore that folder after the main backup. This resolves the earlier open item about rebuilding the import and syncing the Mac. The user stopped the check for duplicate developer wallets; do not pursue it.
- Do not run a full `bin/brain sync` until the timestamp-rewrite bug is fixed. Commit single notes with git instead.

## Working Preferences (Plain English)
- **Plain English everywhere (ELI5):** Skip crypto jargon and cryptic labels in chat, notes, and UI.
- **Time zone:** Always show dates and times in **Europe/Berlin (CET/CEST)**.
- **Desktop-only UI:** Build and check for desktop screens; skip mobile layouts unless asked.
- **Data honesty:** Stay read-only on source databases and files. Never invent numbers. Mark paused or incomplete work clearly as **INTERIM / partial**.
- **No secrets in the brain:** Never save or index `.env` files, private keys, tokens, or `HELIUS_API_KEY` / `HELIUS_API_KEY_2`. A built-in secret scanner blocks writes automatically.
- **No unapproved merges:** Wallets match only by full Solana address. Never merge two wallets or two traders without stored proof.

## Where Everything Lives
- `notes/people/` — Tracked Solana traders (`[[decu]]`, `[[cented]]`, `[[megga]]`).
- `notes/wallets/` — One page per full Solana wallet address (319 wallets), with ownership verdicts, 30-day stats, and proven links.
- `notes/coins/` — Tokens seen in recorded trade activity.
- `notes/projects/` — Core projects (`[[axiom-wallet-tracker]]`, `[[relay-detector]]`, `[[brain]]`) and Mac Desktop projects (`[[pumpfun-launch-system]]`, `[[block-0-desk]]`, `[[memescope-bundle-radar]]`).
- `notes/decisions/` — Plans, specs, and stage gates.
- `notes/findings/` — Audits, research reports, and **INTERIM** relay / ownership updates.
- `notes/preferences/` — Saved working preferences (`[[user-preferences]]`).
- `notes/sources/` — Registry of every ingested source file with its SHA-256 content hash.
- `inbox/` — New unchecked notes added by `brain add` or `brain supersede` (`trust: unreviewed`).
- `map/` — `graph.json` and `bubble-map.html` (open in a desktop browser).
- `prompts/chat-handoff.md` — Copy-paste prompt to capture decisions and lessons from other project chats.

## Common Commands
- `./bin/brain search "<query or full wallet address>"` — Exact + full-text search with source on every hit.
- `./bin/brain ingest` — Incrementally refresh from sources listed in `config.json` (skips unchanged files).
- `./bin/brain add --title "..." --statement "..." --source "..."` — Save a new unchecked note to `inbox/`.
- `./bin/brain supersede --old-fact-id f_... --statement "..." --source "..."` — Replace an old fact without erasing history.
- `./bin/brain review` — List conflicts, unproven wallets, interim facts, unreviewed inbox items, and stale facts.
- `./bin/brain map` — Refresh `map/graph.json` and `map/bubble-map.html`.
- `./bin/brain rebuild` — Rebuild the local `index/brain.sqlite` search database from `notes/` and `inbox/`.

## Keeping the Brain Updated

After finishing each piece of work, run /workspace/brain/bin/brain sync. It reads changed sources, checks for secrets, runs tests, and saves to the private GitHub repo only when something changed. The three Mac Desktop folders stay read-only and are refreshed twice a day with the steps in README.md.

## Coding-assistant memory
Coding assistants can use the brainmaxxing skills: `/reflect`, `/meditate`, `/ruminate`, `/plan`, and `/review`. Start from `brain/index.md` and `CLAUDE.md`.
