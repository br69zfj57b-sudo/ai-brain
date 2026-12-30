---
id: axiom-wallet-tracker-audit-report-2
title: Wallet Tracker Audit Report 2
category: findings
status: proven
trust: reviewed
created_at: "2026-12-30 04:10 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [findings, axiom-wallet-tracker]
meta_interim: false
meta_sha256: fedcf4e053188a527a3e9fb7631b3713b1f459a6170cef1a66ec9f3169613f24
meta_source_path: /workspace/wallet-network-tracker/AUDIT-REPORT-2.md
---

# Wallet Tracker Audit Report 2

Plain-English summary extracted from `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md` (10 sections).

**Related:** [[axiom-wallet-tracker]] · [[cented]] · [[megga]]

## Facts from Sources

- **[proven]** `f_acf884bb02c8`: [Audit Report 2 — Box Wallet Tracker Rebuild] **Date:** 2026-12-30 04:09 CET (Europe/Berlin) **Scope:** Box copy only. Mac mini, Axiom exports and imports, and Desktop folders were not touched.
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L1#Audit Report 2 — Box Wallet Tracker Rebuild`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_5326a499078c`: [Overall Audit Gate: PASS (6 of 6 checks on all 6 wallets)] The final audit started at 03:50 CET and finished at 04:07 CET on 30 Dec. The pass requirements were not loosened.
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L6#Overall Audit Gate: PASS (6 of 6 checks on all 6 wallets)`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_57850329c3aa`: [Final Audit Results] | Step | Result | Numbers | | 1. Complete and up-to-date download | **6/6 PASS** | Every saved transaction matches the last 30 days on the blockchain, with **0 missing, 0 extra and 0 seconds behind**. Transaction counts: `DWHEZ8Jn` 16,635; `Donr7v21` 17,738; `rVGc8R6c` 6,314; `CmDhxm7P` 4,069; `9vY6X8eb` 370; `B7aw3YRk` 1,257. | | 2. Spotting trades | **6...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L10#Final Audit Results`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_48da39fa1df2`: [Fixes Made Before the Final Audit Passed] The earlier audit at 03:47 CET failed on two transactions in two cented wallets (178/180 agreed). Both were checked against the raw blockchain data. 1. **App trade spotting:** When the main download method was limited, the backup download marked every successful transaction as a trade. As a result, the app counted **23 plain coin transfers** as sells with...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L21#Fixes Made Before the Final Audit Passed`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_a425a221cb32`: [Trading #37 Profit Gap] The wallet formerly called megga's Trading Wallet #37 (now #95, `B7aw3YRk`) pays fees to an outside trading bot. The app had counted those fees as trading costs, whereas Axiom calculates profit from the trade itself. The app now separates those outside fees, with a test covering it. Its lifetime profit changed from -$324.28 ($148.48 off Axiom) to **-$180....
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L29#Trading #37 Profit Gap`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_cff23ef36145`: [Trading Wallets (15)] Included: ownership proven, not dismissed, at least 1 trade in the last 7 days, and at least $5,000 traded over 30 days. megga has 8 and cented has 7. Profit is realized profit. | New name | Old name | Trader | 30-day volume | 30-day profit | | megga's Trading Wallet #128 | megga's Personal Vault #3 | megga | $165,738.73 | +$66,425.21 | | megga's Trading...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L33#Trading Wallets (15)`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_71162dcf0221`: [Wallet Names] Each wallet has one permanent number per trader, and the number never changes. Names depend on the wallet's age and how much it trades: - **Trading Wallet:** at least 5 trades or at least $1,000 traded in 30 days. - **Personal Vault:** holds or moves money, with fewer than 5 trades and under $1,000 traded in 30 days. - **Fresh Burner:** first transaction...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L55#Wallet Names`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_286a2586ae1b`: [Downloads] - **Priority 1:** 16/16 downloaded. This includes cented's old Personal Vault #2 (`8YcbyX92`, now Trading Wallet #30), which was missing before. - **Priority 2:** 82/82 processed earlier (67 downloaded, 15 not downloaded because they were too large). - **Priority 3:** 0 of 157 remaining wallets downloaded as of 04:09 CET. The download is still running in...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L63#Downloads`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_c66934b96447`: [Bubble Map, Tests and Build] - **Bubble size:** A wallet's bubble grows with its 30-day dollar trading volume, counting buys and sells together. The radius stays between 14 and 42 pixels, so small wallets remain visible and large ones don't take over. The Main Wallet has a fixed radius of 48 pixels. The layout spaces the bubbles out so they don't overlap. - **Screenshots:** Retaken a...
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L69#Bubble Map, Tests and Build`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_e59960e03f0e`: [Backups] - Database: `/workspace/wallet-network-tracker/backups/tracker-before-rebuild-20261229-191617.db` - App source: `/workspace/wallet-network-tracker/backups/app-src-before-rebuild-20261229-191617.tar.gz` - Previous audit report and the files changed before the final audit: `/workspace/gb25/`
  - source: `/workspace/wallet-network-tracker/AUDIT-REPORT-2.md:L78#Backups`
  - valid_from: `2026-12-30 04:10 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

_None recorded yet._
