"""Tests for the GEO MCP server: structure, all 15 skills, tools, and CRM."""

from __future__ import annotations

import asyncio
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

import pytest
from mcp.client import Client

from practical_mcp import skills as skills_mod
from practical_mcp import tools
from practical_mcp.config import ALL_SKILL_NAMES, GEO_SKILL_NAMES
from practical_mcp.server import build_server

EXPECTED_TOOLS = {
    "fetch_page",
    "fetch_robots_txt",
    "fetch_llms_txt",
    "crawl_sitemap",
    "extract_content_blocks",
    "score_page_citability",
    "validate_llms_txt",
    "generate_llms_txt",
    "scan_brand",
    "list_geo_skills",
    "list_geo_skill_files",
    "read_geo_skill_file",
    "list_prospects",
    "get_prospect",
    "add_prospect",
    "add_prospect_note",
    "update_prospect_status",
    "mark_prospect_won",
    "mark_prospect_lost",
    "pipeline_summary",
}

HOME_HTML = """<!doctype html>
<html lang="en">
<head>
  <title>Test Site | GEO Test</title>
  <meta name="description" content="Test site for the GEO MCP server.">
  <link rel="canonical" href="__BASE__/">
  <script type="application/ld+json">
  {"@context": "https://schema.org", "@type": "Organization", "name": "Test Site",
   "url": "__BASE__/", "sameAs": ["https://www.linkedin.com/company/test-site"]}
  </script>
</head>
<body>
  <h1>Generative Engine Optimization Test Site</h1>
  <p>Generative Engine Optimization (GEO) is the practice of making a website easy for AI
  answer engines to find, read, and cite. A GEO audit checks crawler access, passage
  structure, structured data, and brand mentions.</p>
  <h2>How citability is scored</h2>
  <p>AI assistants prefer passages between 134 and 167 words. Studies in 2024 found that
  GEO-optimized content gets 30 to 115 percent more visibility in AI answers. A direct
  answer in the first sentence raises the citability score by 20 to 40 points.</p>
  <h2>More pages</h2>
  <p>Read the <a href="__BASE__/about">about page</a> and the
  <a href="__BASE__/blog/post">blog post</a> for more details about the test site.</p>
  <footer>Footer text is removed before passage scoring.</footer>
</body>
</html>
"""

ABOUT_HTML = """<!doctype html>
<html lang="en">
<head><title>About | Test Site</title></head>
<body>
  <h1>About Test Site</h1>
  <p>Test Site is a small sample website built for testing the GEO MCP server.
  It has complete server-side rendered HTML so crawlers can read every paragraph.
  The site exists only for tests and has no real clients or customers.</p>
</body>
</html>
"""


class SiteHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):  # noqa: A002
        return

    def _send(self, status: int, content_type: str, body: str) -> None:
        raw = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):  # noqa: N802
        base = self.server.base_url
        path = urlparse(self.path).path
        if path == "/":
            self._send(200, "text/html; charset=utf-8", HOME_HTML.replace("__BASE__", base))
        elif path == "/about":
            self._send(200, "text/html; charset=utf-8", ABOUT_HTML)
        elif path == "/blog/post":
            self._send(200, "text/html; charset=utf-8", ABOUT_HTML.replace("About", "Blog"))
        elif path == "/robots.txt":
            self._send(
                200,
                "text/plain; charset=utf-8",
                "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nAllow: /\n\nUser-agent: ClaudeBot\nDisallow: /\n",
            )
        elif path == "/llms.txt":
            self._send(
                200,
                "text/plain; charset=utf-8",
                f"# Test Site\n\n> Test site description\n\n## Main Pages\n- [Home]({base}/)\n",
            )
        elif path == "/sitemap.xml":
            xml = (
                '<?xml version="1.0" encoding="UTF-8"?>'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                f"<url><loc>{base}/</loc></url>"
                f"<url><loc>{base}/about</loc></url>"
                f"<url><loc>{base}/blog/post</loc></url>"
                "</urlset>"
            )
            self._send(200, "application/xml", xml)
        else:
            self._send(404, "text/plain", "not found")


