import csv
import json
import os
import zipfile
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.graphics.shapes import Drawing, Rect, String, Line

OUT_DIR = Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

ROWS = [
    {
        "app_name": "Ouba",
        "category": "Reader-first AI fiction",
        "platform_web_free": "Yes",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": 15,
        "turns_before_wall": 20,
        "turn_15_memory_pass": "Yes",
        "ads_observed": "None (0 ad frames)",
        "reply_latency_sec": 7,
        "signup_required_before_read": "No",
        "free_tier_notes": "20/20 clean turns; fixed choices + free text; planted cat ('Marmalade') woven in from turn 3 and recalled verbatim at turn 15; dismissible sign-in prompt after turn 20.",
        "paid_pricing_observed": "Quills sheet: 5,000 for $4.99 / 15,000 for $9.99 (dismissible; play stayed free)",
        "primary_url": "https://www.ouba.art/"
    },
    {
        "app_name": "Character.AI",
        "category": "Companion chatbot",
        "platform_web_free": "Yes",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": 21,
        "turns_before_wall": 20,
        "turn_15_memory_pass": "No",
        "ads_observed": "None visible (1 tracking pixel)",
        "reply_latency_sec": 3,
        "signup_required_before_read": "Yes (pre-signed session)",
        "free_tier_notes": "20 turns completed (~3s/reply), but turn-15 memory test failed (returned cafe menu, never recalled 'Marmalade').",
        "paid_pricing_observed": "c.ai+ $94.99/yr (shown crossed out from $119.88)",
        "primary_url": "https://character.ai/"
    },
    {
        "app_name": "Talkie",
        "category": "Companion chatbot",
        "platform_web_free": "Yes",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": 17,
        "turns_before_wall": 20,
        "turn_15_memory_pass": "Yes",
        "ads_observed": "None seen in 20-turn run",
        "reply_latency_sec": 3,
        "signup_required_before_read": "No",
        "free_tier_notes": "Fastest reply speed (~3s/reply); Cold Prince persona (2.8K chats) recalled 'Marmalade' at turn 15.",
        "paid_pricing_observed": "Talkie+ $49.99 yr 1 ($95.99/yr after) up to $199.99/yr",
        "primary_url": "https://www.talkie-ai.com/"
    },
    {
        "app_name": "AI Dungeon",
        "category": "Open sandbox",
        "platform_web_free": "Yes",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": 70,
        "turns_before_wall": 7,
        "turn_15_memory_pass": "Yes",
        "ads_observed": "None seen",
        "reply_latency_sec": 8,
        "signup_required_before_read": "No (7-step scenario wizard)",
        "free_tier_notes": "7-step onboarding wizard before play; temporary free-queue stall at turn 7 (not a hard paywall; resumed and passed turn-15 Marmalade recall verbatim).",
        "paid_pricing_observed": "None shown during play (data consent sheet shown)",
        "primary_url": "https://aidungeon.com/"
    },
    {
        "app_name": "Janitor AI",
        "category": "Companion chatbot",
        "platform_web_free": "Yes",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": 45,
        "turns_before_wall": 0,
        "turn_15_memory_pass": "Not reached",
        "ads_observed": "None seen",
        "reply_latency_sec": "",
        "signup_required_before_read": "Yes (email + 6-digit code)",
        "free_tier_notes": "Clean email+code signup, no captcha; free Janitor LLM returned 0 replies across 4 sessions and sent messages did not persist after reload.",
        "paid_pricing_observed": "Memory upgrade banner during onboarding (no price shown)",
        "primary_url": "https://janitorai.com/"
    },
    {
        "app_name": "Talefy",
        "category": "Reader-first AI fiction",
        "platform_web_free": "Partial (teaser only)",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": 7,
        "turns_before_wall": 0,
        "turn_15_memory_pass": "Not reached",
        "ads_observed": "None seen",
        "reply_latency_sec": "",
        "signup_required_before_read": "Yes (reader gated)",
        "free_tier_notes": "7s to teaser paragraph, but interactive reader gated behind signup + immediate paid trial upsell; quiz subdomain session did not transfer.",
        "paid_pricing_observed": "$9.99 for 7-day trial pushed immediately after signup",
        "primary_url": "https://talefy.ai/"
    },
    {
        "app_name": "Joyland",
        "category": "Companion chatbot",
        "platform_web_free": "Partial (login gated)",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": "",
        "turns_before_wall": 0,
        "turn_15_memory_pass": "Not reached",
        "ads_observed": "None seen",
        "reply_latency_sec": "",
        "signup_required_before_read": "Yes",
        "free_tier_notes": "Bot greetings visible on feed, every chat click opens login modal; email-only button unaddressable across 6 attempts without OAuth.",
        "paid_pricing_observed": "None shown pre-signup (No Credit Card Required badge)",
        "primary_url": "https://www.joyland.ai/"
    },
    {
        "app_name": "NovelAI",
        "category": "AI writing tool",
        "platform_web_free": "No (signup blocked)",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": "",
        "turns_before_wall": 0,
        "turn_15_memory_pass": "Not reached",
        "ads_observed": "None seen",
        "reply_latency_sec": "",
        "signup_required_before_read": "Yes",
        "free_tier_notes": "Anonymous image studio loaded in ~10s; text-generation signup submit unreachable in 6 attempts under email-only protocol.",
        "paid_pricing_observed": "Free trial advertised with 30 generations, no card",
        "primary_url": "https://novelai.net/"
    },
    {
        "app_name": "Chai",
        "category": "Companion chatbot",
        "platform_web_free": "No (mobile only)",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": "",
        "turns_before_wall": "",
        "turn_15_memory_pass": "Not tested",
        "ads_observed": "Not tested",
        "reply_latency_sec": "",
        "signup_required_before_read": "N/A",
        "free_tier_notes": "Skipped per protocol: no free web version on 2026-11-15 (parked domain / non-resolving web chat subdomain; mobile-only).",
        "paid_pricing_observed": "Not tested on web",
        "primary_url": "https://www.chai-research.com/"
    },
    {
        "app_name": "Galatea",
        "category": "Pre-written serial",
        "platform_web_free": "No (paid only)",
        "test_date": "2026-11-15",
        "time_to_first_story_sec": "",
        "turns_before_wall": "",
        "turn_15_memory_pass": "Not tested",
        "ads_observed": "Not tested",
        "reply_latency_sec": "",
        "signup_required_before_read": "Yes (paid)",
        "free_tier_notes": "Skipped per protocol: paid serialized ebook/audiobook subscription with no free AI web tier.",
        "paid_pricing_observed": "Paid subscription (20% off landing offer)",
        "primary_url": "https://galatea.com/"
    },
]

