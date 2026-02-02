# Quick Start - Clous HR Engineering Plugin

Welcome! This plugin provides comprehensive tools for engineering management - from hiring to performance management.

## Installation

### Option 1: Test Locally (Recommended for first use)

```bash
cd /Users/alvipe/Desktop/SOFTWARE/agents
claude --plugin-dir .
```

### Option 2: Install Permanently

```bash
# Copy to Claude plugins directory
mkdir -p ~/.claude/plugins
cp -r /Users/alvipe/Desktop/SOFTWARE/agents ~/.claude/plugins/clous-hreng
claude
```

## First Steps

### 1. Configure for Your Team

```bash
# Copy settings template
cp templates/settings-template.md .claude/clous-hreng.local.md

# Edit with your team details
# - Engineering levels
# - Compensation bands
# - Performance cycles
# - Tech stack
```

### 2. Try a Command

```bash
# Launch hiring intake wizard
/clous:intake

# Create onboarding plan
/clous:onboard

# Run team health check
/clous:health-check
```

### 3. Use a Skill

Skills activate automatically when you ask relevant questions:

```
"I need a structured hiring intake for a senior role"
→ Invokes hreng-hire-intake skill

"I'm worried about team burnout"
→ Invokes hreng-burnout skill
```

## Common Workflows

### Hire a New Engineer

```
1. /clous:intake
   → Creates structured hiring intake

2. "Build a hiring plan for this role"
   → hreng-hiring agent assembles strategy + interview loop
```

### Onboard a New Hire

```
1. /clous:onboard
   → Creates 30/60/90 day plan

2. "Create career ladder for reference"
   → hreng-ladder skill outputs level expectations

3. Schedule checkpoints from plan
```

### Manage Performance

```
1. /clous:feedback-round
   → Collects structured feedback via hreng-performance agent

2. /clous:review-packet
   → Generates promotion/review docs

3. If needed: /clous:pip
   → Builds PIP plan via hreng-performance agent
```

### Check Team Health

```
1. /clous:health-check
   → Analyzes git patterns, metrics

2. "Analyze workload distribution"
   → hreng-burnout skill runs
```

## Available Tools

### 📚 Skills (7) - Auto-activate on relevant questions
- `hreng-hire-intake`
- `hreng-hire-eval`
- `hreng-onboard-306090`
- `hreng-ladder`
- `hreng-skills`
- `hreng-perf-diagnose`
- `hreng-burnout`

### ⚡ Commands (6) - Interactive wizards
- `/clous:intake` - Hiring intake
- `/clous:feedback-round` - Feedback collection
- `/clous:review-packet` - Promotion/review docs
- `/clous:pip` - PIP workflow
- `/clous:health-check` - Team diagnostics
- `/clous:onboard` - 30/60/90 planner

### 🤖 Agents (3) - Orchestrators
- `hreng-hiring`
- `hreng-performance`
- `hreng-org`

## Getting Help

- **Documentation:** See [README.md](./README.md)
- **Testing:** See [TESTING.md](./TESTING.md)
- **Contributing:** See [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Issues:** https://github.com/clousai/agents/issues
- **Support:** team@clous.ai

## Tips

1. **Start with `/clous:intake`** for hiring
2. **Use `/help`** to see all commands
3. **Configure team settings** in `.claude/clous-hreng.local.md`
4. **Validate outputs** with scripts in `skills/*/scripts/`
5. **Consult legal** before PIPs, terminations, compensation decisions

## Legal Reminder

⚠️ This plugin provides guidance, NOT legal advice.

Always consult with HR and legal counsel before:
- Issuing PIPs
- Terminating employees
- Making compensation decisions
- Conducting performance reviews
- Any employment decisions

---

**Ready to start?** Try: `/clous:intake` or ask "How do I hire a senior engineer?"
