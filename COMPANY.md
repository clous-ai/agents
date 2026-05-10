# Clous Agent Company

This repository publishes Clous plugins for AI coding agents and agent teams.

## Plugin Families

- `clous-development`: developer-facing integration pack for the SDKs, CLI, API, OAuth, A2A, webhooks, and remote MCP.
- `clous-use`: operator-facing pack for external AI agents that need to use Clous safely.
- `clous-hr`: people operations pack for hiring, onboarding, performance, reporting, change management, and HR/legal workflows.

## Distribution Surfaces

- Codex marketplace: `.agents/plugins/marketplace.json`
- Claude marketplace: `.claude-plugin/marketplace.json`
- Cursor-compatible marketplace: `.cursor-plugin/marketplace.json`

Each plugin is intentionally self-contained. Do not add active skills, commands, agents, hooks, SDK code, or MCP config at the repository root.
