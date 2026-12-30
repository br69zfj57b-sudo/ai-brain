---
id: axiom-wallet-tracker-master-plan
title: Wallet Tracker Master Plan
category: decisions
status: proven
trust: reviewed
created_at: "2026-12-29 18:42 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [decisions, axiom-wallet-tracker]
meta_interim: false
meta_sha256: bc966d1ca473ff959ba4c09b39c1103ac775b81f9796bced3ab1996671d0fdc9
meta_source_path: /workspace/wallet-network-tracker/MASTER-PLAN.md
---

# Wallet Tracker Master Plan

Plain-English summary extracted from `/workspace/wallet-network-tracker/MASTER-PLAN.md` (6 sections).

**Related:** [[axiom-wallet-tracker]] · [[decu]] · [[cented]] · [[megga]]

## Facts from Sources

- **[proven]** `f_cad028c3a252`: [Wallet Tracker – Master Plan (fixed, Dec 29 2026)] Rules: one stage at a time, in order. A stage is DONE only when every check passes. No partial credit. A finished stage is not reopened unless a check is shown to fail.
  - source: `/workspace/wallet-network-tracker/MASTER-PLAN.md:L1#Wallet Tracker – Master Plan (fixed, Dec 29 2026)`
  - valid_from: `2026-12-29 18:42 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_393ce35543d2`: [Stage 1 – Trade counter matches Axiom — OPEN] Done when: for both test wallets (cented 9vY6…Jtut and megga B7aw…ShRr), our buy count, sell count and profit match Axiom's numbers within 1%. Now: 9vY6…Jtut matches. B7aw…ShRr misses (2 buys, 3 sells and about $148 of profit off). FAIL.
  - source: `/workspace/wallet-network-tracker/MASTER-PLAN.md:L5#Stage 1 – Trade counter matches Axiom — OPEN`
  - valid_from: `2026-12-29 18:42 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_f60ce4d1afd3`: [Stage 2 – Drop weak ownership links — OPEN] Done when: no wallet counts as proven from rent payments, shared coin buys or co-trading alone, and every proven wallet has stored proof (a direct transfer, a private shared funder or co-signing). Now: 77 rent-only links downgraded. One gap: megga Trading #93's co-signing proof sits only in its note, not as a stored link. FAIL until that link is stored (a...
  - source: `/workspace/wallet-network-tracker/MASTER-PLAN.md:L9#Stage 2 – Drop weak ownership links — OPEN`
  - valid_from: `2026-12-29 18:42 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_cf27b3be048e`: [Stage 3 – Sort every wallet into three buckets — OPEN] Buckets: Trading now (at least 1 trade in the last 7 days AND at least $5k traded over 30 days), Gone quiet (has traded before, fails the filter now), Not trading (never traded). Done when: every wallet sits in exactly one bucket and all three show in the app. Now: only "Trading now" exists. FAIL.
  - source: `/workspace/wallet-network-tracker/MASTER-PLAN.md:L13#Stage 3 – Sort every wallet into three buckets — OPEN`
  - valid_from: `2026-12-29 18:42 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_ef37af349b59`: [Stage 4 – Trading Wallets section on the Mac mini — OPEN] Done when: the section is live on the Mac mini in the old layout, shows only proven Trading-now wallets, every name is unique and honest (no "Fresh Burner" on a 3-month-old wallet), and you sign off on the list. Now: live, old layout, cented 7, megga 8, decu 0. Duplicate names and the Burner #1 label still FAIL. Waiting on your sign-off.
  - source: `/workspace/wallet-network-tracker/MASTER-PLAN.md:L18#Stage 4 – Trading Wallets section on the Mac mini — OPEN`
  - valid_from: `2026-12-29 18:42 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_03cfe07f84ab`: [Stage 5 – Axiom import — PARKED] Starts only after you explicitly approve the Stage 4 list. Done when: the import has exactly the approved wallets plus the main wallets, in the decu, cented, megga main and megga secondary groups, and you've imported it into Axiom. Order of work: Stage 2 one-item fix, then Stage 1, then 3, then 4. Stage 5 waits for you.
  - source: `/workspace/wallet-network-tracker/MASTER-PLAN.md:L22#Stage 5 – Axiom import — PARKED`
  - valid_from: `2026-12-29 18:42 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

_None recorded yet._
