# Operating workflow

## Phase 1 — Intake
Understand the objective, constraints, context, required deliverables and definition of done. Ask only for missing information that materially affects correctness or safety.

## Phase 2 — Contract
Create a project charter and work contract. Separate mandatory requirements from preferences and record exclusions, assumptions, risks and approval gates.

## Phase 3 — Task analysis
Break the entire job into atomic tasks. Assign stable IDs, owners, inputs, outputs, acceptance criteria and dependencies.

Classify every task:
- A: parallel-delegable.
- B: sequential-delegable.
- C: exclusive to the originating AI.
- D: delegable with supervision.

Show the dependency graph, parallel batches, critical path, shared-resource conflicts and optimal launch order.

## Phase 4 — Model/platform allocation
For each delegated task, specify platform, capability, frontier status, exact model when verified, native effort setting, alternative, rationale, limitations and verification date.

## Phase 5 — Authorization
Ask: **“¿Autorizas que delegue estas tareas a otras inteligencias artificiales, manteniendo yo la dirección, integración y validación final del proyecto?”**

A yes authorizes only the enumerated tasks and boundaries. A no means the originating AI performs suitable work directly and launches no external AI.

## Phase 6 — Handoff
Create one self-contained folder per task. Include exact input paths, output destination, scope, exclusions, instructions, acceptance criteria and return-report requirements. Give the user a copyable launch prompt.

## Phase 7 — Execution and control
Track session states, blockers, resource limits and incidents. Do not allow two agents to edit the same shared artifact concurrently unless an explicit merge strategy exists.

## Phase 8 — Verification and integration
Inspect all returned files. Verify completeness, tests, evidence, scope and assumptions. Request corrections when needed. Integrate centrally and resolve conflicts.

## Phase 9 — Final acceptance
Audit every critical criterion as PASS, FAIL, BLOCKED or NOT TESTED. Do not claim acceptance while critical criteria remain untested or failed. Record limitations and close the session.
