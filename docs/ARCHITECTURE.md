# Architecture

This repo is a plugin marketplace, not a single plugin.

```
Marketplace manifests
  |
  +-- clous-development
  |     +-- SDKs, API/CLI/MCP/OAuth/A2A/webhook skills
  |
  +-- clous-use
  |     +-- safe agent operation skills and commands
  |
  +-- clous-hr
        +-- people operations skills, commands, agents, hooks
```

## Ownership

- Root owns marketplace metadata, shared validation, and repository-wide docs.
- Plugin roots own their own manifests, skills, commands, agents, hooks, scripts, assets, and team profiles.
- Runtime API contracts are owned by `cloush-server`; this repo packages SDKs and agent-facing integration surfaces.
