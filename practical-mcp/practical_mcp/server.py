"""MCP server wiring: tools, skill resources and skill prompts."""

from __future__ import annotations

import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer

from . import skills as skills_mod
from . import tools
from .config import geo_skill_dir

SERVER_NAME = "practical-mcp"
SERVER_INSTRUCTIONS = (
    "GEO (Generative Engine Optimization) tools for AI search visibility. "
    "Use the tools to collect facts about a website: fetch_page, fetch_robots_txt, "
    "fetch_llms_txt, crawl_sitemap, extract_content_blocks, score_page_citability, "
    "validate_llms_txt, generate_llms_txt, scan_brand. "
    "Use the CRM tools to track prospects under ~/.geo-prospects. "
    "All 33 Practical skills (15 GEO + 18 core) are available as prompts with the same names as the skills. "
    "Load the matching skill prompt before you write analysis, reports, proposals, or comparisons. "
    "Read skill files and resources only when a skill asks for them."
)

TOOL_FUNCTIONS = (
    tools.fetch_page,
    tools.fetch_robots_txt,
    tools.fetch_llms_txt,
    tools.crawl_sitemap,
    tools.extract_content_blocks,
    tools.score_page_citability,
    tools.validate_llms_txt,
    tools.generate_llms_txt,
    tools.scan_brand,
    tools.list_geo_skills,
    tools.list_geo_skill_files,
    tools.read_geo_skill_file,
    tools.list_prospects,
    tools.get_prospect,
    tools.add_prospect,
    tools.add_prospect_note,
    tools.update_prospect_status,
    tools.mark_prospect_won,
    tools.mark_prospect_lost,
    tools.pipeline_summary,
)


def _read_bundled_file(folder: Path, file_name: str, marker: str) -> str:
    if "/" in file_name or "\\" in file_name or ".." in file_name or not file_name:
        raise ValueError("file_name must be a plain file name.")
    root = (geo_skill_dir() / folder).resolve()
    target = (root / file_name).resolve()
    if target.parent != root or not target.is_file():
        raise FileNotFoundError(f"Bundled file not found: {folder}/{file_name}")
    text = target.read_text(encoding="utf-8")
    if marker == "json":
        json.loads(text)
    return text


def build_server() -> MCPServer:
    """Create the MCP server with all tools, resources, and the 15 skill prompts."""
    skill_list = skills_mod.discover_skills()
    mcp = MCPServer(
        name=SERVER_NAME,
        instructions=SERVER_INSTRUCTIONS,
    )

    for fn in TOOL_FUNCTIONS:
        mcp.tool(name=fn.__name__, description=(fn.__doc__ or "").strip())(fn)

    @mcp.resource(
        "practical://skills",
        name="geo-skills-index",
        description="JSON index of all 15 GEO skills.",
        mime_type="application/json",
    )
    def skills_index() -> str:
        return json.dumps(
            [
                {
                    "name": skill["name"],
                    "description": skill["description"],
                    "resource": f"practical://skills/{skill['name']}",
                    "prompt": skill["name"],
                }
                for skill in skill_list
            ],
            indent=2,
        )

    @mcp.resource(
        "practical://skills/{name}",
        name="geo-skill",
        description="Full SKILL.md text of one GEO skill.",
        mime_type="text/markdown",
    )
    def skill_resource(name: str) -> str:
        for skill in skill_list:
            if skill["name"] == name:
                return skill["raw"]
        raise ValueError(f"Unknown GEO skill: {name}")

    @mcp.resource(
        "practical://schemas/{file_name}",
        name="geo-schema",
        description="Bundled JSON-LD schema template (for example organization.json).",
        mime_type="application/json",
    )
    def schema_resource(file_name: str) -> str:
        return _read_bundled_file(Path("schema"), file_name, "json")

    @mcp.resource(
        "practical://templates/{file_name}",
        name="geo-template",
        description="Bundled report template (geo-report-template.html or geo-report-style.css).",
        mime_type="text/plain",
    )
    def template_resource(file_name: str) -> str:
        return _read_bundled_file(Path("templates"), file_name, "text")

    for skill in skill_list:
        def make_prompt(entry: dict):
            def prompt() -> str:
                return skills_mod.skill_prompt_text(entry)

            return prompt

        mcp.prompt(
            name=skill["name"],
            title=skill["name"],
            description=skill["description"],
        )(make_prompt(skill))

    return mcp
