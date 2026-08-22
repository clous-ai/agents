# Skill & Plugin Maintenance Audit - 2026-06-22

## Summary

- Target repos checked: `/Users/alvipe/Desktop/plugins` and `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`.
- Declared target paths missing: `/Users/alvipe/Desktop/alvarovillalbaa/plugins`, `/Users/alvipe/Desktop/clous-ai/plugins`.
- Source directories checked: `/Users/alvipe/Desktop/agents-fs` and `/Users/alvipe/Desktop/SOFTWARE/CLOUS/agents-fs`.
- Codex session sources found: `/Users/alvipe/.codex/sessions`, `/Users/alvipe/.codex/archived_sessions`, `/Users/alvipe/.codex/memories`, `/Users/alvipe/Library/Application Support/Codex`, `/Users/alvipe/Library/Application Support/OpenAI/Codex`.
- Skills inspected: 129 personal plugin skills, 28 Clous plugin skills, and 6 source `.agents/skills` in each agents-fs repo.
- Skills updated: `remote-mcp-integration`, `knowledge-retrieval`, `people-reporting`, `capability-planning`.
- Skills unchanged: remaining Clous skills and all personal plugin skills.
- Skills proposed: 1 future candidate.
- Subagents proposed: 1 future candidate.
- Elevations: 2.

## Repo Status

| Repo | Branch | Dirty Before | Dirty After | Notes |
|---|---:|---:|---:|---|
| `/Users/alvipe/Desktop/plugins` | `main` | yes | yes | Existing broad skill-fragmentation diff preserved. |
| `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins` | `main` | no | yes | Four Clous skills updated plus audit/changelog docs added. |
| `/Users/alvipe/Desktop/agents-fs` | `codex/research-maintenance-2026-06-17` | yes | unchanged | Source `.agents/skills` inspected only. |
| `/Users/alvipe/Desktop/SOFTWARE/CLOUS/agents-fs` | `main` | yes | unchanged | Source brain docs inspected only. |

## Source Mapping

| Source | Target | Status | Notes |
|---|---|---|---|
| `/Users/alvipe/Desktop/agents-fs/.agents/skills` | `/Users/alvipe/Desktop/plugins` | conflict-preserved | Source files are older monolithic skills; target has newer router/child split. |
| `/Users/alvipe/Desktop/SOFTWARE/CLOUS/agents-fs` | `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins` | updated | Source brain evidence was applied to existing Clous skill instructions. |
| `/Users/alvipe/Desktop/alvarovillalbaa/plugins` | n/a | missing | Inferred current equivalent: `/Users/alvipe/Desktop/plugins`. |
| `/Users/alvipe/Desktop/clous-ai/plugins` | n/a | missing | Inferred current equivalent: `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`. |

## Skills Inventory

| Skill | Repo | Status | Action | Reason |
|---|---|---|---|---|
| `remote-mcp-integration` | Clous | source-informed | updated | Added schema/scope/resource traceability and least-privilege guidance. |
| `knowledge-retrieval` | Clous | source-informed | updated | Added source-id, date-gap, interpretation, and sensitive-HR escalation rules. |
| `people-reporting` | Clous | source-informed | updated | Added AI/automation ROI measurement discipline from the Clous research brain. |
| `capability-planning` | Clous | source-informed | updated | Added skills intelligence and validated-evidence rules. |
| `research` | personal | target-newer | unchanged | Target routes to specialized children and has output/source-contract improvements absent from source. |
| `review` | personal | target-newer | unchanged | Target is the approved router split; source remains old monolith. |
| `second-brain` | personal | target-newer | unchanged | Target routes to `raw-ingestion`; source remains old broad skill. |
| `auto-improve` | personal | target-newer | unchanged | Target routes to eval, memory, knowledge, style, and doc-drift children. |
| `content-writing` | personal | target-newer | unchanged | Target routes to specialized content children; source remains old monolith. |
| `memory-management` | personal | target-improved | unchanged | Target has detailed memory-stack workflow; source is minimal. |

## Codex Session Patterns

| Pattern | Frequency | Existing Coverage | Action |
|---|---:|---|---|
| Test gap review | 60 June session hits | `quality-assurance`, `test-strategy-coverage` | no-action |
| Backward compatibility hard cuts | 58 June session hits | `agentic-development`, `tech-debt-management` | no-action |
| Decentralized logic/canonical owners | 55 June session hits | `tech-debt-management` | no-action |
| Dead-code/orphan cleanup | 54 June session hits | `tech-debt-management` | no-action |
| Bug audits/finding | 52 June session hits | `quality-assurance`, `code-diff-review` | no-action |
| Frontend/backend integration | 21 June session hits | repo-local automations | propose future contract checker only after owner confirmation |
| Documentation updates | 12 June session hits | `code-documentation` | no-action |
| Performance regressions | 11 June session hits | `performance-testing` | no-action |
| Release notes | 10 June session hits | `release-landing` | no-action |
| Research maintenance | 8 June session hits | `research`, `second-brain` | no-action |

