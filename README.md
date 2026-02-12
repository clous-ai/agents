# Clous HR Engineering Plugin

> Comprehensive engineering management toolkit for the complete employee lifecycle - from hiring to performance management.

## Overview

The Clous HR Engineering Plugin is a professional toolkit for engineering leaders, helping them navigate the complete employee lifecycle with evidence-based practices, legal compliance, and structured frameworks.

## Features

### 🎯 Core Capabilities

- **Talent Acquisition**: Structured hiring intake, interview planning, and assessment evaluation
- **Onboarding & Development**: 30/60/90 plans, career ladders, and skills inventory
- **Performance Management**: Performance diagnostics, feedback/PIP planning, and burnout detection
- **Org Planning**: Headcount planning and capacity modeling (via agents)

### 📋 Skills (10 workflows)

| Skill | Purpose |
|-------|---------|
| `hreng-hire-intake` | Structured hiring intake → JSON |
| `hreng-hire-eval` | Evaluate assessments, detect trivia over-indexing |
| `hreng-onboard-306090` | Generate role-specific onboarding plans |
| `hreng-ladder` | Define levels, competencies, promotion packets |
| `hreng-skills` | Team skills inventory and gap analysis |
| `hreng-perf-diagnose` | Performance pattern analysis |
| `hreng-burnout` | Workload and burnout pattern detection |
| `hreng-1-1-prep` | 1:1 agenda and talking points from feedback/goals |
| `hreng-offboard` | Exit checklist, handoff doc, access revoke |
| `hreng-router` | Command ↔ skill mapping (when to use what) |

### ⚡ Commands (13)

- `/clous:intake` - Launch hiring intake wizard
- `/clous:eval` - Evaluate candidate packet / rubric / assessment
- `/clous:burnout` - Assess burnout risk (person/team)
- `/clous:skills-gap` - Build skills matrix and gap analysis
- `/clous:perf-diagnose` - Diagnose performance (person/team)
- `/clous:ladder` - Define/update ladder and level definitions
- `/clous:1-1-prep` - 1:1 agenda and talking points
- `/clous:offboard` - Exit checklist and handoff
- `/clous:feedback-round` - Initiate team feedback collection
- `/clous:review-packet` - Generate promotion/review documentation
- `/clous:pip` - Start PIP workflow
- `/clous:health-check` - Run team health diagnostics
- `/clous:onboard` - Create 30/60/90 plan for new hire

### 🤖 Agents (3 orchestrators)

- `hreng-hiring` - Intake → strategy → interview loop → evaluation
- `hreng-performance` - Diagnose performance + feedback/PIP planning
- `hreng-org` - Skills inventory + ladder alignment + headcount plan

### 🔧 Hooks

- **PreToolUse**: MCP legitimacy check (HR workflow vs exfil); validate legal language in PIPs/feedback; PII guard; guard destructive Bash
- **PostToolUse**: After Write/Edit of intake/eval/report/PIP → suggest next command; log metrics; validate JSON
- **UserPromptSubmit**: Suggest relevant /clous commands
- **SubagentStop**: Append one-liner to session audit (Subagent X produced Y)
- **Stop**: Legal/termination caveat; PIP/termination reminder to involve HR/legal
- **SessionStart** / **SessionEnd** / **PreCompact**: Session and compaction behavior

## Installation

### As a Claude Code Plugin

```bash
# Load during development
claude --plugin-dir ./agents

# Or install permanently
cd ~/.claude/plugins
git clone https://github.com/clousai/agents.git clous-hreng
```

### As Agent Skills (NPM)

```bash
npx skills add clousai/agents
```

## Configuration

Create a `.claude/clous-hreng.local.md` file to customize for your team:

```yaml
---
# Team Configuration
team_name: "Platform Engineering"
company_stage: "scaleup"  # startup|scaleup|enterprise
team_size: 45

# Engineering Levels
engineering_levels:
  - name: "Junior"
    years_exp: "0-2"
  - name: "Mid"
    years_exp: "2-5"
  - name: "Senior"
    years_exp: "5-8"
  - name: "Staff"
    years_exp: "8+"
  - name: "Principal"
    years_exp: "10+"

# Performance & Feedback
performance_cycle: "biannual"
feedback_culture: "continuous"

# Compensation (optional)
compensation_bands:
  junior: "$120k-150k"
  mid: "$150k-200k"
  senior: "$200k-280k"

# Legal & Compliance
jurisdiction: "US-California"
legal_review_required: true
---

Additional team context:
- Tech stack: Python, React, Kubernetes
- Remote policy: Hybrid
```

## Usage Examples

### Hiring a New Engineer

```bash
# Start with intake
/clous:intake

# Claude will guide you through:
# - Role definition
# - Must-haves vs nice-to-haves
# - Compensation bands
# - Timeline

# Output: Structured JSON + job description draft
```

### Onboarding a New Hire

```bash
/clous:onboard

# Creates comprehensive 30/60/90 plan with:
# - Measurable outcomes
# - Key stakeholders
# - Risk mitigation
# - Success criteria
```

### Running Performance Review Cycles

```bash
# Collect feedback
/clous:feedback-round

# Analyze patterns
# (Just mention "I'm worried about team burnout")
# → hreng-burnout skill runs

# Generate review packets
/clous:review-packet
```

## Legal & Compliance

⚠️ **Important**: This plugin provides guidance based on best practices and common legal frameworks, but it is **not legal advice**. Always consult with HR and legal counsel before:

- Implementing PIPs
- Terminating employees
- Making compensation decisions
- Conducting performance reviews

The plugin includes:
- EEOC compliance guidelines
- State-specific references (when configured)
- Legal language validation hooks
- Documentation best practices

## Contributing

We welcome contributions! See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

### Development Setup

```bash
# Clone repository
git clone https://github.com/clousai/agents.git
cd agents

# Test locally
claude --plugin-dir .
```

## Architecture

```
agents/
├── .claude-plugin/
│   └── plugin.json          # Plugin manifest
├── skills/                   # 7 comprehensive skills
│   ├── hreng-hire-intake/
│   │   ├── SKILL.md         # Main instructions
│   │   ├── references/      # Detailed legal/framework docs
│   │   ├── references.md    # Reference index
│   │   ├── examples/        # Example inputs/outputs
│   │   ├── templates/       # JSON schemas, templates
│   │   └── scripts/         # Validation scripts
│   └── ...
├── commands/                 # 6 interactive wizards
├── agents/                   # 3 orchestrators
├── hooks/
│   └── hooks.json           # Event-driven automation
└── scripts/                 # Shared utilities
```

## Roadmap

- [ ] HRIS integration (MCP servers for Bamboo, Workday, Greenhouse)
- [ ] Advanced analytics (turnover prediction, promotion readiness)
- [ ] Multi-language support
- [ ] Company-specific customization packs
- [ ] Slack/Teams integrations

## License

MIT License - see [LICENSE](./LICENSE) for details.

## Support

- 📧 Email: team@clous.ai
- 💬 Discord: [Join our community](https://discord.gg/clousai)
- 🐛 Issues: [GitHub Issues](https://github.com/clousai/agents/issues)

---

**Built with ❤️ by Clous AI** | [Website](https://clous.ai) | [Documentation](https://docs.clous.ai)
