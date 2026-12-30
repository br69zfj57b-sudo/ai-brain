---
id: memescope-bundle-radar
title: "Project: Memescope-Bundle-Radar"
category: projects
status: proven
trust: reviewed
created_at: "2026-12-30 20:51 CET"
updated_at: "2026-12-30 20:51 CET"
tags: [project, desktop, memescope-bundle-radar]
meta_sha256: 4d4806b763708b1ad1869b7ae1ccd46c601ee61ad90d4d2699d274de7327c208
meta_source_prefix: desktop/Memescope-Bundle-Radar
---

# Project: Memescope-Bundle-Radar

Mac Desktop project `Memescope-Bundle-Radar` ingested read-only from `desktop/Memescope-Bundle-Radar/` (13 docs, 87 code files across 5 module folders).

**Related:** [[block-0-desk]] · [[pumpfun-launch-system]] · [[axiom-wallet-tracker]]

## Facts from Sources

- **[proven]** `f_54cfbe22cd92`: Package 'memescope-bundle-radar' (app/package.json): Read-only Solana memecoin bundle analysis for Axiom, with a Bubblemaps-style holder map. scripts=backtest, build, context-mode, demo, dev, lint, test, test:unit; key deps=d3-force, d3-zoom, react, react-dom.
  - source: `desktop/Memescope-Bundle-Radar/app/package.json`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_93319f07b810`: app/README.md — [Memescope Bundle Radar] Read-only Solana memecoin analysis for Axiom. The Chrome side panel sits beside Axiom, reads the open coin, and asks a local backend for the answer. The Helius key stays in the backend environment. This project never trades, signs, or touches a wallet.
  - source: `desktop/Memescope-Bundle-Radar/app/README.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_2e17cba15e73`: app/README.md — [What it shows] The bubble map is the main view. Around it, the tool answers: 1. Who is moving the price: unrelated buyers, a linked group, or snipers. 2. Whether a bundle is in the coin, with confidence and supply share. 3. Who funded or controls that group, and how the wallets link. 4. What the group is doing now: buying more, holding, moving coins, selling slowly, or...
  - source: `desktop/Memescope-Bundle-Radar/app/README.md:L5`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_c904ea2a646a`: app/README.md — [Run locally] npm install npm test npm run build npm run dev The app runs on Node 22 or later. The local Context Mode plugin used by coding agents needs Node 24.15 or later. See `docs/CONTEXT-MODE.md` and `AGENTS.md`. Then open `http://127.0.0.1:8787/?view=desktop`. For live coins, copy `.env.example` to `.env` in the project root and set `HELIUS_API_KEY`. `HELIUS_API_...
  - source: `desktop/Memescope-Bundle-Radar/app/README.md:L16`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_968803e81337`: app/AGENTS.md — [Agent instructions] Every coding agent working in this repository uses the local Context Mode plugin, together with ECC and pstack.
  - source: `desktop/Memescope-Bundle-Radar/app/AGENTS.md:L1`
  - valid_from: `2026-12-28 14:34 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_1475edfc2c77`: app/AGENTS.md — [Context Mode] - Use the project dependency `context-mode` (the free local plugin from https://github.com/mksglu/context-mode). Do not install or sign in to the hosted Context Mode Gateway. - Context Mode needs Node 24.15.0 or later. The app itself still runs on Node 22 or later. - Start the local server from the project root with `npx context-mode server --agent claude...
  - source: `desktop/Memescope-Bundle-Radar/app/AGENTS.md:L5`
  - valid_from: `2026-12-28 14:34 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_edf8840adeef`: app/AGENTS.md — [ECC and pstack] Follow the ECC and pstack practices already used on this project: write a failing test for a bug, fix the root cause, and prove the result with the test suite and a build.
  - source: `desktop/Memescope-Bundle-Radar/app/AGENTS.md:L15`
  - valid_from: `2026-12-28 14:34 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_089a5c207fee`: Memescope-Bundle-Radar-Roadmap.md — [Memescope Bundle Radar — ECC Roadmap] Planning document. No code has been built. Nothing in this roadmap trades, signs, or touches a wallet. - Written: Sunday, 27 December 2026, Europe/Berlin (CET, UTC+1). - Updated: Sunday, 27 December 2026, 18:50 Europe/Berlin. The user's decision to make a live interactive bubble map the primary output overrides conflicting text-first presentation in the o...
  - source: `desktop/Memescope-Bundle-Radar/Memescope-Bundle-Radar-Roadmap.md:L1`
  - valid_from: `2026-12-27 21:00 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_59f3b6f3db92`: Memescope-Bundle-Radar-Roadmap.md — [1. Goal] This project is strictly for trading analysis. It is not for launching coins, and it is not Pump.fun developer work. **User decision.** When the user looks at Memescope and clicks a coin, the product should instantly show a live, interactive bubble map. The map itself must make it visible whether there is a bundle, who is bundling, and whether the bundle...
  - source: `desktop/Memescope-Bundle-Radar/Memescope-Bundle-Radar-Roadmap.md:L19`
  - valid_from: `2026-12-27 21:00 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_fef2c6f3451a`: Memescope-Bundle-Radar-Roadmap.md — [2. Standing rules] These rules apply to every phase. - **Plain English on screen.** Any text that remains must replace crypto jargon and cryptic labels with everyday words. Keep it secondary and optional. Do not show parallel written tables in the product unless the user asks. This roadmap is a planning document, so it uses tables where they help. - **Visual first, desktop...
  - source: `desktop/Memescope-Bundle-Radar/Memescope-Bundle-Radar-Roadmap.md:L36`
  - valid_from: `2026-12-27 21:00 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_500cb5d4f218`: Tech-Implementation-Plan.md — [Tech Implementation Plan] Written Sunday, 27 December 2026, Europe/Berlin. Planning only: no app code was changed, nothing was installed, and no existing file was overwritten. Nothing gets built until you approve this plan. Based on the installed version v9 at `/workspace/memescope-live-test-v9`, the earlier draft `Memescope-Live-Launch-Plan.md`, the four teammate contributions in...
  - source: `desktop/Memescope-Bundle-Radar/Tech-Implementation-Plan.md:L1`
  - valid_from: `2026-12-27 22:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_6dc963a47b57`: Tech-Implementation-Plan.md — [Short summary] Tech already finds launch bundles well, follows the coin you open on Axiom, and draws a good bubble map in a Chrome side panel next to Axiom. What it cannot do yet is keep watching. It checks a coin once, when the Axiom address changes, and can reuse a saved answer for up to 10 minutes. It shows one bundle verdict in text, not each bundle in its own secti...
  - source: `desktop/Memescope-Bundle-Radar/Tech-Implementation-Plan.md:L7`
  - valid_from: `2026-12-27 22:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_f2f8f1069235`: Tech-Implementation-Plan.md — [Proposed panel layout] ┌──────────── Axiom (chart + trading) ────────────┬──────── Tech panel ────────┐ │ │ COIN · 14s old · ● LIVE │ │ │ │ │ │ BUNDLED 38% │ │ │ 3 bundles · 41% at launch │ │ │ │ │ │ ┌─ ■ Bundle 1 ────────────┐ │ │ │ │ 22% held · 6 wallets │ │ │ │ │ ▼▼ SELLING −4.1% 3s │ │ │ │ └─────────────────────────┘ │ │ │ ┌─ ■ Bundle 2 ────────────┐ │ │ │ │ 11% held · 4 wa...
  - source: `desktop/Memescope-Bundle-Radar/Tech-Implementation-Plan.md:L19`
  - valid_from: `2026-12-27 22:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_61b2112f4b30`: app/docs/DECISIONS.md — [Recorded decisions] Updated Sunday, 27 December 2026, Europe/Berlin.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/DECISIONS.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_767ca904cfd2`: app/docs/DECISIONS.md — [Kickoff answers] 1. **Platform.** The user works on Axiom (`axiom.trade`), especially the Memescope / Pulse coin view. Axiom is the primary trading platform for this product. 2. **Interface.** The primary interface is a Chrome browser side panel next to Axiom. The same UI can also open in a larger desktop tab. A separate companion window is no longer the provisional defau...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/DECISIONS.md:L5`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_3bb4cea5399a`: app/docs/DECISIONS.md — [Still true] - Desktop only. - Read-only. The extension only reads Axiom pages. It never clicks trades or touches wallets. - Blockchain data comes from read-only Helius, or from labeled fixtures. The product does not use private Axiom APIs or Axiom login sessions. - Helius keys stay in the backend. The backend loads `.env` from the project root, and existing process e...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/DECISIONS.md:L11`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_e952e0e8aa90`: app/docs/MODULES.md — [Module owners] Four assistant teammates maintain these modules. They do not need to run inside the app. | Teammate | Owns | Folders | | --- | --- | --- | | Data Collection | Read-only Helius access, retries, completeness, transaction normalization, Axiom link and pair resolution | `src/data-collection`, `src/trigger` | | Bundle Detection | Clustering, exclusions, price-...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/MODULES.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_76c7a8535dca`: app/docs/Memescope-Bundle-Radar-Roadmap.md — [Memescope Bundle Radar — ECC Roadmap] Planning document. No code has been built. Nothing in this roadmap trades, signs, or touches a wallet. - Written: Sunday, 27 December 2026, Europe/Berlin (CET, UTC+1). - Updated: Sunday, 27 December 2026, 18:50 Europe/Berlin. The user's decision to make a live interactive bubble map the primary output overrides conflicting text-first presentation in the o...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/Memescope-Bundle-Radar-Roadmap.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_639448b28288`: app/docs/Memescope-Bundle-Radar-Roadmap.md — [1. Goal] This project is strictly for trading analysis. It is not for launching coins, and it is not Pump.fun developer work. **User decision.** When the user looks at Memescope and clicks a coin, the product should instantly show a live, interactive bubble map. The map itself must make it visible whether there is a bundle, who is bundling, and whether the bundle...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/Memescope-Bundle-Radar-Roadmap.md:L19`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_e78e894a504a`: app/docs/Memescope-Bundle-Radar-Roadmap.md — [2. Standing rules] These rules apply to every phase. - **Plain English on screen.** Any text that remains must replace crypto jargon and cryptic labels with everyday words. Keep it secondary and optional. Do not show parallel written tables in the product unless the user asks. This roadmap is a planning document, so it uses tables where they help. - **Visual first, desktop...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/Memescope-Bundle-Radar-Roadmap.md:L36`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_5c12348ef531`: app/docs/bubblemaps_v2_spec.md — [Block 0 Desk — Bubble Map page: visual & animation engine spec] Target: recreate the holder-map visualization shown in \`pump-research/bubblemaps_v2_reference.webp\` (1920×1200 screenshot, SKYNET/solana) inside **Block 0 Desk**, under the existing **Bubble Map** tab. Branding rule: use **Block 0 Desk** name, logo and colors only. Do **not** copy the third-party name, logo, watermark, promoted-token ticker, swap widget...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/bubblemaps_v2_spec.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_7261946a0f4c`: app/docs/bubblemaps_v2_spec.md — [0. Stack] - React + TypeScript. Canvas 2D for the galaxy (the reference renders on a 2D canvas via the \`force-graph\` library, which sits on \`d3-force\`). **[src]** - Physics: \`d3-force\` (\`forceLink\`, \`forceManyBody\`, \`forceX\`, \`forceY\`) or \`react-force-graph-2d\`. Either is fine as long as the parameters in §3 match. - Chart: lightweight canvas candle...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/bubblemaps_v2_spec.md:L16`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_f3089f11b615`: app/docs/bubblemaps_v2_spec.md — [1.1 Reference geometry (1920×1200 screenshot) [px]] | Element | Measured | | Third-party navbar | y 87–138 (52 px tall) [src navbarHeight 52] | | Map canvas top | y ≈ 139 | | Right Address List card | x 1556–1907 → **350 px** wide [src addressListMaxifiedWidth 350]; y 151–1146 | | Floating margin around cards | **12 px** [src floatingWindowMargin 12] | | Bottom chart card | x 12–1545; y 957–1156 → **~190–1...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/bubblemaps_v2_spec.md:L44`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_73ebbc20de91`: app/docs/AXIOM.md — [How Axiom names the open coin] Checked on 27 December 2026.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/AXIOM.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_59f94974ece9`: app/docs/AXIOM.md — [What the user opens] Axiom Pulse (`https://axiom.trade/pulse`) is the launch feed. Opening a coin goes to a token page. Public examples and third-party tools use: - `https://axiom.trade/meme/{address}?chain=sol` - `https://axiom.trade/t/{mint}` Axiom docs say search accepts a ticker or a contract address. They do not say the path address is always the mint.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/AXIOM.md:L5`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_f9ce138fd38a`: app/docs/AXIOM.md — [Pair versus mint] A documented Axiom URL was checked on chain: - URL address: `FJ1Gf7yYZQnpjAd2Go6Rws14WmStjZyo8XgxmLPHHaEU` - Account owner: PumpSwap AMM `pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA` - This is a trading pair, not a token mint. - The pool holds WSOL and mint `t9bnCGiZVUYsRKvx4d5dPcoDCSyuBM9C33ZNGNULARP`. So an Axiom coin link can name the pair. The radar r...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/AXIOM.md:L14`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_06a2dce5aa19`: app/docs/BUBBLEMAPS-VERIFICATION.md — [Bubblemaps verification] Target: Bubblemaps v2 at bubblemaps.io.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/BUBBLEMAPS-VERIFICATION.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_a7e03d6841a9`: app/docs/BUBBLEMAPS-VERIFICATION.md — [What was checked] - Saved reference screenshot of the SKYNET holder map. - Saved close-up of the glass bubbles. - Public Bubblemaps page text for the same mint, fetched 27 December 2026. The live canvas itself was not available as a scriptable page in this environment. - The saved design spec. Some of its motion notes are marked as design choices, not measured Bubblemaps v...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/BUBBLEMAPS-VERIFICATION.md:L5`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_1304ec1a3ebb`: app/docs/BUBBLEMAPS-VERIFICATION.md — [What this build copies from those references] - Dark radial background, no grid. - Glass-sphere bubbles with an offset radial gradient and colored rims. - Cluster colors from the saved spec. - Address List on the right, chart at the bottom, token card at the top left. - Dashed shared-funder bubbles. - Zoom, pan, drag, hover dimming, and selection outline.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/BUBBLEMAPS-VERIFICATION.md:L12`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_4dae3af0abc2`: app/docs/CONTEXT-MODE.md — [Context Mode] This repository uses the free local Context Mode plugin, package `context-mode`, from https://github.com/mksglu/context-mode. It is a project development dependency. It is not the hosted Context Mode Gateway.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/CONTEXT-MODE.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_905b8bdcb852`: app/docs/CONTEXT-MODE.md — [Requirements] - Node 24.15.0 or later to run Context Mode. The plugin uses Node's built-in `node:sqlite`. - The Memescope app itself still runs on Node 22 or later.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/CONTEXT-MODE.md:L7`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_06db7306d1d8`: app/docs/CONTEXT-MODE.md — [Install] From the project root: npm install That installs `context-mode` with the other development dependencies. Cursor reads `.cursor/mcp.json` and starts `npx context-mode server --agent claude-code --workspace-folder` with the project root. Context Mode 2.2.25 does not list Cursor as a supported agent. The project uses the Claude Code server mode because that...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/CONTEXT-MODE.md:L12`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_c62004e3c27f`: app/docs/memescope-bundle-radar.md — [Memescope Bundle Radar — Fresh Start Handoff] Paste this entire document into your new chat to start fresh with full context.
  - source: `desktop/Memescope-Bundle-Radar/app/docs/memescope-bundle-radar.md:L1`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_29339e76c397`: app/docs/memescope-bundle-radar.md — [1. The Goal (Solana Memecoin Trading)] This project is strictly for trading (not launching or dev work). When I am looking at Memescope and click on a coin, I want to see — in an instant, ELI5 plain-English way: 1. What is driving the price right now? (Real organic buyers vs. coordinated cluster wallets vs. snipers/bots.) 2. Is a bundle inside the coin? (Clear yes/no, confidence level, and wha...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/memescope-bundle-radar.md:L5`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_8efc22b31209`: app/docs/memescope-bundle-radar.md — [2. Standing Rules & Working Style] - ELI5 plain English everywhere: Replace crypto jargon and cryptic labels with instant, everyday plain English. Keep replies short and insight-first; skip parallel written tables unless asked. - Visual-first, desktop-only: I like charts, bubble maps, and clear visual indicators. Skip mobile layouts and mobile screenshots to save usage unless I explicitly...
  - source: `desktop/Memescope-Bundle-Radar/app/docs/memescope-bundle-radar.md:L14`
  - valid_from: `2026-12-28 10:13 CET`
  - saved_at: `2026-12-30 20:51 CET`
- **[proven]** `f_ade22e016918`: Code modules in Memescope-Bundle-Radar: app/src (49 files), app/tests (27 files), app/scripts (5 files), app/extension (4 files), app (2 files).
  - source: `desktop/Memescope-Bundle-Radar/`
  - valid_from: `2026-12-30 20:51 CET`
  - saved_at: `2026-12-30 20:51 CET`

## Conclusions

_None recorded yet._

## Details

### Key Source Files

- `desktop/Memescope-Bundle-Radar/app/package.json`
- `desktop/Memescope-Bundle-Radar/app/README.md` (49 lines)
- `desktop/Memescope-Bundle-Radar/app/AGENTS.md` (21 lines)
- `desktop/Memescope-Bundle-Radar/Memescope-Bundle-Radar-Roadmap.md` (1135 lines)
- `desktop/Memescope-Bundle-Radar/Tech-Implementation-Plan.md` (217 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/DECISIONS.md` (21 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/MODULES.md` (12 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/Memescope-Bundle-Radar-Roadmap.md` (1139 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/bubblemaps_v2_spec.md` (494 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/AXIOM.md` (29 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/BUBBLEMAPS-VERIFICATION.md` (33 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/CONTEXT-MODE.md` (40 lines)
- `desktop/Memescope-Bundle-Radar/app/docs/memescope-bundle-radar.md` (32 lines)