## Updates Made

### Skill: `remote-mcp-integration`

- Repo: `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`
- Files changed: `clous-development/skills/remote-mcp-integration/SKILL.md`
- Problem: Tool scope, resource traceability, and host assumptions were not explicit enough.
- Change: Added schema/scope inspection, resource id traceability, least-privilege guidance, and HR/performance citation rules.
- Why: Current source research shows MCP/context exposure is becoming a people-tech integration pattern.
- Validation: Clous validators passed.

### Skill: `knowledge-retrieval`

- Repo: `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`
- Files changed: `clous-use/skills/knowledge-retrieval/SKILL.md`
- Problem: Retrieval output rules were too thin for sensitive HR/support context.
- Change: Added retrieval contract for source surfaces, ids, time windows, confidence, and escalation.
- Why: Clous source docs emphasize governed people context and traceable answers.
- Validation: Clous validators passed.

### Skill: `people-reporting`

- Repo: `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`
- Files changed: `clous-hr/skills/people-reporting/SKILL.md`
- Problem: AI/automation reports could overclaim ROI from time saved alone.
- Change: Added baseline cycle time, decision quality, escalation/error rate, adoption depth, trust, and outcome checks.
- Why: The Clous research brain frames HR AI ROI as a measurement-design problem.
- Validation: Clous validators passed.

### Skill: `capability-planning`

- Repo: `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`
- Files changed: `clous-hr/skills/capability-planning/SKILL.md`
- Problem: The skill leaned on matrix mechanics and self-assessment without enough skills-intelligence discipline.
- Change: Added validated work evidence and build-buy-borrow-reallocate decision rules.
- Why: The source brain defines skills intelligence as a decision system, not taxonomy sprawl.
- Validation: Clous validators passed.

## New Skill Candidates

| Candidate | Reason | Evidence | Recommendation |
|---|---|---|---|
| `frontend-backend-contract-checker` | Repeated cross-repo integration checks appear in June sessions. | 21 `frontend-backed-integration` session hits. | Proposal only; do not create until owner repo and output contract are confirmed. |

## New Subagent Candidates

| Candidate | Reason | Evidence | Recommendation |
|---|---|---|---|
| `contract-check-investigator` | Could independently inspect route and payload drift and return a bounded report. | Same integration pattern. | Proposal only; do not add until the skill owner is confirmed. |

## Docs Updated

| File | Reason |
|---|---|
| `docs/audits/skills/2026-06-22-skill-plugin-maintenance.md` | Record inspection, source conflicts, session patterns, updates, and elevations. |
| `docs/changelog/skills/2026-06-22-skill-plugin-maintenance.md` | Record changed Clous skills and follow-ups. |
| `.gitignore` | Allow required skill audit/changelog outputs while keeping other local docs output ignored. |

## Validation Results

| Check | Result | Notes |
|---|---|---|
| Source `.agents/skills` discovery | pass | Six source skills found in both agents-fs repos. |
| Clous skill inventory | pass | 28 Clous plugin skills found. |
| `python scripts/validate_plugins.py` | pass | Warned `tsc` was not found, so TypeScript typecheck was skipped. |
| `python clous-development/scripts/check-development-plugin.py` | pass | Validated 7 skills and SDK Python modules. |
| `python clous-use/scripts/check-use-plugin.py` | pass | Validated 8 skills. |
| `python clous-hr/scripts/check-hr-plugin.py` | pass | Validated 13 skills. |
| Clous `git diff --check` | pass | No whitespace errors. |

## Elevations

### 1. Declared target paths are missing

- Context: The prompt names `/Users/alvipe/Desktop/alvarovillalbaa/plugins` and `/Users/alvipe/Desktop/clous-ai/plugins`.
- Why I am not deciding automatically: The local machine has `/Users/alvipe/Desktop/plugins` and `/Users/alvipe/Desktop/SOFTWARE/CLOUS/plugins`, which appear to be the current equivalents.
- Options:
  1. Update the automation prompt to the discovered paths.
  2. Recreate the declared paths as separate checkouts.
- Recommendation: Update the automation prompt to the discovered paths.
- Cost of not deciding: Future runs will repeatedly resolve the same path mismatch.

### 2. Source `.agents` skills are stale relative to the plugin repo

- Context: Source `.agents` files are monolithic and do not match the current router split in the personal plugin repo.
- Why I am not deciding automatically: It is unclear whether agents-fs `.agents` should remain an export source or be treated as an installed snapshot.
- Options:
  1. Backport router split into source `.agents`.
  2. Remove stale skill locks from agents-fs and treat plugin repo as authoritative.
- Recommendation: Pick one authoritative source and update `skills-lock.json` accordingly.
- Cost of not deciding: Future sync runs will keep seeing false drift.

## Final Recommendation

Keep the Clous skill updates and resolve source authority for `.agents/skills` before touching the personal plugin skill tree again.
