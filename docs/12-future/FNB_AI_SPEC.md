# Food and Beverage AI Specification

## Objective

Support in-house ordering, menu questions, kitchen routing, billing, and delivery tracking.

## Users

- Guest
- Restaurant/kitchen staff
- Reception
- Manager

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- menu
- menu_item
- dietary_attribute
- order
- order_item
- kitchen_ticket
- delivery

## Primary workflow

1. Verify stay/room.
2. Show current menu/availability.
3. Capture items and dietary notes.
4. Calculate price/tax.
5. Submit order.
6. Track preparation/delivery.
7. Post to approved billing method.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- Allergen disclaimer and human confirmation.
- No invented availability or price.
- Payment/room charge authorization.
- Food safety questions route to staff.

## Events

- `fnb.order_created`
- `fnb.order_accepted`
- `fnb.order_ready`
- `fnb.order_delivered`
- `fnb.order_cancelled`

## Minimum acceptance criteria

- Correct menu/price.
- Kitchen receives structured ticket.
- Dietary warning visible.
- Billing auditable.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
