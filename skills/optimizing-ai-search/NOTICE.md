# Notice

The AI-search skills in `skills/optimizing-ai-search` and its sibling skills are adapted from
"GEO-SEO Claude" by Zubair Trabzada, which its own documentation states is MIT licensed
(source: https://github.com/zubair-trabzada/geo-seo-claude).

The MIT license requires that the copyright notice and permission notice stay with all
copies and substantial portions of the work. The upstream LICENSE text is included next
to this file as `LICENSE-geo-seo-claude`.

Changes made here: skills renamed, descriptions rewritten, hard-coded `~/.claude/skills/geo/`
paths replaced by `$GEO_SKILL_DIR`, the `geo-update` skill removed, the master skill no longer
depends on separate agent files, and two oversized skills split into `references/` files.
