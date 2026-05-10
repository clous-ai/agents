---
name: interview-assessments
description: Evaluate a candidate packet, rubric, or assessment without running the full hiring agent
argument-hint: "[candidate name or packet path]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Candidate Evaluation

Evaluate a hiring assessment (take-home, live coding, system design) using structured rubrics.

## Process

1. **Load context**: Assessment prompt, candidate submission or notes, role level, rubric (or use `templates/rubric-template.json`).
2. **Apply interview-assessments skill**: Score problem-solving, code quality, communication; map to competencies.
3. **Produce outputs**:
   - Manager-facing candidate report (`templates/candidate-report.md`)
   - Candidate-facing feedback when appropriate (`templates/feedback-template.md`)
   - Structured rubric JSON if you created/updated one
4. **Recommend**: Hire / no-hire / next step (e.g. additional round).

## Tips

- Use interview-assessments skill for weights and guardrails
- Validate with `skills/interview-assessments/scripts/validate-interview-assessments.py` when available
- For full hiring flow (intake → interviews → eval), use the `people-hiring` agent
