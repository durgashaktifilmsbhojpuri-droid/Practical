---
name: exporting-report-pdf
description: Use when a finished GEO audit report (GEO-AUDIT-REPORT.md) needs to become a styled PDF for a client
version: 2.0.0
author: geo-seo-claude
tags: [geo, pdf, report, client-deliverable, professional]
allowed-tools: Read, Grep, Glob, Bash, Write
---

# Exporting Report PDF

> **Bundled files.** The helper scripts, templates, and schema files live in the `optimizing-ai-search` skill folder. Set `GEO_SKILL_DIR` to that folder's absolute path (in a plugin install: `<plugin>/skills/optimizing-ai-search`), for example `export GEO_SKILL_DIR=/absolute/path/to/skills/optimizing-ai-search`, and use the files by their absolute path from the project you are working in.

## Prerequisites

- **pandoc** — any OS (macOS: `brew install pandoc`; Debian/Ubuntu: `apt install pandoc`; Windows: `winget install JohnMacFarlane.Pandoc`)
- **Google Chrome** (or Chromium) — installed at the normal location for your OS. Step 4 shows the macOS, Linux, and Windows paths.
- **Internet access while generating the PDF** — the report template loads Google Fonts from the web.

No Python dependencies. No ReportLab. No JSON data wrangling.

## How It Works

1. Read `GEO-AUDIT-REPORT.md` in the current directory (created by `/optimizing-ai-search audit`)
2. Extract cover metadata from the report (brand name, domain, GEO score, date, locations)
3. Run `pandoc` with the bundled CSS + HTML template to produce a self-contained `GEO-REPORT.html`
4. Run Chrome headless to print the HTML to `GEO-REPORT.pdf`

The pandoc template (`$GEO_SKILL_DIR/templates/geo-report-template.html`) injects:
- A full-bleed dark navy cover section with the GEO score badge
- Per-section cover metadata (date, business type, locations, platform)
- JavaScript that runs inside Chrome before printing to color-code score cells and severity-tag finding sections

## Workflow

### Step 1: Check for audit report

Look for `GEO-AUDIT-REPORT.md` in the current directory. If absent, tell the user to run `/optimizing-ai-search audit <url>` first.

### Step 2: Extract cover metadata from the report

Read the top of `GEO-AUDIT-REPORT.md` and extract:

| Field | Where to find it |
|---|---|
| `brand_name` | First H1 title (after "GEO Audit Report:") |
| `domain` | Second bold line (e.g. `**Domain:** alexamediasolutions.com`) |
| `geo_score` | Line matching `## Overall GEO Score: XX / 100` |
| `score_label` | Word after the score on that same line (e.g. "Poor", "Fair", "Good") |
| `date` | `**Audit Date:**` line |
| `business_type` | `**Business Type:**` line |
| `locations` | `**Locations:**` line |
| `platform` | `**CMS:**` line |

### Step 3: Run pandoc

```bash
pandoc GEO-AUDIT-REPORT.md \
  --to html5 \
  --standalone \
  --embed-resources \
  --template $GEO_SKILL_DIR/templates/geo-report-template.html \
  --css $GEO_SKILL_DIR/templates/geo-report-style.css \
  --metadata title="GEO Audit Report — <brand_name>" \
  --metadata brand_name="<brand_name>" \
  --metadata domain="<domain>" \
  --metadata geo_score="<geo_score>" \
  --metadata score_label="<score_label>" \
  --metadata date="<date>" \
  --metadata business_type="<business_type>" \
  --metadata locations="<locations>" \
  --metadata platform="<platform>" \
  -o GEO-REPORT.html
```

Replace `<field>` placeholders with values extracted in Step 2. If a field is not found in the report, omit that `--metadata` flag — the template has sensible defaults.

### Step 4: Run Chrome headless

Pick the Chrome path for your operating system, then run Chrome:

```bash
# macOS
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# Linux: uncomment one of these
# CHROME="$(command -v google-chrome || command -v chromium || command -v chromium-browser)"
# Windows (Git Bash or WSL): uncomment this
# CHROME="/c/Program Files/Google/Chrome/Application/chrome.exe"

"$CHROME" \
  --headless=new \
  --disable-gpu \
  --no-sandbox \
  --print-to-pdf="$(pwd)/GEO-REPORT.pdf" \
  --print-to-pdf-no-header \
  --no-pdf-header-footer \
  --virtual-time-budget=5000 \
  "file://$(pwd)/GEO-REPORT.html"
```

### Step 5: Report completion

Tell the user:
- `GEO-REPORT.pdf` was generated in the current directory
- File size
- Optionally: open `GEO-REPORT.pdf` in your PDF viewer to preview it

## What the PDF Contains

- **Cover page** — Dark navy gradient, brand name, domain, GEO score badge (colored by score), audit date, business type, locations, CMS platform
- **Score tables** — Cells containing `XX/100` are color-coded: ≥80 green, ≥65 blue, ≥50 amber, ≥35 orange, <35 red
- **Finding sections** — `h3` headings containing "Critical / High / Medium / Low" get severity-colored left-border callout blocks (red / orange / yellow / green)
- **Section page breaks** — Major sections (High Priority, 90-Day Roadmap, Component Score Summary, Generated Schema) break to new pages automatically
- **Code blocks** — JSON schema templates render with dark theme monospace styling
- **Page footer** — Brand name · GEO Audit · date + page numbers (via CSS `@page`)

## Customizing the Report

- **Colors / typography** — Edit `$GEO_SKILL_DIR/templates/geo-report-style.css`
- **Cover layout** — Edit `$GEO_SKILL_DIR/templates/geo-report-template.html`
- **Score thresholds for color-coding** — Edit the `scoreColor()` function in the template's `<script>` block
- **Which sections get page breaks** — Edit the `breakBefore` array in the template's `<script>` block

## Troubleshooting

| Problem | Fix |
|---|---|
| `pandoc: command not found` | Install pandoc for your OS (`brew install pandoc`, `apt install pandoc`, or `winget install JohnMacFarlane.Pandoc`) |
| Chrome not found | Set `CHROME` to the Chrome or Chromium path for your OS (see Step 4) |
| PDF is blank / empty | Increase `--virtual-time-budget` to 8000 |
| Cover metadata missing | Check GEO-AUDIT-REPORT.md has the standard header format |
| Fonts not loading | The template loads Google Fonts from the internet; check the connection. System fonts are used as fallback. |
