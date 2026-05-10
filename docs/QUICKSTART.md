# Docs Quickstart

1. Choose the plugin:
   - `clous-development` for integration work.
   - `clous-use` for external agent operation.
   - `clous-hr` for people operations.
2. Validate the marketplace:

```bash
python scripts/validate_plugins.py
```

3. For SDK work, start with:

```bash
cd clous-development/sdk/python
PYTHONPATH=src python -m clous_sdk.cli --help
```
