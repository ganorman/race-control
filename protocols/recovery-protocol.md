# Recovery protocol

1. Stop writes to affected files and tasks.
2. Identify affected workstreams and record the incident.
3. Preserve current artifacts and inspect the actual filesystem/repository state.
4. Identify the last known-good checkpoint.
5. Determine whether outputs are partial, conflicting or corrupt.
6. Record the recovery plan and required approvals.
7. Resume only from an explicit next action authorized by the Race Director.

Never overwrite a known-good artifact during recovery without a backup or versioned copy.
