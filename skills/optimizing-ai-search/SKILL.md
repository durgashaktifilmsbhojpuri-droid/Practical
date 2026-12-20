---
name: optimizing-ai-search
description: Use when the user wants a website analyzed or improved for AI search visibility (GEO) or SEO: whether ChatGPT, Claude, Perplexity, Gemini, or Google AI Overviews can find and cite it
allowed-tools: Read, Grep, Glob, Bash, WebFetch, Write
---

# Optimizing AI Search

> **Bundled files.** The helper scripts, templates, and schema files live in the `optimizing-ai-search` skill folder. Set `GEO_SKILL_DIR` to that folder's absolute path (in a plugin install: `<plugin>/skills/optimizing-ai-search`), for example `export GEO_SKILL_DIR=/absolute/path/to/skills/optimizing-ai-search`, and use the files by their absolute path from the project you are working in.

> **Philosophy:** GEO-first, SEO-supported. AI search is eating traditional search.
> This tool optimizes for where traffic is going, not where it was.

---

## Quick Reference

| Command | What It Does |
|---------|-------------|
| `/optimizing-ai-search audit <url>` | Full GEO + SEO audit with parallel subagents |
| `/optimizing-ai-search page <url>` | Deep single-page GEO analysis |
| `/optimizing-ai-search citability <url>` | Score content for AI citation readiness |
| `/optimizing-ai-search crawlers <url>` | Check AI crawler access (robots.txt analysis) |
| `/optimizing-ai-search llmstxt <url>` | Analyze or generate llms.txt file |
| `/optimizing-ai-search brands <url>` | Scan brand mentions across AI-cited platforms |
| `/optimizing-ai-search platforms <url>` | Platform-specific optimization (ChatGPT, Perplexity, Google AIO) |
| `/optimizing-ai-search schema <url>` | Detect, validate, and generate structured data |
| `/optimizing-ai-search technical <url>` | Traditional technical SEO audit |
| `/optimizing-ai-search content <url>` | Content quality and E-E-A-T assessment |
| `/optimizing-ai-search report <url>` | Generate client-ready GEO deliverable |
| `/optimizing-ai-search report-pdf <url>` | Generate professional PDF report with charts and scores |
| `/optimizing-ai-search quick <url>` | 60-second GEO visibility snapshot |
| `/optimizing-ai-search prospect <cmd>` | CRM-lite: manage prospects through the sales pipeline |
| `/optimizing-ai-search proposal <domain>` | Auto-generate client proposal from audit data |
| `/optimizing-ai-search compare <domain>` | Monthly delta report: show score improvements to client |

---

## Market Context (Why GEO Matters)

| Metric | Value | Source |
|--------|-------|--------|
| GEO services market (2025) | $850M-$886M | Yahoo Finance / Superlines |
| Projected GEO market (2031) | $7.3B (34% CAGR) | Industry analysts |
| AI-referred sessions growth | +527% (Jan-May 2025) | SparkToro |
| AI traffic conversion vs organic | 4.4x higher | Industry data |
| Google AI Overviews reach | 1.5B users/month, 200+ countries | Google |
| ChatGPT weekly active users | 900M+ | OpenAI |
| Perplexity monthly queries | 500M+ | Perplexity |
| Gartner: search traffic drop by 2028 | -50% | Gartner |
| Marketers investing in GEO | Only 23% | Industry surveys |
| Brand mentions vs backlinks for AI | 3x stronger correlation | Ahrefs (Dec 2025) |

---

## Orchestration Logic

### Full Audit (`/optimizing-ai-search audit <url>`)

**Phase 1: Discovery (Sequential)**
1. Fetch homepage HTML (curl or WebFetch)
2. Detect business type (SaaS, Local, E-commerce, Publisher, Agency, Other)
3. Extract key pages from sitemap.xml or internal links (up to 50 pages)

**Phase 2: Parallel Analysis (Delegate to Subagents)**
Launch these 5 subagents simultaneously:

| Subagent | Defined in | Responsibility |
|----------|------|---------------|
| ai-visibility-analyst | inline in `assessing-ai-visibility` | GEO audit, citability, AI crawlers, llms.txt, brand mentions |
| platform-analyst | inline in `assessing-ai-visibility` | Platform-specific optimization (ChatGPT, Perplexity, Google AIO) |
| inspecting-technical-seo | inline in `assessing-ai-visibility` | Technical SEO, Core Web Vitals, crawlability, indexability |
| evaluating-content-eeat | inline in `assessing-ai-visibility` | Content quality, E-E-A-T, readability, AI content detection |
| structuring-schema-markup | inline in `assessing-ai-visibility` | Schema markup detection, validation, generation |

