# Contributing to StayZa

StayZa is proprietary and confidential.

## Before work

- Read the active instructions and milestone plan.
- Confirm the task belongs to the current milestone.
- Confirm no higher-priority source contradicts the task.
- Identify tenant, permission, idempotency, audit, privacy, and rollback implications.

## Development

- Create a focused branch or worktree.
- Write failing tests first for critical behavior.
- Keep domain logic in domain/application services.
- Keep external providers behind adapters.
- Do not add dependencies without justification.
- Do not expand scope silently.
- Do not weaken safety rules to make a test pass.

## Verification

Run:

- Formatting
- Lint
- Type checks
- Unit tests
- Relevant integration tests
- Relevant end-to-end tests
- Security checks
- Accessibility checks for UI work

## Change documentation

Update:

- Active implementation plan
- `docs/implementation/status.md`
- ADR when architecture changes
- Changelog for user-visible changes
- Runbook when operations change

## Pull request evidence

Include:

- Requirement
- Files changed
- Tests and output
- Screenshots where applicable
- Migration/rollback
- Security/privacy impact
- Known limitations
