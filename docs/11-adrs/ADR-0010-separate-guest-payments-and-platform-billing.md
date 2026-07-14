# ADR-0010: Separate guest payments and platform billing

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

Use property-owned merchant accounts for room payments and StayZa-owned platform billing for subscriptions.

## Rationale

Separates funds, credentials, webhooks, accounting, and legal responsibilities.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
