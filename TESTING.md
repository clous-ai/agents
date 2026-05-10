# Testing

Run structural validation first:

```bash
python scripts/validate_plugins.py
```

Plugin-local checks:

```bash
python clous-development/scripts/check-development-plugin.py
python clous-use/scripts/check-use-plugin.py
python clous-hr/scripts/check-hr-plugin.py
```

Python SDK smoke checks:

```bash
PYTHONPATH=clous-development/sdk/python/src python -m pytest clous-development/sdk/python/tests
PYTHONPATH=clous-development/sdk/python/src python -m clous_sdk.cli --help
```

TypeScript SDK check, when TypeScript is installed:

```bash
tsc --noEmit -p clous-development/sdk/typescript/tsconfig.json
```
