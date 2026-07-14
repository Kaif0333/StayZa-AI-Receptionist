# AI Group Booking Specification

## Objective

Support weddings, corporate events, tours, and groups without forcing a standard single-room flow.

## Users

- Guest/group organizer
- Sales/manager
- Owner

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- group_enquiry
- group_requirement
- group_quote
- room_block_request
- negotiation_rule
- group_approval

## Primary workflow

1. Collect dates, room counts, guests, event purpose, meal/meeting needs, and budget.
2. Check inventory scenarios without final allocation.
3. Prepare an approved-range quote.
4. Route negotiation or exceptions to staff.
5. Create approved room blocks/holds.
6. Send proposal, deposit request, and follow-up.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- No unrestricted AI negotiation.
- No group block without inventory transaction.
- Final contract/discount requires authority.
- Protect attendee PII.

## Events

- `group.enquiry_created`
- `group.quote_prepared`
- `group.approval_requested`
- `group.block_created`
- `group.deposit_received`

## Minimum acceptance criteria

- No conflict with individual inventory.
- Quote/version/audit preserved.
- Staff can amend/approve/reject.
- Guest receives clear proposal and expiry.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
