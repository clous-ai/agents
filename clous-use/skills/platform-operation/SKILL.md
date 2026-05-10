---
name: platform-operation
description: Use when an external AI agent needs to operate Clous safely across MCP, SDK, CLI, and API surfaces while preserving user/company context and avoiding unsafe mutations.
---

# Clous Platform Operation

Use this as the default operating skill for external AI agents using Clous.

## Order of Operations

1. Identify the user's goal, company context, and authorization surface.
2. Prefer read-only discovery before mutation.
3. Choose the safest interface: MCP first when the host has it, SDK/API second, CLI for automation and CI.
4. Preserve object IDs, run IDs, and audit-relevant outputs.
5. Summarize what changed and what still needs human review.

## Safety Defaults

- Never export employee, candidate, or customer data without a stated destination and purpose.
- Do not execute write actions from browser push or passive notification payloads.
- Treat permission failures as real authorization boundaries, not retry prompts.
