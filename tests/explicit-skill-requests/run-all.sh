#!/usr/bin/env bash
# Run all explicit skill request tests
# Usage: ./run-all.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROMPTS_DIR="$SCRIPT_DIR/prompts"

echo "=== Running All Explicit Skill Request Tests ==="
echo ""

PASSED=0
FAILED=0
RESULTS=""

# Test: orchestrating-subagent-builds, please
echo ">>> Test 1: orchestrating-subagent-builds-please"
if "$SCRIPT_DIR/run-test.sh" "orchestrating-subagent-builds" "$PROMPTS_DIR/orchestrating-subagent-builds-please.txt"; then
    PASSED=$((PASSED + 1))
    RESULTS="$RESULTS\nPASS: orchestrating-subagent-builds-please"
else
    FAILED=$((FAILED + 1))
    RESULTS="$RESULTS\nFAIL: orchestrating-subagent-builds-please"
fi
echo ""

# Test: use tracing-root-causes
echo ">>> Test 2: use-tracing-root-causes"
if "$SCRIPT_DIR/run-test.sh" "tracing-root-causes" "$PROMPTS_DIR/use-tracing-root-causes.txt"; then
    PASSED=$((PASSED + 1))
    RESULTS="$RESULTS\nPASS: use-tracing-root-causes"
else
    FAILED=$((FAILED + 1))
    RESULTS="$RESULTS\nFAIL: use-tracing-root-causes"
fi
echo ""

# Test: please use discovering-requirements
echo ">>> Test 3: please-use-discovering-requirements"
if "$SCRIPT_DIR/run-test.sh" "discovering-requirements" "$PROMPTS_DIR/please-use-discovering-requirements.txt"; then
    PASSED=$((PASSED + 1))
    RESULTS="$RESULTS\nPASS: please-use-discovering-requirements"
else
    FAILED=$((FAILED + 1))
    RESULTS="$RESULTS\nFAIL: please-use-discovering-requirements"
fi
echo ""

# Test: mid-conversation execute plan
echo ">>> Test 4: mid-conversation-execute-plan"
if "$SCRIPT_DIR/run-test.sh" "orchestrating-subagent-builds" "$PROMPTS_DIR/mid-conversation-execute-plan.txt"; then
    PASSED=$((PASSED + 1))
    RESULTS="$RESULTS\nPASS: mid-conversation-execute-plan"
else
    FAILED=$((FAILED + 1))
    RESULTS="$RESULTS\nFAIL: mid-conversation-execute-plan"
fi
echo ""

echo "=== Summary ==="
echo -e "$RESULTS"
echo ""
echo "Passed: $PASSED"
echo "Failed: $FAILED"
echo "Total: $((PASSED + FAILED))"

if [ "$FAILED" -gt 0 ]; then
    exit 1
fi
