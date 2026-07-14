# Consent-Based Guest Memory Specification

## Objective

Remember useful returning-guest preferences without exposing sensitive stay history.

## Users

- Guest
- Authorized hotel staff

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- guest_preference
- memory_consent
- preference_source
- correction_request
- deletion_request

## Primary workflow

1. Verify guest phone/account.
2. Ask consent.
3. Store approved preferences.
4. Use only relevant preferences in future interaction.
5. Allow correction/revocation/deletion.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- No surprise disclosure of past stays.
- No sensitive inference.
- Organization-scoped visibility.
- Consent version and expiry.
- Do not use for discriminatory decisions.

## Events

- `guest_memory.consent_granted`
- `guest_memory.preference_added`
- `guest_memory.corrected`
- `guest_memory.deleted`

## Minimum acceptance criteria

- Consent proven.
- Guest can view/correct/delete.
- AI never reveals private history unexpectedly.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
