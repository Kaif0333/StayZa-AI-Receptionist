# Codex Configuration Guidance

Codex reads `AGENTS.md` from the repository root and closer nested instruction files.

The current instruction hierarchy is intentionally concise. Verify it with:

```bash
codex --ask-for-approval never "List the instruction files you loaded and summarize them."
```

Use `.codex/config.toml.example` only as a reviewed example. User/global Codex configuration is outside the repository and must not be overwritten automatically.
