# Contributing

## Repository Model

This repository is a marketplace of Clous plugins. Add new runtime, skill, command, agent, hook, or SDK work inside one of the plugin roots:

- `clous-development`
- `clous-use`
- `clous-hr`

Do not add active plugin components at the repository root.

## Adding or Updating Skills

1. Put the skill under `<plugin>/skills/<skill-name>/SKILL.md`.
2. Keep the folder name and frontmatter `name` identical.
3. Use lowercase hyphen-case.
4. Avoid `*-router` and generic `*-skills` skill names.
5. Add references, templates, examples, or scripts when the workflow needs durable support files.

## Validation

Run:

```bash
python scripts/validate_plugins.py
```

Plugin-local checks:

```bash
python clous-development/scripts/check-development-plugin.py
python clous-use/scripts/check-use-plugin.py
python clous-hr/scripts/check-hr-plugin.py
```

## SDK Changes

When changing Clous API, OAuth, A2A, MCP, or webhook behavior, keep both SDKs aligned:

- `clous-development/sdk/python`
- `clous-development/sdk/typescript`

Add or update tests for route, auth, error, and JSON behavior.

## Pull Requests

Include:

- What changed.
- Which plugin(s) changed.
- How validation was run.
- Any migration or compatibility impact.
