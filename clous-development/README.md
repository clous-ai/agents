# Clous Development

Developer plugin for building Clous integrations.

## Includes

- Python SDK and CLI in `sdk/python`
- TypeScript SDK in `sdk/typescript`
- Skills for API, CLI, remote MCP, OAuth, A2A, webhooks, and SDK release checks
- Commands and agents for integration design, implementation, and security review

## Common Commands

```bash
python scripts/check-development-plugin.py
PYTHONPATH=sdk/python/src python -m clous_sdk.cli info
```

Use scoped credentials through `CLOUS_API_KEY` or `CLOUS_ACCESS_TOKEN`.
