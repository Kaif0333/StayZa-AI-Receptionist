# PMS and OTA Integration Specification

## Objective

Synchronize rooms, rates, restrictions, reservations, and status with approved external systems.

## Users

- Owner/manager
- StayZa admin
- External PMS/OTA

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- integration_connection
- external_mapping
- sync_cursor
- sync_conflict
- channel_update

## Primary workflow

1. Authorize connection.
2. Map properties/room types/rates.
3. Initial import and reconciliation.
4. Incremental sync.
5. Detect conflicts.
6. Apply authoritative-source policy.
7. Monitor.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- No credential in unapproved n8n.
- Idempotency and replay.
- Conflict queue.
- Rate limits.
- Provider contract/versioning.

## Events

- `integration.connected`
- `sync.started`
- `sync.completed`
- `sync.conflict`
- `sync.failed`

## Minimum acceptance criteria

- No duplicate reservation.
- Mapping review.
- Reconciliation report.
- Disconnect/rollback.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
