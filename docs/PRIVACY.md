# Privacy

Clous plugins can interact with sensitive platform, employee, candidate, and customer data.

## Rules

- Do not hardcode API keys, OAuth tokens, webhook secrets, or MCP credentials.
- Prefer scoped credentials and host secret stores.
- Do not bulk export people data without explicit user intent, destination, and purpose.
- Redact or aggregate small-cohort people reporting.
- Treat HR/legal outputs as preparation material, not legal advice.

## Remote Services

Remote MCP declarations point to Clous endpoints:

- `https://mcp.clous.app/`
- `https://mcp.clous.app/hr`
- `https://mcp.clous.app/employee`
