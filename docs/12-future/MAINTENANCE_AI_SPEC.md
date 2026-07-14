# Maintenance AI Specification

## Objective

Capture, prioritize, assign, and track room/property maintenance safely.

## Users

- Guest
- Reception
- Maintenance staff
- Manager

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- maintenance_issue
- asset
- work_order
- severity
- room_block
- repair_evidence

## Primary workflow

1. Capture issue and media.
2. Classify severity.
3. Create work order.
4. Block room when required.
5. Assign and track.
6. Verify repair and release block.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- Gas/electrical/fire/water emergencies escalate immediately.
- AI cannot declare safety.
- Only authorized role releases critical block.

## Events

- `maintenance.issue_created`
- `maintenance.blocked_room`
- `maintenance.assigned`
- `maintenance.resolved`
- `maintenance.room_released`

## Minimum acceptance criteria

- Critical escalation.
- Inventory block integration.
- Evidence/audit.
- No unsafe AI advice.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
