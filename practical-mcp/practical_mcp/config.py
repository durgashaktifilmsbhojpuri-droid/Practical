"""Paths and constants for the GEO MCP server."""

from __future__ import annotations

import os
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_DIR.parents[1]

# All 33 skills shipped by Practical: 15 GEO skills + 18 core skills.
ALL_SKILL_NAMES = (
    # GEO skills (15)
    "optimizing-ai-search",
    "assessing-ai-visibility",
    "scoring-ai-citability",
    "mapping-ai-crawler-access",
    "crafting-llms-txt",
    "scanning-brand-authority",
    "tuning-for-ai-platforms",
    "structuring-schema-markup",
    "inspecting-technical-seo",
    "evaluating-content-eeat",
    "compiling-client-report",
    "exporting-report-pdf",
    "managing-prospect-pipeline",
    "drafting-service-proposals",
    "comparing-monthly-progress",
    # Core Practical skills (18)
    "practical",
    "auditing-security-surface",
    "authoring-skills",
    "building-test-first",
    "changing-code-safely",
    "commissioning-code-review",
    "coordinating-parallel-agents",
    "diagnosing-session-failures",
    "discovering-requirements",
    "drafting-implementation-plans",
    "driving-browser-flows",
    "evaluating-review-feedback",
    "isolating-workspaces",
    "landing-completed-work",
    "orchestrating-subagent-builds",
    "running-plans-inline",
    "tracing-root-causes",
    "verifying-with-evidence",
)

# The 15 GEO skills only. Used for bundled-file paths and GEO-only prompts.
GEO_SKILL_NAMES = (
    "optimizing-ai-search",
    "assessing-ai-visibility",
    "scoring-ai-citability",
    "mapping-ai-crawler-access",
    "crafting-llms-txt",
    "scanning-brand-authority",
    "tuning-for-ai-platforms",
    "structuring-schema-markup",
    "inspecting-technical-seo",
    "evaluating-content-eeat",
    "compiling-client-report",
    "exporting-report-pdf",
    "managing-prospect-pipeline",
    "drafting-service-proposals",
    "comparing-monthly-progress",
)


def skills_dir() -> Path:
    """Folder that holds all skill folders. Override with PRACTICAL_MCP_SKILLS_DIR."""
    raw = os.environ.get("PRACTICAL_MCP_SKILLS_DIR")
    if raw:
        return Path(raw).expanduser().resolve()
    return (REPO_ROOT / "skills").resolve()


def geo_skill_dir() -> Path:
    """Folder of the master skill with scripts, schema and templates."""
    return skills_dir() / "optimizing-ai-search"


def prospects_dir() -> Path:
    """CRM data folder. Override with GEO_PROSPECTS_DIR."""
    raw = os.environ.get("GEO_PROSPECTS_DIR")
    if raw:
        return Path(raw).expanduser().resolve()
    return (Path.home() / ".geo-prospects").resolve()
