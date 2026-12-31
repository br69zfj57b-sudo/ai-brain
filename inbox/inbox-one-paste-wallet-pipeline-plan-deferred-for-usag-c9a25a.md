---
id: inbox-one-paste-wallet-pipeline-plan-deferred-for-usag-c9a25a
title: "One-paste wallet pipeline plan, deferred for usage (2026-12-31)"
category: inbox
status: proven
trust: unreviewed
created_at: "2026-12-31 16:22 CET"
updated_at: "2026-12-31 16:22 CET"
tags: [inbox, unreviewed]
---

# One-paste wallet pipeline plan, deferred for usage (2026-12-31)

Unchecked incoming note added on 2026-12-31 16:22 CET.

## Facts from Sources

- **[proven]** `f_c9a25afa3381`: One-paste pipeline plan, deferred (2026-12-31 16:19 CET). Goal (user): the tracker is a test bed, and in the final version the user pastes any trader's main wallet and the full process runs automatically, as it did for decu, cented and megga. Current state: the app has NetworkScanner (src/discovery/scanner.ts), which finds connected wallets from a main wallet, and relayDetect.ts, which holds the Trading Wallet, container and $5,000/7-day rules. But the 30-31 Dec work ran as one-off scripts in /workspace/wt1 steered by hand (history download, relay detection detect.py, audit gate run_audit_gate.py, casino screening). The relay script was also hard-wired to decu until it was fixed. Nothing in the app recognizes casinos, exchanges or payout services. Plan: phase 1 is a non-trading-wallet filter (casino, exchange, payout, relayer, giveaway) plus one entry point that takes a main wallet, downloads histories, finds and proves ownership, and measures relays. Phase 2 moves the 6-step audit gate and a one-page report into the app. Every phase is tested by reproducing the decu, cented and megga results. Usage constraint: on 2026-12-31 the user had used 94% of the weekly limit, shared with the Grok Bot teammate (which used 93%), and it resets Monday 2027-01-04 at 14:15 CET. The build waits until after that reset and the user's go-ahead. Only cheap work, such as writing plans and saving notes, happens before then. For scale, the cented and megga container check alone took about 4.5 hours of agent work.
  - source: `Grok Bot Wallet Tracker session 2026-12-31; /workspace/wt1; app/data/tracker.db`
  - valid_from: `2026-12-31`
  - saved_at: `2026-12-31 16:22 CET`

## Conclusions

_None recorded yet._
