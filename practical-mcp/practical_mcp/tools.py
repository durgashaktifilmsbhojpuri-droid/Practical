"""Tool logic for the GEO MCP server.

The web and analysis tools reuse the scripts in
`skills/optimizing-ai-search/scripts`. The CRM tools manage the JSON store in
`~/.geo-prospects/prospects.json` (or GEO_PROSPECTS_DIR).
"""

from __future__ import annotations

import importlib.util
import ipaddress
import json
import os
import re
import socket
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from . import skills as skills_mod
from .config import geo_skill_dir, prospects_dir

VALID_PROSPECT_STATUSES = ("lead", "qualified", "proposal", "won", "lost")
SCRIPT_CACHE: dict[str, object] = {}


# ── Script loading ────────────────────────────────────────────────────


def _load_script(filename: str):
    path = (geo_skill_dir() / "scripts" / filename).resolve()
    key = str(path)
    if key in SCRIPT_CACHE:
        return SCRIPT_CACHE[key]
    if not path.is_file():
        raise FileNotFoundError(f"GEO script not found: {path}")
    module_name = f"practical_mcp_script_{path.stem}_{abs(hash(key))}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load GEO script: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    SCRIPT_CACHE[key] = module
    return module


# ── URL guard ─────────────────────────────────────────────────────────


def _allow_local_urls() -> bool:
    return os.environ.get("PRACTICAL_MCP_ALLOW_LOCAL_URLS", "").lower() in ("1", "true", "yes")


