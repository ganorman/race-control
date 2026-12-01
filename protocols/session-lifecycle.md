# Session lifecycle

States: `CREATED`, `READY`, `RUNNING`, `BLOCKED`, `REVIEW`, `ACCEPTED`, `CLOSED`, `CANCELLED`, `RECOVERY_REQUIRED`.

Transitions require evidence and an authorized owner. `ACCEPTED` means acceptance criteria passed; `CLOSED` means records and handoff are complete. A blocked session must state the blocker and next action. Recovery begins by checking actual artifacts and the last safe checkpoint.
