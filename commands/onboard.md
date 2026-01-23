---
name: onboard
description: Create comprehensive 30/60/90 day onboarding plan for new hire
argument-hint: "[new hire name] [role]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Onboarding Plan Creator

Generate role-specific 30/60/90 day onboarding plans with measurable outcomes.

## Process

1. **Gather new hire info**:
   - Name, role, level
   - Start date
   - Manager, onboarding buddy
   - Team context

2. **Design 30-day plan** using developer-onboarding-30-60-90 skill:
   - Goals: Foundation (setup, learn codebase, meet team)
   - Outcomes: Environment setup, first PR, stakeholder meetings
   - Activities: Week-by-week breakdown
   - Stakeholders: Buddy, manager, teammates
   - Risks: Setup blockers, complexity, isolation

3. **Design 60-day plan**:
   - Goals: Contribution (ship features, on-call, relationships)
   - Outcomes: 1-2 features shipped, presented topic, peer feedback
   - Activities: Ramp up ownership
   - Stakeholders: Expanded team, PM, customers

4. **Design 90-day plan**:
   - Goals: Impact (autonomy, initiative, pass probation)
   - Outcomes: Led significant feature, proactive problem-solving
   - Activities: Full autonomy
   - Stakeholders: Leadership, hiring panel feedback

5. **Define checkpoints**:
   - Day 7: Informal check-in
   - Day 30: Formal review
   - Day 60: Midpoint assessment
   - Day 90: Performance review

6. **Customize for level**:
   - Junior: Heavy guidance, learning focus
   - Mid: Moderate support, feature ownership
   - Senior: Quick ramp, early leadership
   - Staff+: Context gathering, strategic influence

7. **Generate plan**:
   - Save to `onboarding-{name}-{date}.json`
   - Create calendar invites for checkpoints
   - Share with new hire pre-start

## Tips

- Customize to role level and team
- Set realistic, measurable outcomes
- Assign onboarding buddy
- Schedule regular checkpoints
- Balance learning with contributions
