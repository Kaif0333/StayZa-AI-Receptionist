# Corporate Booking Portal Specification

## Objective

Support negotiated rates, employee stays, approvals, GST invoicing, and corporate reporting.

## Users

- Corporate booker
- Corporate approver
- Hotel sales/manager
- StayZa admin

## Dependencies

- Stable Front Desk MVP
- Shared tenancy, RBAC, audit, messaging, billing, and event platform
- Approved data/privacy model
- Feature flag and separate rollout plan

## New domain entities

- corporate_account
- corporate_rate_agreement
- employee_traveler
- approval_policy
- corporate_booking
- billing_profile

## Primary workflow

1. Create/verify corporate account.
2. Configure negotiated rates and policy.
3. Book employee/traveler.
4. Apply approval workflow.
5. Confirm inventory/payment/credit terms.
6. Issue invoice/report.

## AI boundary

- AI collects, summarizes, recommends, and communicates.
- Deterministic services validate availability, price, permissions, task state, and financial effects.
- Humans approve exceptions and high-risk actions.

## Safety and privacy

- Corporate data isolated.
- Rate agreement version/effective date.
- Credit booking requires contract and authority.
- Traveler privacy.

## Events

- `corporate.account_approved`
- `corporate.booking_requested`
- `corporate.approval_granted`
- `corporate.booking_confirmed`
- `corporate.invoice_issued`

## Minimum acceptance criteria

- Correct rate and approval.
- Audit corporate actor.
- GST details configurable.
- No cross-company traveler data.

## Release

- Separate milestone and ADR
- Property/organization feature flag
- Pilot with selected properties
- Independent metrics and rollback
