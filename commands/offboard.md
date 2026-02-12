---
name: offboard
description: Generate exit checklist, handoff doc, and access-revoke list for a departing team member
argument-hint: "[person] [optional: last day date]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Offboard / Exit Checklist

Produce an exit checklist, handoff plan, and access-revoke list.

## Process

1. **Scope**: Person, role, last day (if known).
2. **Use hreng-offboard skill**: Checklist (access, docs, knowledge transfer, last day), handoff doc template.
3. **Gather** (AskUserQuestion or Read): Systems they use, docs they own, key contacts, handoff recipient.
4. **Generate**:
   - Exit checklist (access revoke, docs, knowledge transfer, final day)
   - Handoff doc (owner, status, contacts)
   - Reminder to coordinate with HR/IT for access and equipment

## Tips

- Use hreng-offboard skill for structure
- Complements onboarding; close the lifecycle with clear handoff
