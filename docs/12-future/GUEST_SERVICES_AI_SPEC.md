# Guest Services AI Specification

## Objective

Handle in-stay service requests and route work to the correct hotel team.

## Users

- In-house guest
- Reception
- Department staff
- Manager

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- service_request
- service_category
- service_sla
- service_assignment
- service_update

## Primary workflow

1. Verify stay/room.
2. Capture request.
3. Classify and prioritize.
4. Assign department/staff.
5. Notify guest.
6. Track completion and escalation.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- Emergency/safety routes bypass ordinary AI.
- No room/guest leakage.
- Staff may correct classification.
- SLA is configurable.

## Events

- `service.request_created`
- `service.assigned`
- `service.escalated`
- `service.completed`

## Minimum acceptance criteria

- Correct room/request.
- Clear ownership/status.
- Guest updates.
- Escalation works.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
