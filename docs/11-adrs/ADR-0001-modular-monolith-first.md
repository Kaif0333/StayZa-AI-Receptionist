# ADR-0001: Modular monolith first

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

Use a domain-modular FastAPI backend before extracting services.

## Rationale

Reduces operational complexity for 5–20 hotels while preserving clear boundaries.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
