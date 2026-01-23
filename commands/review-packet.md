---
name: review-packet
description: Generate promotion or performance review documentation packet
argument-hint: "[employee name] [target level]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Review Packet Generator

Create comprehensive promotion packets or performance review documentation.

## Process

1. **Determine packet type**:
   - Promotion packet (specify target level)
   - Performance review (current level)
   - Annual review

2. **Gather evidence** using AskUserQuestion:
   - Key projects and accomplishments
   - Technical contributions
   - Leadership examples
   - Collaboration examples
   - Peer feedback

3. **Map to competencies** using developer-career-ladder skill:
   - Technical excellence (60-70%)
   - Leadership (10-30%)
   - Collaboration (10-20%)
   - Level-specific expectations

4. **Structure packet**:
   - Summary (1 paragraph)
   - Competency evidence with examples
   - Peer feedback quotes
   - Growth trajectory
   - Recommendation

5. **Generate document**:
   - Save to `promotion-{name}-{level}-{date}.md`
   - Include approval checkboxes
   - Add supporting artifacts (links to work)

## Tips

- Use promotion-packet template
- Include specific, quantified impact
- Get peer feedback quotes
- Show growth over time
