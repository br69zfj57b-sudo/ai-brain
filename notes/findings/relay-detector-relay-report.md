---
id: relay-detector-relay-report
title: decu Side-Wallet Relay Report (INTERIM)
category: findings
status: superseded
trust: reviewed
created_at: "2026-12-30 17:18 CET"
updated_at: "2026-12-30 18:16 CET"
tags: [findings, relay-detector, superseded]
meta_interim: false
meta_sha256: a1c07b04696ec6625a3f388dba4e29d1119906f41131b8504828b5f43bf9e296
meta_source_path: /workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md
meta_superseded_by: relay-detector-relay-report-final
---

# decu Side-Wallet Relay Report (INTERIM)

Historical interim note, replaced by [[relay-detector-relay-report-final]]. INTERIM / PARTIAL REPORT — Plain-English summary extracted from `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md` (7 sections).

**Related:** [[relay-detector]] · [[decu]] · [[axiom-wallet-tracker]] · [[4hQZ1GtLTvAzetszCcWrb8zxiuVvEt85Bb7y6VNzA2ve]] · [[9k4kV6mHCcnTbqLrudMH8kQyKeMYJye62WaraHaGAqr5]] · [[6yCLZ7XWwZefPGMeJLHuZJm1v9faYsWNQ4RiAFHrFxnV]] · [[relay-detector-relay-report-final]]

## Facts from Sources

- **[superseded]** `f_414208c2b98c`: [decu: coins moved through side wallets] **INTERIM — 52,200 of 58,048 blocks scanned. These numbers are incomplete.** Written 2026-12-30 17:18 CET. The pattern is real: decu's main wallet buys a coin, sends it to a side wallet, gets it back, and sells it. #16, #35, #26 each have at least 3 completed round trips. The send is often within a few seconds, but not always within 1–2 seconds. Period: 2...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L1#decu: coins moved through side wallets`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_616f0f2a874c`: INTERIM: [Matching wallets] | Side wallet | Round trips | Distinct coins | Buy cost | Sell proceeds | Total relayed volume | | #16 | 1,109 | 1,107 | $94,073 | $134,932 | $229,006 | | #35 | 297 | 297 | $14,842 | $23,279 | $38,121 | | #26 | 48 | 47 | $2,113 | $2,981 | $5,093 | Across all three wallets, counting each coin movement only once: $100,564 in buys + $143,986 in sells = **$24...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L9#Matching wallets`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_3ea68701e8ff`: INTERIM: [Timing] Each cell is median / 90th percentile / maximum. | Side wallet | Buy to send | Return to sell | Time in side wallet | | #16 | 4 s / 12 s / 4.8 min | 2 s / 6 s / 9.5 min | 37 s / 3.1 min / 4.8 d | | #35 | 5 s / 13 s / 90 s | 2 s / 12 s / 9.5 min | 61 s / 3.9 min / 18.8 min | | #26 | 3 s / 17.2 s / 2.6 min | 2 s / 15.5 s / 2.8 min | 62.5 s / 3.0 min / 8.6 m...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L19#Timing`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_1327325690c7`: INTERIM: [Tracker comparison] - #16: already listed under decu as **decu's Trading Wallet #16**, ownership verdict **proven**; 9 saved links to decu's group (2 directly with main). Not in the exclusion list. - #35: already listed under decu as **decu's Trading Wallet #35**, ownership verdict **proven**; 10 saved links to decu's group (2 directly with main). Not in the exclusion list....
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L33#Tracker comparison`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_67712161552b`
- **[superseded]** `f_0e5ca176b265`: INTERIM: [Share of main's buys that were relayed] This is a **sample**, not all of decu's buys. The scanned blocks are those near transfers to or from #16, #35 and #26, so this sample leans toward coins that were relayed. - All main buys seen in those blocks: 776 of 4,401 (17.6%) were followed within 5 seconds by a transfer of the same coin from main to one of these side wallets. Within 60 seconds: 1,371...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L44#Share of main's buys that were relayed`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_1b09bf7c6007`
- **[superseded]** `f_243b319640b0`: INTERIM: [How the numbers were counted] - Main's buys and sells were rebuilt with the tracker's trade ledger from main's balance changes. - Coins were followed by amount. When main sent a coin, it was taken from main's most recent buys of that coin (up to 10 minutes before). Moves between #16, #35 and #26 were followed. When main sold, returned coins were matched first, ahead of coins that neve...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L52#How the numbers were counted`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_bea29db721be`
- **[superseded]** `f_dd3aa12cdce2`: INTERIM: [Caveats] - Both Helius keys were over their usage limit, so the data came from public Solana RPC. All four side-wallet histories for the period were downloaded completely, including a retry of transactions the first pass missed. - Only #16, #35, #26 and #55 were checked as side wallets. Other side wallets may carry more coins. - Main's full history could not be do...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L61#Caveats`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_d9292a1d5a5c`

## Conclusions

- **[superseded]** `f_7a2545f42c72`: This report (decu Side-Wallet Relay Report (INTERIM)) is INTERIM / paused and must not be treated as final numbers.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L1`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
