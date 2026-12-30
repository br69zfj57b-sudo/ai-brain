---
id: inbox-container-wallets-count-as-trading-wallets-user-53e180
title: Container wallets count as Trading Wallets (user decision)
category: inbox
status: proven
trust: unreviewed
created_at: "2026-12-30 21:02 CET"
updated_at: "2026-12-30 21:02 CET"
tags: [inbox, unreviewed]
---

# Container wallets count as Trading Wallets (user decision)

Unchecked incoming note added on 2026-12-30 21:02 CET.

## Facts from Sources

- **[proven]** `f_53e18054c364`: User decided on 2026-12-30 at 20:04 CET that container wallets belong in the Trading Wallets section because the trader uses them actively in trading. A container wallet is a proven side wallet where the trader's main wallet buys a coin, sends it to the side wallet within seconds, gets it back and sells it. For a proven wallet, Trading volume = own 30-day volume + passed-through (relayed) volume; activity = own trade or relay in the last 7 days; the bar stays ,000 per 30 days. Unproven wallets never count. Implemented in app/src/discovery/relayDetect.ts; relay stats stored in relay columns and wallet_relay_trips.
  - source: `User voice call 2026-12-30 20:04 CET; /workspace/container-wallets/STATUS.md; audit/audit_gate_container.json`
  - valid_from: `2026-12-30`
  - saved_at: `2026-12-30 21:02 CET`

## Conclusions

_None recorded yet._
