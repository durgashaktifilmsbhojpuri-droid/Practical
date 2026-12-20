---
name: scanning-brand-authority
description: Use when checking how visible a brand is on the platforms AI models draw on, such as Reddit, YouTube, Wikipedia, and LinkedIn
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash
  - WebFetch
  - Write
---

# Scanning Brand Authority

## Core Insight

Brand mentions correlate approximately 3x more strongly with AI visibility than traditional backlinks. An Ahrefs study published in December 2025, analyzing 75,000 brands across AI search platforms, found that **unlinked brand mentions** -- references to a brand name without a hyperlink -- are a stronger predictor of whether AI systems cite and recommend a brand than Domain Rating or backlink count.

The critical finding: **the platform where the mention appears matters enormously.** Not all mentions are equal. A mention on YouTube or Reddit carries far more weight for AI citation than a mention on a low-authority blog, because AI training data and retrieval systems disproportionately index high-engagement platforms.

This inverts a core assumption of traditional SEO. In traditional SEO, a backlink from a high-DR site is the gold standard. In GEO, an unlinked mention on Reddit or a YouTube video description may be more valuable than a dofollow backlink from a DR 70 blog.

---

## Platform Importance Ranking for AI Citations

Read [references/platform-importance-ranking.md](references/platform-importance-ranking.md) first. It ranks each platform by how strongly its brand mentions correlate with AI citations and explains what to look for on each one.

---

## Composite Brand Authority Score

### Scoring Formula

| Platform | Weight | Rationale |
|---|---|---|
| YouTube Presence | 25% | Strongest correlation with AI citation (0.737) |
| Reddit Presence | 25% | Second strongest correlation; critical for product recommendations |
| Wikipedia / Wikidata | 20% | Entity recognition foundation; AI training data cornerstone |
| LinkedIn Authority | 15% | Professional authority signals; B2B relevance |
| Other Platforms | 15% | Supplementary signals from Quora, GitHub, news, forums, podcasts |

**Formula:**
```
Brand_Authority_Score = (YouTube * 0.25) + (Reddit * 0.25) + (Wikipedia * 0.20) + (LinkedIn * 0.15) + (Other * 0.15)
```

### Score Interpretation

| Score Range | Rating | Interpretation |
|---|---|---|
| 85-100 | Dominant | Brand is a well-recognized entity across AI platforms. Highly likely to be cited and recommended by AI systems. |
| 70-84 | Strong | Brand has solid cross-platform presence. AI systems likely recognize and cite it for relevant queries. |
| 50-69 | Moderate | Brand has presence on some platforms but gaps exist. AI citation is inconsistent. |
| 30-49 | Weak | Brand has limited platform presence. AI systems may not recognize it as a distinct entity. |
| 0-29 | Minimal | Brand has negligible platform presence. AI systems are unlikely to cite or recommend it. |

---

## Analysis Procedure

### Step 1: Identify Brand Information

Gather the following from the user or from the website:
- **Brand name** (exact spelling, including any official variants)
- **Founder/CEO name(s)**
- **Domain URL**
- **Industry/category**
- **Key products or services** (top 3)
- **Key competitors** (for comparison context)

### Step 2: Platform Scanning

For each platform, use WebFetch to search and assess presence:

**YouTube Check:**
1. Search: `[brand name] site:youtube.com`
2. Check: `youtube.com/@[brand-name]` or `youtube.com/c/[brand-name]` for official channel
3. Search: `"[brand name]" site:youtube.com` (exact match for mentions in descriptions)
4. Note: Channel subscriber count, video count, latest upload date, third-party mention count

**Reddit Check:**
1. Search: `[brand name] site:reddit.com`
2. Search: `"[brand name]" site:reddit.com` (exact match)
3. Check: `reddit.com/r/[brand-name]` for official subreddit
4. Check: `reddit.com/user/[brand-name]` for official account
5. Note: Thread count, dominant subreddits, sentiment (positive/negative/neutral), recommendation frequency

**Wikipedia Check (IMPORTANT — use BOTH methods to avoid false negatives):**

