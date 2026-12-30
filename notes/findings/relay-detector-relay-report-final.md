---
id: relay-detector-relay-report-final
title: decu Side-Wallet Relay Report (Final)
category: findings
status: proven
trust: reviewed
created_at: "2026-12-30 18:16 CET"
updated_at: "2026-12-30 18:16 CET"
tags: [findings, relay-detector]
meta_interim: false
meta_sha256: 5de7234d8bfe0ccd0b9f5ad65849fbab853f2b0c886fabbfd1f33df45ccce475
meta_source_path: /workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md
---

# decu Side-Wallet Relay Report (Final)

Plain-English summary extracted from `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md` (9 sections). Replaces [[relay-detector-relay-report]] and [[relay-detector-status]].

**Related:** [[relay-detector]] · [[decu]] · [[axiom-wallet-tracker]] · [[4hQZ1GtLTvAzetszCcWrb8zxiuVvEt85Bb7y6VNzA2ve]] · [[9k4kV6mHCcnTbqLrudMH8kQyKeMYJye62WaraHaGAqr5]] · [[6yCLZ7XWwZefPGMeJLHuZJm1v9faYsWNQ4RiAFHrFxnV]] · [[relay-detector-relay-report]] · [[relay-detector-status]]

## Facts from Sources

- **[proven]** `f_2fe80d4e8520`: [decu: coins moved through side wallets] Final scan of the selected side wallets. Written 2026-12-30 18:14 CET. The pattern is real: decu's main wallet buys a coin, sends it to a side wallet, gets it back, and sells it. #16, #35, #26 each have at least 3 completed round trips. The send is often within a few seconds, but not always within 1–2 seconds. Period: 2026-11-30 10:47 CET to 2026-12-30 10...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L1#decu: coins moved through side wallets`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_8db6b6ba6192`: [Change since the interim report] Final result, replacing the interim report of 2026-12-30 17:18 CET. All 58,048 selected blocks were scanned. Compared with that interim report, unique relayed volume rose from $244,550 to $257,945 (+$13,395). Round trips rose from 1,109 to 1,171 for #16, from 297 to 309 for #35, and from 48 to 50 for #26.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L9#Change since the interim report`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_75f27baeb2bb`: [Matching wallets] | Side wallet | Round trips | Distinct coins | Buy cost | Sell proceeds | Total relayed volume | | #16 | 1,171 | 1,169 | $99,341 | $142,447 | $241,788 | | #35 | 309 | 309 | $15,517 | $24,415 | $39,933 | | #26 | 50 | 49 | $2,207 | $3,069 | $5,276 | Across all three wallets, counting each coin movement only once: $106,070 in buys + $151,875 in sells = **$25...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L14#Matching wallets`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_d5738e5ee18e`: [Timing] Each cell is median / 90th percentile / maximum. | Side wallet | Buy to send | Return to sell | Time in side wallet | | #16 | 4 s / 12 s / 4.8 min | 2 s / 6 s / 9.5 min | 38 s / 3.3 min / 4.8 d | | #35 | 5 s / 13 s / 90 s | 2 s / 12 s / 9.5 min | 61 s / 4.1 min / 18.8 min | | #26 | 3 s / 16.4 s / 2.6 min | 2 s / 12.5 s / 2.8 min | 64.5 s / 3.0 min / 8.6 m...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L24#Timing`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_dc5de1b5a942`: [Tracker comparison] - #16: already listed under decu as **decu's Trading Wallet #16**, ownership verdict **proven**; 9 saved links to decu's group (2 directly with main). Not in the exclusion list. - #35: already listed under decu as **decu's Trading Wallet #35**, ownership verdict **proven**; 10 saved links to decu's group (2 directly with main). Not in the exclusion list....
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L38#Tracker comparison`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_f7d88cc18d5e`: [Share of main's buys that were relayed] This is a **sample**, not all of decu's buys. The scanned blocks are those near transfers to or from #16, #35 and #26, so this sample leans toward coins that were relayed. - All main buys seen in those blocks: 813 of 4,615 (17.6%) were followed within 5 seconds by a transfer of the same coin from main to one of these side wallets. Within 60 seconds: 1,443...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L49#Share of main's buys that were relayed`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_882a04fa03de`: [How the numbers were counted] - Main's buys and sells were rebuilt with the tracker's trade ledger from main's balance changes. - Coins were followed by amount. When main sent a coin, it was taken from main's most recent buys of that coin (up to 10 minutes before). Moves between #16, #35 and #26 were followed. When main sold, returned coins were matched first, ahead of coins that neve...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L57#How the numbers were counted`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_28cfc0eb6831`: [Caveats] - The original Helius keys were over their usage limit, so most data came from public Solana RPC. The last 4,648 blocks used two additional Helius keys, alternating between them, with public RPC as a fallback when they hit rate limits. All four side-wallet histories for the period were downloaded completely, including a retry of transactions the first pas...
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L67#Caveats`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`
- **[proven]** `f_c02df400acf5`: [Decision] This is a read-only prototype. The app's Trading Wallet rules were not changed; whether relayed volume should count is still your decision.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L77#Decision`
  - valid_from: `2026-12-30 18:16 CET`
  - saved_at: `2026-12-30 18:16 CET`

