---
name: object-management
description: Use when reading, creating, updating, or deleting Clous objects such as employees, candidates, jobs, reviews, skills, and forms.
---

# Clous Object Management

Object operations use `/v1/objects`.

## Workflow

1. Read object types first.
2. List with filters before selecting a target.
3. Retrieve the target object and verify it is the intended record.
4. Apply the smallest create/update/delete operation.
5. Return object ID, changed fields, and any follow-up action.

## Guardrails

- Deleting objects requires explicit user intent.
- Employee and candidate objects may contain sensitive data; do not copy full records into unrelated tools.
