---
id: inbox-container-wallet-check-cented-and-megga-final-20-88aacd
title: "Container wallet check: cented and megga final (2026-12-31)"
category: inbox
status: proven
trust: unreviewed
created_at: "2026-12-31 01:56 CET"
updated_at: "2026-12-31 01:56 CET"
tags: [inbox, unreviewed]
---

# Container wallet check: cented and megga final (2026-12-31)

Unchecked incoming note added on 2026-12-31 01:56 CET.

## Facts from Sources

- **[proven]** `f_88aacdc2b186`: Container (relay) check for cented and megga finished on 2026-12-31, with figures as of 01:11 CET. Every Trading Wallet below passed all 6 audit gate steps (run 01:18-01:55 CET), app tests passed 101/101, typecheck was clean and the build passed. cented went from 7 to 8 Trading Wallets, with measured passed-through volume replacing the earlier estimates. #7 own $81,505.76 + passed through $499,459.96 (273 relays/7d, container; estimate was $767,178). #15 $87,188.41 + $365,179.33 (260, container; est $649,032). #51 $98,368.67 + $178,740.32 (168, container; est $297,047). #29 $68,359.60 + $58,400.62 (69, container; est $101,320). #74 $45,070.15 + $17,287.32 (20, container; est $20,869). #30 $1,508,699.29 + $2,982.73 (3, container, new; spot-checked 20 trades on chain). #36 $7,393.23 own only. #72 $369,481.53 own only (new; ownership proof is a 1.70 SOL transfer to proven #51). megga went from 8 to 7 Trading Wallets, none of them containers: #31 $42,856.65, #82 $35,877.16, #112 $31,975.51, #113 $27,606.21, #128 $155,102.83, #176 $49,849.71, #179 $21,510.06. megga #2 dropped out because its 30-day volume fell to $3,882.61 (under $5,000) as old trades aged out. INTERIM: five giant megga wallets (#118, #132, #144, #150, #154) were sampled only and are not counted (casino, relayer, deposit-collector, public distributor). Root-cause fixes: detection was hard-wired to decu; same-second ordering; missed Helius coin-filter transactions; quadratic gate hang; coin-for-coin deposit misread as a buy; pump.fun creation misread as a sale. The Axiom import was not rebuilt and the Mac copy was not synced (awaiting user approval). Work files are in /workspace/wt1.
  - source: `/workspace/wt1/gate-each3; relay-cented-final.json; relay-megga-final.json; app/data/tracker.db`
  - valid_from: `2026-12-31`
  - saved_at: `2026-12-31 01:56 CET`

## Conclusions

_None recorded yet._
