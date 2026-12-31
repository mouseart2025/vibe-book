# Vibe Book

**Turn scattered notes, photos, and memories into a book worth holding — crafted with AI, governed by human taste.**

[简体中文](README.zh-CN.md) · [Read the Living Showcase (PDF)](https://files.seeedstudio.com/Chaihuo-Makerspace/MCV_Captains_Diary_Complete.pdf) · [How It Was Made](showcase/mcv-diary-making-of.md)

![Vibe Book Living Showcase — Born Wild: Chaihuo AI Basecamp Captain's Diary](docs/assets/hero-showcase.jpg)

---

## Start With a Real Book

Most publishing tools start by showing you an empty template. **Vibe Book** starts with a real book that survived hundreds of pages and dozens of revisions.

In 2026, a mobile AI makerspace van (*Chaihuo AI Basecamp · UNIT 00*) traveled **32,712 km** across **28 provinces and 70 cities** in **207 days**, hosting **108 public workshops**. Along the way, three rotating captains left behind **178 raw field diaries** and **3,499 unedited photos**.

Instead of dragging frames by hand in desktop layout software for months—or letting an LLM hallucinate a generic summary—we built an open-source, human-in-the-loop bookmaking craft around **Typst** and structured AI collaboration. From that single raw archive, the same workflow produced:

- **The Complete Interactive Commemorative Edition** — 488 pages, 8 volumes, 178 stops, 925 figures, 589 clickable links (linking every stop back to its original online diary), mirrored folios, and dual vector QR codes.
- **The Condensed Print-Candidate Edition** — 278 pages, 451 figures (444 at ≥300 PPI, zero below 240 PPI), distilled from the exact same source of truth.

> **Flip through the finished book first:**  
> 📖 **[Born Wild: Chaihuo AI Basecamp Captain's Diary (Complete Edition PDF)](https://files.seeedstudio.com/Chaihuo-Makerspace/MCV_Captains_Diary_Complete.pdf)**  
> 🔍 **Read the full production anatomy:** [How a 207-Day Journey Became a Book](showcase/mcv-diary-making-of.md)

---

## Why Vibe Book?

AI is great at drafting, organizing, and spotting mechanical errors—but terrible at quietly respecting your editorial taste across 300+ pages. Change one caption or swap one photo, and a naive pipeline silently shifts page numbers, crops someone's head off, or drops a link ten chapters away.

**Vibe Book** solves this with a simple division of labor:

- **You are the Editor-in-Chief & Art Director**: you set the trim size, typographic rhythm, visual rules, and final judgment on every human face and caption.
- **AI is your Tireless Associate Editor**: it structures raw material, proposes edits as reviewable plans, compiles Typst builds, and flags clipping, low-DPI images, broken links, or layout drift.
- **Every revision is inspectable and reversible**: raw sources stay read-only; every figure carries a stable ID; every change leaves a clear before/after proof.

---

## The Five Acts of Bookmaking

![The Five Acts of Bookmaking](docs/assets/five-acts-workflow.svg)

Whether you are making a 16-page zine, a family photo chronicle, a community yearbook, or a 400-page field manual, Vibe Book follows five clear stages:

1. **Act I · Preserve the Raw Truth (Ingest)**  
   Mirror your raw notes and original-resolution photos as read-only inputs. Never let AI rewrite your memories before you have seen the whole picture.
2. **Act II · Survey & Set the Voice (Survey)**  
   Audit what you actually have—word counts, authors, aspect ratios, missing captions—before touching layout. Lock your typographic rules and editorial voice first.
3. **Act III · Structured Weaving (Structure)**  
   Separate content, captions, image focus coordinates, and layout themes. One structured manuscript can compile into both an interactive digital edition and a condensed print-ready master.
4. **Act IV · Human-in-the-Loop Proofing (Review & Proof)**  
   Let scripts catch text overflow, white collage seams, EXIF rotation errors, low effective PPI, and cross-version layout shifts. Spend your human attention on contact sheets and visual taste.
5. **Act V · Reproducible Release (Release)**  
   Build dual outputs (screen interactive PDF + bleed print candidate) alongside a verifiable release record with page counts, figure counts, link checks, and SHA-256 checksums.

---

## Two Ways to Make Your First Book

![Two Ways In — Creator Agent-First vs Developer CLI-First](docs/assets/dual-entry-paths.svg)

### Path A · Creator Workflow (Agent-First, Zero CLI Required)

If you prefer directing an AI assistant (Claude Code, Gemini, Codex, Cursor, etc.) in plain language:

1. Drop your Markdown notes and photos into `starter/`.
2. Point your AI assistant to [`craft/AGENTS.md`](craft/AGENTS.md) and say:
   > *"Survey my notes and photos in `starter/`, build a first landscape photo-essay draft using the default theme, and render contact-sheet proofs for me to review."*
3. Review the rendered proofs like an art director:
   > *"Move the group photo focus up on page 6 so no one's head is clipped, shorten the caption on page 9, and show me a before/after proof."*

The assistant follows the operating contract in `craft/AGENTS.md`—generating structured edit plans, backing up prior states, running automated checks, and handing you clean comparison proofs.

### Path B · Developer & Studio Workflow (CLI-First)

If you want repeatable builds, custom Typst themes, and CI regression gates:

```bash
# Install the CLI (requires Typst >= 0.15)
pipx install vibebook

# Create a new book workspace from the starter kit
vibebook init my-book
cd my-book

# Compile PDF, run editorial/layout checks, and render proofs
vibebook build
vibebook review
vibebook proofs --pages 1-12

# Compare revisions without losing track when figures are added or removed
vibebook diff previous.pdf current.pdf --baseline review/figure-facts.json

# Package a verified release
vibebook release
```

---

## Repository Map

![Vibe Book Starter Preview — Weekend Field Notes](starter/assets/starter-preview.jpg)

```text
vibe-book/
├── showcase/                 # Living showcase: making-of anatomy of MCV Captain's Diary
├── craft/                    # Bookmaking philosophy, AGENTS.md, and AI co-editing prompts
├── studio/                   # Open-source engine: Python CLI, Typst themes, JSON Schemas
├── starter/                  # A clean, fully licensed 12-page starter book you can build in minutes
└── ASSETS.md                 # Transparent license inventory for starter assets & fonts
```

---

## Honest Boundaries

Vibe Book catches layout regressions, broken links, clipped text, and low-resolution crops—it does **not** replace human editorial judgment or your print shop's final press check. Factual accuracy, portrait/copyright clearance, CMYK color separation, ink limits, and physical press proofs remain human responsibilities.

## License

- **Code (`studio/`)**: MIT License
- **Methodology & Guides (`craft/`, `showcase/`)**: CC BY 4.0
- **Starter Assets & Fonts**: Individually licensed and documented in `ASSETS.md`
- **External Showcase PDF**: The linked *Chaihuo AI Basecamp Captain's Diary* PDF is shared publicly for reading and inspiration; its original manuscripts, photographs, and partner logos remain the property of their respective creators.
