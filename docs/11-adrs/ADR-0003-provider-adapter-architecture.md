# ADR-0003: Provider adapter architecture

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

All telephony, STT, TTS, LLM, messaging, payment, and storage providers use replaceable adapters.

## Rationale

Reduces lock-in and enables per-language routing.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
