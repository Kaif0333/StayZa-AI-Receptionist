# Claude Code Configuration

Claude Code reads the root `CLAUDE.md`, which imports `AGENTS.md`.

Path-scoped rules under `.claude/rules/` load only when matching files are read. This keeps the always-loaded context concise and reduces conflicting instructions.

Use `.claude/settings.example.json` as a reviewed starting point. Do not commit machine-specific or secret values.
