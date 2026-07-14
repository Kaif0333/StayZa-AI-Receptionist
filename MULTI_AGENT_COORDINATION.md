# Multi-Agent Coordination

## Principle

Multiple agents may work in parallel only when scopes are independent and interfaces are agreed.

## Ownership

Each task records:

- Milestone
- Owner agent/person
- Branch/worktree
- Files/directories owned
- Interfaces consumed/produced
- Dependencies
- Merge order
- Verification owner

## Parallel-safe examples

- Marketing content and backend tenancy foundation
- Independent provider simulators
- Documentation generation and non-overlapping test fixtures

## Unsafe parallel examples

- Two agents editing the same state machine
- Database schema and API contract changing independently
- Voice tool contract and backend tool endpoint changing without coordination
- Multiple migrations with unknown order

## Handoff contract

A handoff includes:

- Commit SHA
- Tests
- Interface/schema version
- Known limitations
- Migration order
- Required follow-up

No agent may overwrite another agent’s unreviewed work to “resolve” a conflict.
