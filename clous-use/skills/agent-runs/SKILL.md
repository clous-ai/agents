---
name: agent-runs
description: Use when creating, inspecting, waiting for, or summarizing Clous agent runs through `/v1/responses` or A2A run endpoints.
---

# Clous Agent Runs

Agent runs can be created through API responses or A2A.

## Workflow

1. Decide API responses vs A2A based on caller identity.
2. Create the run with explicit input and any required object context.
3. Store `run_id` or `call_id`.
4. Poll until a terminal state or follow the stream URL.
5. Summarize outputs, artifacts, pending approvals, and failures.
