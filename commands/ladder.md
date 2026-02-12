---
name: ladder
description: Define or update career ladder and export level definitions
argument-hint: "[optional: track e.g. IC, management, platform]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Career Ladder

Define, update, or export engineering career ladder and level definitions.

## Process

1. **Scope**: Full org ladder, or specific track (IC, management, platform, data).
2. **Gather inputs**: Existing level structure, job descriptions, org size, calibration constraints.
3. **Apply hreng-ladder skill**: Level definitions, competencies, expectations.
4. **Produce**:
   - Levels/competencies JSON (`templates/levels-competencies.json`)
   - Ladder levels outline (`templates/ladder-levels-outline.md`)
   - Promotion packet template (`templates/promotion-packet.md`)
5. **Optional**: Export level definitions for intake, review-packet, or calibration.

## Tips

- Use hreng-ladder skill for structure and calibration guidance
- Ladder output feeds `/clous:review-packet` and hiring intake level expectations
