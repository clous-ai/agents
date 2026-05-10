---
name: career-path
description: Define or update career path and export level definitions
argument-hint: "[optional: track e.g. IC, management, platform]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Career Path

Define, update, or export engineering career path and level definitions.

## Process

1. **Scope**: Full org career path, or specific track (IC, management, platform, data).
2. **Gather inputs**: Existing level structure, job descriptions, org size, calibration constraints.
3. **Apply career-path skill**: Level definitions, competencies, expectations.
4. **Produce**:
   - Levels/competencies JSON (`templates/levels-competencies.json`)
   - Career path levels outline (`templates/career-path-levels-outline.md`)
   - Promotion packet template (`templates/promotion-packet.md`)
5. **Optional**: Export level definitions for intake, review-packet, or calibration.

## Tips

- Use career-path skill for structure and calibration guidance
- Career path output feeds `/clous-hr:review-packet` and hiring intake level expectations
