# Chat Handoff Prompt — Save Decisions & Lessons to the AI Brain

Copy and paste the prompt below into any chat where you worked on a project (for example PumpFun-Launch-System, Block-0-Desk, or Memescope-Bundle-Radar). Save the reply as a new `.md` file inside `inbox/`, then run `./bin/brain rebuild`.

---

```text
Write a short "Decisions & Lessons" handoff note for my local AI Brain based ONLY on what actually happened in this chat and the project files we worked on.

Follow these strict rules:
1. Plain English (ELI5) — no jargon or cryptic labels.
2. Never invent facts, numbers, or file paths. If something was incomplete or paused, mark it [partial].
3. Never include any API keys, tokens, .env contents, private keys, or HELIUS_API_KEY values.
4. Keep "Facts from Sources" separate from "Conclusions".
5. Every bullet MUST include:
   - status: [proven], [unproven], or [partial]
   - source: exact file path + line/section, or "chat:<date> <topic>"
   - valid_from and saved_at in Europe/Berlin time (YYYY-MM-DD HH:MM CET)
6. Use the exact Markdown format below so my brain CLI can index it into inbox/ as unchecked (trust: unreviewed):

---
id: inbox-<project-slug>-decisions-lessons
title: "Decisions & Lessons: <Project Name>"
category: inbox
status: partial
trust: unreviewed
created_at: "YYYY-MM-DD HH:MM CET"
updated_at: "YYYY-MM-DD HH:MM CET"
tags: [inbox, unreviewed, decisions, lessons, <project-slug>]
---

# Decisions & Lessons: <Project Name>

Short 2-sentence plain-English summary of what this project does and where it stands today.

**Related:** [[<project-slug>]] · [[axiom-wallet-tracker]]

## Facts from Sources

- **[proven]** `f_manual_01`: Key decision we made and why.
  - source: `desktop/<Project-Name>/<file-path>`
  - valid_from: `YYYY-MM-DD HH:MM CET`
  - saved_at: `YYYY-MM-DD HH:MM CET`

- **[partial]** `f_manual_02`: Open item or unfinished work still left to do.
  - source: `desktop/<Project-Name>/<file-path>`
  - valid_from: `YYYY-MM-DD HH:MM CET`
  - saved_at: `YYYY-MM-DD HH:MM CET`

## Conclusions

- **[unproven]** `f_manual_03`: Main lesson learned or rule to follow next time.
  - source: `chat:YYYY-MM-DD <project-slug>`
  - valid_from: `YYYY-MM-DD HH:MM CET`
  - saved_at: `YYYY-MM-DD HH:MM CET`
```
