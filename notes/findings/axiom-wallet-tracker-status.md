---
id: axiom-wallet-tracker-status
title: decu Ownership Work Status (FINAL)
category: findings
status: proven
trust: reviewed
created_at: "2026-12-30 19:50 CET"
updated_at: "2026-12-30 19:50 CET"
tags: [findings, axiom-wallet-tracker]
meta_interim: false
meta_sha256: 3fa26117296e1a65836a3200baf7a55f2452d2c73f28309c09a915e42d22780c
meta_source_path: /workspace/decu-ownership/STATUS.md
---

# decu Ownership Work Status (FINAL)

Plain-English summary extracted from `/workspace/decu-ownership/STATUS.md` (15 sections).

**Related:** [[axiom-wallet-tracker]] · [[decu]] · [[cented]] · [[megga]] · [[relay-detector]]

## Facts from Sources

- **[proven]** `f_b85e4f4b8cf5`: [decu ownership work status (FINAL)] Updated: 2026-12-30 10:40 CET - [x] Step 0 backup: backups/tracker-before-decu-20261230-103423.db - [ ] Step 1 root cause + ownership check code for every group, with test - [ ] Step 2 decu ownership verdicts (raw fetch of 147 sample txs running: fetch_raw.py, raw/) - [ ] Step 3 decu downloads - [ ] Step 4 apply_stats_and_names + Fresh Burner fix - [ ] St...
  - source: `/workspace/decu-ownership/STATUS.md:L1#decu ownership work status (FINAL)`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_b6c8a3bd56de`: [Update 10:48 CET] - [x] Step 1: app/src/discovery/ownershipCheck.ts + audit/ownership_check.mts (runner, dry-run default) + app/tests/ownershipCheck.test.ts (7 pass). Raw sample txs for all groups saved in rawall/ (935). - [x] Step 2: decu applied (backup backups/tracker-before-decu-ownership-apply-20261230-104714.db). decu after: 14 proven, 47 not_proven, 0 not_checked. A...
  - source: `/workspace/decu-ownership/STATUS.md:L18#Update 10:48 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_01ccabef9e2a`: [Update 11:02 CET] - [x] Fresh Burner fix: walletNaming.ts historyKnown flag + apply_stats_and_names.mts uses prior role when no history. Tests 92/92 pass. apply NOT yet run. - [ ] Step 3 decu downloads running: download_decu.py (setsid), list decu_download_list.txt (12 wallets incl main), state download_state.json. First wallet 4cTuSjRo is huge (22,525 ok txs), ~1400 parse...
  - source: `/workspace/decu-ownership/STATUS.md:L23#Update 11:02 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_4bcf391c6159`: [Update 11:42 CET] - Decu download order now: 7ks326H4, D6btfNt3, E1icorNR, FpwQQhQQ, D89hHJT5, DAbjWBKN, DPqsobys, RTYizu6b, 4vw54BmA (Main), 4cTuSjRo, 6fQaVhYZ (flooded, last). 4hQZHDGa done. - 6fQaVhYZ is spam-flooded (~425k sigs, ~98% failed). download_decu.py now, for wallets with >=20k sigs in 30d, keeps only txs the wallet signed or that change its SOL/token balance;...
  - source: `/workspace/decu-ownership/STATUS.md:L30#Update 11:42 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_3a179de1274b`: [Update 13:18 CET] - 7ks326H4 done (saved ok=11080). D6btfNt3 (Co-Trader #44) is huge (~129k ok in one day) -> moved later. E1icorNR (#49) also large -> moved later. - Order now: D89hHJT5 (#45 proven), DAbjWBKN (#46), DPqsobys (#48 proven), RTYizu6b (#60), FpwQQhQQ (#54 proven), E1icorNR, Main, 4cTuSjRo, D6btfNt3, 6fQaVhYZ. - D89hHJT5 listed: 184,870 ok in 30d; fetching sin...
  - source: `/workspace/decu-ownership/STATUS.md:L35#Update 13:18 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_c39c9db96901`: [Update 13:25 CET] - Jobs alive after interruption (download_decu pid 143369, pipeline pid 5439). Not restarted except to reorder. - Order now: D89hHJT5 (#45 proven), DPqsobys (#48 proven), FpwQQhQQ (#54 proven), then DAbjWBKN, RTYizu6b, E1icorNR, Main, 4cTuSjRo, D6btfNt3, 6fQaVhYZ. Restarted download at 13:21, resumed #45 at 1399. - #45 sample of 1399 parsed txs: 1342 paid...
  - source: `/workspace/decu-ownership/STATUS.md:L42#Update 13:25 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_9c2c6dbf0ee1`: [Update 13:50 CET] - Checked raw: 14 sampled #45 txs are plain SOL or USDC transfers (only system/spl-token programs), plus token sends like CARDSc with only the fee in SOL. Trade counter on 5,998 downloaded #45 txs: 0 buys, 0 sells. The earlier STATUS note calling them swaps was wrong: audit/rpc_convert.py stamped every successful raw-RPC tx as type SWAP. - Root fix: rpc_c...
  - source: `/workspace/decu-ownership/STATUS.md:L49#Update 13:50 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_22b3592d787b`: [Update 15:01 CET] - All jobs alive after interruption: download_decu.py (pid 229354, on FpwQQhQQ ~9,700/182,445), pipeline.py --p3-only (pid 5439), triage/run_all.sh (RTYizu6b listing ~378k). - Triage FpwQQhQQ (#54, proven for decu and megga): 300 successful txs spread over 30.0 days, all labeled TRANSFER, trade counter found 0 trades, $0 volume. Defer to end of queue; che...
  - source: `/workspace/decu-ownership/STATUS.md:L55#Update 15:01 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_6619a579e00b`: [Update 15:22 CET] - Separate background pipeline (audit/pipeline.py --p3-only) was still fully downloading DPqsobys (#48), contrary to its deferred priority in the decu downloader. Moved D89hHJT5 (#45) and DPqsobys (#48) to the end of audit/p3_remaining.txt and restarted as pid 388833. Preserved #48 checkpoint (22600 transactions). Previous queue: /workspace/wallet-network...
  - source: `/workspace/decu-ownership/STATUS.md:L60#Update 15:22 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_30b3f881e7f1`: [Update 16:25 CET] - Updated triage/sample.py for subsequent launches: append each signature page to a small journal and save atomic final checkpoints, instead of rewriting the full compressed list every 1,000 signatures. Resuming now also uses newer triage progress when audit checkpoint is incomplete. Offline tests passed; sampling behavior unchanged. Running processes wer...
  - source: `/workspace/decu-ownership/STATUS.md:L63#Update 16:25 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_5df0f4cdddd6`: [Update 17:02 CET] - RTYizu6b (#60, not proven) listing stopped at the 30-day cutoff: 956,624 signatures, 4,848 successful. Sampled 300 successful txs spread over 29.7 days: trade counter found 157 trades (82 buys, 74 sells), $14,802 volume in the sample. It trades, so it gets a full download. Signature list copied to decu_ckpt_RTYizu6b_sigs.json.gz so it is not listed agai...
  - source: `/workspace/decu-ownership/STATUS.md:L66#Update 17:02 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_6ff7f8b440c4`: [Update 18:26 CET] - Jobs had stopped around 17:26. Restarted 17:57 from checkpoints. Switched RPC to HELIUS_API_KEY_3 and HELIUS_API_KEY_4 (rotate; public RPC last fallback). Enhanced batch works again. - RTYizu6b (#60) full download saved 18:06: ok=4775 kept, spam skipped 15. Full history: 1,266 buys / 1,282 sells, $247.6k traded in 30d, 465 trades in 7d, PnL +$26.1k. NOT...
  - source: `/workspace/decu-ownership/STATUS.md:L70#Update 18:26 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_8b676a5de64f`: [Update 19:43 CET] - Course correction: download_decu.py (pid 611551) and triage sample.py on Main (pid 619640) were stopped by the parent at 19:39. Files kept, including triage/4vw54BmA_sigs.json.gz.delta. - Main 4vw54BmA signature listing is PARTIAL. Kept journal has 7,894,000 signatures, oldest 2026-12-29 06:08 CET. Not a full 30-day history. Main is the group's own wall...
  - source: `/workspace/decu-ownership/STATUS.md:L77#Update 19:43 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_9477f478a998`: [Update 19:50 CET] - 6fQaVhYZ triage finished: listed 962,620 to the 30-day cutoff, 25,021 successful. 300 samples over 29.6 days: 0 trades, $0. Deferred. D6btfNt3 already deferred (3 trades, $54). - Downloader not restarted for full downloads of deferred wallets. - Stats and names rerun 19:47, backup backups/tracker-before-stats-20261230-194731.db. decu Trading Wallets 0....
  - source: `/workspace/decu-ownership/STATUS.md:L87#Update 19:50 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`
- **[proven]** `f_9c42445438c6`: [FINAL 2026-12-30 19:50 CET] - This log is finished. The final write-up is /workspace/wallet-network-tracker/decu-ownership-report.md. - decu Trading Wallets under the existing rules: 0. - Main wallet 4vw54BmA history is PARTIAL, back to 2026-12-29 06:08 CET. Main is not a side-wallet candidate. - If relayed volume counted: #16 and #35 would pass; #26 would not, because it has 0 trad...
  - source: `/workspace/decu-ownership/STATUS.md:L95#FINAL 2026-12-30 19:50 CET`
  - valid_from: `2026-12-30 19:50 CET`
  - saved_at: `2026-12-30 19:50 CET`

## Conclusions

_None recorded yet._
