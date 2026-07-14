# ADR-0005: n8n safety and license boundary

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

Use n8n for approved internal communication/integration workflows, not business truth.

## Rationale

Protects core operations and avoids unsupported credential/resale usage.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
