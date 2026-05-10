# Clous Python SDK

Production Python client for Clous external integration surfaces.

```python
from clous_sdk import ClousClient

client = ClousClient(api_key="sk_live_...")
print(client.info())
run = client.create_response({"model": "gpt-5.4", "input": "Summarize company goals"})
```

Environment defaults:

- `CLOUS_API_BASE_URL`, default `https://api.clous.app/v1`
- `CLOUS_API_KEY`
- `CLOUS_ACCESS_TOKEN`
- `CLOUS_MCP_URL`, default `https://mcp.clous.app/`
- `CLOUS_A2A_HMAC_SECRET`

CLI:

```bash
clous info
clous objects types
clous agents run --input "Create a hiring plan"
clous a2a manifest --base-url https://api.clous.app
```
