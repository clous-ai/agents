# Quick Start

## Install Locally

Point your agent host at the marketplace file for the surface you use:

- Codex: `.agents/plugins/marketplace.json`
- Claude: `.claude-plugin/marketplace.json`
- Cursor-compatible: `.cursor-plugin/marketplace.json`

## Validate

```bash
python scripts/validate_plugins.py
```

## Use

- Developers: enable `clous-development`.
- External agents: enable `clous-use`.
- People teams: enable `clous-hr`.

For SDK work:

```bash
cd clous-development/sdk/python
PYTHONPATH=src python -m clous_sdk.cli info
```
