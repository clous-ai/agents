---
name: cli-use
description: Use when an AI agent should use the Clous CLI to inspect objects, run agents, retrieve knowledge, or manage webhooks in noninteractive JSON workflows.
---

# Clous CLI Use

Use `clous` from `clous-development/sdk/python`.

## Workflow

1. Verify `CLOUS_API_KEY` or `CLOUS_ACCESS_TOKEN`.
2. Run `clous info`.
3. Use read commands before writes.
4. Keep JSON input in temporary files when payloads are long.
5. Return the command result and exit status.

## Common Commands

```bash
clous info
clous objects types
clous objects list employee
clous agents run --data @payload.json
clous a2a manifest
```