## Conclusions

_None recorded yet._

## Details

# decu: coins moved through side wallets

Final scan of the selected side wallets. Written 2026-12-30 18:14 CET.

The pattern is real: decu's main wallet buys a coin, sends it to a side wallet, gets it back, and sells it. #16, #35, #26 each have at least 3 completed round trips. The send is often within a few seconds, but not always within 1–2 seconds.

Period: 2026-11-30 10:47 CET to 2026-12-30 10:47 CET. Side-wallet histories contain 1,305 coin transfers from main and 1,702 back to main.

## Change since the interim report

Final result, replacing the interim report of 2026-12-30 17:18 CET. All 58,048 selected blocks were scanned.
Compared with that interim report, unique relayed volume rose from $244,550 to $257,945 (+$13,395). Round trips rose from 1,109 to 1,171 for #16, from 297 to 309 for #35, and from 48 to 50 for #26.

## Matching wallets

| Side wallet | Round trips | Distinct coins | Buy cost | Sell proceeds | Total relayed volume |
|---|---:|---:|---:|---:|---:|
| #16 | 1,171 | 1,169 | $99,341 | $142,447 | $241,788 |
| #35 | 309 | 309 | $15,517 | $24,415 | $39,933 |
| #26 | 50 | 49 | $2,207 | $3,069 | $5,276 |

Across all three wallets, counting each coin movement only once: $106,070 in buys + $151,875 in sells = **$257,945**. Adding the wallet rows counts some coins twice because #16 sometimes passed coins to #35 or #26.

## Timing

Each cell is median / 90th percentile / maximum.

| Side wallet | Buy to send | Return to sell | Time in side wallet |
|---|---|---|---|
| #16 | 4 s / 12 s / 4.8 min | 2 s / 6 s / 9.5 min | 38 s / 3.3 min / 4.8 d |
| #35 | 5 s / 13 s / 90 s | 2 s / 12 s / 9.5 min | 61 s / 4.1 min / 18.8 min |
| #26 | 3 s / 16.4 s / 2.6 min | 2 s / 12.5 s / 2.8 min | 64.5 s / 3.0 min / 8.6 min |

- **#16** (4hQZ1GtLTvAzetszCcWrb8zxiuVvEt85Bb7y6VNzA2ve): 0 round trips arrived through another side wallet. Main sent the coin within 5 seconds of buying in 786 of 1,171 (67.1%), and within 60 seconds in 1,163 of 1,171 (99.3%). Main sold within 5 seconds of getting it back in 1,052 of 1,171 (89.8%). Within your original limits (send within 5 seconds, sell within 5 minutes): 786 round trips, $161,292.
- **#35** (9k4kV6mHCcnTbqLrudMH8kQyKeMYJye62WaraHaGAqr5): 193 round trips arrived through another side wallet. Main sent the coin within 5 seconds of buying in 178 of 309 (57.6%), and within 60 seconds in 308 of 309 (99.7%). Main sold within 5 seconds of getting it back in 257 of 309 (83.2%). Within your original limits (send within 5 seconds, sell within 5 minutes): 178 round trips, $23,324.
- **#26** (6yCLZ7XWwZefPGMeJLHuZJm1v9faYsWNQ4RiAFHrFxnV): 38 round trips arrived through another side wallet. Main sent the coin within 5 seconds of buying in 37 of 50 (74.0%), and within 60 seconds in 48 of 50 (96.0%). Main sold within 5 seconds of getting it back in 42 of 50 (84.0%). Within your original limits (send within 5 seconds, sell within 5 minutes): 37 round trips, $3,770.

