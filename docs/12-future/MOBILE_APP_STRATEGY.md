# Mobile Application Strategy

## Objective

Deliver focused owner/staff mobile experiences after responsive web workflows are validated.

## Users

- Owner
- Manager
- Reception/department staff

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- device_registration
- push_subscription
- offline_action_queue
- biometric_session

## Primary workflow

1. Start with responsive/PWA experience.
2. Identify native-only needs.
3. Build shared API client/design tokens.
4. Implement push, secure session, offline-safe tasks.
5. Release through controlled app stores.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- No offline booking confirmation without server validation.
- Secure token storage.
- Remote session revocation.
- Device privacy.

## Events

- `mobile.device_registered`
- `mobile.push_sent`
- `mobile.offline_action_reconciled`

## Minimum acceptance criteria

- Critical workflows work reliably.
- Offline actions are conflict-safe.
- Accessibility and low-end Android performance.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
