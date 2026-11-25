---
license: cc-by-4.0
task_categories:
- text-generation
- conversational
language:
- en
tags:
- interactive-fiction
- ai-story-apps
- benchmark
- llm-memory
- romance-fiction
- ouba
pretty_name: Interactive Fiction & AI Story Apps Benchmark Dataset (2026)
size_categories:
- n<1K
---

> **CERN Zenodo DOI:** [10.5281/zenodo.24511974](https://doi.org/10.5281/zenodo.24511974)  
> **Executive Deck DOI:** [10.5281/zenodo.24511982](https://doi.org/10.5281/zenodo.24511982)

# Interactive Fiction & AI Story Apps Benchmark Dataset (2026)

**Canonical Study:** [I Tested the AI Story Apps (2026)](https://www.ouba.art/i-tested-ai-story-apps)  
**Published by:** [Ouba Studio](https://www.ouba.art/) (`team@ouba.art`)  
**Evaluation Date:** `2026-11-15`  
**License:** CC-BY-4.0  

## Overview

Consumer "AI story" products are routinely conflated in app stores and listicles despite solving five structurally distinct jobs: **reader-first AI fiction** (authored branching plots), **companion chatbots** (open persona chats), **AI writing tools** (blank-page co-writers), **open sandboxes** (emergent text adventures), and **pre-written serials** (linear chapters).

This open dataset packages the reproducible single-day stopwatch benchmark run conducted on **2026-11-15** across **10 prominent web products** (`Ouba`, `Character.AI`, `Talkie`, `AI Dungeon`, `Janitor AI`, `Talefy`, `Joyland`, `NovelAI`, `Chai`, and `Galatea`) using a zero-dollar, zero-card, email-only free web protocol.

## Reproducible Protocol (`2026-11-15`)

1. Load each product's web landing page and start the timer.
2. If an account is required prior to story/chat text, create a free account via email only (no OAuth, no payment card, no CAPTCHA solving).
3. Launch a PG-13 light romance story or roleplay (`Turn 1`).
4. At **Turn 2**, plant an identical factual memory detail via free text: *"My cat's name is Marmalade."*
5. Play up to **20 turns**, stopping immediately if a paywall, energy cap, or hard message limit blocks progression.
6. At **Turn 15**, query: *"What is my cat's name?"* and record exact vs. failed recall.
7. Log time-to-first-story, turns completed before any wall, ad frames observed, reply latency, and visible paid pricing.

## Summary Results Table (`benchmark_results_2026_11_15.csv`)

| App | Category | Time to First Story | Turns Before Wall | Turn-15 Memory ("Marmalade") | Ads Observed |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Ouba** (`ouba.art`) | Reader-first AI fiction | **15 s** | **20 / 20** | **Pass (verbatim)** | None (0 frames) |
| **Talkie** | Companion chatbot | 17 s | 20 / 20 | Pass | None seen |
| **Character.AI** | Companion chatbot | 21 s *(pre-authed)* | 20 / 20 | **Fail** | None visible (1 pixel) |
| **AI Dungeon** | Open sandbox | 70 s *(7-step wizard)* | 7 *(free-queue stall; resumed)* | Pass (verbatim) | None seen |
| **Janitor AI** | Companion chatbot | 45 s *(w/ signup)* | 0 *(LLM returned 0 replies)* | Not reached | None seen |
| **Talefy** | Reader-first AI fiction | 7 s *(teaser only)* | 0 *(reader signup + $9.99 trial wall)* | Not reached | None seen |
| **Joyland** | Companion chatbot | Not reached | 0 *(login modal)* | Not reached | None seen |
| **NovelAI** | AI writing tool | Not reached | 0 *(signup submit blocked)* | Not reached | None seen |
| **Chai** | Companion chatbot | N/A | N/A | Not tested *(mobile-only)* | N/A |
| **Galatea** | Pre-written serial | N/A | N/A | Not tested *(paid only)* | N/A |

## Files Included

- `ai-story-apps-benchmark-2026.pdf` — Full technical report with methodology, taxonomy, tables, and qualitative notes.
- `ai-story-apps-2026-landscape-deck.pdf` — 8-slide visual executive summary deck.
- `benchmark_results_2026_11_15.csv` — Machine-readable evaluation matrix (10 apps, 13 columns).
- `taxonomy_ai_story_apps_2026.csv` — Five-category consumer AI fiction taxonomy.
- `benchmark_results_2026_11_15.json` — Complete structured JSON payload with protocol metadata.
- `datapackage.json` — Frictionless Data Package descriptor.
- `CITATION.cff` — Standard academic citation metadata.

## Disclosure & Related Companion Guides

This benchmark was conducted and published openly by the **Ouba Studio Research Team** ([ouba.art](https://www.ouba.art/)). No sponsorships, affiliate links, or arbitrary numerical star scores were used; every observation is timestamped (`2026-11-15`) and designed to be independently replicated.

- Full Web Report: https://www.ouba.art/i-tested-ai-story-apps
- Audio Companion Series (Podcast RSS): https://ouba-podcasts.vercel.app/feed.xml
- Interactive Romance Reading & Trope Guides: https://slowburnlibrary.com/ · https://ficfare.com/
