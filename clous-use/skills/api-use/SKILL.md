---
name: api-use
description: Use when an AI agent should call Clous API v1 directly through the SDK or HTTP to manage objects, agent runs, webhooks, and tool retrieval.
---

# Clous API Use

Use direct API calls when MCP is unavailable or when the user asks for code-level integration.

## Workflow

1. Discover `GET /v1/info/`.
2. Authenticate with a scoped bearer token.
3. Use `/v1/objects/types/` to avoid guessing object resources.
4. For agent tasks, create a response run and poll status.
5. For write operations, include a concise reason in logs or caller metadata when possible.
