---
id: brain-report
title: AI Brain Research Report
category: findings
status: proven
trust: reviewed
created_at: "2026-12-30 17:32 CET"
updated_at: "2026-12-30 17:46 CET"
tags: [findings, brain]
meta_interim: false
meta_sha256: f2112426eb979841bdeb69f7b2d6c226badbcbd751ebd8ceb84128a200372ffd
meta_source_path: /workspace/brain-research/REPORT.md
---

# AI Brain Research Report

Plain-English summary extracted from `/workspace/brain-research/REPORT.md` (13 sections).

**Related:** [[brain]] · [[axiom-wallet-tracker]]

## Facts from Sources

- **[proven]** `f_675b21aa0e32`: [1. The short answer] An AI brain usually keeps your information outside the AI itself, in readable notes, files and databases that stay saved between conversations. The assistant saves new notes as it works, links related people, wallets, coins and decisions together, and builds a search list so it can find things quickly. When you ask a question, it looks up only the most re...
  - source: `/workspace/brain-research/REPORT.md:L3#1. The short answer`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_cb45c5232cf1`: [2. The building blocks] - **Capture:** The assistant saves conversations, findings and decisions as it works, and picks up new or changed reports and files. [OpenAI](https://openai.com/index/chatgpt-memory-dreaming/), [Basic Memory](https://docs.basicmemory.com/reference/technical-information) - **Storage:** Keep the original evidence untouched, and keep a separate set of notes...
  - source: `/workspace/brain-research/REPORT.md:L7#2. The building blocks`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_2f6ba1f8c202`: [3. The best options for you] 1. **[Obsidian](https://obsidian.md/pricing), used with Andrej Karpathy's [linked-notes approach](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** — The assistant writes and maintains connected plain-text notes, and you read them on your Mac mini or see them as a map. Free and local; its optional sync service is paid. [Storage](https:/...
  - source: `/workspace/brain-research/REPORT.md:L15#3. The best options for you`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_d4d12ae6ebe1`: [4. Recommended design for you] - Put the main copy on the Linux box where your assistant works, and leave the wallet tracker's database and your existing reports where they are, reading from them without changing them. - At the end of each piece of work, have the assistant add short notes to one linked folder: one page per trader, wallet or coin, plus pages for decisions and findings....
  - source: `/workspace/brain-research/REPORT.md:L22#4. Recommended design for you`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_979a5bb61653`: [The main approaches] Product details below come from each project's own documentation unless stated otherwise. Trade-offs marked "my view" are my assessment.
  - source: `/workspace/brain-research/REPORT.md:L48#The main approaches`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_0ffe68e0d839`: [Plain files plus a search list] - **Markdown and Obsidian:** Markdown is plain text with simple formatting. Obsidian saves notes as local files that other apps can open. **Good:** you can read and edit everything yourself. **Bad:** folders of files do not by themselves check whether facts conflict; Karpathy suggests periodically asking the AI to look for contradictions, stale claims and...
  - source: `/workspace/brain-research/REPORT.md:L52#Plain files plus a search list`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_adc1fd7435fb`: [Search by meaning] This approach turns text into lists of numbers that represent its meaning. When answering, the assistant fetches the closest-matching passages and uses them. **Good:** finds relevant notes even when you use different words. **Bad:** it can miss exact identifiers, such as a specific code, which is why Anthropic combines it with ordinary word search. For yo...
  - source: `/workspace/brain-research/REPORT.md:L58#Search by meaning`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_4a986e7aa3b3`: [Maps of connected facts] These store things (a trader, a wallet, a coin) and the links between them ("sent coins to"). They are good at answering questions like "which wallets are connected to this trader?" - **[Graphiti and Zep](https://github.com/getzep/graphiti):** Graphiti is free, open-source software. Each fact has a time range and points back to the original data. It searc...
  - source: `/workspace/brain-research/REPORT.md:L66#Maps of connected facts`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_a3c4ad763d6a`: [Ready-made memory toolkits for assistants] - **[Mem0](https://github.com/mem0ai/mem0):** Pulls useful memories out of conversations for users, sessions and assistants. It can run on your own computer or as a hosted service. In its April 2026 version, new memories are only added and never overwrite old ones. Mem0 says its published test scores come from its hosted service. - **[Letta, formerly MemG...
  - source: `/workspace/brain-research/REPORT.md:L75#Ready-made memory toolkits for assistants`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_ef4fc75e7a54`: [How good systems keep information honest] - **Automatic capture:** OpenAI's ChatGPT runs a background process that gathers memories from conversations, and Basic Memory watches files for changes. [OpenAI](https://openai.com/index/chatgpt-memory-dreaming/), [Basic Memory](https://docs.basicmemory.com/reference/technical-information) - **Duplicates:** Zep looks for existing things with similar name...
  - source: `/workspace/brain-research/REPORT.md:L82#How good systems keep information honest`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_3a0e5b5a442b`: [How the big labs do it] 1. **Anthropic keeps the assistant's working memory small.** Claude Code loads a short CLAUDE.md file at the start and opens other files only when needed. For long work, Anthropic summarizes old conversation content and has the assistant write notes that persist outside the conversation. Claude Code also separates instructions you write from notes Claude...
  - source: `/workspace/brain-research/REPORT.md:L91#How the big labs do it`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_b8bb717af709`: [ECC's take] ECC (Everything Claude Code) is a free, open-source collection of skills and tools for coding assistants, released under the MIT license. It has all four kinds of features you asked about. [Repository](https://github.com/affaan-m/ECC), [license](https://github.com/affaan-m/ECC/blob/main/LICENSE) - **Memory Vault:** A shared local folder of plain-text note...
  - source: `/workspace/brain-research/REPORT.md:L102#ECC's take`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`
- **[proven]** `f_7d1eb327e84e`: [Sources] - https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f — Andrej Karpathy's pattern for an AI-maintained collection of linked notes. - https://agents.md/ — Standard instruction file for AI assistants. - https://obsidian.md/pricing — Obsidian pricing. - https://obsidian.md/help/data-storage — How Obsidian stores notes. - https://github.com/basi...
  - source: `/workspace/brain-research/REPORT.md:L115#Sources`
  - valid_from: `2026-12-30 17:32 CET`
  - saved_at: `2026-12-30 17:46 CET`

## Conclusions

_None recorded yet._
