# Testing Guide - Clous HR Engineering Plugin

## Quick Start

Test the plugin locally before distributing to your team.

### Installation for Testing

```bash
# From this directory, load plugin with Claude Code
claude --plugin-dir .

# Alternative: Copy to Claude plugins directory
cp -r . ~/.claude/plugins/clous-hreng
claude
```

## Component Testing

### 1. Test Skills

Skills are invoked automatically by Claude based on context. Test by asking questions that match the skill descriptions:

**Test hreng-hire-intake:**
```
You: "I need to start the hiring process for a senior backend engineer"
Expected: Claude invokes hreng-hire-intake skill
```

**Test hreng-burnout:**
```
You: "I'm worried about burnout on my team"
Expected: Claude invokes hreng-burnout skill
```

**Verify all skills:**
- Check `/help` shows skills listed
- Ask questions matching each skill's description
- Confirm skill content loads correctly

### 2. Test Commands

Commands are slash commands you invoke directly:

**Test /clous:intake:**
```bash
/clous:intake
# Should launch interactive wizard asking about role, requirements, compensation
```

**Test /clous:feedback-round:**
```bash
/clous:feedback-round
# Should ask who feedback is for, who should provide it, generate prompts
```

**Test all commands:**
```bash
/clous:intake
/clous:feedback-round
/clous:review-packet
/clous:pip
/clous:health-check
/clous:onboard
```

**Expected behavior:**
- Each command should ask clarifying questions
- Commands should invoke relevant skills
- Output should be structured (JSON/Markdown)
- Files should be created when appropriate

### 3. Test Agents

Agents orchestrate multi-step workflows:

**Test hreng-hiring:**
```
You: "Build a hiring plan for a senior backend engineer"
Expected: Agent gathers context, runs hreng-hire-intake, assembles strategy + interview loop
```

**Test hreng-performance:**
```
You: "I need a PIP plan for a struggling engineer"
Expected: Agent runs hreng-perf-diagnose and produces a PIP template
```

**Test hreng-org:**
```
You: "Plan headcount for next two quarters"
Expected: Agent runs hreng-skills + hreng-ladder and outputs headcount plan
```

**Verify agents:**
- Check `/agents` lists all 3 agents
- Trigger conditions work as expected

### 4. Test Hooks

Hooks run automatically on events:

**Test PreToolUse validation (legal language):**
```
1. Create file: pip-john-doe.md
2. Write content with problematic language: "You're fired", "lazy"
3. Try to Write file
Expected: Hook runs validate-legal-language.sh, warns about problematic terms
```

**Test PostToolUse logging:**
```
1. Run: git log --since="1 week ago"
Expected: Hook logs metrics analysis to ~/.claude/clous-hreng/logs/
```

**Test UserPromptSubmit suggestions:**
```
You: "I need to run a performance review cycle"
Expected: Hook suggests using /clous:feedback-round or relevant agents
```

## Validation Scripts

Run validation scripts to check data quality:

```bash
# Validate hiring intake
python skills/hreng-hire-intake/scripts/validate-intake.py intake-example.json

# Validate PIP for legal language
bash scripts/validate-legal-language.sh pip-example.md

# Validate plugin structure
bash scripts/validate-plugin.sh
```

## Integration Testing

### Scenario 1: Complete Hiring Flow

```
1. /clous:intake
   → Creates intake JSON

2. Ask: "Build a hiring plan for this role"
   → hreng-hiring agent assembles strategy + interview loop
   → Provides consolidated plan
```

### Scenario 2: Performance Management

```
1. /clous:feedback-round "Alice Smith"
   → Generates feedback prompts
   → Collects responses
   → Synthesizes themes

2. /clous:review-packet "Alice Smith" "Senior"
   → Creates promotion packet

3. If performance concerns:
   /clous:pip "Bob Jones"
   → Creates legal-safe PIP
```

### Scenario 3: Team Health Check

```
1. /clous:health-check
   → Analyzes git patterns
   → Checks burnout indicators
   → Generates health report

2. If burnout detected:
   Ask: "Analyze workload distribution"
   → hreng-burnout skill runs
   → Recommends interventions
```

## Configuration Testing

Test with team-specific settings:

```bash
# Create .claude/clous-hreng.local.md
cp templates/settings-template.md .claude/clous-hreng.local.md

# Edit with your team details
# Test that skills/commands use team config
```

## Known Limitations

1. **Validation scripts require Python 3.7+**
2. **Git analysis requires git repos in paths specified**
3. **WebSearch for comp data requires internet connection**
4. **Some skills reference templates that may need customization**

## Troubleshooting

**Skills not loading:**
- Check `claude --version` (need 1.0.33+)
- Verify SKILL.md has proper frontmatter
- Run `bash scripts/validate-plugin.sh`

**Commands not appearing:**
- Check commands/*.md files exist
- Restart Claude Code
- Try `/help` to list available commands

**Agents not triggering:**
- Verify agent descriptions match your queries
- Check agent .md files have proper frontmatter
- Agents may need specific phrases to trigger

**Hooks not running:**
- Check hooks/hooks.json syntax
- Verify script paths use ${CLAUDE_PLUGIN_ROOT}
- Check script permissions (chmod +x)

## Reporting Issues

Found a bug? Missing feature?

1. Check TESTING.md (this file) for known issues
2. Run validation: `bash scripts/validate-plugin.sh`
3. Report at: https://github.com/clousai/agents/issues

Include:
- Claude Code version
- Error message
- Steps to reproduce
- Expected vs actual behavior

## Success Criteria

Plugin is ready when:
- ✅ All 12 skills load and trigger correctly
- ✅ All 6 commands execute without errors
- ✅ All 4 agents trigger on appropriate scenarios
- ✅ Hooks run successfully
- ✅ Validation scripts pass
- ✅ Integration scenarios complete end-to-end

---

**Next Steps:** After testing, see [CONTRIBUTING.md](./CONTRIBUTING.md) for how to contribute improvements or [README.md](./README.md) for usage documentation.
