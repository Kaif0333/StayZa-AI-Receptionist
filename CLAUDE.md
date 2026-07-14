@AGENTS.md

# Claude Code-Specific Instructions

- Keep this file concise; detailed path-scoped guidance lives under `.claude/rules/`.
- Use plan mode for every milestone and any booking, payment, security, voice, or infrastructure change.
- Run `/memory` when instruction loading is uncertain.
- Auto-memory is not authoritative; promote durable requirements into approved repository documents.
- Use repository-local files, not chat memory, as the source of truth.
- Do not use production secrets during ordinary agent execution.
- Stop after creating the Milestone 0 plan on the first run.