class LocalSite:
    def __init__(self) -> None:
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), SiteHandler)
        self.port = self.httpd.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.httpd.base_url = self.base_url
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def start(self) -> None:
        self.thread.start()

    def stop(self) -> None:
        self.httpd.shutdown()
        self.httpd.server_close()


@pytest.fixture
def site(monkeypatch, tmp_path):
    local = LocalSite()
    local.start()
    monkeypatch.setenv("PRACTICAL_MCP_ALLOW_LOCAL_URLS", "1")
    monkeypatch.setenv("GEO_PROSPECTS_DIR", str(tmp_path / "geo-prospects"))
    try:
        yield local.base_url
    finally:
        local.stop()


def run_with_client(callback):
    async def runner():
        server = build_server()
        async with Client(server) as client:
            return await callback(client)

    return asyncio.run(runner())


def result_text(result) -> str:
    content = getattr(result, "content", None) or []
    parts = [getattr(item, "text", "") for item in content]
    return "\n".join(part for part in parts if part)


def result_json(result) -> dict:
    structured = getattr(result, "structured_content", None)
    if structured:
        return structured
    return json.loads(result_text(result))


def test_all_33_skill_files_exist():
    found = skills_mod.discover_skills()
    assert len(found) == 33
    assert tuple(skill["name"] for skill in found) == ALL_SKILL_NAMES
    for skill in found:
        assert skill["description"], skill["name"]


def test_server_registers_tools_resources_and_15_prompts():
    async def check(client):
        tool_names = {tool.name for tool in (await client.list_tools()).tools}
        assert EXPECTED_TOOLS <= tool_names

        prompts = await client.list_prompts()
        prompt_names = {prompt.name for prompt in prompts.prompts}
        assert set(ALL_SKILL_NAMES) <= prompt_names

        index = await client.read_resource("practical://skills")
        index_text = "".join(getattr(item, "text", "") for item in index.contents)
        assert len(json.loads(index_text)) == 33

        skill_doc = await client.read_resource("practical://skills/optimizing-ai-search")
        doc_text = "".join(getattr(item, "text", "") for item in skill_doc.contents)
        assert "Optimizing AI Search" in doc_text

        schema = await client.read_resource("practical://schemas/organization.json")
        schema_text = "".join(getattr(item, "text", "") for item in schema.contents)
        assert json.loads(schema_text)

        prompt = await client.get_prompt("scoring-ai-citability", {})
        prompt_text = " ".join(
            getattr(message.content, "text", "") for message in prompt.messages
        )
        assert "Bundled files folder" in prompt_text
        assert "Citability" in prompt_text

        result = await client.call_tool("list_geo_skills", {})
        payload = result_json(result)
        assert payload["count"] == 33

    run_with_client(check)


def test_skill_file_tools_and_traversal_guard():
    async def check(client):
        listing = result_json(await client.call_tool("list_geo_skill_files", {"skill": "optimizing-ai-search"}))
        assert "scripts/fetch_page.py" in listing["files"]

        read = result_json(
            await client.call_tool(
                "read_geo_skill_file",
                {"skill": "optimizing-ai-search", "file_path": "schema/organization.json"},
            )
        )
        assert json.loads(read["content"])

        bad = await client.call_tool(
            "read_geo_skill_file",
            {"skill": "optimizing-ai-search", "file_path": "../../README.md"},
        )
        assert getattr(bad, "is_error", False) or "error" in result_text(bad).lower()

    run_with_client(check)
    with pytest.raises(ValueError):
        skills_mod.read_skill_file("optimizing-ai-search", "../../README.md")
    with pytest.raises(ValueError):
        skills_mod.read_skill_file("not-a-skill", "SKILL.md")


