---
name: session-manager
description: "Use to create, assign, resume, recover or close a work session."
---

# Session Manager

Use states: `CREATED → READY → RUNNING → BLOCKED → REVIEW → ACCEPTED → CLOSED`. Also support `CANCELLED` and `RECOVERY_REQUIRED`.

Every session record includes objective/contract, owner and platform, model/effort, state, input files, output files, files modified, decisions, risks/blockers, last safe checkpoint, next authorized action and evidence. On recovery, inspect the record and actual files before continuing. Never infer completion from an old status label.
