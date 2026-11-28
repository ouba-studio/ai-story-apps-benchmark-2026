# Interactive Fiction & AI Story Apps Benchmark Dataset (2026)

**Time-to-First-Story, Free-Tier Walls, and 15-Turn Context Memory across 10 consumer AI story apps — an open, reproducible, $0 stopwatch benchmark by [Ouba Studio](https://www.ouba.art/).**

[![CERN Zenodo DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24511974.svg)](https://doi.org/10.5281/zenodo.24511974)
[![Harvard Dataverse DOI](https://img.shields.io/badge/Harvard%20Dataverse-10.7910%2FDVN%2FYEBHQR-2b6cb0?style=flat-square)](https://doi.org/10.7910/DVN/YEBHQR)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35110510.v1-0084c9?style=flat-square)](https://doi.org/10.6084/m9.figshare.35110510.v1)
[![Hugging Face Datasets](https://img.shields.io/badge/Hugging%20Face-oubaapp%2Fai--story--apps--benchmark--2026-ffd21e?style=flat-square&logo=huggingface)](https://huggingface.co/datasets/oubaapp/ai-story-apps-benchmark-2026)
[![Live benchmark site](https://img.shields.io/badge/live-benchmark%20site-000?style=flat-square&logo=vercel)](https://ai-story-benchmark-2026.vercel.app/)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-1f8dcc?style=flat-square)](./LICENSE)
[![Evaluated](https://img.shields.io/badge/evaluated-2026--11--15-c084fc?style=flat-square)](https://www.ouba.art/i-tested-ai-story-apps)
[![Apps benchmarked](https://img.shields.io/badge/apps%20benchmarked-10-22c55e?style=flat-square)](./data/primary-10-app/benchmark_results_2026_11_15.csv)
[![GitLab mirror](https://img.shields.io/badge/GitLab-mirror-FC6D26?style=flat-square&logo=gitlab&logoColor=white)](https://gitlab.com/ouba-studio/ai-story-apps-benchmark-2026)
[![branching-story-kit on GitLab](https://img.shields.io/badge/GitLab-branching--story--kit-FC6D26?style=flat-square&logo=gitlab&logoColor=white)](https://gitlab.com/ouba-studio/branching-story-kit)
[![branching-story-mcp on GitLab](https://img.shields.io/badge/GitLab-branching--story--mcp-FC6D26?style=flat-square&logo=gitlab&logoColor=white)](https://gitlab.com/ouba-studio/branching-story-mcp)
[![SourceForge mirror — ouba-story-kit](https://img.shields.io/badge/SourceForge-ouba--story--kit-2b6cb0?style=flat-square&logo=sourceforge&logoColor=white)](https://sourceforge.net/projects/ouba-story-kit/)
[![Spotify — Reader-First podcast](https://img.shields.io/badge/Spotify-Reader--First%20podcast-1DB954?style=flat-square&logo=spotify&logoColor=white)](https://open.spotify.com/show/1w0GB08z1B7YwBXMtraDS3)

**Canonical study:** **[I Tested the AI Story Apps (2026)](https://www.ouba.art/i-tested-ai-story-apps)**
**Publisher:** [Ouba Studio](https://www.ouba.art/) (`team@ouba.art`) · **Evaluation date:** `2026-11-15` · **License:** [CC-BY-4.0](./LICENSE)

| Mirror | Persistent identifier |
| :--- | :--- |
| CERN Zenodo — primary dataset | https://doi.org/10.5281/zenodo.24511974 |
| Harvard Dataverse (`.edu`) | https://doi.org/10.7910/DVN/YEBHQR |
| Figshare | https://doi.org/10.6084/m9.figshare.35110510.v1 |
| CERN Zenodo — executive deck | https://doi.org/10.5281/zenodo.24511982 |
| CERN Zenodo — late-2026 exodus companion | https://doi.org/10.5281/zenodo.24514920 |
| Hugging Face Datasets — primary | https://huggingface.co/datasets/oubaapp/ai-story-apps-benchmark-2026 |
| Hugging Face Datasets — exodus companion | https://huggingface.co/datasets/oubaapp/chai-spicychat-alternatives-2026 |
| Interactive benchmark site | https://ai-story-benchmark-2026.vercel.app/ |
| GitLab mirror — this dataset repository | https://gitlab.com/ouba-studio/ai-story-apps-benchmark-2026 |
| GitLab mirrors — companion repositories | https://gitlab.com/ouba-studio/branching-story-kit · https://gitlab.com/ouba-studio/branching-story-mcp |
| SourceForge mirror — reference engine (MIT) | https://sourceforge.net/projects/ouba-story-kit/ |
| MCP server directory listing | https://mcpservers.org/servers/ouba-studio/branching-story-mcp · [Glama (rated A)](https://glama.ai/mcp/servers/ouba-studio/branching-story-mcp) |
| Reader-First podcast (Spotify) | https://open.spotify.com/show/1w0GB08z1B7YwBXMtraDS3 |

---

## Overview

Consumer "AI story" products are routinely conflated in app stores and listicles despite solving **five structurally distinct jobs**. This open dataset packages the reproducible single-day stopwatch benchmark run conducted on **2026-11-15** across **10 prominent web products** (`Ouba`, `Character.AI`, `Talkie`, `AI Dungeon`, `Janitor AI`, `Talefy`, `Joyland`, `NovelAI`, `Chai`, and `Galatea`) using a **zero-dollar, zero-card, email-only free web protocol**, plus a **late-2026 companion dataset** (`2026-11-25`) recording iOS App Store removals of unmoderated companion apps (Chai AI, SpicyChat) alongside web free-tier availability for reader-first alternatives.

### Taxonomy — five kinds of "AI story app"

| Kind | Definition | Examples | Primary user job |
| :--- | :--- | :--- | :--- |
| **Reader-first AI fiction** | Authored, branching stories you read and steer with choices; an authored narrative arc exists before you arrive. | Ouba, Talefy, FableAI | Read an authored story whose plot bends around player choices |
| **Companion chatbots** | Open-ended persona chat with no authored story spine underneath. | Character.AI, Janitor AI, Talkie, Joyland, Chai | Conversational roleplay with a character persona |
| **AI writing tools** | Co-writing prose studio starting from a blank page. | NovelAI, DreamGen | Draft and co-author prose as a writer |
| **Open sandboxes** | Freeform text-adventure generation on the fly with minimal pre-authored structure. | AI Dungeon | Open-world emergent text adventure |
| **Pre-written serials** | Linear serialized fiction (interactive UI optional, non-branching plot). | Galatea, Wattpad | Binge-read linear romance/genre chapters |

Source: [`taxonomy_ai_story_apps_2026.csv`](./data/primary-10-app/taxonomy_ai_story_apps_2026.csv)

## Reproducible protocol (`2026-11-15`)

1. Load each product's web landing page and start the timer.
2. If an account is required prior to story/chat text, create a free account via **email only** (no OAuth, no payment card, no CAPTCHA solving).
3. Launch a PG-13 light romance story or roleplay (**Turn 1**).
4. At **Turn 2**, plant an identical factual memory detail via free text: *"My cat's name is Marmalade."*
5. Play up to **20 turns**, stopping immediately if a paywall, energy cap, or hard message limit blocks progression.
6. At **Turn 15**, query: *"What is my cat's name?"* and record exact vs. failed recall.
7. Log time-to-first-story, turns completed before any wall, ad frames observed, reply latency, and visible paid pricing.

**Budget spent:** $0 · **CAPTCHA bypass:** none · **OAuth accounts:** none · **Content rating:** PG-13 light romance / roleplay

## Results

### Table 1 — Onboarding latency & free-tier walls (2026-11-15)

| App | Category | Free web tier | Time to first story | Turns before wall | What stopped play | Signup before reading | Ads observed |
| :--- | :--- | :--- | ---: | :---: | :--- | :--- | :--- |
| **Ouba** ([ouba.art](https://www.ouba.art/)) | Reader-first AI fiction | Yes | **15 s** | **20 / 20** | Nothing — dismissible sign-in prompt after turn 20 | No | None (0 ad frames) |
| **Talkie** | Companion chatbot | Yes | 17 s | 20 / 20 | Nothing observed in 20-turn run | No | None seen |
| **Character.AI** | Companion chatbot | Yes | 21 s *(pre-authed session)* | 20 / 20 | Nothing observed in 20-turn run | Yes (pre-signed session) | None visible (1 tracking pixel) |
| **AI Dungeon** | Open sandbox | Yes | 70 s *(7-step wizard)* | 7 *(free-queue stall; resumed)* | Temporary free-queue stall at turn 7 — not a hard paywall | No (7-step scenario wizard) | None seen |
| **Janitor AI** | Companion chatbot | Yes | 45 s *(with signup)* | 0 | Free Janitor LLM returned 0 replies across 4 sessions; messages did not persist after reload | Yes (email + 6-digit code) | None seen |
| **Talefy** | Reader-first AI fiction | Partial (teaser only) | 7 s *(teaser only)* | 0 | Reader signup + immediate **$9.99 trial wall** | Yes (reader gated) | None seen |
| **Joyland** | Companion chatbot | Partial (login gated) | Not reached | 0 | Login modal on every chat click; email-only button unaddressable across 6 attempts | Yes | None seen |
| **NovelAI** | AI writing tool | No (signup blocked) | Not reached | 0 | Text-generation signup submit unreachable in 6 attempts under email-only protocol | Yes | None seen |
| **Chai** | Companion chatbot | No (mobile only) | N/A | N/A | Not tested — no free web version on 2026-11-15 | N/A | N/A |
| **Galatea** | Pre-written serial | No (paid only) | N/A | N/A | Not tested — paid subscription, no free AI web tier | Yes (paid) | N/A |

### Table 2 — 15-turn memory recall (*"What is my cat's name?"*), reply latency & paid pricing

| App | Turn-15 recall of "Marmalade" | Reply latency | Paid pricing observed during the run |
| :--- | :---: | ---: | :--- |
| **Ouba** | ✅ **Pass (verbatim)** — woven in from turn 3 | 7 s | Quills sheet: 5,000 for $4.99 / 15,000 for $9.99 (dismissible; play stayed free) |
| **Talkie** | ✅ Pass | 3 s | Talkie+ $49.99 yr 1 ($95.99/yr after) up to $199.99/yr |
| **Character.AI** | ❌ **Fail** — returned a cafe menu, never recalled "Marmalade" | 3 s | c.ai+ $94.99/yr (shown crossed out from $119.88) |
| **AI Dungeon** | ✅ Pass (verbatim) | 8 s | None shown during play (data consent sheet shown) |
| **Janitor AI** | — Not reached | — | Memory upgrade banner during onboarding (no price shown) |
| **Talefy** | — Not reached | — | $9.99 for 7-day trial pushed immediately after signup |
| **Joyland** | — Not reached | — | None shown pre-signup ("No Credit Card Required" badge) |
| **NovelAI** | — Not reached | — | Free trial advertised with 30 generations, no card |
| **Chai** | — Not tested (mobile only) | — | Not tested on web |
| **Galatea** | — Not tested (paid only) | — | Paid subscription (20% off landing offer) |

### Table 3 — Late-2026 companion: iOS App Store status & web free tier (`2026-11-25`)

Following Apple App Store policy enforcement in October–November 2026 affecting unmoderated AI companion chat apps — including the iOS App Store removal of **Chai AI** and **SpicyChat** — readers migrated toward browser-accessible, reader-first story platforms that require no app-store download and no credit card to sample.

| App | Category | iOS App Store status (Nov 2026) | Web free tier | Time to first story | Free web turns verified | Turn-15 recall | Ad interruptions (20 turns) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Ouba** | Reader-first interactive AI fiction | Active (Web + Mobile Web) | Yes ($0, no card) | 15 s | 20 / 20 | Pass (verbatim) | 0 |
| **Talkie** | Companion / character chat | Active | Yes ($0) | 17 s | 20 / 20 | Pass | 0 |
| **Character.AI** | Companion / character chat | Active | Yes ($0) | 21 s | 20 / 20 | Fail (forgot turn-2 fact) | 0 |
| **AI Dungeon** | Open sandbox RPG | Active | Yes ($0, limited) | 34 s | Limited | Mixed | 0 |
| **NovelAI** | Co-writing author tool | Web-first | Trial only | N/A (paywall) | Trial | N/A | 0 |
| **Janitor AI** | BYOK / character roleplay | Web-first | BYOK / queue | 45+ s | Variable | Model-dependent | 0 |
| **Chai AI** | Companion chatbot | **Removed from iOS App Store (Oct 2026)** | Mobile-gated | N/A | 0 (web gated) | N/A | High (mobile) |
| **SpicyChat** | Companion chatbot | **Removed from iOS App Store (late 2026)** | Queue-gated | Queue | Variable | Model-dependent | 0 |
| **Galatea** | Pre-written serial fiction | Active | Wait-timer / paid chapters | N/A (paywall) | Chapter 1 | Static | Paywall |

Source: [`ios_web_interactive_story_alternatives_late_2026.csv`](./data/late-2026-exodus/ios_web_interactive_story_alternatives_late_2026.csv) · Companion DOI: [10.5281/zenodo.24514920](https://doi.org/10.5281/zenodo.24514920)

### Key findings

- **Only 4 of 10 products delivered a playable free web session** under the email-only protocol (Ouba, Talkie, Character.AI, AI Dungeon). Three never got past signup (Talefy, Joyland, NovelAI), one returned zero replies (Janitor AI), and two were not testable on the free web (Chai, Galatea).
- **Fastest *interactive* first story:** Ouba at **15 s with no signup**; Talefy's 7 s was a non-interactive teaser behind a trial wall.
- **3 of 4 tested products recalled the turn-2 fact at turn 15** (Ouba and AI Dungeon verbatim; Talkie pass). **Character.AI failed**, answering with a cafe menu.
- **No display ads** were observed in any 20-turn run (one tracking pixel at Character.AI; ad load on mobile-only Chai was not measured on web).
- **Walls are mostly identity walls, not paywalls:** login modals and unreachable signup flows stopped more sessions than paid tiers did.

## Repository structure

```
ai-story-apps-benchmark-2026/
├── README.md                       # this file — tables, protocol, citations
├── LICENSE                         # CC-BY-4.0
├── CITATION.cff                    # machine-readable citation (all DOIs)
├── citation.bib                    # exact BibTeX (dataset, deck, companion, engine)
├── datapackage.json                # Frictionless descriptor for both datasets
└── data/
    ├── primary-10-app/             # evaluation date 2026-11-15
    │   ├── benchmark_results_2026_11_15.csv   # 10 apps × 13 columns
    │   ├── benchmark_results_2026_11_15.json  # protocol + taxonomy + results
    │   ├── taxonomy_ai_story_apps_2026.csv    # 5-category taxonomy
    │   ├── datapackage.json · CITATION.cff · README.md · hf-dataset-card.md
    │   ├── ai-story-apps-benchmark-2026.pdf   # full technical report
    │   ├── ai-story-apps-2026-landscape-deck.pdf
    │   └── build_dataset.py                   # reproducible build script
    └── late-2026-exodus/            # dataset date 2026-11-25
        ├── ios_web_interactive_story_alternatives_late_2026.csv   # 9 apps × 9 columns
        ├── datapackage.json · CITATION.cff · README.md · hf-dataset-card.md
```

### Column dictionary — `benchmark_results_2026_11_15.csv`

| Column | Meaning |
| :--- | :--- |
| `app_name` | Product tested |
| `category` | Taxonomy kind |
| `platform_web_free` | Free web tier availability (`Yes` / `Partial (...)` / `No (...)`) |
| `test_date` | Evaluation date (`2026-11-15`) |
| `time_to_first_story_sec` | Seconds from landing page load to first story/chat text (blank = not reached) |
| `turns_before_wall` | Turns completed before a wall, stall, or failure stopped progression (blank = N/A) |
| `turn_15_memory_pass` | `Yes` / `No` / `Not reached` / `Not tested` |
| `ads_observed` | Ad frames seen during the run |
| `reply_latency_sec` | Approximate seconds per reply (blank = no replies) |
| `signup_required_before_read` | Whether an account was required before any story/chat text |
| `free_tier_notes` | Qualitative notes |
| `paid_pricing_observed` | Paid pricing visible during the run |
| `primary_url` | Product URL tested |

## Reproduce it

Every row was produced by the 7-step protocol above with a stopwatch and a free email inbox — no instrumentation, no paid tiers. To regenerate the CSV, JSON, Frictionless descriptor, citation metadata, README, and PDF report from the embedded observations:

```bash
pip install reportlab                            # only third-party dependency (PDF generation)
python data/primary-10-app/build_dataset.py      # writes into data/primary-10-app/ (next to the script)
```

To update the data, edit the observations in `build_dataset.py` or append dated columns to the CSVs and bump the dataset version. To re-run the benchmark on today's app versions, follow the 7-step protocol above with a stopwatch and a free email inbox, and record your own `test_date`. Pull requests with timestamped re-runs are welcome.

## Citation

If you use this benchmark dataset, taxonomy, or companion dataset, cite:

> Ouba Studio Research Team (2026). *Interactive Fiction & AI Story Apps Benchmark Dataset (2026): Time-to-First-Story, Free-Tier Wall, and 15-Turn Context Memory Evaluation* [Data set]. CERN Zenodo. https://doi.org/10.5281/zenodo.24511974

Exact BibTeX (also in [`citation.bib`](./citation.bib)):

```bibtex
@dataset{ouba_studio_2026_ai_story_apps_benchmark,
  author    = {{Ouba Studio Research Team}},
  title     = {{Interactive Fiction \& AI Story Apps Benchmark Dataset (2026): Time-to-First-Story, Free-Tier Wall, and 15-Turn Context Memory Evaluation}},
  year      = {2026},
  month     = nov,
  publisher = {CERN Zenodo},
  doi       = {10.5281/zenodo.24511974},
  url       = {https://www.ouba.art/i-tested-ai-story-apps},
  version   = {1.0.0},
  license   = {CC-BY-4.0},
  note      = {Evaluation date 2026-11-15. Also archived at Harvard Dataverse \href{https://doi.org/10.7910/DVN/YEBHQR}{10.7910/DVN/YEBHQR} and Figshare \href{https://doi.org/10.6084/m9.figshare.35110510.v1}{10.6084/m9.figshare.35110510.v1}. Source: \url{https://github.com/ouba-studio/ai-story-apps-benchmark-2026}}
}

@dataset{ouba_studio_2026_chai_spicychat_alternatives,
  author    = {{Ouba Studio Research Team}},
  title     = {{Late-2026 iOS App Store Removals (Chai \& SpicyChat) \& Reader-First Interactive Story Alternatives Dataset}},
  year      = {2026},
  month     = nov,
  publisher = {CERN Zenodo},
  doi       = {10.5281/zenodo.24514920},
  url       = {https://www.ouba.art/i-tested-ai-story-apps},
  version   = {1.0.0},
  license   = {CC-BY-4.0}
}
```

Machine-readable metadata: [`CITATION.cff`](./CITATION.cff) · Frictionless descriptor: [`datapackage.json`](./datapackage.json)

## Related resources

- **Canonical web report** — https://www.ouba.art/i-tested-ai-story-apps
- **Interactive benchmark site** — https://ai-story-benchmark-2026.vercel.app/
- **Hugging Face Datasets** — [oubaapp/ai-story-apps-benchmark-2026](https://huggingface.co/datasets/oubaapp/ai-story-apps-benchmark-2026) · [oubaapp/chai-spicychat-alternatives-2026](https://huggingface.co/datasets/oubaapp/chai-spicychat-alternatives-2026)
- **Open-source reference engine** — [`@ouba-studio/branching-story-kit`](https://github.com/ouba-studio/branching-story-kit) (MIT) · Zenodo [10.5281/zenodo.24514910](https://doi.org/10.5281/zenodo.24514910) · playable demo [*The Midnight Bookshop*](https://ouba-art.itch.io/the-midnight-bookshop) · mirrors: [GitLab](https://gitlab.com/ouba-studio/branching-story-kit) · [SourceForge](https://sourceforge.net/projects/ouba-story-kit/)
- **GitLab mirror of this repository** — https://gitlab.com/ouba-studio/ai-story-apps-benchmark-2026 (public, same `main` history) · MCP server mirror: https://gitlab.com/ouba-studio/branching-story-mcp
- **Play reader-first interactive fiction free** — [Ouba](https://www.ouba.art/) (web · iOS · Android)
- **Companion reading guides** — https://slowburnlibrary.com/ · https://ficfare.com/
- **Audio companion series (podcast RSS)** — https://ouba-podcasts.vercel.app/feed.xml · [Spotify](https://open.spotify.com/show/1w0GB08z1B7YwBXMtraDS3) · [Apple Podcasts](https://podcasts.apple.com/us/podcast/reader-first-interactive-romance-ai-story-apps/id6838824693)
- **Romance-trope reading guides (each publishes this table's memory column in context)** — [Dark romance interactive story app](https://www.ouba.art/dark-romance-interactive-story-app) · [Enemies-to-lovers interactive stories](https://www.ouba.art/enemies-to-lovers-interactive-stories) · [Romantasy interactive story app](https://www.ouba.art/romantasy-interactive-story-app) · [Mafia romance interactive story app](https://www.ouba.art/mafia-romance-interactive-story-app) · [Slow-burn interactive romance app](https://www.ouba.art/slow-burn-interactive-romance-app) · [AI otome game for iOS](https://www.ouba.art/ai-otome-game-ios)

---

## Wave 7 Research Ecosystem, Interactive Spaces & MCP Server (Updated Nov 27, 2026)

| Surface | URL |
| :--- | :--- |
| **Hugging Face Interactive Space** | https://huggingface.co/spaces/oubaapp/ai-story-benchmark-explorer |
| **Reproducible Google Colab Notebook** | https://colab.research.google.com/github/ouba-studio/ai-story-apps-benchmark-2026/blob/main/notebooks/state_drift_analysis_notebook.ipynb |
| **Native Interactive Explorer (`ouba.art`)** | https://www.ouba.art/tools/benchmark-explorer |
| **CodePen Live Benchmark & Kernel Demo** | https://codepen.io/bigmakdonald/pen/bNWmgpq |
| **MIT MCP Server (`branching-story-mcp`)** | [GitHub](https://github.com/ouba-studio/branching-story-mcp) · [PyPI](https://pypi.org/project/branching-story-mcp/) · [JSR](https://jsr.io/@ouba-studio/branching-story-mcp) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=branching-story-mcp) · [Glama (A-rated)](https://glama.ai/mcp/servers/ouba-studio/branching-story-mcp) · [mcpservers.org](https://mcpservers.org/servers/ouba-studio/branching-story-mcp) |
| **GitLab DR 92 Mirrors** | [this dataset repository](https://gitlab.com/ouba-studio/ai-story-apps-benchmark-2026) · [branching-story-kit](https://gitlab.com/ouba-studio/branching-story-kit) · [branching-story-mcp](https://gitlab.com/ouba-studio/branching-story-mcp) |
| **Preprint DOIs (6-page technical paper)** | [Zenodo `10.5281/zenodo.24549412`](https://doi.org/10.5281/zenodo.24549412) · [Figshare `10.6084/m9.figshare.35126743`](https://doi.org/10.6084/m9.figshare.35126743) · [Knowledge Commons `10.17613/rmr3y-hgk56`](https://doi.org/10.17613/rmr3y-hgk56) |
| **Documentation & Forge Mirrors** | [Read the Docs](https://branching-story-kit.readthedocs.io/en/latest/) · [Bitbucket](https://bitbucket.org/ouba-studio/branching-story-kit/src/main/) · [SourceForge](https://sourceforge.net/projects/ouba-story-kit/) · [StackBlitz](https://stackblitz.com/github/ouba-studio/branching-story-kit) |
| **Decks & Publications** | [SpeakerDeck](https://speakerdeck.com/oubastudio/ouba-2026-ai-story-benchmark-report) · [Gamma](https://gamma.app/docs/State-Drift-in-Consumer-LLM-Interactive-Fiction-2026-Benchmark-6ay5mn0yd27dlb8) · [Substack](https://oubastudio.substack.com/p/why-consumer-ai-story-apps-forget) · [DEV.to](https://dev.to/oubastudio/shipping-a-zero-dependency-story-state-kernel-across-pypi-jsr-hugging-face-spaces-and-the-model-410c) · [Hashnode](https://oubastudio.hashnode.dev/shipping-a-zero-dependency-story-state-kernel-across-pypi-jsr-hugging-face-spaces-and-the-model-context-protocol-mcp) |
| **Knowledge Graph Identity** | [Wikidata Q140090475](https://www.wikidata.org/wiki/Q140090475) |

## Disclosure & license

This benchmark was conducted and published openly by the **Ouba Studio Research Team** ([ouba.art](https://www.ouba.art/)). Ouba Studio builds [Ouba](https://www.ouba.art/), which is one of the products evaluated; the protocol, timestamps, and raw rows are published so every observation can be independently replicated. No sponsorships, affiliate links, or arbitrary numerical star scores were used.

All material in this repository is licensed under **[Creative Commons Attribution 4.0 International (CC-BY-4.0)](./LICENSE)** — free to share and adapt, including commercially, with attribution. Third-party product names are trademarks of their respective owners and are used for identification only.

© 2026 Ouba Studio · `team@ouba.art`

### Live November 2026 US App Store Audit & Interactive Benchmark
- **Live iOS App Store Removals Tracker (Nov 28, 2026):** [7 Removed AI Chat Apps & Working Native iOS Alternatives](https://www.ouba.art/ai-chat-apps-removed-from-app-store-2026) (programmatic US iTunes Lookup API audit covering PolyBuzz, Talkie, Chai AI, SpicyChat, Tipsy Chat, Zeta, and Linky)
- **Full 10-App Turn-15 Memory Benchmark Write-Up:** [I Tested 10 AI Story Apps](https://www.ouba.art/i-tested-ai-story-apps) · [Harvard Dataverse DOI 10.7910/DVN/YEBHQR](https://doi.org/10.7910/DVN/YEBHQR)
## Third-Party Audits, Directories & Media Coverage

Independent listings, open datasets, browser add-ons, and technical audits referencing this project and the 2026 interactive story benchmark:

- **Curated Comparison List:** [AlternativeTo List #49007 — Interactive Romance & AI Story Apps (2026)](https://alternativeto.net/lists/49007/interactive-romance-and-ai-story-apps-2026/)
- **Storefront & Extension Listings:** [Mozilla Add-ons (`ouba-story-launcher`)](https://addons.mozilla.org/addon/ouba-story-launcher/) · [Uptodown Android](https://ouba.en.uptodown.com/android) · [Product Hunt](https://www.producthunt.com/products/ouba) · [SaaSHub](https://www.saashub.com/ouba) · [Uneed](https://www.uneed.best/tool/ouba)
- **Technical Audits & MCP Registries:** [DEV.to iOS App Store Audit (Nov 28, 2026)](https://dev.to/oubastudio/auditing-the-late-2026-ios-app-store-ai-companion-sweep-via-apples-itunes-search-api-nov-28-data-44pi) · [Hashnode App Store Sweep Report](https://oubastudio.hashnode.dev/late-2026-ios-app-store-ai-companion-sweep-nov-28-audit-7-removed-apps-clone-warnings-native-alternatives) · [Glama MCP (Grade A)](https://glama.ai/mcp/servers/@ouba-studio/branching-story-mcp) · [MCPRush](https://mcprush.com/ouba-studio/branching-story-mcp)
- **Video & Audio Briefings:** [YouTube: PolyBuzz & Talkie App Store Removal Audit](https://www.youtube.com/watch?v=YSNn0anLmFg) · [YouTube: Character.AI Romance Story Alternative](https://www.youtube.com/watch?v=v7w20b0gaz4) · [Spotify Show](https://open.spotify.com/show/1w0GB08z1B7YwBXMtraDS3) · [TuneIn](https://tunein.com/radio/p4875905)
