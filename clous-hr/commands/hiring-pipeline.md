---
name: hiring-pipeline
description: Launch interactive hiring intake wizard to gather structured role requirements
argument-hint: "[optional: role title]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Hiring Intake Wizard

Launch interactive wizard to create structured hiring intake document.

## Process

1. **Gather role context** using AskUserQuestion:
   - Role title, level, team
   - Business context (new headcount vs backfill)
   - Target start date and urgency

2. **Define requirements**:
   - Must-have vs nice-to-have skills
   - Years of experience
   - Technical competencies

3. **Map competencies**:
   - Technical weight (typically 60-70%)
   - Leadership weight (typically 10-30%)
   - Collaboration weight (typically 10-20%)

4. **Set compensation**:
   - Research market rates
   - Define base + equity ranges
   - Document positioning (market-rate, above, below)

5. **Plan timeline**:
   - Target start date
   - Interview capacity (slots per week)
   - Estimated weeks to hire

6. **Generate output**:
   - Save JSON to `intake-{role}-{date}.json`
   - Validate with hiring-pipeline skill
   - Present next steps

## Tips

- Use hiring-pipeline skill for guidance
- Validate output with `skills/hiring-pipeline/scripts/validate-intake.py`
- Share intake with recruiter and hiring manager
- Use output as input for the `people-hiring` agent