## Tracker comparison

- #16: already listed under decu as **decu's Trading Wallet #16**, ownership verdict **proven**; 9 saved links to decu's group (2 directly with main). Not in the exclusion list.
- #35: already listed under decu as **decu's Trading Wallet #35**, ownership verdict **proven**; 10 saved links to decu's group (2 directly with main). Not in the exclusion list.
- #26: already listed under decu as **decu's Trading Wallet #26**, ownership verdict **proven**; 10 saved links to decu's group (2 directly with main). Not in the exclusion list.
- #55: already listed under decu as **decu's Trading Wallet #55**, ownership verdict **proven**; 18 saved links to decu's group (1 directly with main). Not in the exclusion list.

Repeatedly receiving coins from main and sending the same coins back is strong evidence that these wallets belong to decu, especially because several of them send coins back in the same transaction. The tracker itself was not changed.

#55 had no transactions in the last 30 days, so it has no round trips here.

## Share of main's buys that were relayed

This is a **sample**, not all of decu's buys. The scanned blocks are those near transfers to or from #16, #35 and #26, so this sample leans toward coins that were relayed.

- All main buys seen in those blocks: 813 of 4,615 (17.6%) were followed within 5 seconds by a transfer of the same coin from main to one of these side wallets. Within 60 seconds: 1,443 of 4,615 (31.3%); within 10 minutes: 1,624 of 4,615 (35.2%).
- Buys of at least 0.5 SOL: 707 of 1,284 (55.1%) relayed within 5 seconds. Buys under 0.5 SOL: 106 of 3,331 (3.2%).
- First buy seen for each coin: 679 of 1,184 (57.3%) relayed within 5 seconds; 1,171 of 1,184 (98.9%) within 10 minutes.

## How the numbers were counted

- Main's buys and sells were rebuilt with the tracker's trade ledger from main's balance changes.
- Coins were followed by amount. When main sent a coin, it was taken from main's most recent buys of that coin (up to 10 minutes before). Moves between #16, #35 and #26 were followed. When main sold, returned coins were matched first, ahead of coins that never left main.
- One round trip is one transfer into a side wallet whose coins later went back to main and were sold, at least in part. Several partial returns or sales of the same arrival count as one trip. A coin forwarded from #16 to #35 counts for both wallets.
- Only sales by main within 10 minutes after the coin returned are counted.
- Buy-to-send time runs from main's buy to main's send to the first side wallet. Hold time runs from arrival in that side wallet until the coin left it. If several trades or partial returns belong to one trip, the shortest gap is used.
- USD for each portion = main's net SOL spent on that buy × the fraction of bought coins in that portion × SOL/USD at the buy time. Sell proceeds use the same method with SOL received and the SOL/USD price at the sale. Total volume adds buys and sells. SOL/USD comes from the tracker's daily price file, interpolated between points, with Dec 30 prices added from CoinGecko.
- The wider count includes completed trips where main waited longer than 5 seconds before sending. The original strict limits are shown separately above.

## Caveats

- The original Helius keys were over their usage limit, so most data came from public Solana RPC. The last 4,648 blocks used two additional Helius keys, alternating between them, with public RPC as a fallback when they hit rate limits. All four side-wallet histories for the period were downloaded completely, including a retry of transactions the first pass missed.
- Only #16, #35, #26 and #55 were checked as side wallets. Other side wallets may carry more coins.
- Main's full history could not be downloaded because other wallets flood its address with unrelated transactions. Main's buys and sells were read from whole blockchain blocks near the known transfers (±10 minutes). Buys or sells outside that window, or coins bought before the 30-day period, are missing.
- The downloaded block data contains balance changes but not transfer instructions, so the ledger relies on balance changes. Net SOL changes include small network fees and deposits for opening coin accounts, so the USD values differ slightly from the exact trade price.
- The trade ledger also detected some trades by the side wallets themselves (#16: 23 buys and 4 sells, #35: 11 buys and 4 sells, #26: 0 buys and 0 sells).
- Blockchain timestamps are whole seconds and can differ slightly from actual order; the order used here comes from block order.
- Coins still held by a side wallet at the end of the period are not counted as completed round trips.

## Decision

This is a read-only prototype. The app's Trading Wallet rules were not changed; whether relayed volume should count is still your decision.
