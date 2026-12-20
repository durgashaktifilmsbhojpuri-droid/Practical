#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

fail() { echo "FAIL: $*" >&2; exit 1; }

skills=(
  changing-code-safely
  driving-browser-flows
  auditing-security-surface
)

for skill in "${skills[@]}"; do
  file="$REPO_ROOT/skills/$skill/SKILL.md"
  [ -f "$file" ] || fail "missing skills/$skill/SKILL.md"

  name=$(sed -n 's/^name: //p' "$file" | head -n 1)
  [ "$name" = "$skill" ] || fail "$file name is '$name', expected '$skill'"

  description=$(sed -n 's/^description: //p' "$file" | head -n 1)
  [[ "$description" == "Use when"* ]] || fail "$file description must start with 'Use when'"

  size=$(wc -c <"$file" | tr -d ' ')
  ((size < 20000)) || fail "$file is $size bytes (limit: under 20000)"
done

grep -q 'AUDIT' "$REPO_ROOT/skills/changing-code-safely/SKILL.md" \
  || fail "existing-project skill omits the audit gate"
grep -q 'SEARCH' "$REPO_ROOT/skills/changing-code-safely/SKILL.md" \
  || fail "existing-project skill omits the search gate"
grep -q 'REGRESSION' "$REPO_ROOT/skills/changing-code-safely/SKILL.md" \
  || fail "existing-project skill omits the regression gate"
grep -q 'REAL BROWSER' "$REPO_ROOT/skills/driving-browser-flows/SKILL.md" \
  || fail "browser skill omits the real-browser requirement"
grep -q 'Checked' "$REPO_ROOT/skills/auditing-security-surface/SKILL.md" \
  || fail "security skill omits the Checked report list"
grep -q 'Not checked' "$REPO_ROOT/skills/auditing-security-surface/SKILL.md" \
  || fail "security skill omits the Not checked report list"

echo "PASS: new skills have matching names, valid descriptions, and required guidance"