**Phase 3: Synthesis (Sequential)**
1. Collect all subagent reports
2. Calculate composite GEO Score (0-100)
3. Generate prioritized action plan
4. Output client-ready report

### Scoring Methodology

| Category | Weight | Measured By |
|----------|--------|-------------|
| AI Citability & Visibility | 25% | Passage scoring, answer block quality, AI crawler access |
| Brand Authority Signals | 20% | Mentions on Reddit, YouTube, Wikipedia, LinkedIn; entity presence |
| Content Quality & E-E-A-T | 20% | Expertise signals, original data, author credentials |
| Technical Foundations | 15% | SSR, Core Web Vitals, crawlability, mobile, security |
| Structured Data | 10% | Schema completeness, JSON-LD validation, rich result eligibility |
| Platform Optimization | 10% | Platform-specific readiness (Google AIO, ChatGPT, Perplexity) |

---

## Business Type Detection

Analyze homepage for patterns:

| Type | Signals |
|------|---------|
| **SaaS** | Pricing page, "Sign up", "Free trial", "/app", "/dashboard", API docs |
| **Local Service** | Phone number, address, "Near me", Google Maps embed, service area |
| **E-commerce** | Product pages, cart, "Add to cart", price elements, product schema |
| **Publisher** | Blog, articles, bylines, publication dates, article schema |
| **Agency** | Portfolio, case studies, "Our services", client logos, testimonials |
| **Other** | Default — apply general GEO best practices |

Adjust recommendations based on detected type. Local businesses need LocalBusiness schema and Google Business Profile optimization. SaaS needs SoftwareApplication schema and comparison page strategy. E-commerce needs Product schema and review aggregation.

---

## Sub-Skills (14 Specialized Components)

| # | Skill | Directory | Purpose |
|---|-------|-----------|---------|
| 1 | assessing-ai-visibility | `skills/assessing-ai-visibility/` | Full audit orchestration and scoring |
| 2 | scoring-ai-citability | `skills/scoring-ai-citability/` | Passage-level AI citation readiness |
| 3 | mapping-ai-crawler-access | `skills/mapping-ai-crawler-access/` | AI crawler access and robots.txt |
| 4 | crafting-llms-txt | `skills/crafting-llms-txt/` | llms.txt standard analysis and generation |
| 5 | scanning-brand-authority | `skills/scanning-brand-authority/` | Brand presence on AI-cited platforms |
| 6 | tuning-for-ai-platforms | `skills/tuning-for-ai-platforms/` | Platform-specific AI search optimization |
| 7 | structuring-schema-markup | `skills/structuring-schema-markup/` | Structured data for AI discoverability |
| 8 | inspecting-technical-seo | `skills/inspecting-technical-seo/` | Technical SEO foundations |
| 9 | evaluating-content-eeat | `skills/evaluating-content-eeat/` | Content quality and E-E-A-T |
| 10 | compiling-client-report | `skills/compiling-client-report/` | Client-ready deliverable generation |
| 11 | managing-prospect-pipeline | `skills/managing-prospect-pipeline/` | CRM-lite prospect and client pipeline management |
| 12 | drafting-service-proposals | `skills/drafting-service-proposals/` | Auto-generate client proposals from audit data |
| 13 | comparing-monthly-progress | `skills/comparing-monthly-progress/` | Monthly delta tracking and progress reports |
| 14 | exporting-report-pdf | `skills/exporting-report-pdf/` | Styled PDF export of an audit report |

---

## Subagents (5 Parallel Workers)

The five workers are described inline in `assessing-ai-visibility` (Phase 2); no separate agent files are needed.

| Agent | Defined in | Skills Used |
|-------|------|-------------|
| ai-visibility-analyst | inline in `assessing-ai-visibility` | scoring-ai-citability, mapping-ai-crawler-access, crafting-llms-txt, scanning-brand-authority |
| platform-analyst | inline in `assessing-ai-visibility` | tuning-for-ai-platforms |
| inspecting-technical-seo | inline in `assessing-ai-visibility` | inspecting-technical-seo |
| evaluating-content-eeat | inline in `assessing-ai-visibility` | evaluating-content-eeat |
| structuring-schema-markup | inline in `assessing-ai-visibility` | structuring-schema-markup |

---

## Output Files

All commands generate structured output:

