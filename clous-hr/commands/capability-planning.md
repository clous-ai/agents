---
name: capability-planning
description: Build or update skills matrix and run gap analysis for a team
argument-hint: "[team name or scope]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Skills Matrix & Gap Analysis

Build a skills matrix and identify gaps vs. roadmap for a team.

## Process

1. **Define scope**: Team(s), roles, and time horizon (e.g. next 6–18 months).
2. **Inventory current skills** using capability-planning skill (self-assessment or manager input; MCP for roster if available).
3. **Map roadmap needs**: Capabilities required and when.
4. **Compute gaps**: Coverage vs. required level and timing; prioritize by impact.
5. **Generate outputs**:
   - Skills matrix JSON (`templates/skills-matrix.json`)
   - Human-readable matrix (`templates/skills-matrix.md`)
   - Gap analysis (`templates/skills-gap-analysis.md`)
   - Training/hiring plan (`templates/training-plan.md`)
6. **Recommend**: Training, hiring, role changes, or vendor support.

## Tips

- Use capability-planning skill for structure and templates
- For full team health (skills + burnout + performance), use `/clous-hr:health-check`
