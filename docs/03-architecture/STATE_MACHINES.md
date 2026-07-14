# State Machines

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define reservation, allocation, payment, call, and handoff states and legal transitions.

---

# 16. RESERVATION, HOLD, ROOM, AND PAYMENT STATE MACHINES

## 16.1 Reservation states

- `ENQUIRY`
- `QUOTED`
- `HELD`
- `PENDING_APPROVAL`
- `PAYMENT_PENDING`
- `CONFIRMED`
- `CHECKED_IN`
- `CHECKED_OUT`
- `CANCELLED`
- `NO_SHOW`
- `EXPIRED`
- `REJECTED`

## 16.2 Payment requirement modes

Every reservation snapshot records one of:

- `FULL_PREPAYMENT`
- `PARTIAL_DEPOSIT`
- `PAY_AT_PROPERTY`
- `NO_PREPAYMENT`
- `MANUAL_STAFF_DECISION`

The property policy and rate plan determine the mode. The LLM cannot select or override it.

## 16.3 Allowed reservation transitions

```text
ENQUIRY -> QUOTED
QUOTED -> HELD
HELD -> PAYMENT_PENDING
HELD -> PENDING_APPROVAL
HELD -> CONFIRMED
HELD -> EXPIRED
PENDING_APPROVAL -> PAYMENT_PENDING
PENDING_APPROVAL -> CONFIRMED
PENDING_APPROVAL -> REJECTED
PENDING_APPROVAL -> EXPIRED
PAYMENT_PENDING -> CONFIRMED
PAYMENT_PENDING -> EXPIRED
CONFIRMED -> CHECKED_IN
CONFIRMED -> CANCELLED
CONFIRMED -> NO_SHOW
CHECKED_IN -> CHECKED_OUT
```

Rules:

- `HELD -> CONFIRMED` is allowed only when the payment requirement mode permits pay-at-property/no-prepayment and property policy permits automatic or authorized manual confirmation.
- `PAYMENT_PENDING -> CONFIRMED` requires the configured successful payment condition.
- An online prepayment or deposit is confirmed only after a valid signed gateway webhook.
- A manual or no-prepayment confirmation requires an authorized, audited backend command.
- A checked-in stay is not “cancelled.” Early departure is recorded as `CHECKED_OUT` with an early-departure reason and any financial adjustment handled separately.
- Terminal states cannot be silently reopened. Reinstatement requires a dedicated audited workflow.

Every transition:

- Requires an authorized actor or verified provider event.
- Is validated by domain rules.
- Runs transactionally.
- Creates an audit event.
- Emits an outbox event.
- Uses idempotency for externally retried commands.
- Stores a reason when required.

## 16.4 Payment states

- `CREATED`
- `PENDING`
- `AUTHORIZED`
- `CAPTURED`
- `FAILED`
- `EXPIRED`
- `PARTIALLY_REFUNDED`
- `REFUNDED`
- `DISPUTED`

`AUTHORIZED` and `CAPTURED` behavior is gateway-specific and normalized by the payment adapter.

## 16.5 Room allocation states

- `HELD`
- `PENDING_APPROVAL`
- `PAYMENT_PENDING`
- `CONFIRMED`
- `CHECKED_IN`
- `RELEASED`
- `EXPIRED`
- `CANCELLED`

Allocation state must remain consistent with the reservation state in the same transaction.

## 16.6 Call states

- `RINGING`
- `CONNECTED`
- `ACTIVE_AI`
- `HANDOFF_REQUESTED`
- `TRANSFERRED`
- `COMPLETED`
- `FAILED`
- `ABANDONED`

## 16.7 Handoff states

- `REQUESTED`
- `NOTIFIED`
- `ACKNOWLEDGED`
- `CONNECTING`
- `CONNECTED`
- `FAILED`
- `EXPIRED`
- `RESOLVED`

## 16.8 No screenshot confirmation

A payment screenshot:

- May be attached to a support case.
- Must not change payment state.
- Must not confirm a booking.
- Must not override webhook verification.
- Must be treated as unverified guest-provided information.

---