| Command | Output File |
|---------|------------|
| `/optimizing-ai-search audit` | `GEO-AUDIT-REPORT.md` |
| `/optimizing-ai-search page` | `GEO-PAGE-ANALYSIS.md` |
| `/optimizing-ai-search citability` | `GEO-CITABILITY-SCORE.md` |
| `/optimizing-ai-search crawlers` | `GEO-CRAWLER-ACCESS.md` |
| `/optimizing-ai-search llmstxt` | `llms.txt` (ready to deploy) |
| `/optimizing-ai-search brands` | `GEO-BRAND-MENTIONS.md` |
| `/optimizing-ai-search platforms` | `GEO-PLATFORM-OPTIMIZATION.md` |
| `/optimizing-ai-search schema` | `GEO-SCHEMA-REPORT.md` + generated JSON-LD |
| `/optimizing-ai-search technical` | `GEO-TECHNICAL-AUDIT.md` |
| `/optimizing-ai-search content` | `GEO-CONTENT-ANALYSIS.md` |
| `/optimizing-ai-search report` | `GEO-CLIENT-REPORT.md` (presentation-ready) |
| `/optimizing-ai-search report-pdf` | `GEO-REPORT.pdf` (professional PDF with charts) |
| `/optimizing-ai-search quick` | Inline summary (no file) |
| `/optimizing-ai-search prospect` | Updates `~/.geo-prospects/prospects.json` |
| `/optimizing-ai-search proposal` | `~/.geo-prospects/proposals/<domain>-proposal-<date>.md` |
| `/optimizing-ai-search compare` | `~/.geo-prospects/reports/<domain>-monthly-<YYYY-MM>.md` |

---

## PDF Report Generation

The `/optimizing-ai-search report-pdf <url>` command converts `GEO-AUDIT-REPORT.md` into a styled, client-ready PDF.

### Requirements
- **pandoc** — `brew install pandoc`
- **Google Chrome** — `/Applications/Google Chrome.app/` (standard Mac install)

No Python dependencies required for PDF generation.

### What the PDF Includes
- **Cover page** — dark navy gradient, GEO score badge, brand/domain/date/location metadata
- **Color-coded score tables** — cells with `XX/100` values are automatically colored green/blue/amber/orange/red
- **Severity-tagged findings** — Critical/High/Medium/Low sections get colored left-border callout blocks
- **Section page breaks** — major sections break to new pages automatically
- **Styled code blocks** — JSON schema templates render with dark monospace theme

### Templates
Bundled at `$GEO_SKILL_DIR/templates/`:
- `geo-report-style.css` — stylesheet (edit colors, fonts, layout here)
- `geo-report-template.html` — pandoc HTML template (edit cover fields here)

### Workflow
1. Run `/optimizing-ai-search audit <url>` to produce `GEO-AUDIT-REPORT.md`
2. Run `/optimizing-ai-search report-pdf` — extracts metadata from the report and runs:
   ```bash
   pandoc GEO-AUDIT-REPORT.md \
     --to html5 --standalone --embed-resources \
     --template $GEO_SKILL_DIR/templates/geo-report-template.html \
     --css $GEO_SKILL_DIR/templates/geo-report-style.css \
     --metadata brand_name="..." --metadata geo_score="..." \
     -o GEO-REPORT.html

   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless=new --disable-gpu --no-sandbox \
     --print-to-pdf="$(pwd)/GEO-REPORT.pdf" \
     --print-to-pdf-no-header --no-pdf-header-footer \
     --virtual-time-budget=5000 \
     "file://$(pwd)/GEO-REPORT.html"
   ```
3. Output: `GEO-REPORT.pdf` in the current directory

---

## Quality Gates

- **Crawl limit:** Max 50 pages per audit (focus on quality over quantity)
- **Timeout:** 30 seconds per page fetch
- **Rate limiting:** 1-second delay between requests, max 5 concurrent
- **Robots.txt:** Always respect, always check
- **Duplicate detection:** Skip pages with >80% content similarity

---

## Quick Start Examples

```
# Full GEO audit of a website
/optimizing-ai-search audit https://example.com

# Check if AI bots can see your site
/optimizing-ai-search crawlers https://example.com

# Score a specific page for AI citability
/optimizing-ai-search citability https://example.com/blog/best-article

# Generate an llms.txt file for your site
/optimizing-ai-search llmstxt https://example.com

# Get a 60-second visibility snapshot
/optimizing-ai-search quick https://example.com

# Generate a client-ready report
/optimizing-ai-search report https://example.com
```
