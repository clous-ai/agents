# Changelog

All notable changes to the Clous HR Engineering Plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-02

### Breaking

- Renamed skills to `hreng-*` prefixes:
  - `developer-hiring-intake` → `hreng-hire-intake`
  - `developer-assessment-evaluator` → `hreng-hire-eval`
  - `developer-onboarding-30-60-90` → `hreng-onboard-306090`
  - `developer-career-ladder` → `hreng-ladder`
  - `developer-skills-inventory` → `hreng-skills`
  - `developer-performance-diagnostic` → `hreng-perf-diagnose`
  - `developer-burnout-diagnose` → `hreng-burnout`
- Removed skills (now handled inside agents): `developer-recruiting-strategy`, `developer-interview-loop-design`, `developer-feedback-collector`, `developer-pip-designer`, `developer-headcount-planner`
- Replaced autonomous validators with orchestrator agents: `hreng-hiring`, `hreng-performance`, `hreng-org`

### Added

- Remote MCP server declarations for `clous-hr` and `clous-employee`
- Standardized skill skeleton: `examples/`, `templates/`, `references.md`
- Docs: `docs/NAMING.md`, `docs/PRIVACY.md`, `docs/QUICKSTART.md`, `docs/ARCHITECTURE.md`

## [0.1.0] - 2026-01-22

### Added

**Skills (12):**
- `hreng-hire-intake` - Structured hiring intake → JSON
- `hreng-hire-eval` - Evaluate assessments, detect trivia over-indexing
- `hreng-onboard-306090` - New hire onboarding plans with measurable outcomes
- `hreng-ladder` - Engineering levels, competencies, promotion packets
- `hreng-skills` - Team skills matrix + gap analysis
- `hreng-perf-diagnose` - Performance pattern detection
- `hreng-burnout` - Workload and burnout analysis via git/metrics

**Commands (6):**
- `/clous:intake` - Interactive hiring intake wizard
- `/clous:feedback-round` - Feedback collection cycle
- `/clous:review-packet` - Promotion/review documentation generator
- `/clous:pip` - Performance improvement plan workflow
- `/clous:health-check` - Team health diagnostics
- `/clous:onboard` - 30/60/90 day onboarding plan creator

**Agents (3):**
- `hreng-hiring` - Orchestrates hiring intake, strategy, loop, and evaluation
- `hreng-performance` - Orchestrates performance diagnosis and intervention plans
- `hreng-org` - Orchestrates skills inventory, ladders, and headcount planning

**Infrastructure:**
- Hooks for legal language validation, metrics logging, skill suggestions
- Validation scripts (Python) for intake, PIPs, assessments
- Comprehensive templates (JSON schemas, documents, frameworks)
- Legal compliance references (EEOC, state laws, protected classes)
- Team configuration system (.local.md files)

**Documentation:**
- README with installation, usage, examples
- TESTING guide with component and integration tests
- CONTRIBUTING guide for community contributions
- LICENSE (MIT) with legal disclaimer

### Features

- **Legal compliance focus:** EEOC guidelines, pay transparency, bias detection
- **Quantitative models:** Capacity planning formulas, burnout thresholds, comp benchmarking
- **Qualitative frameworks:** Competency models, interview rubrics, feedback synthesis
- **Progressive disclosure:** Lean SKILL.md files with detailed references/
- **Interactive workflows:** Multi-step commands using AskUserQuestion
- **Agent orchestrators:** Multi-step workflows with standardized templates
- **Evidence-based:** Templates based on industry best practices and research

### Security

- Validation hooks for legal language in performance documents
- No hardcoded credentials or sensitive data
- Local-only processing (no external data transmission except WebSearch for comp data)

## [Unreleased]

### Planned

- HRIS integration (MCP servers for Bamboo, Workday, Greenhouse)
- Advanced analytics (turnover prediction, promotion readiness scoring)
- Multi-language support (Spanish, Mandarin)
- Company-specific customization packs
- Slack/Teams integrations for feedback collection
- Mobile app companion

### Under Consideration

- AI-powered interview question generation
- Automated compensation benchmarking updates
- Performance review template library
- Team diversity analytics
- Succession planning tools

---

## Version History

- **1.0.0 (2026-02-02):** Breaking rename to `hreng-*`, new orchestrator agents, MCP server declarations
- **0.1.0 (2026-01-22):** Initial release with 12 skills, 6 commands, 4 agents

---

For upgrade instructions and breaking changes, see [UPGRADING.md](./UPGRADING.md) (when available).
