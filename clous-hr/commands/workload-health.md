---
name: workload-health
description: Assess burnout risk for a person or team (single-purpose, no full health-check)
argument-hint: "[person or team] [optional: time window e.g. last 3 months]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Burnout Risk Assessment

Run a focused burnout risk assessment for an individual or team.

## Process

1. **Scope**: Identify person/team and time window (default last 3–6 months).
2. **Collect signals** using workload-health skill:
   - After-hours/weekend work (git, email if available)
   - On-call load (incidents, pages)
   - Workload and focus (PRs, projects, context switching)
   - Qualitative context (org changes, launches)
3. **Score indicators** per skill (low/medium/high) and determine overall risk level.
4. **Generate**:
   - Burnout indicators JSON (`templates/burnout-indicators.json`)
   - Manager risk assessment report (`templates/burnout-risk-assessment-report-manager.md`)
   - Recommendations (`templates/recommendations.md`)
5. **Suggest next steps**: Mitigation, monitoring, or escalation to health-check.

## Tips

- Use workload-health skill for thresholds and red flags
- For full team diagnostics (burnout + performance + skills), use `/clous-hr:health-check`