**Method 1 — Python API check (MOST RELIABLE, do this FIRST):**
```bash
python3 -c "
import requests, json
from urllib.parse import quote_plus
brand = '[Brand_Name]'
# Check Wikipedia API directly
api_url = f'https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={quote_plus(brand)}&format=json'
r = requests.get(api_url, headers={'User-Agent': 'GEO-Audit/1.0'}, timeout=15)
data = r.json()
results = data.get('query', {}).get('search', [])
if results and brand.lower() in results[0].get('title', '').lower():
    print(f'WIKIPEDIA PAGE EXISTS: {results[0][\"title\"]}')
    print(f'URL: https://en.wikipedia.org/wiki/{results[0][\"title\"].replace(\" \", \"_\")}')
else:
    print('No direct Wikipedia page found')
# Check Wikidata
wd_url = f'https://www.wikidata.org/w/api.php?action=wbsearchentities&search={quote_plus(brand)}&language=en&format=json'
r2 = requests.get(wd_url, headers={'User-Agent': 'GEO-Audit/1.0'}, timeout=15)
wd = r2.json()
entities = wd.get('search', [])
if entities:
    print(f'WIKIDATA ENTRY: {entities[0].get(\"id\", \"\")} — {entities[0].get(\"description\", \"\")}')
"
```

**Method 2 — Direct URL check (backup verification):**
1. WebFetch: `https://en.wikipedia.org/wiki/[Brand_Name]` — check if the page loads (not a redirect to search)
2. WebFetch: `https://en.wikipedia.org/wiki/[Founder_Name]` for founder article

**Method 3 — Search (least reliable, use only for supplemental info):**
1. Search: `[brand name] site:wikipedia.org`
2. Search: `[brand name] site:wikidata.org`

**CRITICAL:** Web search alone is NOT reliable for determining Wikipedia presence. ALWAYS run the Python API check first. If the API says a page exists, it exists — do not override this with a search result that fails to find it.

5. Note: Article existence, quality, edit history, Wikidata completeness

**LinkedIn Check:**
1. Search: `[brand name] site:linkedin.com`
2. Check: `linkedin.com/company/[brand-name]` for company page
3. Note: Follower count, post frequency, employee count listed, engagement levels

**Other Platforms:**
1. Search: `[brand name] site:quora.com`
2. Search: `[brand name] site:stackoverflow.com` (if technical brand)
3. Search: `[brand name] site:github.com` (if technical brand)
4. Search: `[brand name] site:news.ycombinator.com` (Hacker News)
5. Search: `"[brand name]"` broadly for news mentions (filter to last 6 months)
6. Note: Presence/absence and quality of mentions on each platform

### Step 3: Sentiment Assessment

For Reddit and other discussion platforms, assess sentiment by analyzing the most recent and most prominent mentions:

| Sentiment | Indicators |
|---|---|
| **Positive** | Recommendations ("I love [brand]," "We switched to [brand] and...", "Highly recommend"), upvoted mentions, positive comparison against competitors |
| **Neutral** | Factual mentions ("We use [brand] for...", "[Brand] offers..."), questions about the brand, balanced comparisons |
| **Negative** | Complaints ("Avoid [brand]", "[Brand] has terrible support"), downvoted recommendations, negative comparisons |
| **Mixed** | Combination of positive and negative. Note the ratio and primary themes. |

### Step 4: Competitive Comparison (Optional)

If competitors are identified, do a quick scan of their platform presence for context. This helps calibrate the score -- a brand with "moderate" Reddit presence in an industry where competitors have zero Reddit presence is relatively strong.

### Step 5: Score Calculation

1. Score each platform (0-100) using the rubrics above.
2. Apply weights to calculate the composite Brand Authority Score.
3. Identify the strongest and weakest platforms.
4. Generate specific, actionable recommendations for the weakest platforms.

---

## Output Format

Generate a file called `GEO-BRAND-MENTIONS.md`:

