---
id: axiom-wallet-tracker-detection-spec
title: Connected-Wallet Detection Spec
category: decisions
status: proven
trust: reviewed
created_at: "2026-12-29 19:36 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [decisions, axiom-wallet-tracker]
meta_interim: false
meta_sha256: 7bb2c807580ef41d01f338c59160ed5eca74c497c457a8f4c2af98ff0097010f
meta_source_path: /workspace/wallet-network-tracker/DETECTION-SPEC.md
---

# Connected-Wallet Detection Spec

Plain-English summary extracted from `/workspace/wallet-network-tracker/DETECTION-SPEC.md` (20 sections).

**Related:** [[axiom-wallet-tracker]] · [[relay-detector]] · [[pumpfun-launch-system]]

## Facts from Sources

- **[proven]** `f_a0cbab816f94`: [Axiom Wallet Network Tracker — Connected-Wallet Detection Spec & Reference Library] **Status:** Design specification (research-first, pre-implementation — no app code changed yet) **Updated:** 2026-12-28 (Europe/Berlin, CET) **Methodology:** ECC research-first discipline — every API endpoint, credit cost, on-chain mechanic, and reference source below was verified against 2026 Helius docs, Solana token/runtime specs, and our existing v1 c...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L1#Axiom Wallet Network Tracker — Connected-Wallet Detection Spec & Reference Library`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_f5f41456b58e`: [0. Plain-English Goal] When a trader on Axiom uses side wallets, fresh burners, or profit vaults, we want to see **the whole person**, not just one address — **without** accidentally connecting them to random strangers who happen to use Binance, Jupiter, Pump.fun, or Axiom. Everything in this system follows two rules: 1. **Ignore shared public infrastructure first** (exchanges,...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L9#0. Plain-English Goal`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_7afb83382531`: [1. Reference Lists ("Who to Ignore vs Who to Tag")] A connected-wallet engine is only as clean as its exclusion & tagging list. We never invent or hardcode unverified addresses; every entry comes from a verified source below and carries a `source` tag (`builtin_verified`, `helius_identity`, `imported_registry`, or `auto_hub`).
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L19#1. Reference Lists ("Who to Ignore vs Who to Tag")`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_10d1dbf56d31`: [1.1 Categories & Verified Public Sources] | Category | Plain-English UI Tag | What It Covers | Action in Graph | Verified Sources | | --- | --- | --- | --- | --- | | `cex_hot` | Exchange (e.g., *Binance*, *OKX*) | Binance, Coinbase, OKX, Bybit, Kraken, KuCoin, Gate.io, MEXC, Bitget, HTX | **Do not link** wallets through it directly; **do** feed into Signal 7 (CEX Wash Timing) | Helius Wallet Iden...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L23#1.1 Categories & Verified Public Sources`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_beaaf20771a7`: [1.2 Two-Layer Lookup (Local Registry + Helius Identity API)] 1. **Layer 1 — Local Verified Registry (0 credits):** Checked first in memory/SQLite. Starts with v1's 33 verified addresses plus verified additions for Bitget, HTX, ChangeNOW/FixedFloat/SideShift, Meteora, Mayan, PumpSwap, and Axiom/Photon/BullX/Trojan fee wallets imported from the public registries above. 2. **Layer 2 — Helius Batch Identity API (paid p...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L35#1.2 Two-Layer Lookup (Local Registry + Helius Identity API)`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_65f560ecb393`: [1.3 Dynamic Hub-Wallet Guard (Catches Unknown Services Automatically)] Even the best label list misses brand-new hot wallets or rotated bot fee collectors. Our Dynamic Hub Guard watches **both directions** (v1 only watched outbound): - **Outbound Fan-Out Hub (`high_fanout_hub`):** Any non-excluded wallet that sends `>= 0.05 SOL` to **more than 15 distinct wallets** within a rolling **30-day window** (or **> 8 distinct wallet...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L40#1.3 Dynamic Hub-Wallet Guard (Catches Unknown Services Automatically)`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_8e23a4bfdf5f`: [2. The 7 Detection Methods (Exact Signals & Guardrails)] Each signal outputs a plain-English reason, a base confidence tier (`Proven`, `Strong`, or `Possible`), and up to 5 Solscan proof signatures.
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L51#2. The 7 Detection Methods (Exact Signals & Guardrails)`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_1bf22cc541c7`: [Signal 1 — Direct Transfer] - **Plain-English label:** *"Sent SOL / tokens straight to each other"* - **On-chain mechanic:** Native SOL transfer (`SystemProgram.transfer`) or SPL / Token-2022 transfer directly between Wallet A and Wallet B (one-way or round-trip). - **Helius field used:** Parsed Events `nativeTransfers` / `tokenTransfers` (or decoded `system.transfer` / `spl-token.t...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L55#Signal 1 — Direct Transfer`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_a85cbcec90bd`: [Signal 2 — Shared Gas Payer / Co-Signer *(New)*] - **Plain-English label:** *"Paid gas fees for each other"* - **On-chain mechanic:** On Solana, the first signer (`feePayer`) pays the transaction fee and can sign alongside another wallet's authority in the same transaction (e.g., funding/sweeping a burner, creating its token accounts, or executing a coordinated multi-signer transfer). Random strangers a...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L65#Signal 2 — Shared Gas Payer / Co-Signer *(New)*`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_9b45b3cab261`: [Signal 3 — Token-Account Cleanup / Rent Sweep *(New)*] - **Plain-English label:** *"Sent leftover account rent back to the same wallet"* - **On-chain mechanic:** Every Solana meme coin a wallet trades creates an Associated Token Account (ATA) that locks ~`0.002039 SOL` in rent. When Axiom traders clean up empty burners (manually or via tools like Sol Incinerator / Axiom's close-accounts button), the SPL Token...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L74#Signal 3 — Token-Account Cleanup / Rent Sweep *(New)*`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_a717ad522b03`: [Signal 4 — Private Funding Tree (1-Hop & 2–3-Hop Relay Chains) *(Upgraded)*] - **Plain-English label:** - 1-hop: *"Funded by the same private wallet"* - 2–3-hop: *"Funded through a short middleman chain"* - **On-chain mechanic:** - **1-hop (already in v1):** Private Wallet F sends `>= 0.05 SOL` to both Wallet A and Wallet B (especially as each wallet's **initial funding**). - **2–3-hop relay chain *(New)*:** `Main -> Relay 1 -> Bu...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L83#Signal 4 — Private Funding Tree (1-Hop & 2–3-Hop Relay Chains) *(Upgraded)*`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_c9b1ceed9dc3`: [Signal 5 — Shared Profit / Cash-Out Sink *(Already in v1, tightened)*] - **Plain-English label:** *"Sent profits to the same cash-out wallet"* - **On-chain mechanic:** Multiple trading wallets send SOL or USDC proceeds back to one private vault, hardware wallet, or personal CEX deposit address. - **Helius field used:** Parsed Events outbound `nativeTransfers` and USDC `tokenTransfers`. - **Thresholds:** Both Wallet A and Wal...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L105#Signal 5 — Shared Profit / Cash-Out Sink *(Already in v1, tightened)*`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_b4b90721b264`: [Signal 6 — Repeat Co-Trading on the Same Meme Coins *(Upgraded: Entry + Exit + Bet Size)*] - **Plain-English label:** *"Bought and sold the same meme coins seconds apart"* - **On-chain mechanic:** A trader running multiple Axiom wallets (or copy-executing across side wallets) doesn't just enter the same coin — they often **exit** within seconds of each other and use recognizable SOL bet sizes. - **Helius field used:** Parsed Events decoded swap...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L113#Signal 6 — Repeat Co-Trading on the Same Meme Coins *(Upgraded: Entry + Exit + Bet Size)*`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_c38a39a57e77`: [Signal 7 — CEX / Instant-Swapper / Bridge Wash Timing Correlation *(New)*] - **Plain-English label:** *"Cashed into an exchange, and a fresh wallet pulled out the same amount minutes later"* - **On-chain mechanic:** The #1 way Axiom traders try to break their on-chain trail is sending SOL from Main Wallet A to Binance / OKX / Bybit / ChangeNOW / FixedFloat / Mayan Bridge, then withdrawing almost the exact same SOL amount to a br...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L130#Signal 7 — CEX / Instant-Swapper / Bridge Wash Timing Correlation *(New)*`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_d67d027c43d4`: [3. Combined Confidence Scoring & Human-in-the-Loop Rules] Instead of treating every signal in isolation, we combine independent signals between the same pair of wallets `(A, B)`: | Resulting Tier | Plain-English Badge | Exact Rule | | --- | --- | --- | | **Proven** | Green — *"Confirmed link"* | User manually clicked **Confirm**, OR any `Proven` signal (Direct Transfer, Direct `closeAccount` Rent Sweep, Repeated...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L147#3. Combined Confidence Scoring & Human-in-the-Loop Rules`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_262d8f8aa6bf`: [Human-in-the-Loop Persistence] - **Confirm (`confirmed`):** Pins the wallet to the trader's network, upgrades badge to **Proven (User Confirmed)**, and allows one-click expansion from that wallet. - **Not This Trader (`dismissed`):** Hides the wallet and **permanently blocks re-linking** it to that trader group on future scans (stored in SQLite `nodes.user_override = 'dismissed'`). - *...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L157#Human-in-the-Loop Persistence`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_b3be751bc702`: [4. Helius Credit-Smart Query Strategy (2026 Verified)] Migrating from v1's legacy Enhanced Transactions to Helius's 2026 endpoints cuts per-scan credit burn by **~10x** while giving us deeper instruction decoding for `closeAccount` and `feePayer`. | Task | v1 Endpoint (Legacy) | v2 Endpoint (Recommended) | Credit Cost | Plan Support | | --- | --- | --- | --- | --- | | Wallet transaction history (transfers, sw...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L165#4. Helius Credit-Smart Query Strategy (2026 Verified)`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_137d86f7ae95`: [Caching & Pagination Guardrails] - **SQLite incremental checkpoints:** Never re-fetch already-stored signatures; top-of-history refresh stops as soon as it hits a known signature. - **Identity cache:** Cache `batch-identity` & `funded-by` results in SQLite for **30 days** (initial funding source never changes -> cache permanently!). - **Strict scan caps:** Default cap of `25` pages per w...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L177#Caching & Pagination Guardrails`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_0bf440876bf2`: [5. Upgrade Roadmap: What v1 Has vs What v2 Adds] | Area | Already Built in v1 (`/workspace/wallet-network-tracker/app`) | Adding in v2 (Next — after your approval) | | --- | --- | --- | | **Helius API** | Legacy `v0` Enhanced Transactions (100 credits/req) | Migrate to `v1` **Parsed Events** (10 credits/req, full instruction decoding) + `getTransactionsForAddress` (`asc`) + optional Paid-plan **Wallet I...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L185#5. Upgrade Roadmap: What v1 Has vs What v2 Adds`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_e888e64467a5`: [Fixed Wallet Naming & Role Rule (Dec 29, 2026)] Code: `app/src/discovery/walletNaming.ts`. - **Unique, stable numbering:** Every non-seed wallet in a trader group is assigned a persistent per-trader integer `wallet_seq` once and stored on `wallet_nodes.wallet_seq`. Sequences are never reused or renumbered between scans. Because `wallet_seq` is unique per trader across all roles, `<trader>'s <Role> #<wa...
  - source: `/workspace/wallet-network-tracker/DETECTION-SPEC.md:L196#Fixed Wallet Naming & Role Rule (Dec 29, 2026)`
  - valid_from: `2026-12-29 19:36 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

_None recorded yet._
