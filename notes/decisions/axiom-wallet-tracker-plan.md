---
id: axiom-wallet-tracker-plan
title: Wallet Tracker Architecture Plan
category: decisions
status: proven
trust: reviewed
created_at: "2026-12-28 16:50 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [decisions, axiom-wallet-tracker]
meta_interim: false
meta_sha256: dd7bef6e52874e09340f550f68087e97c6aacfad954d01cc87ddfd2ee9896aa0
meta_source_path: /workspace/wallet-network-tracker/PLAN.md
---

# Wallet Tracker Architecture Plan

Plain-English summary extracted from `/workspace/wallet-network-tracker/PLAN.md` (21 sections).

**Related:** [[axiom-wallet-tracker]] · [[memescope-bundle-radar]] · [[pumpfun-launch-system]]

## Facts from Sources

- **[proven]** `f_4b0effddfe7d`: [Axiom Wallet Network Tracker — Build-Ready Architecture & Implementation Plan] > **Status:** Plan only — zero application code written. Ready for operator review and Phase 0 green-light. > **Time zone:** Europe/Berlin (CET/CEST) · **Mode:** Strictly Read-Only · **UI Target:** Desktop-only (`>= 1280px`) ---
  - source: `/workspace/wallet-network-tracker/PLAN.md:L1#Axiom Wallet Network Tracker — Build-Ready Architecture & Implementation Plan`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_f1c4b16a236b`: [1. Product Vision (ELI5 Plain English)] When you spot a sharp meme coin trader on Axiom, watching just one wallet misses half the story — good traders split buys across side wallets, spin up fresh burners, fund them from a main stash, and sweep profits into a separate cash-out wallet. **Axiom Wallet Network Tracker** lets you paste any trader's wallet, give them a plain-English name, and automa...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L8#1. Product Vision (ELI5 Plain English)`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_0ae2a2bcb53c`: [2. Architecture Choice] Following the `architect`, `principle-foundational-thinking`, and `principle-boundary-discipline` skills, we compared two concrete shapes before committing.
  - source: `/workspace/wallet-network-tracker/PLAN.md:L14#2. Architecture Choice`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_bbe1bc3e22d4`: [Shape A (Chosen): Local Node/TS Backend + Built-in SQLite + React/Vite Desktop App (+ Optional Thin Side-Panel)] - **Single state owner:** One local Node.js (`>= 22`) TypeScript server owns SQLite (`node:sqlite`), dual-key Helius RPC calls (`$HELIUS_API_KEY` / `$HELIUS_API_KEY_2`), scan jobs, exclusion lists, and activity polling. - **Pure desktop UI:** React 19 + Vite 8 + `d3-force` + `d3-zoom` talks only to `http://127.0.0.1:<port>` over JSON + SSE. The browser ne...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L18#Shape A (Chosen): Local Node/TS Backend + Built-in SQLite + React/Vite Desktop App (+ Optional Thin Side-Panel)`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_994874e844d0`: [Shape B (Rejected): Chrome Extension-Only (MV3 Service Worker + IndexedDB)] - **Why rejected:** MV3 service workers suspend during multi-hop scans, IndexedDB splits state from CLI/backtest scripts, and storing Helius keys in extension storage violates the shell-env-only secret rule.
  - source: `/workspace/wallet-network-tracker/PLAN.md:L23#Shape B (Rejected): Chrome Extension-Only (MV3 Service Worker + IndexedDB)`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_00a8f46e0f90`: [Module Boundaries (Shape A)] src/ ├── domain/ # Pure types, branded primitives, link-evidence unions (zero I/O) ├── shared/ # base58 validation, secret redaction, Europe/Berlin time helpers ├── storage/ # SQLite schema + repositories (single writer for all persistent state) ├── helius/ # Boundary adapter: dual-key failover, token-bucket rate limiter, retry, raw->domain parser ├── dis...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L26#Module Boundaries (Shape A)`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_e2703bdbd5ad`: [3. Core Domain Model & Types] Designed per `principle-model-the-domain` and `principle-boundary-discipline`: external inputs are parsed into branded primitives at the boundary, and scan completeness is a discriminated union so a partial scan can **never** be displayed as complete. // Branded primitives — only constructed by boundary parsers export type WalletAddress = string & { reado...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L46#3. Core Domain Model & Types`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_d787f674d645`: [4.1 Helius API Usage & Dual-Key Failover] - **Endpoints:** Helius Enhanced Transactions API (`/v0/addresses/{address}/transactions`) for human-readable transfers and swaps, plus JSON-RPC (`getSignaturesForAddress`) when cursor pagination needs lightweight history checks. - **Secret isolation:** Reads `process.env.HELIUS_API_KEY` (Key 1, primary) and `process.env.HELIUS_API_KEY_2` (Key 2, backup)...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L191#4.1 Helius API Usage & Dual-Key Failover`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_efdd01384716`: [4.2 Four Plain-English Link Signals & False-Positive Guards] | # | Signal | Plain-English UI Label | Confidence Tier | Exact Rule & False-Positive Guard | | 1 | Direct SOL or SPL transfer | **"Sent money directly"** | **Proven** | Transfer `>= 0.05 SOL` (or non-dust SPL transfer) directly between two non-excluded wallets. Ignores dust (`< 0.001 SOL`) and program fee accounts. | | 2 | Shared funding wallet | **"Fund...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L203#4.2 Four Plain-English Link Signals & False-Positive Guards`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_636d8288f144`: [4.3 Multi-Hop Expansion & User Overrides] - **Default depth:** Automatic scan runs **1 hop** from every seed wallet in the group so results arrive fast and clean. - **2nd hop on demand:** Clicking **"Expand 1 more step"** on any confirmed/strong wallet runs hop 2 from that node (still bounded by the 15-recipient hub guard and 30-wallet group cap). - **Persistent user overrides:** Confirming a wal...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L212#4.3 Multi-Hop Expansion & User Overrides`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_45aa52e0722e`: [5. Desktop-Only UI & Visual Design] Built for desktop (`>= 1280px`), inspired by **Bubblemaps v2** (clean dark canvas, readable glowing nodes, crisp zoom/pan) and **Axiom** (instant token/wallet scanning), with **100% ELI5 plain English** and zero mobile breakpoints. 1. **Left Sidebar — Tracked Traders:** - "+ Track New Trader" bar (paste Solana wallet + type a plain-English name). - List o...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L219#5. Desktop-Only UI & Visual Design`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_6a13fc5f8d2c`: [6. Verifiable Phased Build Plan] Structured per `poteto-mode` (`playbooks/multi-phase-plan.md`), `principle-sequence-verifiable-units`, and `principle-prove-it-works`. Each phase is one self-contained PR/unit with unit, live, and performance verification boxes.
  - source: `/workspace/wallet-network-tracker/PLAN.md:L238#6. Verifiable Phased Build Plan`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_30018848f087`: [Landing Order & Dependency Graph] P0 (Scaffold, Domain Types, Cursor/Context-Mode) └──► P1 (SQLite Store + Dual-Key Helius Client + Exclusions) └──► P2 (Wallet Link Discovery & Hub Guard Engine) ├──► P3 (Network Trade Feed Poller + Local HTTP/SSE API) │ └──► P4 (Desktop UI + Bubblemaps-Style Map) [OPERATOR REVIEW-GATED] │ └──► P5 (Fixture Backtests + Live Smoke + Optional Axiom Side-Panel...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L242#Landing Order & Dependency Graph`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_e35bda52ed10`: [Phase P0 — Scaffold, Core Domain Types & Tooling Setup] - [ ] **Depends on:** None (trunk) - [ ] **Files to create:** `package.json`, `tsconfig.json`, `vitest.config.ts`, `AGENTS.md`, `.cursor/mcp.json`, `.gitignore`, `src/domain/types.ts`, `src/shared/base58.ts`, `src/shared/redact.ts`, `src/shared/time.ts`, `tests/domain.test.ts` - [ ] **One change built:** Project scaffold with strict TypeScript, Vitest, lo...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L258#Phase P0 — Scaffold, Core Domain Types & Tooling Setup`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_bec169473754`: [Phase P1 — SQLite Store & Dual-Key Helius Client] - [ ] **Depends on:** P0 - [ ] **Files to create:** `src/storage/schema.sql`, `src/storage/db.ts`, `src/storage/repositories.ts`, `src/helius/rateLimit.ts`, `src/helius/retry.ts`, `src/helius/client.ts`, `src/helius/exclusions.ts`, `tests/storage.test.ts`, `tests/helius.test.ts` - [ ] **One change built:** Persistent SQLite store (groups, nodes, edges, ex...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L267#Phase P1 — SQLite Store & Dual-Key Helius Client`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_177204af2ee6`: [Phase P2 — Wallet Link Discovery & Hub Exclusion Engine] - [ ] **Depends on:** P1 - [ ] **Files to create:** `src/discovery/signals.ts`, `src/discovery/hubGuard.ts`, `src/discovery/scanner.ts`, `src/discovery/fixtures/sample-cluster.json`, `tests/discovery.test.ts` - [ ] **One change built:** Pure signal detectors for all 4 link types (direct transfer, shared funder, shared cash-out, repeat co-buy), 15-wallet h...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L276#Phase P2 — Wallet Link Discovery & Hub Exclusion Engine`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_64fdae2835c7`: [Phase P3 — Network Trade Activity Feed & Local HTTP/SSE API] - [ ] **Depends on:** P2 - [ ] **Files to create:** `src/feed/parser.ts`, `src/feed/poller.ts`, `src/server/routes.ts`, `src/server/app.ts`, `tests/feed.test.ts`, `tests/server.test.ts` - [ ] **One change built:** Polled swap/trade parser for pump.fun & Solana DEXs across all active wallets in tracked groups, plus localhost HTTP API (`/api/groups`, `/api/...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L285#Phase P3 — Network Trade Activity Feed & Local HTTP/SSE API`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_b488bad38ae8`: [Phase P4 — Desktop UI & Bubblemaps-Style Network Map *(Operator Review-Gated)*] - [ ] **Depends on:** P3 - [ ] **Files to create:** `index.html`, `vite.config.ts`, `src/ui/main.tsx`, `src/ui/App.tsx`, `src/ui/Sidebar.tsx`, `src/ui/NetworkMap.tsx`, `src/ui/ActivityFeed.tsx`, `src/ui/EvidenceDrawer.tsx`, `src/ui/ScanStatusBar.tsx`, `src/ui/styles.css` - [ ] **One change built:** Complete desktop-only (`>= 1280px`) dark UI with `d3-forc...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L294#Phase P4 — Desktop UI & Bubblemaps-Style Network Map *(Operator Review-Gated)*`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_8f44b0f87734`: [Phase P5 — Fixture Backtests, Real Helius Smoke Check & Optional Axiom Side-Panel *(Review-Gated if Extension Included)*] - [ ] **Depends on:** P4 - [ ] **Files to create:** `scripts/backtest.ts`, `scripts/smoke-live.ts`, `tests/fixtures/*.json`, *(optional)* `extension/manifest.json`, `extension/sidepanel.html` - [ ] **One change built:** Deterministic backtest script checking precision/false-positive rate on saved wallet clusters (including CEX/hub traps), repeatable live...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L303#Phase P5 — Fixture Backtests, Real Helius Smoke Check & Optional Axiom Side-Panel *(Review-Gated if Extension Included)*`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_0b70e7456412`: [7. Safety, Secrets & Workflow Guardrails] - **Strictly read-only:** Zero private keys, zero wallet-adapter signing, zero transaction building or broadcasting code anywhere in the repo. - **Secrets in Shell/env only:** `HELIUS_API_KEY` and `HELIUS_API_KEY_2` are read only by `src/helius/client.ts` on the local server. Never print, log, commit, index, or pass to the browser or cloud prompts. - **Da...
  - source: `/workspace/wallet-network-tracker/PLAN.md:L314#7. Safety, Secrets & Workflow Guardrails`
  - valid_from: `2026-12-28 16:50 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

_None recorded yet._
