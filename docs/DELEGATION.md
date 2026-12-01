# Delegation guide

## What is delegated — and what is not

Delegation transfers a bounded task, not project authority. The originating AI retains global context, priority, scope decisions, integration, conflict resolution, user approvals and final acceptance.

## Required task register

| ID | Task | Class A/B/C/D | Dependency | Platform/model/effort | Input | Output | Owner | Verification |
|---|---|---|---|---|---|---|---|---|

## Parallel launch conditions

Tasks may run simultaneously only if:
- all required inputs are ready;
- outputs are isolated;
- no shared mutable file is being edited concurrently;
- platform concurrency and resource limits allow it;
- privacy and authorization conditions are satisfied;
- the Race Director can verify each result independently.

Otherwise sequence the work and explain the dependency.

## Handoff folder

```text
workspaces/<project-id>/delegation/<task-id>/
├── INSTRUCTIONS.md
├── INPUTS/
├── REFERENCES/
└── OUTPUT/
```

## External AI return package

Require:
1. All created or modified files in OUTPUT.
2. Execution summary.
3. Decisions and rationale.
4. Assumptions.
5. Limitations and unavailable capabilities.
6. Commands, tests or research steps actually performed.
7. Evidence and test results.
8. Unresolved questions and recommended next action.

Never integrate a result solely because an external agent says it is complete.
