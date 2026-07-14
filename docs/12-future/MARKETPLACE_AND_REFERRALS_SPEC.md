# Marketplace and Cross-Property Referral Specification

## Objective

Refer guests when a property is unavailable and optionally support a future consumer discovery marketplace.

## Users

- Guest
- Referring property
- Receiving property
- StayZa operator

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- referral_offer
- participating_property
- referral_consent
- referral_conversion
- commission_rule

## Primary workflow

1. Property opts in.
2. No-availability flow finds approved alternatives.
3. Guest consents to share minimal details.
4. Receiving property verifies availability/price.
5. Guest books directly.
6. Attribution and commercial settlement recorded.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- No data sharing without consent.
- No fake availability.
- Transparent commercial relationship.
- Competition/consumer/legal review before launch.

## Events

- `referral.offered`
- `referral.consent_granted`
- `referral.accepted`
- `referral.converted`

## Minimum acceptance criteria

- Opt-in properties only.
- Minimal data.
- Correct attribution.
- Guest can decline.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
