# RACE CONTROL

**Portable, skills-based orchestration for complex AI-assisted work.**

RACE CONTROL helps an AI system plan complex work, decide what to delegate, select suitable AI platforms and model effort, coordinate parallel sessions, inspect external contributions, manage incidents and verify final deliverables.

It uses Formula 1 race direction as an operating metaphor. Terms such as Race Director, Yellow Flag and Safety Car are functional analogies only; this project is not an FIA rulebook and does not claim official FIA equivalence.

## Core governance rule

The originating AI remains the **Race Director**. It retains global context, task decomposition, priorities, dependency resolution, integration, conflict arbitration, user approvals and final acceptance. Other AI systems receive bounded task assignments only. Delegating work does not transfer global command.

## What it does

1. Defines a bounded work contract and observable acceptance criteria.
2. Decomposes the full task into atomic work items before execution.
3. Analyzes every task for delegation and concurrency.
4. Classifies tasks as parallel-delegable, sequential-delegable, original-AI-exclusive, or delegable-with-supervision.
5. Recommends a platform, model class, exact model when verifiable, and effort setting for each external task.
6. Requests user authorization before external delegation.
7. Creates self-contained handoff packets with exact input/output paths.
8. Tracks sessions, risks, blockers, incidents and recovery points.
9. Verifies external outputs before integration.
10. Audits the final result against the original contract.

## Quick start

1. Make this repository's `skills/` directory available to your compatible AI agent.
2. Start with [skills/race-director/SKILL.md](skills/race-director/SKILL.md).
3. The Race Director reads [protocols/quality-gates.md](protocols/quality-gates.md), then invokes relevant skills.
4. Before execution, it must complete the delegation analysis in [skills/parallel-delegation/SKILL.md](skills/parallel-delegation/SKILL.md).
5. It must obtain explicit authorization before sending tasks to external AIs.
6. Use the templates in [templates/](templates/) to create project records and handoff packets.

No MCP server, proprietary runtime, automatic account connection, or network access is required by the core method. Platform-specific integrations are optional and must never be assumed.

## The 14 skills

| Skill | Purpose |
|---|---|
| [race-director](skills/race-director/SKILL.md) | Entry point, authority, planning and acceptance |
| [race-control](skills/race-control/SKILL.md) | Global status and workstream coordination |
| [session-manager](skills/session-manager/SKILL.md) | Session lifecycle and recovery |
| [work-contract](skills/work-contract/SKILL.md) | Scope, constraints and acceptance contract |
| [brainstorm](skills/brainstorm/SKILL.md) | Alternatives and premise testing |
| [research](skills/research/SKILL.md) | Evidence-based research |
| [solution-design](skills/solution-design/SKILL.md) | Architecture and solution design |
| [parallel-delegation](skills/parallel-delegation/SKILL.md) | Task classification, dependency graph and concurrency |
| [external-handoff](skills/external-handoff/SKILL.md) | Self-contained external task packets |
| [independent-review](skills/independent-review/SKILL.md) | Skeptical review independent of authorship |
| [incident-management](skills/incident-management/SKILL.md) | Risks, operational flags and corrective action |
| [quality-control](skills/quality-control/SKILL.md) | Evidence-based verification and acceptance |
| [knowledge-management](skills/knowledge-management/SKILL.md) | Decisions, rationale and continuity |
| [resource-management](skills/resource-management/SKILL.md) | Capacity, concurrency, time, tokens and cost |

## Operational protocols

- [Delegation protocol](protocols/delegation-protocol.md)
- [Operational flags](protocols/flags.md)
- [Model and effort selection](protocols/model-selection.md)
- [Quality gates](protocols/quality-gates.md)
- [Recovery protocol](protocols/recovery-protocol.md)
- [Session lifecycle](protocols/session-lifecycle.md)

## Delegation categories

- **A — Parallel-delegable:** independent tasks with ready inputs and isolated outputs.
- **B — Sequential-delegable:** tasks that must wait for prerequisite results.
- **C — Original-AI-exclusive:** global direction, integration, arbitration, scope changes and final acceptance.
- **D — Delegable-with-supervision:** external execution whose results require explicit inspection, testing or approval.

The plan must show dependencies, simultaneous launch groups, critical path, resource conflicts, risk and recommended launch order. Delegation is optional; it is used only when it offers a concrete advantage.

## Model and effort recommendations

For every proposed delegation, the plan must identify:
- Recommended platform and task-specific capability.
- Whether frontier-class intelligence is justified.
- Exact model name only when the current selector or official documentation verifies it.
- Native effort/reasoning setting (not an invented cross-platform equivalent).
- A viable alternative and the reason for the recommendation.
- Account, plan, tool-access, cost, privacy and availability caveats.
- Verification date and source when the recommendation depends on current platform facts.

Model names, rankings, quotas and effort controls change. See [protocols/model-selection.md](protocols/model-selection.md). Never treat the examples there as a permanent live catalog.

## External task workspace

A project can use this portable layout:

```text
workspaces/<project-id>/
├── 00-project-charter.md
├── 01-master-plan.md
├── 02-task-register.md
├── delegation/
│   └── <task-id>/
│       ├── INSTRUCTIONS.md
│       ├── INPUTS/
│       ├── REFERENCES/
│       └── OUTPUT/
├── integration/
├── reviews/
└── final-deliverables/
```

Paths are relative to the project root. Each external AI receives only the files and permissions needed for its task. It must return the requested files plus an execution report, decisions, assumptions, limitations, tests/evidence and unresolved issues.

## Platform portability

The core is Markdown and ordinary files. It can be adapted manually to Claude Code, Codex, Antigravity, OpenCode, Manus and other compatible AI systems. Installation conventions differ; follow each platform's current official documentation. Do not assume that a platform automatically discovers this repository's skills.

## Detailed guides

- [Installation by platform](docs/INSTALLATION.md)
- [End-to-end operating workflow](docs/WORKFLOW.md)
- [Delegation and handoff guide](docs/DELEGATION.md)
- [Frequently asked questions](docs/FAQ.md)
- [Contribution guidelines](CONTRIBUTING.md)

## Repository map

- `skills/` — 14 portable skill instructions.
- `protocols/` — shared operational rules.
- `templates/` — reusable project, session, handoff and audit documents.
- `examples/` — illustrative workflows.

## Independence

RACE CONTROL is an independent project. It does not fork, wrap, modify, or depend on another plugin or repository. It contains no mandatory server or provider-specific runtime.

## Limitations

RACE CONTROL is an operating method, not an autonomous execution engine. It cannot grant itself access to external accounts, tools, repositories or local files. Those capabilities depend on the host AI platform and explicit user permissions. It does not guarantee that an external model's output is correct; verification remains mandatory.

## Versioning

See [CHANGELOG.md](CHANGELOG.md). The current release is 0.1.0, an initial implementation whose cross-platform behavior still requires practical validation.

## License

MIT. See [LICENSE](LICENSE).
