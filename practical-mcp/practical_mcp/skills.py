"""Load the 15 GEO skills as MCP prompts and resources."""

from __future__ import annotations

from pathlib import Path

from .config import ALL_SKILL_NAMES, GEO_SKILL_NAMES, geo_skill_dir, skills_dir

MAX_SKILL_FILE_BYTES = 200_000
SKIP_DIRS = {"__pycache__", ".git", ".DS_Store"}


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Split YAML frontmatter into a flat dict and return the body."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    meta: dict[str, str] = {}
    end = None
    for index in range(1, len(lines)):
        line = lines[index]
        if line.strip() == "---":
            end = index
            break
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, value = line.split(":", 1)
            meta[key.strip()] = _strip_quotes(value)
    if end is None:
        return {}, text
    body = "\n".join(lines[end + 1 :]).lstrip("\n")
    return meta, body


def discover_skills(base_dir: Path | str | None = None) -> list[dict]:
    """Return the 15 GEO skills in registry order. Raise if one is missing."""
    base = Path(base_dir) if base_dir is not None else skills_dir()
    found: list[dict] = []
    missing: list[str] = []
    for name in ALL_SKILL_NAMES:
        path = base / name / "SKILL.md"
        if not path.is_file():
            missing.append(name)
            continue
        raw = path.read_text(encoding="utf-8")
        meta, body = split_frontmatter(raw)
        found.append(
            {
                "name": meta.get("name") or name,
                "description": meta.get("description", ""),
                "dir": str(path.parent),
                "path": str(path),
                "body": body,
                "raw": raw,
            }
        )
    if missing:
        raise FileNotFoundError(
            f"Missing GEO skill folders under {base}: {', '.join(missing)}"
        )
    return found


def skills_by_name(base_dir: Path | str | None = None) -> dict[str, dict]:
    return {skill["name"]: skill for skill in discover_skills(base_dir)}


def skill_prompt_text(skill: dict) -> str:
    """Prompt text for one skill. Names its folder and bundled files path."""
    lines = [f"Skill: {skill['name']}", f"Skill folder: {skill['dir']}"]
    if skill["name"] in GEO_SKILL_NAMES:
        lines.append(f"Bundled files folder (scripts, schema, templates): {geo_skill_dir()}")
    lines.append("")
    lines.append(skill["body"])
    return "\n".join(lines)


def resolve_skill_file(skill_name: str, file_path: str) -> Path:
    """Resolve a file inside one skill folder and block path traversal."""
    skills = skills_by_name()
    if skill_name not in skills:
        raise ValueError(f"Unknown GEO skill: {skill_name}")
    skill_dir = Path(skills[skill_name]["dir"]).resolve()
    rel = Path(file_path)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError("file_path must be relative and stay inside the skill folder.")
    target = (skill_dir / rel).resolve()
    if target != skill_dir and skill_dir not in target.parents:
        raise ValueError("file_path must stay inside the skill folder.")
    if not target.is_file():
        raise FileNotFoundError(f"File not found in skill {skill_name}: {file_path}")
    return target


def read_skill_file(skill_name: str, file_path: str) -> str:
    target = resolve_skill_file(skill_name, file_path)
    if target.stat().st_size > MAX_SKILL_FILE_BYTES:
        raise ValueError(f"File is too large to return (limit {MAX_SKILL_FILE_BYTES} bytes).")
    raw = target.read_bytes()
    if b"\x00" in raw:
        raise ValueError("Binary files cannot be returned as text.")
    return raw.decode("utf-8", errors="replace")


def list_skill_files(skill_name: str) -> list[str]:
    skills = skills_by_name()
    if skill_name not in skills:
        raise ValueError(f"Unknown GEO skill: {skill_name}")
    root = Path(skills[skill_name]["dir"])
    files = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS or part.startswith(".") for part in rel.parts):
            continue
        files.append(rel.as_posix())
    return files