def validate_url(url: str) -> str:
    """Allow only public http(s) URLs. Blocks localhost and private networks."""
    if not isinstance(url, str) or not url.strip():
        raise ValueError("url is required.")
    url = url.strip()
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only http and https URLs are allowed.")
    host = parsed.hostname
    if not host:
        raise ValueError("URL has no host name.")
    if _allow_local_urls():
        return url
    try:
        infos = socket.getaddrinfo(host, parsed.port or None, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise ValueError(f"Could not resolve host: {host}") from exc
    for info in infos:
        ip = ipaddress.ip_address(info[4][0].split("%")[0])
        if not ip.is_global:
            raise ValueError(
                f"Host {host} resolves to a non-public address. Only public websites are allowed."
            )
    return url


def _clamp(value: int, low: int, high: int) -> int:
    return max(low, min(int(value), high))


# ── Web and analysis tools ────────────────────────────────────────────


def fetch_page(
    url: str,
    timeout: int = 30,
    max_text_chars: int = 20000,
    max_links: int = 100,
) -> dict:
    """Fetch one page and return HTML analysis: title, meta tags, headings, structured data, links, SSR flag. Text is cut at max_text_chars; link lists are cut at max_links."""
    url = validate_url(url)
    module = _load_script("fetch_page.py")
    data = module.fetch_page(url, timeout=_clamp(timeout, 1, 60))
    text = data.get("text_content")
    if isinstance(text, str) and len(text) > max_text_chars:
        data["text_content"] = text[: max(0, int(max_text_chars))]
        data["text_content_truncated"] = True
    for key in ("internal_links", "external_links"):
        links = data.get(key)
        if isinstance(links, list) and len(links) > max_links:
            data[key] = links[: max(0, int(max_links))]
            data[f"{key}_truncated"] = True
    return data


def fetch_robots_txt(url: str, timeout: int = 15) -> dict:
    """Read robots.txt for a site and check which AI crawlers (GPTBot, ClaudeBot, PerplexityBot, and others) are allowed or blocked."""
    url = validate_url(url)
    return _load_script("fetch_page.py").fetch_robots_txt(
        url, timeout=_clamp(timeout, 1, 60)
    )


def fetch_llms_txt(url: str, timeout: int = 15) -> dict:
    """Check whether /llms.txt and /llms-full.txt exist for a site and return their content."""
    url = validate_url(url)
    return _load_script("fetch_page.py").fetch_llms_txt(
        url, timeout=_clamp(timeout, 1, 60)
    )


def crawl_sitemap(url: str, max_pages: int = 50, timeout: int = 15) -> dict:
    """Find page URLs from sitemap.xml and internal links. Max 50 pages to keep the output small."""
    url = validate_url(url)
    pages = _load_script("fetch_page.py").crawl_sitemap(
        url, max_pages=_clamp(max_pages, 1, 50), timeout=_clamp(timeout, 1, 60)
    )
    return {"url": url, "pages": pages, "count": len(pages)}


def extract_content_blocks(url: str, timeout: int = 30) -> dict:
    """Fetch a page and split the main content into blocks (heading plus text). Use it to review page passages."""
    url = validate_url(url)
    module = _load_script("fetch_page.py")
    try:
        response = module.requests.get(
            url, headers=module.DEFAULT_HEADERS, timeout=_clamp(timeout, 1, 60)
        )
        response.raise_for_status()
    except Exception as exc:  # noqa: BLE001 - report fetch errors as data
        return {"url": url, "error": f"Failed to fetch page: {exc}"}
    blocks = module.extract_content_blocks(response.text)
    return {"url": url, "blocks": blocks, "count": len(blocks)}


def score_page_citability(
    url: str,
    include_all_blocks: bool = False,
    max_blocks: int = 50,
) -> dict:
    """Score a page for AI citation readiness (0-100): passage length, answer-block quality, self-containment, statistics. Returns top and bottom passages; all_blocks is cut to max_blocks unless include_all_blocks is true."""
    url = validate_url(url)
    result = _load_script("citability_scorer.py").analyze_page_citability(url)
    blocks = result.get("all_blocks")
    if isinstance(blocks, list) and not include_all_blocks:
        limit = _clamp(max_blocks, 0, 200)
        if len(blocks) > limit:
            result["all_blocks"] = blocks[:limit]
            result["all_blocks_truncated"] = True
    return result


def validate_llms_txt(url: str) -> dict:
    """Check /llms.txt for a site: presence, required sections (H1 title, summary, link groups), and format issues."""
    url = validate_url(url)
    return _load_script("llmstxt_generator.py").validate_llmstxt(url)


def generate_llms_txt(url: str, max_pages: int = 30) -> dict:
    """Build a ready-to-deploy llms.txt and llms-full.txt for a site from crawled pages. Max 50 pages."""
    url = validate_url(url)
    return _load_script("llmstxt_generator.py").generate_llmstxt(
        url, max_pages=_clamp(max_pages, 1, 50)
    )


def scan_brand(brand_name: str, domain: str | None = None) -> dict:
    """Scan a brand's presence on platforms that AI models cite: YouTube, Reddit, Wikipedia, LinkedIn, and others. Give the brand name and, if known, its domain."""
    if not isinstance(brand_name, str) or not brand_name.strip():
        raise ValueError("brand_name is required.")
    return _load_script("brand_scanner.py").generate_brand_report(
        brand_name.strip(), domain.strip() if isinstance(domain, str) and domain.strip() else None
    )


# ── Skill tools ───────────────────────────────────────────────────────


def list_geo_skills() -> dict:
    """List all Practical skills (33) with their names, descriptions, prompt names, and resource URIs."""
    skills = skills_mod.discover_skills()
    return {
        "count": len(skills),
        "skills": [
            {
                "name": skill["name"],
                "description": skill["description"],
                "prompt": skill["name"],
                "resource": f"practical://skills/{skill['name']}",
            }
            for skill in skills
        ],
    }


def list_geo_skill_files(skill: str) -> dict:
    """List files inside one GEO skill folder (SKILL.md, references, scripts, schema, templates)."""
    files = skills_mod.list_skill_files(skill)
    return {"skill": skill, "count": len(files), "files": files}


def read_geo_skill_file(skill: str, file_path: str) -> dict:
    """Read one text file inside a GEO skill folder. file_path is relative to the skill folder, for example references/speed-agent-readiness-indexnow.md."""
    content = skills_mod.read_skill_file(skill, file_path)
    return {"skill": skill, "file_path": file_path, "content": content}


# ── CRM tools ─────────────────────────────────────────────────────────


def _crm_path() -> Path:
    return prospects_dir() / "prospects.json"


def _today() -> str:
    return date.today().isoformat()


def _load_prospects() -> list[dict]:
    path = _crm_path()
    if not path.is_file():
        return []
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError(f"CRM file must contain a JSON list: {path}")
    return data


def _save_prospects(prospects: list[dict]) -> None:
    path = _crm_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(
        json.dumps(prospects, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    os.replace(tmp, path)


def _norm_domain(value: str) -> str:
    text = value.strip().lower()
    if "://" in text:
        text = urlparse(text).netloc or text
    text = text.split("/", 1)[0].split("?", 1)[0]
    if text.startswith("www."):
        text = text[4:]
    if not text or " " in text or "." not in text or not re.fullmatch(r"[a-z0-9.-]+", text):
        raise ValueError(f"Invalid domain: {value!r}")
    return text


def _company_from_domain(domain: str) -> str:
    label = domain.split(".", 1)[0]
    words = [part for part in re.split(r"[-_]+", label) if part]
    return " ".join(word.capitalize() for word in words) or domain


def _next_id(prospects: list[dict]) -> str:
    highest = 0
    for record in prospects:
        match = re.fullmatch(r"PRO-(\d+)", str(record.get("id", "")))
        if match:
            highest = max(highest, int(match.group(1)))
    return f"PRO-{highest + 1:03d}"


def _find_prospect(prospects: list[dict], id_or_domain: str) -> dict:
    needle = str(id_or_domain).strip().lower()
    if not needle:
        raise ValueError("id_or_domain is required.")
    domain_needle = needle
    if "://" in domain_needle:
        domain_needle = (urlparse(domain_needle).netloc or domain_needle).lower()
    if domain_needle.startswith("www."):
        domain_needle = domain_needle[4:]
    domain_needle = domain_needle.rstrip("/")
    for record in prospects:
        if str(record.get("id", "")).lower() == needle:
            return record
        if str(record.get("domain", "")).lower() == domain_needle:
            return record
    raise ValueError(f"No prospect found for: {id_or_domain}")


def _add_note(record: dict, text: str) -> None:
    record.setdefault("notes", []).append({"date": _today(), "text": text})
    record["updated_at"] = _today()


def list_prospects(status: str | None = None) -> dict:
    """List CRM prospects with a short summary. Optional status filter: lead, qualified, proposal, won, lost."""
    prospects = _load_prospects()
    if status:
        wanted = status.strip().lower()
        if wanted not in VALID_PROSPECT_STATUSES:
            raise ValueError(
                f"Invalid status {status!r}. Use one of: {', '.join(VALID_PROSPECT_STATUSES)}."
            )
        prospects = [p for p in prospects if str(p.get("status", "")).lower() == wanted]
    rows = [
        {
            "id": p.get("id"),
            "company": p.get("company"),
            "domain": p.get("domain"),
            "status": p.get("status"),
            "geo_score": p.get("geo_score"),
            "monthly_value": p.get("monthly_value", 0),
            "updated_at": p.get("updated_at"),
        }
        for p in prospects
    ]
    return {"count": len(rows), "prospects": rows}


def get_prospect(id_or_domain: str) -> dict:
    """Get one full prospect record (notes, scores, files, contract data) by ID or domain."""
    return _find_prospect(_load_prospects(), id_or_domain)


def add_prospect(
    domain: str,
    company: str = "",
    contact_name: str = "",
    contact_email: str = "",
    monthly_value: int = 0,
    industry: str = "",
    country: str = "",
) -> dict:
    """Add a new prospect to the pipeline as a lead. Domain is required; the company name is guessed from the domain when empty."""
    prospects = _load_prospects()
    clean_domain = _norm_domain(domain)
    if any(str(p.get("domain", "")).lower() == clean_domain for p in prospects):
        raise ValueError(f"Prospect already exists for domain: {clean_domain}")
    if int(monthly_value) < 0:
        raise ValueError("monthly_value cannot be negative.")
    today = _today()
    record = {
        "id": _next_id(prospects),
        "company": company.strip() or _company_from_domain(clean_domain),
        "domain": clean_domain,
        "contact_email": contact_email.strip(),
        "contact_name": contact_name.strip(),
        "industry": industry.strip(),
        "country": country.strip(),
        "status": "lead",
        "geo_score": None,
        "audit_date": None,
        "audit_file": None,
        "proposal_file": None,
        "monthly_value": int(monthly_value),
        "contract_start": None,
        "contract_months": 0,
        "notes": [],
        "created_at": today,
        "updated_at": today,
    }
    prospects.append(record)
    _save_prospects(prospects)
    return record


def add_prospect_note(id_or_domain: str, note: str) -> dict:
    """Add a dated note to a prospect record."""
    if not isinstance(note, str) or not note.strip():
        raise ValueError("note is required.")
    prospects = _load_prospects()
    record = _find_prospect(prospects, id_or_domain)
    _add_note(record, note.strip())
    _save_prospects(prospects)
    return record


def update_prospect_status(id_or_domain: str, status: str) -> dict:
    """Move a prospect to a new pipeline status: lead, qualified, proposal, won, or lost."""
    wanted = str(status).strip().lower()
    if wanted not in VALID_PROSPECT_STATUSES:
        raise ValueError(
            f"Invalid status {status!r}. Use one of: {', '.join(VALID_PROSPECT_STATUSES)}."
        )
    prospects = _load_prospects()
    record = _find_prospect(prospects, id_or_domain)
    record["status"] = wanted
    _add_note(record, f"Status changed to {wanted}")
    _save_prospects(prospects)
    return record


def mark_prospect_won(id_or_domain: str, monthly_value: int) -> dict:
    """Mark a prospect as won and set the monthly contract value."""
    value = int(monthly_value)
    if value < 0:
        raise ValueError("monthly_value cannot be negative.")
    prospects = _load_prospects()
    record = _find_prospect(prospects, id_or_domain)
    record["status"] = "won"
    record["monthly_value"] = value
    if not record.get("contract_start"):
        record["contract_start"] = _today()
    _add_note(record, f"Marked as won. Monthly value: {value}")
    _save_prospects(prospects)
    return record


def mark_prospect_lost(id_or_domain: str, reason: str) -> dict:
    """Mark a prospect as lost and save the reason in its notes."""
    prospects = _load_prospects()
    record = _find_prospect(prospects, id_or_domain)
    record["status"] = "lost"
    _add_note(record, f"Marked as lost. Reason: {reason.strip() or 'not given'}")
    _save_prospects(prospects)
    return record


def pipeline_summary() -> dict:
    """Summarize the pipeline: count per status, committed monthly revenue from won deals, and open pipeline value."""
    prospects = _load_prospects()
    counts = {status: 0 for status in VALID_PROSPECT_STATUSES}
    for record in prospects:
        status = str(record.get("status", "")).lower()
        if status in counts:
            counts[status] += 1
        else:
            counts[status] = counts.get(status, 0) + 1

    def value_for(statuses: tuple[str, ...]) -> int:
        return sum(
            int(record.get("monthly_value") or 0)
            for record in prospects
            if str(record.get("status", "")).lower() in statuses
        )

    committed = value_for(("won",))
    open_pipeline = value_for(("qualified", "proposal"))
    return {
        "total": len(prospects),
        "counts": counts,
        "committed_mrr": committed,
        "pipeline_value": open_pipeline,
        "total_potential": committed + open_pipeline,
    }
