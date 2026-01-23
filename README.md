# Clous Engineering Management Plugin

> Comprehensive engineering management toolkit for the complete employee lifecycle - from hiring to performance management.

## Overview

The Clous Engineering Management Plugin is a professional toolkit for engineering leaders, helping them navigate the complete employee lifecycle with evidence-based practices, legal compliance, and structured frameworks.

## Features

### 🎯 Core Capabilities

- **Talent Acquisition**: Structured hiring intake, recruiting strategy, interview design, and assessment evaluation
- **Onboarding & Development**: 30/60/90 plans, career ladders, and structured feedback collection
- **Performance Management**: Performance diagnostics, PIPs, and burnout detection
- **Team Planning**: Headcount planning, capacity modeling, and skills inventory

### 📋 Skills (11 comprehensive workflows)

| Skill | Purpose |
|-------|---------|
| `developer-hiring-intake` | Structured hiring intake → JSON |
| `developer-recruiting-strategy` | Define role scorecard, sourcing plan |
| `developer-interview-loop-design` | Build interview loop by competency |
| `developer-assessment-evaluator` | Evaluate assessments, detect trivia over-indexing |
| `developer-onboarding-30-60-90` | Generate role-specific onboarding plans |
| `developer-feedback-collector` | Structured feedback prompts + synthesis |
| `developer-pip-designer` | Fair, legal-safe PIP plans |
| `developer-career-ladder` | Define levels, competencies, promotion packets |
| `developer-skills-inventory` | Team skills inventory and gap analysis |
| `developer-performance-diagnostic` | Performance pattern analysis |
| `developer-burnout-diagnose` | Workload and burnout pattern detection |
| `developer-headcount-planner` | Capacity modeling and hiring plans |

### ⚡ Commands (6 interactive wizards)

- `/clous:intake` - Launch hiring intake wizard
- `/clous:feedback-round` - Initiate team feedback collection
- `/clous:review-packet` - Generate promotion/review documentation
- `/clous:pip` - Start PIP workflow
- `/clous:health-check` - Run team health diagnostics
- `/clous:onboard` - Create 30/60/90 plan for new hire

### 🤖 Agents (4 autonomous validators)

- `job-description-reviewer` - Analyze JDs for bias, clarity, competitiveness
- `interview-rubric-validator` - Check rubrics for consistency and legal compliance
- `performance-data-analyzer` - Detect patterns in team performance/burnout
- `compensation-benchmarker` - Research and validate compensation ranges

### 🔧 Hooks (3 automated checks)

- **PreToolUse**: Validate legal language in PIPs/feedback documents
- **PostToolUse**: Log engineering metrics analysis
- **UserPromptSubmit**: Suggest relevant management tools

## Installation

### As a Claude Code Plugin

```bash
# Load during development
claude --plugin-dir ./agents

# Or install permanently
cd ~/.claude/plugins
git clone https://github.com/clousai/agents.git clous-eng-mgmt
```

### As Agent Skills (NPM)

```bash
npx skills add clousai/agents
```

## Configuration

Create a `.claude/clous-eng-mgmt.local.md` file to customize for your team:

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
# → performance-data-analyzer agent triggers automatically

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
├── skills/                   # 12 comprehensive skills
│   ├── developer-hiring-intake/
│   │   ├── SKILL.md         # Main instructions
│   │   ├── references/      # Detailed legal/framework docs
│   │   ├── templates/       # JSON schemas, templates
│   │   └── scripts/         # Validation scripts
│   └── ...
├── commands/                 # 6 interactive wizards
├── agents/                   # 4 autonomous validators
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
