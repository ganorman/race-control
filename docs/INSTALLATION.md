# Installation and platform setup

RACE CONTROL is distributed as portable Markdown skills. The repository itself does not install software or grant tool access.

## General setup

1. Clone or download this repository.
2. Inspect the skills and protocols.
3. Make the `skills/` directory available to the AI platform using that platform's documented skill/instruction mechanism.
4. Keep the `protocols/` and `templates/` directories accessible alongside the skills because skill instructions reference them.
5. Start a new task by invoking `race-director`.
6. Confirm that the agent reads the delegation protocol and asks for authorization before external handoffs.

## Platform-specific notes

- **Claude Code:** adapt the skill folders to the skill discovery convention supported by the installed Claude Code version. Verify official documentation before copying files into a global or project-specific skills directory.
- **Codex:** use the documented skills/instructions discovery mechanism supported by the installed Codex version. Preserve the relative directory structure.
- **Antigravity:** provide the skill instructions through the supported project rules/agent workflow. Do not assume it auto-loads this repository.
- **OpenCode:** configure the repository instructions/skills according to the installed version and enabled provider.
- **Manus:** provide the relevant instructions and task packet as project context or uploaded files; verify file and tool permissions.
- **Other agents:** use the platform's supported custom instructions, project rules or skills mechanism.

Platform conventions change. This guide intentionally avoids hard-coded global paths that may differ by operating system or release.

## Verification after installation

Ask the agent to:
- Identify RACE CONTROL's Race Director role.
- Classify a sample task into A/B/C/D.
- Identify parallel and sequential dependencies.
- Recommend a model and native effort setting without inventing availability.
- Ask before external delegation.
- Generate a task packet with isolated INPUTS and OUTPUT folders.
- Refuse to accept unverified external output as final.
