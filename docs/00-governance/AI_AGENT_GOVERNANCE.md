# AI Coding Agent Governance

## Purpose

Codex, Claude Code, and other coding agents are implementation assistants, not autonomous product owners or production approvers.

## Session start

Every session must:

1. Verify repository root.
2. List active instruction sources.
3. Read the active milestone plan.
4. Check `docs/implementation/status.md`.
5. Confirm scope and external blockers.
6. Avoid loading unrelated future-module details unless required.

## Planning

- One milestone at a time.
- Exact repository-specific plan before implementation.
- No giant one-pass product generation.
- No silent scope expansion.
- No provider or architecture replacement without an ADR.

## Evidence

Agents must distinguish:

- Implemented and tested
- Simulated
- Staging validated
- Production validated
- Blocked
- Not yet evaluated

## Memory

Claude auto-memory, chat history, and agent notes are not sources of truth. They may record useful observations, but requirements must be added to approved repository documents.

## Secrets

Agents must not request or persist production secrets in prompts, Markdown, logs, screenshots, fixtures, or generated reports.

## Human gates

Production deployment, public claims, legal wording, language activation, payment merchant setup, pricing changes, and security acceptance require human approval.
