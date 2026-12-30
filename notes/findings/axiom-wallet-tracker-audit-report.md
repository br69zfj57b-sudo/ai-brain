---
id: axiom-wallet-tracker-audit-report
title: Wallet Tracker Verification Audit 1
category: findings
status: proven
trust: reviewed
created_at: "2026-12-29 19:06 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [findings, axiom-wallet-tracker]
meta_interim: false
meta_sha256: 9d6c6de6e226aa7e88ed1a86991b953e1e433e9e6fce9368e39f7aca062d23b1
meta_source_path: /workspace/wallet-network-tracker/AUDIT-REPORT.md
---

# Wallet Tracker Verification Audit 1

Plain-English summary extracted from `/workspace/wallet-network-tracker/AUDIT-REPORT.md` (10 sections).

**Related:** [[axiom-wallet-tracker]] · [[cented]] · [[megga]]

## Facts from Sources

- **[proven]** `f_37eeca619ce7`: [Wallet tracker verification audit (read-only)] Checked 29 Dec 2026, about 18:45–19:10 Berlin time, on the box copy of the tracker database. No code, filters, database rows or exports were changed. Scripts and raw outputs are in `audit/`. Sample: cented's "Fresh Burner #1" (9vY6…Jtut), megga's Trading Wallet #37 (B7aw…ShRr, dismissed), megga's Personal Vault #3 (DWHEZ…a7ri). "Trading 37" and "B7aw" are...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L1#Wallet tracker verification audit (read-only)`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_65f5512031d7`: [1. Raw download — FAIL (all 3)] Check: pull each wallet's last-30-day transaction list straight from the chain (29 Nov 18:45 to 29 Dec 18:45) and compare it with the saved history the counter uses. Pass bar: every transaction present, none extra. | Wallet | On chain, successful | Saved | Missing | Extra | | cented Burner #1 | 350 | 349 | 1 (29 Dec 17:56, not a trade) | 0 | | megga Tradi...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L9#1. Raw download — FAIL (all 3)`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_c416b2dfd369`: [2. Trade detection — cented PASS, #37 PASS on saved history, Vault #3 NOT RUN in full] Check: classify a random sample straight from raw chain balance changes and compare with the tracker's buy/sell labels. Pass bar: 100% agreement; lifetime buy/sell counts within 1% of Axiom. - cented: 40 random plus 15 known trades checked (overlap possible), 100% agreement. Lifetime 74 buys / 389 sells = Axiom 74 / 389. PASS. - #37: 40 random plus 15 kno...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L21#2. Trade detection — cented PASS, #37 PASS on saved history, Vault #3 NOT RUN in full`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_a4dd45526a1f`: [3. Volume and profit — cented PASS, #37 FAIL, Vault #3 PASS on saved history only] Check: recompute with my own script from the saved balance changes and compare with the app. Pass bar: within 1%. Against Axiom profit: within 2% or $50, whichever is larger. - cented: 30-day volume $5,990.79 and 30-day profit +$5,722.61, identical to the app (0% off). Lifetime profit +$28,746 vs Axiom about +$28.8K, $54 off (0.2%). PASS. - #37: 30-day vo...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L27#3. Volume and profit — cented PASS, #37 FAIL, Vault #3 PASS on saved history only`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_a8cf13ca4ca0`: [4. Ownership proof — PASS (all 3)] Check: confirm each stored link marked proven against the raw transaction. Pass bar: reproducible, and a strong type; any rent/setup-only link marked proven = FAIL. - cented: 1 proven link, cented's Personal Vault #1 sent 2 SOL on 28 Dec 07:00. Raw transaction confirms it. A second transfer of 1 SOL on 23 Dec is also confirmed, so the wallet got 3 SOL in...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L34#4. Ownership proof — PASS (all 3)`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_993d10402c42`: [5. Filter (Trading now) — same bucket on saved numbers, but inputs are stale] Check: recompute trades in the last 7 days and 30-day volume, apply "at least 1 trade in 7 days AND at least $5,000 in 30 days", compare with the app. Pass bar: identical bucket for all 3. - cented: 14 trades in 7 days, $5,990.79 in 30 days, so Trading now. App agrees. It clears $5,000 by only $991, so missing or new trades could flip it. - #37: 261 trade...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L40#5. Filter (Trading now) — same bucket on saved numbers, but inputs are stale`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_1bf1911f9ca5`: [6. Final label — FAIL] Check: trader name, role label and proven flag against the evidence. Pass bar: all correct, role not misleading, no duplicate names. - cented Burner #1: trader cented correct, proven correct. Role "Fresh Burner" is wrong: its first transaction is 19 Sep 2026, about 3 months ago. FAIL. - #37: trader megga correct, not proven is consistent with the evidence...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L48#6. Final label — FAIL`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_1b313f6eaac5`: [Verdict] - Selection (Trading now filter): **not trustworthy yet.** The math matches on saved data, but the saved history is missing recent transactions (26 for #37, 717 for Vault #3), and there are no Gone quiet / Not trading buckets. - Labeling (proven, trader, role): **not trustworthy yet.** Ownership proof holds up for these 3, but names are duplicated and "Fr...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L55#Verdict`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_f5713006ca84`: [Root causes found] 1. Saved transaction history is not refreshed, and the Vault #3 refresh missed newer transactions even when it ran. 2. #37's lifetime profit is $148 lower than Axiom, still unexplained. 3. Wallet names are numbered per scan, so 70 names repeat. 4. Role names like "Fresh Burner" are not based on wallet age, and heavy traders can be labelled vaults. 5. Stor...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L59#Root causes found`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_5b734bb2b007`: [Not finished] - Vault #3 step 2 sample stopped at 17 of 55 planned transactions (raw download was slow). - Step 3 was recomputed from saved balance changes, not from a fresh raw download of all transactions. - The $148 profit gap on #37 was not traced.
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT.md:L67#Not finished`
  - valid_from: `2026-12-29 19:06 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

_None recorded yet._
