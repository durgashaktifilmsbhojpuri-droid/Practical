#!/usr/bin/env bash
# Structural checks for the 15 AI-search skills added from geo-seo-claude.
# Usage: tests/ai-search/test-skill-structure.sh
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
MASTER="optimizing-ai-search"
SKILLS="optimizing-ai-search assessing-ai-visibility scoring-ai-citability mapping-ai-crawler-access crafting-llms-txt scanning-brand-authority tuning-for-ai-platforms structuring-schema-markup inspecting-technical-seo evaluating-content-eeat compiling-client-report exporting-report-pdf managing-prospect-pipeline drafting-service-proposals comparing-monthly-progress"
PASSES=0; FAILURES=0
pass() { echo "  [PASS] $1"; PASSES=$((PASSES + 1)); }
fail() { echo "  [FAIL] $1"; FAILURES=$((FAILURES + 1)); }

for name in $SKILLS; do
  echo "$name"
  md="$REPO_ROOT/skills/$name/SKILL.md"
  [ -f "$md" ] && pass "SKILL.md exists" || { fail "SKILL.md exists"; continue; }
  fm="$(sed -n '2,/^---$/p' "$md")"
  [ "$(echo "$fm" | grep -m1 '^name:' | sed 's/^name:[ ]*//')" = "$name" ] && pass "name matches directory" || fail "name matches directory"
  desc="$(echo "$fm" | grep -m1 '^description:' | sed 's/^description:[ ]*//')"
  case "$desc" in "Use when"*) pass "description starts with 'Use when'" ;; *) fail "description starts with 'Use when'" ;; esac
  [ "${#desc}" -le 1024 ] && pass "description under 1024 chars (${#desc})" || fail "description under 1024 chars"
  size=$(wc -c <"$md" | tr -d ' ')
  [ "$size" -lt 20000 ] && pass "SKILL.md under 20000 bytes ($size)" || fail "SKILL.md under 20000 bytes ($size)"
  if grep -qE '(^|[^A-Za-z0-9_-])geo-(audit|citability|crawlers|llmstxt|brand-mentions|platform-optimizer|schema|technical|content|report|report-pdf|prospect|proposal|compare|update|ai-visibility|platform-analysis)([^A-Za-z0-9_-]|$)' "$md"; then fail "no old geo-* skill names left"; else pass "no old geo-* skill names left"; fi
  grep -q '~/.claude/skills/geo' "$md" && fail "no hard-coded ~/.claude/skills/geo path" || pass "no hard-coded ~/.claude/skills/geo path"
  grep -qE '`agents/[a-z-]+\.md`' "$md" && fail "no dependency on missing agents/ files" || pass "no dependency on missing agents/ files"
  bad=""
  for link in $(grep -oE '\]\(references/[^)#]+' "$md" | sed 's/](//'); do
    [ -f "$REPO_ROOT/skills/$name/$link" ] || bad="$bad $link"
  done
  [ -z "$bad" ] && pass "references/ links resolve" || fail "broken references:$bad"
done

echo "$MASTER (bundled assets and routing)"
m="$REPO_ROOT/skills/$MASTER"
for f in scripts/fetch_page.py scripts/citability_scorer.py scripts/brand_scanner.py scripts/llmstxt_generator.py scripts/crm_dashboard.py scripts/webapp/app.py \
         templates/geo-report-style.css templates/geo-report-template.html schema/organization.json white-label/brand_config.py NOTICE.md requirements.txt; do
  [ -f "$m/$f" ] && pass "$f present" || fail "$f present"
done
for name in $SKILLS; do
  [ "$name" = "$MASTER" ] && continue
  grep -q "$name" "$m/SKILL.md" && pass "master mentions $name" || fail "master mentions $name"
done
[ -d "$REPO_ROOT/skills/geo-update" ] && fail "geo-update not added" || pass "geo-update not added"

echo
echo "Passed: $PASSES  Failed: $FAILURES"
[ "$FAILURES" -eq 0 ]
