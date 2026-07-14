# ADR-0004: Pipecat and Pipecat Flows

## Status

Accepted

## Context

StayZa must operate safely for the first 5–20 hotels while remaining affordable, understandable, and extensible.

## Decision

Use cascaded STT → text LLM → TTS with focused flow nodes.

## Rationale

Improves control, evaluation, and safe tool exposure.

## Consequences

- Implementation must follow this boundary.
- Changes require a superseding ADR.
- Tests and runbooks must reflect the decision.
