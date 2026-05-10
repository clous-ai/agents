# Clous Development Team

Owns developer integration guidance, SDKs, protocol adapters, and contract validation for Clous external surfaces.

## Operating Rules

- Treat `cloush-server` as the backend source of truth for `/v1`, `/a2a`, OAuth, and remote MCP contracts.
- Keep SDK behavior strict and predictable for AI agents: explicit timeouts, structured errors, deterministic JSON output, and no hidden retries beyond configured retry policy.
- Never hardcode credentials in examples, hooks, commands, or tests.
