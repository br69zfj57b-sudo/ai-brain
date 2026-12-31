# Wallet tracker backup, 31 Dec 2026 (refreshed 16:30 CET after the megga casino update)

Saved because the tracker app is not in git anywhere else, and the user plans to move to a different model.

- `tracker-app-src.tar.gz`: app source code, tests, scripts, configs, docs and the audit gate scripts from /workspace/wallet-network-tracker. It leaves out node_modules, dist and the large download caches. Restore by extracting it into /workspace/wallet-network-tracker and running `npm install`.
- `tracker.db.gz`: the tracker database (app/data/tracker.db) with the final cented and megga results. Unzip it with `gunzip`.
- `wt1-scripts-results.tar.gz`: the scripts and results from the 30-31 Dec cented and megga container check (from /workspace/wt1). That includes detect.py (the fixed relay detection), store.mts, the gate fixes and the final per-wallet gate results (gate-each3).
- `SHA256SUMS`: checksums.

There are no secrets in here. The Helius keys live only in the Shell environment.

Later addition: `final-import/` contains the final approved Axiom import files and `app/scripts/export-axiom-trading.ts`, created after this backup. See `final-import/README.md`; it has its own checksum file.
