---
id: relay-detector-status
title: decu Relay Prototype Status (INTERIM)
category: findings
status: superseded
trust: reviewed
created_at: "2026-12-30 17:18 CET"
updated_at: "2026-12-30 18:16 CET"
tags: [findings, relay-detector, superseded]
meta_interim: false
meta_sha256: e103ca467e4510191fdbbd9d5ca3d194aa309a273b072750b931ca9990f2ab44
meta_source_path: /workspace/wallet-network-tracker/relay-proto/STATUS.md
meta_superseded_by: relay-detector-relay-report-final
---

# decu Relay Prototype Status (INTERIM)

Historical interim note, replaced by [[relay-detector-relay-report-final]]. INTERIM / PARTIAL REPORT — Plain-English summary extracted from `/workspace/wallet-network-tracker/relay-proto/STATUS.md` (14 sections).

**Related:** [[relay-detector]] · [[decu]] · [[relay-detector-relay-report-final]]

## Facts from Sources

- **[superseded]** `f_6f2bb9a7c830`: INTERIM: [decu relay prototype status] Updated 2026-12-30 13:09 CET
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L1#decu relay prototype status`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_512ab584f1f2`: INTERIM: [Done] - Side wallets' fresh 30-day histories (public RPC; both Helius keys still 429 max usage): #16 2,900 sigs, #35 736, #26 113, #55 0 (last active Dec 2024). - Relay transfers found between main and the sides: 3,007 (main->side 1,305; side->main 1,702). #35 and #26 often receive the coin from #16 rather than straight from main. - Signature lists of main's to...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L5#Done`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_bb44d4589108`: INTERIM: [Narrowing] - Successful signatures on those token accounts: ~301,000. - Within ±10 min of a relay transfer: ~291,000. Within ±60 s: ~258,000. The ±10 min cut barely helps because the spam sits in the same minutes as the real trades. - The signature lists carry no signer or fee payer, so "main's signatures" cannot be picked out without fetching each transaction. Fetc...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L10#Narrowing`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_2a938e20bd5d`: INTERIM: [Current plan] - Reason for block fetches: a block fetched with transactionDetails=accounts (~0.8 MB gzipped, ~0.5 s) lists every transaction's signers and main's balance changes, so one call replaces dozens of per-transaction calls and skips the spam. - 58,048 distinct slots hold the successful signatures within ±10 min of a relay transfer. Scanning them with 14 worker...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L15#Current plan`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_da8f726d7596`: INTERIM: [Early matched counts (13:13 CET, 2,200/58,048 blocks)] - Main transactions kept so far: 566 (buys, sells, token transfers by main). - #16: 77 full round trips matched to a buy and a sell; buy-to-send median 3 s, p90 14 s, max 200 s; return-to-sell median 2 s, p90 7 s, max 39 s. - #35: 32 full round trips; buy-to-send median 5 s, p90 14 s, max 23 s; return-to-sell median 2 s, p90 12 s, max 256 s. - #26: 6 full...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L21#Early matched counts (13:13 CET, 2,200/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_152093d62c6a`: INTERIM: [Interim (13:56 CET, 11,600/58,048 blocks, ~200 blocks/min, ETA ~17:50 CET)] - #16: 424 full round trips (buy + sell matched); buy-to-send median 3 s, p90 12 s, max 287 s; return-to-sell median 2 s, p90 5 s, max 130 s. - #35: 116 full round trips; buy-to-send median 4 s, p90 15 s, max 29 s; return-to-sell median 2 s, p90 6 s, max 256 s. - #26: 22 full round trips; buy-to-send median 3 s, p90 11 s, max 22 s; return-to-sell median 1...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L28#Interim (13:56 CET, 11,600/58,048 blocks, ~200 blocks/min, ETA ~17:50 CET)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_592543fcb896`: INTERIM: [Interim (14:46 CET, 22,000/58,048 blocks, ETA ~17:45 CET)] - #16: 653 full round trips; buy-to-send median 3 s, p90 12 s, max 287 s; return-to-sell median 2 s, p90 5 s, max 130 s. - #35: 181 full round trips; buy-to-send median 4 s, p90 14 s, max 60 s; return-to-sell median 2 s, p90 5 s, max 571 s. - #26: 39 full round trips; buy-to-send median 3 s, p90 17 s, max 70 s; return-to-sell median 2 s, p90 3 s, max 59 s.
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L33#Interim (14:46 CET, 22,000/58,048 blocks, ETA ~17:45 CET)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_e90678e32afd`: INTERIM: [Interim (2026-12-30 14:48 CET, 22,600/58,048 blocks)] - #16: 669 round trips, 668 coins, buy-to-send 3 s / 11.2 s / 4.8 min, return-to-sell 2 s / 6.2 s / 9.5 min; volume USD 142,958. - #35: 187 round trips, 187 coins, buy-to-send 4 s / 14 s / 60 s, return-to-sell 2 s / 9.4 s / 9.5 min; volume USD 23,811. - #26: 39 round trips, 38 coins, buy-to-send 3 s / 16.8 s / 2.6 min, return-to-sell 2 s / 11.6 s / 82 s;...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L38#Interim (2026-12-30 14:48 CET, 22,600/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_548970d2ffc5`: INTERIM: [Interim (2026-12-30 14:48 CET, 22,800/58,048 blocks)] - #16: 673 round trips, 672 coins, buy-to-send 3 s / 11 s / 4.8 min, return-to-sell 2 s / 6 s / 9.5 min; volume USD 143,517. - #35: 187 round trips, 187 coins, buy-to-send 4 s / 14 s / 60 s, return-to-sell 2 s / 9.4 s / 9.5 min; volume USD 23,811. - #26: 39 round trips, 38 coins, buy-to-send 3 s / 16.8 s / 2.6 min, return-to-sell 2 s / 11.6 s / 82 s; volu...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L44#Interim (2026-12-30 14:48 CET, 22,800/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_cf7c4e697380`: INTERIM: [Interim (2026-12-30 15:18 CET, 29,000/58,048 blocks)] - #16: 762 round trips, 761 coins, buy-to-send 3 s / 11 s / 4.8 min, return-to-sell 2 s / 6 s / 9.5 min; volume USD 159,111. - #35: 209 round trips, 209 coins, buy-to-send 4 s / 14 s / 60 s, return-to-sell 2 s / 12.2 s / 9.5 min; volume USD 26,443. - #26: 41 round trips, 40 coins, buy-to-send 3 s / 16 s / 2.6 min, return-to-sell 2 s / 8 s / 82 s; volume U...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L50#Interim (2026-12-30 15:18 CET, 29,000/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_bc31e00ee7c1`: INTERIM: [Interim (2026-12-30 15:47 CET, 34,800/58,048 blocks)] - #16: 845 round trips, 844 coins, buy-to-send 3 s / 11 s / 4.8 min, return-to-sell 2 s / 6 s / 9.5 min; volume USD 176,060. - #35: 233 round trips, 233 coins, buy-to-send 4 s / 12.8 s / 60 s, return-to-sell 2 s / 9.8 s / 9.5 min; volume USD 29,166. - #26: 43 round trips, 42 coins, buy-to-send 3 s / 15.4 s / 2.6 min, return-to-sell 2 s / 10.4 s / 82 s; vo...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L56#Interim (2026-12-30 15:47 CET, 34,800/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_e92e0c22b330`: INTERIM: [Interim (2026-12-30 16:16 CET, 41,000/58,048 blocks)] - #16: 926 round trips, 924 coins, buy-to-send 3 s / 12 s / 4.8 min, return-to-sell 2 s / 5 s / 9.5 min; volume USD 192,143. - #35: 244 round trips, 244 coins, buy-to-send 4.5 s / 13 s / 60 s, return-to-sell 2 s / 8.4 s / 9.5 min; volume USD 31,046. - #26: 45 round trips, 44 coins, buy-to-send 3 s / 14.8 s / 2.6 min, return-to-sell 2 s / 9.8 s / 82 s; vol...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L62#Interim (2026-12-30 16:16 CET, 41,000/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_1b98189dc89b`: INTERIM: [Interim (2026-12-30 16:46 CET, 47,000/58,048 blocks)] - #16: 1028 round trips, 1026 coins, buy-to-send 4 s / 12 s / 4.8 min, return-to-sell 2 s / 6 s / 9.5 min; volume USD 213,429. - #35: 265 round trips, 265 coins, buy-to-send 5 s / 13 s / 60 s, return-to-sell 2 s / 12 s / 16.0 min; volume USD 33,861. - #26: 46 round trips, 45 coins, buy-to-send 3 s / 18 s / 2.6 min, return-to-sell 2 s / 18.5 s / 16.0 min;...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L68#Interim (2026-12-30 16:46 CET, 47,000/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
- **[superseded]** `f_b3153205b086`: INTERIM: [Interim (2026-12-30 17:18 CET, 52,200/58,048 blocks)] - #16: 1109 round trips, 1107 coins, buy-to-send 4 s / 12 s / 4.8 min, return-to-sell 2 s / 6 s / 9.5 min; volume USD 229,006. - #35: 297 round trips, 297 coins, buy-to-send 5 s / 13 s / 90 s, return-to-sell 2 s / 12 s / 9.5 min; volume USD 38,121. - #26: 48 round trips, 47 coins, buy-to-send 3 s / 17.2 s / 2.6 min, return-to-sell 2 s / 15.5 s / 2.8 min;...
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L74#Interim (2026-12-30 17:18 CET, 52,200/58,048 blocks)`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`

## Conclusions

- **[superseded]** `f_25e3cd441a1d`: This report (decu Relay Prototype Status (INTERIM)) is INTERIM / paused and must not be treated as final numbers.
  - source: `/workspace/wallet-network-tracker/relay-proto/STATUS.md:L1`
  - valid_from: `2026-12-30 17:18 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`
