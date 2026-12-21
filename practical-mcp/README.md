# GEO MCP Server

MCP server (Model Context Protocol) for the Practical AI-search (GEO) skills. It lives in its own folder and does not change the Practical plugin files.

The server gives any MCP client:

- **20 tools**: web fetch, robots.txt, llms.txt, sitemap, citability, brand scan, skill file reader, and prospect CRM.
- **33 skill prompts**: all Practical skills, by the same name (15 GEO + 18 core).
- **Resources**: skill index, each `SKILL.md`, schema templates, and report templates.

## Folder structure

```
practical-mcp/
├── run.py                  # launcher for MCP clients
├── requirements.txt        # pinned dependencies
├── practical_mcp/
│   ├── __init__.py
│   ├── __main__.py         # CLI entry: python -m practical_mcp
│   ├── config.py           # paths, env vars, the 15 skill names
│   ├── skills.py           # loads SKILL.md files, safe file reader
│   ├── tools.py            # tool logic (wraps skills/optimizing-ai-search/scripts)
│   └── server.py           # MCP server wiring: tools, prompts, resources
└── tests/
    ├── conftest.py
    └── test_server.py
```

The server reads existing files from the repo. It does not copy them:

- `skills/optimizing-ai-search/scripts/*.py`, `schema/`, `templates/`
- `skills/<skill>/SKILL.md` for all 15 GEO skills

## Setup

Python 3.10 or newer is needed.

```bash
cd practical-mcp
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Run the server (stdio):

```bash
.venv/bin/python run.py
```

Or from the `practical-mcp` folder:

```bash
.venv/bin/python -m practical_mcp
```

For a remote/team use, run with streamable HTTP:

```bash
.venv/bin/python run.py --transport streamable-http
```

## MCP client config

Use the absolute path of `run.py` and the venv Python. Examples:

**Claude Desktop** (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "geo": {
      "command": "/abs/path/Practical/practical-mcp/.venv/bin/python",
      "args": ["/abs/path/Practical/practical-mcp/run.py"]
    }
  }
}
```

**Cursor** (`.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "geo": {
      "command": "/abs/path/Practical/practical-mcp/.venv/bin/python",
      "args": ["/abs/path/Practical/practical-mcp/run.py"]
    }
  }
}
```

**Codex** (`~/.codex/config.toml`):

```toml
[mcp_servers.geo]
command = "/abs/path/Practical/practical-mcp/.venv/bin/python"
args = ["/abs/path/Practical/practical-mcp/run.py"]
```

**Claude Code**:

```bash
claude mcp add geo -- /abs/path/Practical/practical-mcp/.venv/bin/python /abs/path/Practical/practical-mcp/run.py
```

## Tools

| Tool | What it returns |
|---|---|
| `fetch_page` | Page data: status, headers, title, meta tags, headings, links, structured data, SSR flag. Text cut at `max_text_chars`. |
| `fetch_robots_txt` | robots.txt data and AI crawler access. |
| `fetch_llms_txt` | Presence and content of `/llms.txt` and `/llms-full.txt`. |
| `crawl_sitemap` | Page URLs from sitemap and internal links. Max 50 pages. |
| `extract_content_blocks` | Page content split into heading and text blocks. |
| `score_page_citability` | Citability score 0-100 and the best and worst passages. |
| `validate_llms_txt` | Format check of `/llms.txt`. |
| `generate_llms_txt` | Ready-to-deploy `llms.txt` and `llms-full.txt`. |
| `scan_brand` | Brand presence on YouTube, Reddit, Wikipedia, LinkedIn, and more. |
| `list_geo_skills` | All 15 skills with their prompt names and resource URIs. |
| `list_geo_skill_files` | Files inside one skill folder. |
| `read_geo_skill_file` | One text file inside a skill folder. |
| `list_prospects` | CRM list, optional status filter. |
| `get_prospect` | One full prospect record. |
| `add_prospect` | New prospect as a `lead`. |
| `add_prospect_note` | Add a dated note. |
| `update_prospect_status` | Move to `lead`, `qualified`, `proposal`, `won`, or `lost`. |
| `mark_prospect_won` | Set status `won` and the monthly value. |
| `mark_prospect_lost` | Set status `lost` and save the reason. |
| `pipeline_summary` | Count per status, committed monthly revenue, and open pipeline value. |

## Skills (prompts and resources)

All 33 Practical skills are prompts with the same names (15 GEO + 18 core):

`optimizing-ai-search` (master), `assessing-ai-visibility`, `scoring-ai-citability`, `mapping-ai-crawler-access`, `crafting-llms-txt`, `scanning-brand-authority`, `tuning-for-ai-platforms`, `structuring-schema-markup`, `inspecting-technical-seo`, `evaluating-content-eeat`, `compiling-client-report`, `exporting-report-pdf`, `managing-prospect-pipeline`, `drafting-service-proposals`, `comparing-monthly-progress`.

Resources:

- `practical://skills` — JSON index of all 15 skills.
- `practical://skills/<name>` — full `SKILL.md` text.
- `practical://schemas/<file>` — bundled JSON-LD templates, for example `organization.json`.
- `practical://templates/<file>` — `geo-report-template.html`, `geo-report-style.css`.

The master skill prompt and `assessing-ai-visibility` still describe the full audit workflow and the 5 parallel subagents. The MCP tools give the data. The model still writes the analysis, report, proposal, and comparison.

## Environment variables

| Variable | Default | Use |
|---|---|---|
| `PRACTICAL_MCP_SKILLS_DIR` | `<repo>/skills` | Folder that holds all skill folders. |
| `GEO_PROSPECTS_DIR` | `~/.geo-prospects` | CRM data folder. |
| `PRACTICAL_MCP_ALLOW_LOCAL_URLS` | off | Tests only. Allows localhost and private IP URLs. |
| `PRACTICAL_MCP_TRANSPORT` | `stdio` | Default transport. |

## Tests

```bash
cd practical-mcp
.venv/bin/pip install pytest
.venv/bin/python -m pytest -q
```

The tests start a local sample site, then check tool listing, prompts, resources, web tools, URL guard, and CRM.

## Limits

- **URL guard:** only public `http` and `https` URLs are allowed. Localhost and private IPs are blocked. Redirects to private addresses are not checked again.
- **SSRF note:** do not expose streamable HTTP mode to untrusted users without extra network controls.
- **Output size:** page text and sitemap results are capped. MCP output goes into the model context.
- **PDF export:** `exporting-report-pdf` is a skill prompt only. It needs `pandoc` and Google Chrome on the machine that runs it.
- **Attribution:** the reused scripts come from `skills/optimizing-ai-search/NOTICE.md` and `LICENSE-geo-seo-claude`. Keep them.
