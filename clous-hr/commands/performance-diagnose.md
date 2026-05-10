---
name: performance-diagnose
description: Diagnose performance for a person or team without running full health-check
argument-hint: "[person or team] [optional: time window e.g. last quarter]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Performance Diagnosis

Run a focused performance diagnosis for an individual or team.

## Process

1. **Scope**: Person/team and time window (e.g. last 1–3 quarters).
2. **Collect signals** using performance-diagnose skill:
   - Velocity, quality, reviews, feedback
   - Role expectations (career path if available)
   - Org/product context
3. **Cluster patterns**: Individual vs. systemic; root causes.
4. **Map to interventions** with owners, timelines, success metrics.
5. **Generate**:
   - Diagnostic framework / metrics template if needed
   - Performance diagnosis report (`templates/performance-diagnosis-report.md`)
6. **Recommend**: Conversation prep, PIP consideration, or process changes.

## Tips

- Use performance-diagnose skill for framework and templates
- If burnout is suspected, run `/clous-hr:workload-health` first
- For full team diagnostics, use `/clous-hr:health-check`
