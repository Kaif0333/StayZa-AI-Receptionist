# API Versioning and Compatibility Policy

## Public and internal versions

- Public application API uses `/api/v1`.
- Provider webhooks use provider-specific routes and normalized internal event versions.
- Internal service contracts use explicit schema versions.
- Event payloads include `schema_version`.

## Backward compatibility

A change is breaking when it removes/renames a field, changes meaning/type, tightens accepted input unexpectedly, changes status semantics, or changes authentication/authorization behavior.

Breaking changes require:

- New API/event version or migration window
- Client compatibility plan
- Deprecation notice
- Telemetry of old usage
- Tests for both versions during transition
- Removal approval

## Additive changes

Optional fields may be added if old clients safely ignore them.

## Idempotency and retries

Version changes must preserve idempotency behavior and replay safety.

## OpenAPI

The generated OpenAPI document is versioned and checked for breaking changes in CI.

The canonical artifact is `docs/api/openapi.json`. Generation is deterministic,
and CI rejects both artifact drift and stale generated client contracts. The
Milestone 1 artifact is the compatibility baseline; a later breaking-change
detector must compare against an accepted baseline rather than silently replacing
it.
