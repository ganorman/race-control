---
name: external-handoff
description: "Use to package an authorized task for a separate AI/platform and receive its work safely."
---

# External Handoff

Create one self-contained packet per delegated task. Required layout: `workspaces/<project-id>/delegation/<task-id>/INSTRUCTIONS.md`, `INPUTS/`, `OUTPUT/`, plus optional `REFERENCES/`. Use relative paths only. Include only authorized inputs.

INSTRUCTIONS.md must specify: sufficient project context; task objective; exact scope and exclusions; assigned platform/model/effort recommendation; files to read; files to create; exact output folder; expected formats; acceptance criteria; tests/evidence required; assumptions to report; limitations; stop conditions; and a requirement not to modify files outside OUTPUT unless explicitly authorized.

Provide a copyable launch prompt naming the exact instruction path and output path. Ask the external AI to return all output files plus an execution report, decisions, assumptions, limitations, tests run, evidence and unresolved issues.

On return, compare files with the manifest, inspect content, verify evidence and acceptance tests, scan for scope drift and request corrections if needed. Never merge unverified output. The Race Director remains responsible for integration and acceptance.
