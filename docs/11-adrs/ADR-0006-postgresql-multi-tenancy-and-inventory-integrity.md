# ADR-0006: PostgreSQL multi-tenancy and inventory integrity

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

Use tenant-scoped access, RLS where practical, transactions, and allocation exclusion constraints.

## Rationale

Protects data and prevents double booking.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
