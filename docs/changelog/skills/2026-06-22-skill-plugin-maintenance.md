# Skill & Plugin Maintenance Changelog - 2026-06-22

## Changed

- Updated `clous-development/skills/remote-mcp-integration/SKILL.md` with MCP schema, scope, resource, and traceability rules.
- Updated `clous-use/skills/knowledge-retrieval/SKILL.md` with source-id, date-gap, confidence, interpretation, and escalation rules.
- Updated `clous-hr/skills/people-reporting/SKILL.md` with AI/automation ROI measurement guardrails.
- Updated `clous-hr/skills/capability-planning/SKILL.md` with skills-intelligence and validated-evidence rules.

## Added

- Added a dated Clous skill maintenance audit under `docs/audits/skills/`.
- Added this dated changelog under `docs/changelog/skills/`.
- Added narrow `.gitignore` exceptions so required skill audit/changelog artifacts are visible to git.

## Deprecated

- None.

## Docs

- Documented the missing declared target paths and inferred local equivalents.
- Documented the stale source `.agents` versus current personal plugin router split conflict.

## Validation

- `python scripts/validate_plugins.py` passed, with TypeScript typecheck skipped because `tsc` is not installed.
- `python clous-development/scripts/check-development-plugin.py` passed.
- `python clous-use/scripts/check-use-plugin.py` passed.
- `python clous-hr/scripts/check-hr-plugin.py` passed.
- `git diff --check` passed.

## Follow-ups

- Decide whether `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins` is the permanent replacement for `/Users/alvipe/Desktop/clous-ai/plugins`.
- Decide whether agents-fs `.agents/skills` should be backported from the plugin repo or treated as old installed snapshots.
