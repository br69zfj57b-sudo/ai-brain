---
id: inbox-megga-website-update-casino-wallets-excluded-4-t-95703f
title: "Megga website update: casino wallets excluded, 4 Trading Wallets"
category: inbox
status: partial
trust: unreviewed
created_at: "2026-12-31 16:29 CET"
updated_at: "2026-12-31 16:29 CET"
tags: [inbox, unreviewed]
---

# Megga website update: casino wallets excluded, 4 Trading Wallets

Unchecked incoming note added on 2026-12-31 16:29 CET.

**Related:** [[megga]]

## Facts from Sources

- **[partial]** `f_95703f6003f4`: On 2026-12-31 (Europe/Berlin), the Axiom wallet tracker website was updated with the latest megga findings. Only megga's wallet data changed; cented and decu are unchanged.  Before: megga had 7 Trading Wallets (#31, #82, #112, #113, #128, #176, #179). After: megga has 4 Trading Wallets (#31, #82, #113, #128).  Five giant wallets are now excluded casino or service wallets, not megga's and not counted: #118 (likely Solpump casino operator), #154 (likely Solpump casino payout wallet), #132 (passes payments between wallets), #144 (collects incoming payments), and #150 (public giveaway wallet, still listed separately under decu; never merged). Partial: only the newest 1,000 transactions were sampled for each of these five wallets.  #112, #176 and #179 had no proven link other than through #154 or #118. They are now unproven, needs check, because each is only linked through the Solpump casino. In megga's data, 805 links involving those service wallets were changed to needs review; the original evidence was kept.  The ownership check now ignores links to, from, or through a marked casino or service wallet, with one new unit test. All 102 tests, the type check and the build passed. Megga's map shows the 4 Trading Wallets and a separate panel for excluded and unproven wallets. Database backup: /workspace/wt1/backup/tracker-before-megga-casino.db. Screenshot: /workspace/megga-casino-update/megga-desktop.png.  The general casino detector remains deferred. The Axiom import and Mac copy were not changed. This note describes the change; the earlier full backup in archive/2026-12-31 does not include it.
  - source: `/workspace/wallet-network-tracker/app/data/tracker.db; wallet_nodes and wallet_edges; /workspace/megga-casino-update`
  - valid_from: `2026-12-31 16:29 CET`
  - saved_at: `2026-12-31 16:29 CET`

## Conclusions

_None recorded yet._
