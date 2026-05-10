---
name: remote-mcp-integration
description: Use when configuring, testing, or implementing remote Clous MCP server integrations for Codex, Claude, Cursor, ChatGPT, or other MCP clients.
---

# Remote MCP Integration

Clous publishes remote MCP servers rather than bundling local server binaries in this plugin.

## Servers

- `clous-platform`: `https://mcp.clous.app/`
- `clous-hr`: `https://mcp.clous.app/hr`
- `clous-employee`: `https://mcp.clous.app/employee`

## Workflow

1. Load `.mcp.json` from the plugin root or generate equivalent config with the SDK.
2. Confirm the host supports remote HTTP MCP servers.
3. Authenticate through the host's OAuth flow when required.
4. Run discovery/list tools before invoking mutations.
5. Treat UI resources and structured content as separate output channels.

## Safety

- Do not pass raw employee data to unrelated tools.
- Do not bulk export without destination, purpose, and user confirmation.
- Confirm write tools have a response path back to the product or conversation.
