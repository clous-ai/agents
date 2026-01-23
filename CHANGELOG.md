# Changelog

All notable changes to the Clous Engineering Management Plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-22

### Added

**Skills (12):**
- `developer-hiring-intake` - Structured hiring intake → JSON
- `developer-recruiting-strategy` - Scorecard, sourcing plan, execution
- `developer-interview-loop-design` - Competency-based interview loops
- `developer-assessment-evaluator` - Evaluate assessments, detect trivia over-indexing
- `developer-onboarding-30-60-90` - New hire onboarding plans with measurable outcomes
- `developer-feedback-collector` - Structured feedback prompts + synthesis
- `developer-pip-designer` - Fair, legal-safe Performance Improvement Plans
- `developer-career-ladder` - Engineering levels, competencies, promotion packets
- `developer-skills-inventory` - Team skills matrix + gap analysis
- `developer-performance-diagnostic` - Performance pattern detection
- `developer-burnout-diagnose` - Workload and burnout analysis via git/metrics
- `developer-headcount-planner` - Capacity modeling + hiring recommendations

**Commands (6):**
- `/clous:intake` - Interactive hiring intake wizard
- `/clous:feedback-round` - Feedback collection cycle
- `/clous:review-packet` - Promotion/review documentation generator
- `/clous:pip` - Performance improvement plan workflow
- `/clous:health-check` - Team health diagnostics
- `/clous:onboard` - 30/60/90 day onboarding plan creator

**Agents (4):**
- `job-description-reviewer` - Analyzes JDs for bias, legal compliance, competitiveness
- `interview-rubric-validator` - Validates rubrics for consistency and compliance
- `performance-data-analyzer` - Detects burnout and performance patterns from data
- `compensation-benchmarker` - Researches market compensation using web search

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
- **Proactive agents:** Auto-trigger on relevant user contexts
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

- **0.1.0 (2026-01-22):** Initial release with 12 skills, 6 commands, 4 agents

---

For upgrade instructions and breaking changes, see [UPGRADING.md](./UPGRADING.md) (when available).
