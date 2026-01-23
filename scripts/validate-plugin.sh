#!/bin/bash
# Validate plugin structure and components

echo "🔍 Validating Clous Engineering Management Plugin"
echo ""

ERRORS=0
WARNINGS=0

# Check plugin.json exists
if [ -f ".claude-plugin/plugin.json" ]; then
    echo "✅ Plugin manifest found"
else
    echo "❌ Missing .claude-plugin/plugin.json"
    ERRORS=$((ERRORS + 1))
fi

# Check skills
SKILL_COUNT=$(find skills -name "SKILL.md" | wc -l | tr -d ' ')
echo "✅ Found $SKILL_COUNT skills"

if [ "$SKILL_COUNT" -ne 12 ]; then
    echo "⚠️  Expected 12 skills, found $SKILL_COUNT"
    WARNINGS=$((WARNINGS + 1))
fi

# Check commands
CMD_COUNT=$(find commands -name "*.md" 2>/dev/null | wc -l | tr -d ' ')
echo "✅ Found $CMD_COUNT commands"

# Check agents
AGENT_COUNT=$(find agents -name "*.md" 2>/dev/null | wc -l | tr -d ' ')
echo "✅ Found $AGENT_COUNT agents"

# Check hooks
if [ -f "hooks/hooks.json" ]; then
    echo "✅ Hooks configuration found"
else
    echo "⚠️  No hooks configuration"
    WARNINGS=$((WARNINGS + 1))
fi

# Check for SKILL.md frontmatter
echo ""
echo "📋 Checking SKILL.md frontmatter..."
for skill in skills/*/SKILL.md; do
    if grep -q "^name:" "$skill" && grep -q "^description:" "$skill"; then
        echo "  ✅ $(dirname $skill | xargs basename)"
    else
        echo "  ❌ Missing frontmatter: $(dirname $skill | xargs basename)"
        ERRORS=$((ERRORS + 1))
    fi
done

# Summary
echo ""
echo "═══════════════════════════════════════"
if [ $ERRORS -eq 0 ]; then
    echo "✅ Validation passed ($WARNINGS warnings)"
    exit 0
else
    echo "❌ Validation failed ($ERRORS errors, $WARNINGS warnings)"
    exit 1
fi
