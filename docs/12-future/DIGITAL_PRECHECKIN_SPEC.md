# Digital Pre-Check-in Specification

## Objective

Collect arrival and registration information before arrival while preserving physical/legal verification requirements.

## Users

- Guest
- Reception
- Manager

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- precheckin_session
- guest_registration
- document_submission
- verification_task
- arrival_preference

## Primary workflow

1. Send secure link before arrival.
2. Verify booking and guest channel.
3. Collect required fields and optional requests.
4. Upload approved documents if property requires.
5. Extract suggestions and ask guest to confirm.
6. Route verification to staff.
7. Mark pre-check-in complete without claiming physical check-in.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- Consent and purpose notice.
- Restricted document storage.
- Masking and short retention.
- No official Aadhaar authentication claim without approved system.
- Physical verification remains where required.

## Events

- `precheckin.invited`
- `precheckin.submitted`
- `document.received`
- `verification.requested`
- `precheckin.approved`

## Minimum acceptance criteria

- Mobile completion on low-end device.
- No raw document exposure.
- Staff review/audit.
- Deletion policy executes.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
