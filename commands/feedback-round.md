---
name: feedback-round
description: Initiate team feedback collection cycle with structured prompts
argument-hint: "[employee name]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Feedback Collection Wizard

Launch structured feedback collection for performance reviews or 360 evaluations.

## Process

1. **Define scope**:
   - Who is feedback about?
   - Who should provide feedback? (peers, manager, cross-functional)
   - Timeline for collection

2. **Generate prompts** using developer-feedback-collector skill:
   - Technical excellence questions
   - Leadership questions  
   - Collaboration questions
   - Specific examples required

3. **Collect responses**:
   - Send prompts to respondents
   - Set deadline (typically 1-2 weeks)
   - Option for anonymous feedback

4. **Synthesize**:
   - Identify themes (3+ mentions)
   - Group examples by theme
   - Note outliers and contradictions
   - Generate actionable items

5. **Deliver**:
   - Create feedback summary document
   - Prepare for 1:1 delivery
   - Set action plan

## Tips

- Mix attributed and anonymous feedback
- Ask for specific examples, not generalizations
- Synthesize themes across responses
- Focus on actionable insights
