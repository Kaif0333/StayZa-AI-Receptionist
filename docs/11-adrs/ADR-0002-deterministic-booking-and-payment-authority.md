# ADR-0002: Deterministic booking and payment authority

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

Keep availability, rates, policies, allocations, and payment truth in backend services and PostgreSQL.

## Rationale

Prevents LLM hallucination from corrupting operations.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
