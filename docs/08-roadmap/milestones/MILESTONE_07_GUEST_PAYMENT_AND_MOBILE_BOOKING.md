# Milestone 7: Guest payment and mobile booking

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M07 |
| Stage | C |
| Status | `planned` |
| Type | `guest_payment_and_booking` |
| Critical path | `true` |
| Environment | `preview_synthetic` |
| Provider mode | `simulator` |
| Spend class | `zero_recurring` |
| Funding gate | None |
| Owner | Payments and guest-experience engineering owner |
| Reviewers | Project owner; security reviewer; payments reviewer; accessibility reviewer |

## Objective

Define and prove the safe property-owned guest-payment contract and a
mobile-first booking review/recovery journey using a deterministic payment
simulator, without selecting or activating a real payment provider.

## Required dependencies

- `M05` — Milestone 5 holds, reservations, outbox, and workers is explicitly accepted.

## Optional dependencies

- None.

## External and human gates

- None.

## Environment, provider, and spend boundary

Work runs in synthetic preview using a deterministic
`PropertyPaymentProvider` simulator and synthetic booking/payment data. No
merchant KYC, real payment account, live webhook, guest money, or recurring
provider spend is permitted. Approved free/credit preview hosting may be used
only inside a capped, disposable environment with no production secrets.

## Scope

- Define the `PropertyPaymentProvider` interface and deterministic simulator for hotel-owned guest room payments.
- Implement payment intent and payment link creation from a validated reservation, hold, amount, currency, property, payment-requirement mode, and idempotency key.
- Define signed webhook verification, raw-event protection, replay resistance, event idempotency, request limits, normalized errors, provider references, and reconciliation.
- Validate amount, currency, property, reservation, provider reference, event identity, and configured successful-payment condition before any state change.
- Handle payment expiry, hold expiry, late success, inventory conflict, failure, unknown reference, wrong amount, wrong currency, wrong property, duplicate/replayed event, timeout, and reconciliation mismatch.
- Create invoice records and an authorized refund-request workflow; the AI and receptionist cannot execute refunds.
- Build the mobile-first booking review with dates, guests, room, price/tax, important policy, primary guest name, policy acceptance, and one clear payment action.
- Provide change details, staff help, payment pending, payment failure, resume, duplicate tap, slow network, no-WhatsApp, and safe return-to-confirmation paths.
- Keep guest room revenue on property-owned merchant accounts and keep all StayZa platform billing outside this milestone.
- Treat payment screenshots as unverified attachments that never change payment state or confirm a booking.
- Cover authorization, idempotency, webhook, reconciliation, inventory, tenant, accessibility, low-cost Android, slow-network, retry, and recovery negative paths.

## Explicit non-goals

- Selecting, activating, or onboarding a real property payment gateway.
- Collecting StayZa pilot fees, subscriptions, top-ups, or overages.
- Confirming payment from a screenshot, message, transcript, UI assertion, or LLM conclusion.
- Letting n8n, the LLM, frontend, provider adapter, or receptionist bypass verified-event and deterministic booking rules.
- Executing refunds automatically or without authorized review.
- Receiving real guest money or production data.

## Security, privacy, and tenant impact

- Scope every intent, event, transaction, invoice, refund request, reconciliation, and booking command to the correct organization/property.
- Verify webhook authenticity before interpreting business meaning; reject invalid signatures, replays, unknown references, cross-property payloads, wrong amount/currency, and malformed events.
- Use constant-time signature verification where applicable, bounded raw-body handling, secure secret injection, strict content types, request limits, redacted logs, and protected raw-event retention.
- Make webhook and command idempotency independent and auditable.
- Never expose merchant credentials, raw provider errors, payment secrets, or other tenant identifiers to browsers, logs, n8n, or LLM prompts.
- Preserve payment and reservation history immutably across expiry, conflict, reconciliation, and refund-request paths.

## Required work method

- Create the exact M07 implementation plan after inspecting M05 state machines, idempotency, outbox, tenant controls, guest mobile route contracts, and webhook threat model.
- Write failing tests first for every webhook/security, amount/currency/property, duplicate/replay, timeout, late-payment, conflict, reconciliation, screenshot, refund-request, mobile, accessibility, and recovery path.
- Keep payment and booking authority in deterministic backend services and database transactions.
- Use only the simulator and synthetic data; record no claim that a real gateway was tested.
- Run focused and full payment/booking/API/UI suites, migrations, lint, strict types, accessibility, low-network, webhook-security, secret, and repository checks before acceptance.

## Quantitative exit gates

- `QG-M07-WEBHOOK-SAFETY` — all valid, invalid-signature, duplicate, replay, malformed, oversized, wrong-reference, wrong-property, wrong-amount, wrong-currency, timeout, and reconciliation scenarios pass.
- `QG-M07-ZERO-UNVERIFIED-CONFIRMATION` — zero screenshot-, message-, transcript-, UI-, or LLM-originated payment confirmations occur across the complete suite.
- `QG-M07-MOBILE-BOOKING-RECOVERY` — all booking review, duplicate-tap, pending, failure, resume, change, staff-help, slow-network, and no-WhatsApp scenarios remain accessible and recoverable.
- `QG-M07-TENANT-IDEMPOTENCY` — all payment/booking commands and events are correctly tenant-scoped, idempotent, and auditable.

## Required evidence

- `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` — planned: signed-webhook, invalid-signature, replay, duplicate, request-boundary, amount/currency/property, idempotency, timeout, and reconciliation simulator evidence.
- `EVID-M07-PAYMENT-BOOKING-INTEGRITY` — planned: intent/link, expiry, late payment, inventory conflict, invoice, refund request, screenshot denial, outbox, and immutable-history evidence.
- `EVID-M07-MOBILE-BOOKING` — planned: mobile review, policy, name, change details, staff help, pending, failure, resume, duplicate tap, slow network, no-WhatsApp, accessibility, and recovery evidence.

## Rollback and disable path

Disable new payment intents and automated payment-to-booking confirmation,
preserve existing payment/reservation truth and raw-event audit evidence, route
affected bookings to payment-pending staff review or pay-at-property only when
the configured policy authorizes it, keep the simulator/manual reconciliation
path available, and revert the affected change without marking any unverified
payment successful.

## Ownership and acceptance

- Owner: Payments and guest-experience engineering owner.
- Reviewers: Project owner, security reviewer, payments reviewer, and accessibility reviewer.
- Acceptance authority: Project owner / responsible human after all quantitative gates and required evidence are current.
- Next milestone boundary: Milestone 8 and the M10 dependency path remain blocked until Milestone 7 is explicitly accepted.
