# Housekeeping AI Specification

## Objective

Coordinate cleaning, inspection, linen, amenities, and room readiness.

## Users

- Housekeeping staff
- Supervisor
- Reception
- Manager

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- housekeeping_task
- cleaning_checklist
- inspection
- linen_request
- room_readiness

## Primary workflow

1. Generate tasks from checkout/requests.
2. Assign by shift/floor.
3. Complete checklist.
4. Supervisor inspects if configured.
5. Update room operational condition.
6. Notify front desk.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- AI cannot mark ready without configured proof/role.
- Room status transaction and audit.
- Safety issue escalates.

## Events

- `housekeeping.task_created`
- `housekeeping.started`
- `housekeeping.completed`
- `inspection.passed`
- `room.ready`

## Minimum acceptance criteria

- No premature room sale.
- Mobile/offline-friendly task UI.
- Clear audit and timing.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
