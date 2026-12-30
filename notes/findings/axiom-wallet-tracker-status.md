---
id: axiom-wallet-tracker-status
title: decu Ownership Work Status (INTERIM)
category: findings
status: partial
trust: reviewed
created_at: "2026-12-30 17:01 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [findings, axiom-wallet-tracker, interim]
meta_interim: true
meta_sha256: 5a8708d9a06a6708b8dbb151622455fb3ce2875fed6b7754a0a1f64791c1c5c3
meta_source_path: /workspace/decu-ownership/STATUS.md
---

# decu Ownership Work Status (INTERIM)

INTERIM / PARTIAL REPORT — Plain-English summary extracted from `/workspace/decu-ownership/STATUS.md` (11 sections).

**Related:** [[axiom-wallet-tracker]] · [[decu]] · [[cented]] · [[megga]]

## Facts from Sources

- **[partial]** `f_622376950ddd`: INTERIM: [decu ownership work status] Updated: 2026-12-30 10:40 CET - [x] Step 0 backup: backups/tracker-before-decu-20261230-103423.db - [ ] Step 1 root cause + ownership check code for every group, with test - [ ] Step 2 decu ownership verdicts (raw fetch of 147 sample txs running: fetch_raw.py, raw/) - [ ] Step 3 decu downloads - [ ] Step 4 apply_stats_and_names + Fresh Burner fix - [ ] St...
  - source: `/workspace/decu-ownership/STATUS.md:L1#decu ownership work status`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_6f5dad5d902c`: INTERIM: [Update 10:48 CET] - [x] Step 1: app/src/discovery/ownershipCheck.ts + audit/ownership_check.mts (runner, dry-run default) + app/tests/ownershipCheck.test.ts (7 pass). Raw sample txs for all groups saved in rawall/ (935). - [x] Step 2: decu applied (backup backups/tracker-before-decu-ownership-apply-20261230-104714.db). decu after: 14 proven, 47 not_proven, 0 not_checked. A...
  - source: `/workspace/decu-ownership/STATUS.md:L18#Update 10:48 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_4959d442e114`: INTERIM: [Update 11:02 CET] - [x] Fresh Burner fix: walletNaming.ts historyKnown flag + apply_stats_and_names.mts uses prior role when no history. Tests 92/92 pass. apply NOT yet run. - [ ] Step 3 decu downloads running: download_decu.py (setsid), list decu_download_list.txt (12 wallets incl main), state download_state.json. First wallet 4cTuSjRo is huge (22,525 ok txs), ~1400 parse...
  - source: `/workspace/decu-ownership/STATUS.md:L23#Update 11:02 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_78621c9e2d1c`: INTERIM: [Update 11:42 CET] - Decu download order now: 7ks326H4, D6btfNt3, E1icorNR, FpwQQhQQ, D89hHJT5, DAbjWBKN, DPqsobys, RTYizu6b, 4vw54BmA (Main), 4cTuSjRo, 6fQaVhYZ (flooded, last). 4hQZHDGa done. - 6fQaVhYZ is spam-flooded (~425k sigs, ~98% failed). download_decu.py now, for wallets with >=20k sigs in 30d, keeps only txs the wallet signed or that change its SOL/token balance;...
  - source: `/workspace/decu-ownership/STATUS.md:L30#Update 11:42 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_5335bfd51ab9`: INTERIM: [Update 13:18 CET] - 7ks326H4 done (saved ok=11080). D6btfNt3 (Co-Trader #44) is huge (~129k ok in one day) -> moved later. E1icorNR (#49) also large -> moved later. - Order now: D89hHJT5 (#45 proven), DAbjWBKN (#46), DPqsobys (#48 proven), RTYizu6b (#60), FpwQQhQQ (#54 proven), E1icorNR, Main, 4cTuSjRo, D6btfNt3, 6fQaVhYZ. - D89hHJT5 listed: 184,870 ok in 30d; fetching sin...
  - source: `/workspace/decu-ownership/STATUS.md:L35#Update 13:18 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_8f7a98e15d1d`: INTERIM: [Update 13:25 CET] - Jobs alive after interruption (download_decu pid 143369, pipeline pid 5439). Not restarted except to reorder. - Order now: D89hHJT5 (#45 proven), DPqsobys (#48 proven), FpwQQhQQ (#54 proven), then DAbjWBKN, RTYizu6b, E1icorNR, Main, 4cTuSjRo, D6btfNt3, 6fQaVhYZ. Restarted download at 13:21, resumed #45 at 1399. - #45 sample of 1399 parsed txs: 1342 paid...
  - source: `/workspace/decu-ownership/STATUS.md:L42#Update 13:25 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_f66427a21420`: INTERIM: [Update 13:50 CET] - Checked raw: 14 sampled #45 txs are plain SOL or USDC transfers (only system/spl-token programs), plus token sends like CARDSc with only the fee in SOL. Trade counter on 5,998 downloaded #45 txs: 0 buys, 0 sells. The earlier STATUS note calling them swaps was wrong: audit/rpc_convert.py stamped every successful raw-RPC tx as type SWAP. - Root fix: rpc_c...
  - source: `/workspace/decu-ownership/STATUS.md:L49#Update 13:50 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_f3287112d57e`: INTERIM: [Update 15:01 CET] - All jobs alive after interruption: download_decu.py (pid 229354, on FpwQQhQQ ~9,700/182,445), pipeline.py --p3-only (pid 5439), triage/run_all.sh (RTYizu6b listing ~378k). - Triage FpwQQhQQ (#54, proven for decu and megga): 300 successful txs spread over 30.0 days, all labeled TRANSFER, trade counter found 0 trades, $0 volume. Defer to end of queue; che...
  - source: `/workspace/decu-ownership/STATUS.md:L55#Update 15:01 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_10a106221642`: INTERIM: [Update 15:22 CET] - Separate background pipeline (audit/pipeline.py --p3-only) was still fully downloading DPqsobys (#48), contrary to its deferred priority in the decu downloader. Moved D89hHJT5 (#45) and DPqsobys (#48) to the end of audit/p3_remaining.txt and restarted as pid 388833. Preserved #48 checkpoint (22600 transactions). Previous queue: /workspace/wallet-network...
  - source: `/workspace/decu-ownership/STATUS.md:L60#Update 15:22 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_7e621f9a6911`: INTERIM: [Update 16:25 CET] - Updated triage/sample.py for subsequent launches: append each signature page to a small journal and save atomic final checkpoints, instead of rewriting the full compressed list every 1,000 signatures. Resuming now also uses newer triage progress when audit checkpoint is incomplete. Offline tests passed; sampling behavior unchanged. Running processes wer...
  - source: `/workspace/decu-ownership/STATUS.md:L63#Update 16:25 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[partial]** `f_2c9bf8bcc856`: INTERIM: [Update 17:02 CET] - RTYizu6b (#60, not proven) listing stopped at the 30-day cutoff: 956,624 signatures, 4,848 successful. Sampled 300 successful txs spread over 29.7 days: trade counter found 157 trades (82 buys, 74 sells), $14,802 volume in the sample. It trades, so it gets a full download. Signature list copied to decu_ckpt_RTYizu6b_sigs.json.gz so it is not listed agai...
  - source: `/workspace/decu-ownership/STATUS.md:L66#Update 17:02 CET`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

- **[partial]** `f_d5b4e3ed065e`: This report (decu Ownership Work Status (INTERIM)) is INTERIM / paused and must not be treated as final numbers.
  - source: `/workspace/decu-ownership/STATUS.md:L1`
  - valid_from: `2026-12-30 17:01 CET`
  - saved_at: `2026-12-30 17:46 CET`