```markdown
# Brand Authority Report: [Brand Name]

**Analysis Date:** [Date]
**Brand:** [Brand Name]
**Domain:** [URL]
**Industry:** [Industry]

---

## Brand Authority Score: [X]/100 ([Rating])

### Platform Breakdown

| Platform | Score | Weight | Weighted | Status |
|---|---|---|---|---|
| YouTube | [X]/100 | 25% | [X] | [Active Channel / Mentioned / Absent] |
| Reddit | [X]/100 | 25% | [X] | [Active / Discussed / Absent] |
| Wikipedia | [X]/100 | 20% | [X] | [Article / Mentioned / Absent] |
| LinkedIn | [X]/100 | 15% | [X] | [Active / Basic / Absent] |
| Other Platforms | [X]/100 | 15% | [X] | [Summary] |
| **Total** | | | **[X]/100** | |

---

## Platform Detail

### YouTube ([X]/100)

**Official Channel:** [Yes/No] | [URL if exists]
**Subscribers:** [Count or N/A]
**Videos:** [Count or N/A]
**Last Upload:** [Date or N/A]
**Third-Party Mentions:** [Estimated count]
**Key Findings:**
- [Finding 1]
- [Finding 2]

### Reddit ([X]/100)

**Official Account:** [Yes/No] | [URL if exists]
**Own Subreddit:** [Yes/No] | [URL and member count if exists]
**Mention Volume:** [Estimated thread count]
**Primary Subreddits:** [List of subreddits where brand is discussed]
**Sentiment:** [Positive/Negative/Neutral/Mixed]
**Key Findings:**
- [Finding 1]
- [Finding 2]

### Wikipedia ([X]/100)

**Company Article:** [Yes/No] | [URL if exists]
**Founder Article:** [Yes/No] | [URL if exists]
**Wikidata Entry:** [Yes/No] | [Q-number if exists]
**Cited in Other Articles:** [Yes/No] | [Which articles]
**Key Findings:**
- [Finding 1]
- [Finding 2]

### LinkedIn ([X]/100)

**Company Page:** [Yes/No] | [URL if exists]
**Followers:** [Count or N/A]
**Post Frequency:** [Weekly/Monthly/Rare/Never]
**Key Findings:**
- [Finding 1]
- [Finding 2]

### Other Platforms ([X]/100)

| Platform | Presence | Notes |
|---|---|---|
| Quora | [Yes/No] | [Brief note] |
| Stack Overflow | [Yes/No] | [Brief note] |
| GitHub | [Yes/No] | [Brief note] |
| Hacker News | [Yes/No] | [Brief note] |
| News/Press | [Yes/No] | [Brief note] |
| Podcasts | [Yes/No] | [Brief note] |

---

## Recommendations

### Immediate Actions (Week 1-2)

1. **[Platform]:** [Specific action to take with expected impact]
2. **[Platform]:** [Specific action]

### Short-Term Strategy (Month 1-3)

1. **[Platform]:** [Strategy with tactics]
2. **[Platform]:** [Strategy with tactics]

### Long-Term Authority Building (Month 3-12)

1. **[Platform]:** [Long-term strategy]
2. **[Platform]:** [Long-term strategy]

---

## Competitive Context

[If competitors were analyzed, show a brief comparison table]

| Brand | YouTube | Reddit | Wikipedia | LinkedIn | Other | Total |
|---|---|---|---|---|---|---|
| [Subject Brand] | [X] | [X] | [X] | [X] | [X] | **[X]** |
| [Competitor 1] | [X] | [X] | [X] | [X] | [X] | **[X]** |
| [Competitor 2] | [X] | [X] | [X] | [X] | [X] | **[X]** |

## Key Takeaway

[1-2 sentence summary of the brand's AI visibility standing and the single most impactful action to take]
```

---

## Reference Data

### Correlation Strengths (Ahrefs Dec 2025, 75K Brands)

| Signal | Correlation with AI Citation | Traditional SEO Value |
|---|---|---|
| YouTube mentions | ~0.737 | Low (not a ranking factor) |
| Reddit mentions | High (exact coefficient not published) | Low |
| Wikipedia presence | High | Moderate (trust signal) |
| LinkedIn presence | Moderate | Low |
| Domain Rating | ~0.266 | Very High |
| Backlink count | ~0.266 | Very High |
| Organic traffic | Moderate | Very High |

**Key insight:** The signals that matter most for AI visibility (YouTube, Reddit) are almost irrelevant in traditional SEO, and the signals that matter most for traditional SEO (backlinks, DR) are weak predictors of AI visibility. This requires a fundamentally different optimization strategy.

### Platform-Specific Tips for Building Presence

**YouTube Quick Wins:**
- Create a channel and upload 3-5 explainer videos about your core topics.
- Ensure your brand name appears in video titles, descriptions, and spoken content.
- Pursue guest appearances on relevant industry YouTube channels.
- Create comparison or "alternatives" videos (these get cited by AI for comparison queries).

**Reddit Quick Wins:**
- Identify 3-5 subreddits where your target audience is active.
- Participate authentically (do not shill -- Reddit communities detect and punish this).
- Do an AMA if appropriate for your brand.
- Monitor and respond to mentions of your brand.
- Create genuinely helpful posts that naturally mention your brand's expertise.

**Wikipedia Strategy:**
- Hire a Wikipedia-knowledgeable consultant -- do NOT edit your own article (conflict of interest).
- Build notability through press coverage, academic citations, and industry recognition first.
- Ensure your Wikidata entry is complete even if you do not have a Wikipedia article.
- Contribute to industry-relevant articles where your brand can be naturally cited as a source.

**LinkedIn Quick Wins:**
- Optimize your company page with complete information and regular posting.
- Encourage leadership to post thought leadership content weekly.
- Publish LinkedIn articles on topics where your brand has unique expertise.
- Engage with industry discussions to increase brand visibility in professional contexts.
