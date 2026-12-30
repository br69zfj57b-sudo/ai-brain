---
id: relay-detector
title: "Project: decu Side-Wallet Relay Detector"
category: projects
status: proven
trust: reviewed
created_at: "2026-12-30 18:16 CET"
updated_at: "2026-12-30 18:16 CET"
tags: [project, relay-detector]
---

# Project: decu Side-Wallet Relay Detector

Measures how decu's main wallet buys coins, sends them to side wallets (#16, #35, #26), receives them back, and sells them.

**Related:** [[decu]] · [[axiom-wallet-tracker]] · [[brain]] · [[relay-detector-relay-report-final]] · [[relay-detector-relay-report]]

## Facts from Sources

- **[proven]** `f_773b81eb993e`: Final relay scan completed on 2026-12-30: all 58,048 selected blocks scanned, covering 2026-11-30 10:47 CET to 2026-12-30 10:47 CET. Unique relayed volume, counting each coin movement once: $106,070 buys + $151,875 sells = $257,945 across 1,169 coins.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L22`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
  - supersedes: `f_701d5605041e`
- **[proven]** `f_5e80b474ee62`: #16 (4hQZ1GtLTvAzetszCcWrb8zxiuVvEt85Bb7y6VNzA2ve): 1,171 round trips, 1,169 coins; buys $99,341 + sells $142,447 = $241,788. Median / 90th percentile / maximum: buy to send 4 s / 12 s / 4.8 min; return to sell 2 s / 6 s / 9.5 min; hold 38 s / 3.3 min / 4.8 d.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L18`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_5ace84258749`: #35 (9k4kV6mHCcnTbqLrudMH8kQyKeMYJye62WaraHaGAqr5): 309 round trips, 309 coins; buys $15,517 + sells $24,415 = $39,933. Median / 90th percentile / maximum: buy to send 5 s / 13 s / 90 s; return to sell 2 s / 12 s / 9.5 min; hold 61 s / 4.1 min / 18.8 min.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L19`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_0851de3f70e5`: #26 (6yCLZ7XWwZefPGMeJLHuZJm1v9faYsWNQ4RiAFHrFxnV): 50 round trips, 49 coins; buys $2,207 + sells $3,069 = $5,276. Median / 90th percentile / maximum: buy to send 3 s / 16.4 s / 2.6 min; return to sell 2 s / 12.5 s / 2.8 min; hold 64.5 s / 3.0 min / 8.6 min. #55 had no transactions in this period.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L20`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_67712161552b`: Do not add the three side wallets together: #16 sometimes forwarded coins to #35 or #26. Within the original limits (send within 5 seconds, sell within 5 minutes): #16 had 786 round trips ($161,292), #35 had 178 ($23,324), and #26 had 37 ($3,770). All are already linked to decu with proven ownership; none are on the exclusion list.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L34`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_bea29db721be`: Counting method: follow coin amounts from recent buys (up to 10 minutes before sending), through moves between side wallets, back to main, and to sales within 10 minutes after return. One round trip is one transfer into a side wallet whose coins later returned and were sold at least in part. USD = proportional share of main net SOL change times SOL/USD at that time; volume adds buys and sells.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L61`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_6c042f333eb3`: Compared with the interim report at 17:18 CET (52,200 blocks), unique volume rose by $13,395 from $244,550. Round trips: #16 1,109 to 1,171; #35 297 to 309; #26 48 to 50.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L12`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[partial]** `f_1b09bf7c6007`: Sample only: 813 of 4,615 observed main buys (17.6%) were sent to these side wallets within 5 seconds; 1,624 (35.2%) within 10 minutes. Buys of at least 0.5 SOL: 707 of 1,284 (55.1%) within 5 seconds; smaller buys: 106 of 3,331 (3.2%). The sample covers only blocks near these side-wallet transfers and leans toward relayed coins.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L53`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_d9292a1d5a5c`: Limits: only side wallets #16, #35, #26 and #55 were checked. Main trades were read within 10 minutes before or after known transfers, not from main full history. USD values include small fees and use approximate prices from daily SOL prices. Some trades by #16 and #35 themselves were detected.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L70`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[proven]** `f_373c87273699`: This relay detector is a read-only prototype. The app Trading Wallet rules were not changed; the user decides whether relayed volume counts.
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT-FINAL.md:L79`
  - valid_from: `2026-12-30 18:14 CET`
  - saved_at: `2026-12-30 18:14 CET`
- **[superseded]** `f_701d5605041e`: INTERIM: Relay scan paused at 52,200 of 58,048 blocks (~90%), showing $244,550 in deduplicated relayed volume across #16 ($229,006), #35 ($38,121), and #26 ($5,093).
  - source: `/workspace/wallet-network-tracker/relay-proto/RELAY-REPORT.md:L3`
  - valid_from: `2026-12-30 17:46 CET`
  - saved_at: `2026-12-30 17:46 CET`
  - superseded_by: `f_773b81eb993e`

## Conclusions

_None recorded yet._