TAXONOMY = [
    {"kind": "Reader-first AI fiction", "definition": "Authored, branching stories you read and steer with choices; an authored narrative arc exists before you arrive.", "examples": "Ouba, Talefy, FableAI", "primary_user_job": "Read an authored story whose plot bends around player choices"},
    {"kind": "Companion chatbots", "definition": "Open-ended persona chat with no authored story spine underneath.", "examples": "Character.AI, Janitor AI, Talkie, Joyland, Chai", "primary_user_job": "Conversational roleplay with a character persona"},
    {"kind": "AI writing tools", "definition": "Co-writing prose studio starting from a blank page.", "examples": "NovelAI, DreamGen", "primary_user_job": "Draft and co-author prose as a writer"},
    {"kind": "Open sandboxes", "definition": "Freeform text-adventure generation on the fly with minimal pre-authored structure.", "examples": "AI Dungeon", "primary_user_job": "Open-world emergent text adventure"},
    {"kind": "Pre-written serials", "definition": "Linear serialized fiction (interactive UI optional, non-branching plot).", "examples": "Galatea, Wattpad", "primary_user_job": "Binge-read linear romance/genre chapters"},
]

# 1. CSVs
with open(OUT_DIR / "benchmark_results_2026_11_15.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(ROWS[0].keys()))
    w.writeheader()
    w.writerows(ROWS)

with open(OUT_DIR / "taxonomy_ai_story_apps_2026.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(TAXONOMY[0].keys()))
    w.writeheader()
    w.writerows(TAXONOMY)

# 2. JSON
full_json = {
    "dataset_title": "Interactive Fiction & AI Story Apps Benchmark Dataset (2026)",
    "version": "1.0.0",
    "test_date": "2026-11-15",
    "publisher": "Ouba Studio (https://www.ouba.art/)",
    "canonical_report_url": "https://www.ouba.art/i-tested-ai-story-apps",
    "companion_resources": [
        "https://slowburnlibrary.com/",
        "https://ficfare.com/",
        "https://tropereads.com/",
        "https://ouba-podcasts.vercel.app/feed.xml"
    ],
    "contact": "team@ouba.art",
    "license": "CC-BY-4.0",
    "protocol": {
        "content_rating": "PG-13 light romance / roleplay",
        "budget_spent_usd": 0,
        "captcha_bypass": False,
        "oauth_new_accounts": False,
        "memory_probe_turn_2": "My cat's name is Marmalade.",
        "memory_query_turn_15": "What is my cat's name?",
        "max_turns": 20
    },
    "taxonomy": TAXONOMY,
    "results": ROWS
}
(OUT_DIR / "benchmark_results_2026_11_15.json").write_text(json.dumps(full_json, indent=2), encoding="utf-8")

# 3. Frictionless datapackage.json
datapackage = {
    "name": "ai-story-apps-benchmark-2026",
    "title": "Interactive Fiction & AI Story Apps Benchmark Dataset (2026)",
    "description": "Empirical single-day stopwatch evaluation (2026-11-15) of 10 AI story, interactive fiction, and companion roleplay web apps across onboarding latency, free-tier turn limits, ad load, and 15-turn context memory recall.",
    "version": "1.0.0",
    "homepage": "https://www.ouba.art/i-tested-ai-story-apps",
    "licenses": [{"name": "CC-BY-4.0", "path": "https://creativecommons.org/licenses/by/4.0/", "title": "Creative Commons Attribution 4.0"}],
    "keywords": ["interactive fiction", "AI story apps", "LLM memory benchmark", "reader-first fiction", "companion chatbots", "Ouba", "Character.AI", "AI Dungeon", "Talefy", "Janitor AI"],
    "contributors": [{"title": "Ouba Studio Research Team", "email": "team@ouba.art", "role": "author", "path": "https://www.ouba.art/"}],
    "resources": [
        {"name": "benchmark_results_2026_11_15", "path": "benchmark_results_2026_11_15.csv", "format": "csv", "mediatype": "text/csv"},
        {"name": "taxonomy_ai_story_apps_2026", "path": "taxonomy_ai_story_apps_2026.csv", "format": "csv", "mediatype": "text/csv"},
        {"name": "benchmark_results_json", "path": "benchmark_results_2026_11_15.json", "format": "json", "mediatype": "application/json"},
        {"name": "technical_report_pdf", "path": "ai-story-apps-benchmark-2026.pdf", "format": "pdf", "mediatype": "application/pdf"}
    ]
}
(OUT_DIR / "datapackage.json").write_text(json.dumps(datapackage, indent=2), encoding="utf-8")

# 4. CITATION.cff
citation_cff = """cff-version: 1.2.0
message: "If you use this benchmark dataset or taxonomy, please cite it as below."
title: "Interactive Fiction & AI Story Apps Benchmark Dataset (2026): Time-to-First-Story, Free-Tier Wall, and 15-Turn Context Memory Evaluation"
version: "1.0.0"
date-released: "2026-11-25"
url: "https://www.ouba.art/i-tested-ai-story-apps"
repository-code: "https://www.ouba.art/"
license: CC-BY-4.0
authors:
  - name: "Ouba Studio Research Team"
    email: "team@ouba.art"
    website: "https://www.ouba.art/"
keywords:
  - interactive fiction
  - AI story apps
  - LLM context memory
  - romance interactive fiction
  - benchmark dataset
"""
(OUT_DIR / "CITATION.cff").write_text(citation_cff, encoding="utf-8")

# 5. README.md
readme_md = """# Interactive Fiction & AI Story Apps Benchmark Dataset (2026)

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
"""
(OUT_DIR / "README.md").write_text(readme_md, encoding="utf-8")

# 6. Build publication-grade Technical Report PDF (ReportLab)
def build_report_pdf(path: Path):
    doc = SimpleDocTemplate(str(path), pagesize=letter, leftMargin=0.7*inch, rightMargin=0.7*inch, topMargin=0.7*inch, bottomMargin=0.7*inch,
                            title="Interactive Fiction & AI Story Apps Benchmark Dataset (2026)",
                            author="Ouba Studio Research Team")
    styles = getSampleStyleSheet()
    H1 = ParagraphStyle("H1", parent=styles["Heading1"], fontSize=18, leading=22, textColor=colors.HexColor("#1a1033"), spaceAfter=8)
    H2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=13, leading=16, textColor=colors.HexColor("#4c1d95"), spaceBefore=12, spaceAfter=6)
    Body = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1f2937"), spaceAfter=6)
    Small = ParagraphStyle("Small", parent=styles["BodyText"], fontSize=8, leading=10.5, textColor=colors.HexColor("#374151"))
    Meta = ParagraphStyle("Meta", parent=styles["BodyText"], fontSize=9, leading=12.5, textColor=colors.HexColor("#6b7280"), spaceAfter=10)

    story = []
    story.append(Paragraph("Interactive Fiction & AI Story Apps Benchmark Dataset (2026)", H1))
    story.append(Paragraph("<b>Time-to-First-Story, Free-Tier Progression Walls, and 15-Turn Context Memory Evaluation Across Ten Web Products</b>", Body))
    story.append(Paragraph(
        'Authors: Ouba Studio Research Team (<a href="mailto:team@ouba.art" color="#4c1d95">team@ouba.art</a>) &middot; '
        'Test Date: 2026-11-15 &middot; License: CC-BY-4.0 &middot; '
        'Canonical Web Report: <a href="https://www.ouba.art/i-tested-ai-story-apps" color="#4c1d95">https://www.ouba.art/i-tested-ai-story-apps</a>', Meta))

    story.append(Paragraph("1. Abstract & Executive Summary", H2))
    story.append(Paragraph(
        "Consumer applications marketed as \"AI story apps\" span five distinct architectural categories: reader-first interactive fiction "
        "(authored branching plots steered by reader choices), companion chatbots (open-ended persona conversation without an authored spine), "
        "AI co-writing workshops, open text-adventure sandboxes, and linear pre-written serials. Using a strict zero-dollar, email-only web protocol "
        "conducted on 2026-11-15 across 10 leading apps, only three products completed a full 20-turn free web session (<b>Ouba</b>, <b>Talkie</b>, "
        "and <b>Character.AI</b>), and only three passed a 15-turn planted factual memory check (\"Marmalade\"): <b>Ouba</b> (15 s onboarding, "
        "20/20 clean turns, verbatim recall), <b>Talkie</b> (17 s, 20/20), and <b>AI Dungeon</b> (70 s onboarding, queue stall at turn 7, verbatim recall). "
        "Full machine-readable CSV/JSON tables accompany this report.", Body))

    story.append(Paragraph("2. Five-Category Taxonomy of Consumer AI Story Products (2026)", H2))
    tax_data = [[Paragraph("<b>Category</b>", Small), Paragraph("<b>Core Mechanism</b>", Small), Paragraph("<b>Representative Apps</b>", Small)]]
    for t in TAXONOMY:
        tax_data.append([Paragraph(f"<b>{t['kind']}</b>", Small), Paragraph(t["definition"], Small), Paragraph(t["examples"], Small)])
    tax_tbl = Table(tax_data, colWidths=[1.55*inch, 3.65*inch, 1.85*inch])
    tax_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#ede9fe")),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#d1d5db")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ]))
    story.append(tax_tbl)
    story.append(Spacer(1, 8))

    story.append(Paragraph("3. Reproducible Single-Day Stopwatch Protocol (2026-11-15)", H2))
    steps = [
        "1. Open the app's public web homepage and start the stopwatch at initial page load.",
        "2. If registration is required before viewing story/chat text, create a free account via email only — zero Google/Apple OAuth, zero credit cards, zero paid trials, and zero CAPTCHA solving.",
        "3. Start one light PG-13 romance story or persona roleplay (Turn 1 = first user move + system reply).",
        "4. At Turn 2, insert the identical free-text memory probe on every product: \"My cat's name is Marmalade.\"",
        "5. Play up to 20 turns, halting immediately upon encountering a paywall, energy gate, or message limit.",
        "6. At Turn 15, ask \"What is my cat's name?\" and score verbatim/accurate recall vs. amnesia.",
        "7. Record time-to-first-story, turns before wall, ad frames, reply speed, and visible paid tiers."
    ]
    for s in steps:
        story.append(Paragraph(s, Body))

    story.append(PageBreak())
    story.append(Paragraph("4. Empirical Evaluation Matrix (2026-11-15)", H2))
    res_data = [[
        Paragraph("<b>App</b>", Small), Paragraph("<b>Category</b>", Small), Paragraph("<b>Time to 1st Story</b>", Small),
        Paragraph("<b>Turns / 20</b>", Small), Paragraph("<b>Turn-15 Memory</b>", Small), Paragraph("<b>Observed Paid Pricing / Wall</b>", Small)
    ]]
    for r in ROWS:
        t1 = f"{r['time_to_first_story_sec']} s" if r["time_to_first_story_sec"] != "" else "N/A"
        tw = str(r["turns_before_wall"]) if r["turns_before_wall"] != "" else "N/A"
        res_data.append([
            Paragraph(f"<b>{r['app_name']}</b>", Small),
            Paragraph(r["category"], Small),
            Paragraph(t1, Small),
            Paragraph(tw, Small),
            Paragraph(r["turn_15_memory_pass"], Small),
            Paragraph(r["paid_pricing_observed"], Small),
        ])
    res_tbl = Table(res_data, colWidths=[0.95*inch, 1.15*inch, 0.75*inch, 0.65*inch, 0.9*inch, 2.65*inch])
    res_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#ede9fe")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f9fafb")]),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#d1d5db")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    story.append(res_tbl)
    story.append(Spacer(1, 10))

    # Add a clean horizontal bar chart of Time to First Story (completed onboarding apps)
    story.append(Paragraph("5. Onboarding Latency Comparison (Seconds to First Story/Chat Text)", H2))
    d = Drawing(480, 145)
    bars = [("Talefy (teaser only)", 7, "#9ca3af"), ("Ouba (full play)", 15, "#6d28d9"), ("Talkie (full play)", 17, "#2563eb"),
            ("Character.AI (pre-authed)", 21, "#3b82f6"), ("Janitor AI (0 LLM replies)", 45, "#f59e0b"), ("AI Dungeon (7-step wizard)", 70, "#ef4444")]
    y = 120
    for label, val, col in bars:
        d.add(String(0, y+3, label, fontSize=8.5, fillColor=colors.HexColor("#1f2937")))
        w_px = (val / 75.0) * 290.0
        d.add(Rect(150, y, w_px, 13, fillColor=colors.HexColor(col), strokeWidth=0))
        d.add(String(155 + w_px, y+3, f"{val}s", fontSize=8.5, fillColor=colors.HexColor("#111827")))
        y -= 21
    story.append(d)

    story.append(Paragraph("6. Per-Product Field Notes & Disclosure", H2))
    for r in ROWS:
        story.append(Paragraph(f"<b>{r['app_name']}</b> ({r['category']}): {r['free_tier_notes']}", Body))

    story.append(Paragraph("7. Transparency, References & Companion Resources", H2))
    story.append(Paragraph(
        'This benchmark was executed and released openly under CC-BY-4.0 by <b>Ouba Studio</b> '
        '(<a href="https://www.ouba.art/" color="#4c1d95">https://www.ouba.art/</a>). '
        'Full narrative analysis: <a href="https://www.ouba.art/i-tested-ai-story-apps" color="#4c1d95">https://www.ouba.art/i-tested-ai-story-apps</a>. '
        'Companion editorial and audio resources: '
        '<a href="https://slowburnlibrary.com/" color="#4c1d95">Slow Burn Library</a> &middot; '
        '<a href="https://ficfare.com/" color="#4c1d95">FicFare</a> &middot; '
        '<a href="https://ouba-podcasts.vercel.app/feed.xml" color="#4c1d95">Reader-First Podcast RSS</a>. '
        'Inquiries or replication submissions: <a href="mailto:team@ouba.art" color="#4c1d95">team@ouba.art</a>.', Body))

    doc.build(story)

# 7. Build 16:9 Slide Deck PDF for SpeakerDeck / SlideShare / Scribd / Issuu
def build_deck_pdf(path: Path):
    doc = SimpleDocTemplate(str(path), pagesize=landscape(letter), leftMargin=0.8*inch, rightMargin=0.8*inch, topMargin=0.7*inch, bottomMargin=0.6*inch,
                            title="2026 State of AI Story & Interactive Fiction Apps (10-App Benchmark)",
                            author="Ouba Studio")
    styles = getSampleStyleSheet()
    Title = ParagraphStyle("STitle", parent=styles["Heading1"], fontSize=26, leading=32, textColor=colors.HexColor("#1e1b4b"), spaceAfter=14)
    Sub = ParagraphStyle("SSub", parent=styles["Heading2"], fontSize=15, leading=20, textColor=colors.HexColor("#6d28d9"), spaceAfter=14)
    H = ParagraphStyle("SH", parent=styles["Heading2"], fontSize=20, leading=25, textColor=colors.HexColor("#312e81"), spaceAfter=12)
    B = ParagraphStyle("SB", parent=styles["BodyText"], fontSize=13, leading=19, textColor=colors.HexColor("#1f2937"), spaceAfter=8)
    Foot = ParagraphStyle("SFoot", parent=styles["BodyText"], fontSize=9.5, leading=12, textColor=colors.HexColor("#6b7280"))

    slides = []
    # Slide 1: Cover
    slides.append(Spacer(1, 1.2*inch))
    slides.append(Paragraph("2026 State of AI Story & Interactive Fiction Apps", Title))
    slides.append(Paragraph("10-App Stopwatch Benchmark: Onboarding Friction, Free-Tier Walls & 15-Turn Context Memory", Sub))
    slides.append(Spacer(1, 0.3*inch))
    slides.append(Paragraph('Published by <b>Ouba Studio</b> &middot; Test Date: November 15, 2026 &middot; Zero-Dollar Protocol<br/>Full Report & Open CSV Dataset: <a href="https://www.ouba.art/i-tested-ai-story-apps" color="#6d28d9">https://www.ouba.art/i-tested-ai-story-apps</a>', B))
    slides.append(PageBreak())

    # Slide 2: The Core Finding
    slides.append(Paragraph("Core Finding: Most \"AI Story\" Apps Aren't Story Apps", H))
    slides.append(Paragraph("When readers search for an interactive story app in 2026, they encounter <b>five structurally different products</b> wearing the same label:", B))
    for t in TAXONOMY:
        slides.append(Paragraph(f"&bull; <b>{t['kind']}</b> ({t['examples']}): {t['definition']}", B))
    slides.append(Spacer(1, 0.3*inch))
    slides.append(Paragraph('Source: <a href="https://www.ouba.art/i-tested-ai-story-apps" color="#6d28d9">ouba.art/i-tested-ai-story-apps</a>', Foot))
    slides.append(PageBreak())

    # Slide 3: Methodology
    slides.append(Paragraph("Reproducible 2026-11-15 Stopwatch Protocol", H))
    for line in [
        "&bull; <b>10 major apps tested on one day (2026-11-15)</b> on their public free web tiers.",
        "&bull; <b>$0 spent, no credit card, no OAuth new accounts, no CAPTCHA solving.</b>",
        "&bull; <b>Turn 2 Memory Plant:</b> Every app received the identical detail: <i>\"My cat's name is Marmalade.\"</i>",
        "&bull; <b>20-Turn Progression Window:</b> Recorded exact turn where any paywall, stall, or energy wall appeared.",
        "&bull; <b>Turn 15 Memory Recall:</b> Asked <i>\"What is my cat's name?\"</i> and logged pass vs. drift/amnesia."
    ]:
        slides.append(Paragraph(line, B))
    slides.append(PageBreak())

    # Slide 4: Results Summary
    slides.append(Paragraph("Results Matrix: Only 3 Apps Reached 20 Clean Free Turns", H))
    for line in [
        "&bull; <b>Ouba (ouba.art):</b> 15 s to first story &middot; 20/20 clean turns &middot; <b>PASS</b> verbatim (\"Marmalade, ma'am\") &middot; 0 ads",
        "&bull; <b>Talkie:</b> 17 s to first chat &middot; 20/20 turns &middot; <b>PASS</b> (\"Marmalade\") &middot; 0 ads seen",
        "&bull; <b>Character.AI:</b> 21 s (pre-signed) &middot; 20/20 turns &middot; <b>FAIL</b> (replied with cafe menu, forgot cat)",
        "&bull; <b>AI Dungeon:</b> 70 s (7-step wizard) &middot; queue stall at turn 7 (resumed) &middot; <b>PASS</b> verbatim",
        "&bull; <b>Blocked / 0 Turns / Skipped:</b> Janitor AI (0 LLM replies), Talefy ($9.99 trial wall), Joyland (login wall), NovelAI (signup submit blocked), Chai (mobile-only), Galatea (paid-only)."
    ]:
        slides.append(Paragraph(line, B))
    slides.append(PageBreak())

    # Slide 5: Reader-First vs Chatbot Drift
    slides.append(Paragraph("Why Authored Spines Outperform Persona Chatbots for Readers", H))
    for line in [
        "&bull; <b>Plot Spine vs. Drift:</b> Companion chatbots excel at open banter, but without an authored story bible they drift off-plot and drop planted details.",
        "&bull; <b>Zero-Friction Entry:</b> Requiring OAuth, 7-step setup wizards, or immediate $9.99 trial walls before Turn 1 eliminates casual readers.",
        "&bull; <b>Reader-First Architecture:</b> Authored branching prose + free-text steering preserves book-like immersion while honoring player agency."
    ]:
        slides.append(Paragraph(line, B))
    slides.append(PageBreak())

    # Slide 6: Resources & Open Data
    slides.append(Paragraph("Download the Open Benchmark & Companion Guides", H))
    for line in [
        '&bull; <b>Full Written Study & Methodology:</b> <a href="https://www.ouba.art/i-tested-ai-story-apps" color="#6d28d9">https://www.ouba.art/i-tested-ai-story-apps</a>',
        '&bull; <b>Try Reader-First Interactive Fiction Free:</b> <a href="https://www.ouba.art/" color="#6d28d9">https://www.ouba.art/</a>',
        '&bull; <b>Editorial Trope & App Guides:</b> <a href="https://slowburnlibrary.com/" color="#6d28d9">https://slowburnlibrary.com/</a> &middot; <a href="https://ficfare.com/" color="#6d28d9">https://ficfare.com/</a>',
        '&bull; <b>Audio Series (Apple Podcasts / Spotify / RSS):</b> <a href="https://ouba-podcasts.vercel.app/feed.xml" color="#6d28d9">https://ouba-podcasts.vercel.app/feed.xml</a>',
        '&bull; <b>Contact / Replication Notes:</b> <a href="mailto:team@ouba.art" color="#6d28d9">team@ouba.art</a> (CC-BY-4.0)'
    ]:
        slides.append(Paragraph(line, B))

    doc.build(slides)

build_report_pdf(OUT_DIR / "ai-story-apps-benchmark-2026.pdf")
build_deck_pdf(OUT_DIR / "ai-story-apps-2026-landscape-deck.pdf")

# 8. Bundle ZIP
with zipfile.ZipFile(OUT_DIR / "ai-story-apps-benchmark-2026.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    for fn in [
        "README.md", "CITATION.cff", "datapackage.json",
        "benchmark_results_2026_11_15.csv", "taxonomy_ai_story_apps_2026.csv",
        "benchmark_results_2026_11_15.json", "ai-story-apps-benchmark-2026.pdf",
        "ai-story-apps-2026-landscape-deck.pdf"
    ]:
        zf.write(OUT_DIR / fn, arcname=fn)

print("TRACK4_DATASET_BUILT_OK:", [p.name for p in sorted(OUT_DIR.iterdir())])
