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

- Each scoped agent and approved implementation plan owns at most one active
  milestone. Dependency-independent workstreams may run in parallel under
  separate approved plans with non-overlapping scopes.
- Narrow exception: only after `CR-0004` reaches `Implemented`, its exact
  synthetic-only M03 preparation plan may run beside unfinished M02 fieldwork.
  It is not full M03 entry and cannot accept M02/M03, begin M04, use real data,
  enable imports/transactional state/providers, or promote public claims.
- Exact repository-specific plan before implementation.
- No giant one-pass product generation.
- No silent scope expansion.
- No provider or architecture replacement without an ADR.
- Use the dependency graph, milestone-entry gates, and external-decision
  records; do not assume a purely serial roadmap.
- Check every required dependency, evidence ID, expiry, and responsible-human
  decision before entering or accepting a milestone.
- Continue independent simulator/local work when a paid provider is unavailable,
  but never convert missing external evidence into a pass.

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

Agents must stop the affected transition at any unresolved, rejected, expired,
or stale human/external decision. The stop is scoped: preserve safe independent
work, report the exact gate ID and blocked state, and use the recorded rollback
or simulator path. `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` are
separate decisions; neither substitutes for the other.
