---
name: pip
description: Start performance improvement plan workflow with legal-safe documentation
argument-hint: "[employee name]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# PIP Wizard

Create fair, legal-safe Performance Improvement Plans.

## ⚠️ Important Warnings

- **Always consult HR and legal before issuing PIP**
- PIPs are serious employment actions
- Ensure prior feedback has been documented
- Consider if PIP is appropriate vs. other interventions

## Process

1. **Document performance gaps**:
   - Specific, observable behaviors (not vague criticisms)
   - Dates and evidence
   - Impact on team/product
   - Prior feedback attempts

2. **Set improvement goals** using the `people-performance` agent:
   - Specific, measurable objectives
   - Clear success criteria
   - Realistic timeline (60-90 days)
   - Checkpoints (week 2, 4, 8, 12)

3. **Define support**:
   - Weekly 1:1s
   - Mentorship/pairing
   - Training resources
   - Tools/access needed

4. **Use legal-safe language**:
   - Avoid vague criticisms ("attitude", "culture fit")
   - Focus on observable behaviors
   - Be specific and measurable
   - Run validation script

5. **Generate PIP document**:
   - Save to `pip-{name}-{date}.md`
   - Validate with `scripts/validate-pip-legal.py`
   - Review with HR before delivery

## Tips

- **Never surprise an employee with a PIP**
- Document informal feedback first
- Be specific and measurable
- Provide genuine support
- Consult legal/HR