def test_web_tools_against_local_site(site):
    async def check(client):
        page = result_json(await client.call_tool("fetch_page", {"url": site}))
        assert page["status_code"] == 200
        assert page["title"].startswith("Test Site")
        assert page["has_ssr_content"] is True

        robots = result_json(await client.call_tool("fetch_robots_txt", {"url": site}))
        assert robots.get("found", robots.get("exists", True)) is not False

        llms = result_json(await client.call_tool("fetch_llms_txt", {"url": site}))
        assert llms

        sitemap = result_json(await client.call_tool("crawl_sitemap", {"url": site, "max_pages": 5}))
        assert 1 <= sitemap["count"] <= 5

        blocks = result_json(await client.call_tool("extract_content_blocks", {"url": site}))
        assert blocks["count"] >= 1

        citability = result_json(await client.call_tool("score_page_citability", {"url": site}))
        assert citability["total_blocks_analyzed"] >= 1

        validation = result_json(await client.call_tool("validate_llms_txt", {"url": site}))
        assert validation

        generated = result_json(await client.call_tool("generate_llms_txt", {"url": site, "max_pages": 5}))
        assert generated

    run_with_client(check)


def test_non_public_urls_are_blocked(monkeypatch):
    monkeypatch.delenv("PRACTICAL_MCP_ALLOW_LOCAL_URLS", raising=False)
    with pytest.raises(ValueError):
        tools.validate_url("http://127.0.0.1:8000/")
    with pytest.raises(ValueError):
        tools.validate_url("http://localhost/")
    with pytest.raises(ValueError):
        tools.validate_url("http://192.168.1.10/")
    with pytest.raises(ValueError):
        tools.validate_url("file:///etc/passwd")
    with pytest.raises(ValueError):
        tools.validate_url("ftp://example.com/")


def test_crm_tools_lifecycle(tmp_path, monkeypatch):
    monkeypatch.setenv("GEO_PROSPECTS_DIR", str(tmp_path / "geo-prospects"))

    async def check(client):
        added = result_json(
            await client.call_tool(
                "add_prospect",
                {"domain": "electron-srl.com", "contact_email": "info@electron-srl.com"},
            )
        )
        assert added["id"] == "PRO-001"
        assert added["company"] == "Electron Srl"
        assert added["status"] == "lead"

        second = result_json(await client.call_tool("add_prospect", {"domain": "acme.com"}))
        assert second["id"] == "PRO-002"

        duplicate = await client.call_tool("add_prospect", {"domain": "acme.com"})
        assert getattr(duplicate, "is_error", False) or "error" in result_text(duplicate).lower()

        noted = result_json(
            await client.call_tool(
                "add_prospect_note", {"id_or_domain": "PRO-001", "note": "Called the owner"}
            )
        )
        assert noted["notes"][-1]["text"] == "Called the owner"

        moved = result_json(
            await client.call_tool(
                "update_prospect_status", {"id_or_domain": "electron-srl.com", "status": "proposal"}
            )
        )
        assert moved["status"] == "proposal"

        won = result_json(
            await client.call_tool(
                "mark_prospect_won", {"id_or_domain": "PRO-001", "monthly_value": 4500}
            )
        )
        assert won["status"] == "won"
        assert won["monthly_value"] == 4500

        lost = result_json(
            await client.call_tool(
                "mark_prospect_lost", {"id_or_domain": "acme.com", "reason": "Budget freeze"}
            )
        )
        assert lost["status"] == "lost"

        listing = result_json(await client.call_tool("list_prospects", {"status": "won"}))
        assert [row["id"] for row in listing["prospects"]] == ["PRO-001"]

        summary = result_json(await client.call_tool("pipeline_summary", {}))
        assert summary["total"] == 2
        assert summary["counts"]["won"] == 1
        assert summary["counts"]["lost"] == 1
        assert summary["committed_mrr"] == 4500

    run_with_client(check)
    stored = json.loads((tmp_path / "geo-prospects" / "prospects.json").read_text())
    assert len(stored) == 2
