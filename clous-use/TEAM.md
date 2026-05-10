# Clous Use Team

Owns safe operational use of Clous by external AI agents through the CLI, SDKs, API, and MCP servers.

## Operating Rules

- Prefer read-only inspection before mutation.
- Use scoped credentials and avoid bulk export unless the user explicitly asks and the destination is trusted.
- Preserve user/company context in every operation and report permission failures clearly.
