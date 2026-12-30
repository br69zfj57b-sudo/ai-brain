---
id: axiom-wallet-tracker-decu-ownership-report
title: decu Ownership Report
category: findings
status: proven
trust: reviewed
created_at: "2026-12-30 19:50 CET"
updated_at: "2026-12-30 19:50 CET"
tags: [findings, axiom-wallet-tracker]
meta_interim: false
meta_sha256: 38cfe3cb4f67b19fc95421ee97123ea7ce691666682b442f7dafb15633822f4e
meta_source_path: /workspace/decu-ownership/decu-ownership-report.md
---

# decu Ownership Report

Plain-English summary extracted from `/workspace/decu-ownership/decu-ownership-report.md` (9 sections).

**Related:** [[axiom-wallet-tracker]] · [[decu]] · [[cented]] · [[megga]] · [[relay-detector]]

## Facts from Sources

- **[proven]** `f_8cfc631e1244`: [decu ownership report] Written 2026-12-30 19:50 CET.
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L1#decu ownership report`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_979d766d3845`: [Short answer] decu still has **0 Trading Wallets** under the existing rules. A Trading Wallet must be proven to belong to the group, not dismissed, have at least 1 trade in the last 7 days, and have traded at least $5,000 over 30 days. Those rules were not changed. Relayed volume was not added.
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L5#Short answer`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_e8ccadf6b172`: [Why decu looked empty] The ownership check had never been run for decu. An older one-off script only wrote proven results for cented and megga, so 51 decu wallets stayed "not checked" even when they had strong links. That check now runs for every group. After it ran, decu has **14 proven**, **47 not proven**, and **0 not checked**. Proven decu wallets: - Trading wallets: #16, #...
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L11#Why decu looked empty`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_0bc26b2de917`: [Downloads and triage] Completed full 30-day downloads include the smaller missing wallets plus RTYizu6b and 4cTuSjRo. Checkpoints for RTYizu6b and 4cTuSjRo are intact, and both history files say the 30 days are covered with 0 missing successful transactions. E1icorNR (#49) checkpoint files are readable, but the full history was **not** saved. The download stopped around 8,800...
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L32#Downloads and triage`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_f56f86c336c0`: [Main wallet is PARTIAL] decu's main wallet 4vw54BmA was being listed twice and could not finish a 30-day scan. The downloader has a limit of about 3 million signatures, and Main has millions of signatures per day. The kept triage journal has **7,894,000 signatures**. The oldest one is **2026-12-29 06:08 CET**. So Main's own history is **PARTIAL**: it covers back to Dec 29 06:08...
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L46#Main wallet is PARTIAL`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_f952b7c21778`: [If relayed volume counted (not applied)] A separate read-only check found that Main buys a coin, sends it to a side wallet, gets it back, and sells it. Over 30 days: - #16 relayed $241,788 - #35 relayed $39,933 - #26 relayed $5,276 Under the existing rules, relayed volume does not count. If it did count, and the other rules stayed the same: - **#16 would pass**: proven, 3 trades in 7 days, own v...
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L56#If relayed volume counted (not applied)`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_fb132b43ce02`: [cented and megga] Ownership was rerun earlier today. - cented: 65 proven. - megga: 128 proven, including #112 and #179, which the new check would no longer call proven. They were left proven and flagged, as asked. A raw review of 117 new proven direct-transfer links found 0 temporary-account artifacts. Borderline small payments just over 0.2 SOL are listed in /workspace/de...
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L70#cented and megga`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_291ae350a439`: [Checks] - Stats and names rerun at 19:47 CET. Backup: backups/tracker-before-stats-20261230-194731.db. No Fresh Burner labels. No duplicate names. Database integrity ok. - Audit gate on decu Trading Wallets: **not run**, because there are 0 decu Trading Wallets to check. The bars were not loosened. - npm test: 92 passed, 14 files. npm run build: passed. 19:47 CET.
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L83#Checks`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_9359f6263860`: [Caveats] - Main history is partial, as above. - E1icorNR full history is incomplete. It is not proven. - Deferred huge wallets were judged from samples or partial checkpoints, not from a finished 30-day download. Their samples show too little trading to reach $5,000, and only #45, #48 and #54 among them are proven. - Relayed volume is not part of the Trading Walle...
  - source: `/workspace/decu-ownership/decu-ownership-report.md:L89#Caveats`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`

## Conclusions

_None recorded yet._
