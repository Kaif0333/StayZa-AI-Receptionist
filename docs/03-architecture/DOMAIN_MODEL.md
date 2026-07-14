# Domain Model

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define property, room, rate, policy, guest, reservation, allocation, payment, call, and event concepts.

---

# 14. PROPERTY, BUILDING, FLOOR, ROOM, AND INVENTORY MODEL

## 14.1 Hierarchy

```mermaid
graph TD
  O[Organization] --> P[Property]
  P --> B[Building]
  B --> W[Wing]
  B --> F[Floor]
  F --> R[Room]
  P --> RT[Room Type]
  RT --> R
```

Building and wing are optional. Floor is recommended. A room always belongs to exactly one property and one room type.

## 14.2 Room operational condition

Store the current physical/operational condition separately from reservation occupancy:

- `READY`
- `CLEANING`
- `INSPECTION`
- `MAINTENANCE`
- `OWNER_BLOCKED`
- `OUT_OF_SERVICE`

Do not store “occupied” as an independently editable room condition when it can be derived from checked-in allocations.

## 14.3 Time-bound room blocks

Use `room_blocks` for conditions that apply to a defined period:

- Maintenance
- Renovation
- Owner use
- Deep cleaning
- Safety closure
- Temporary out of service

A block includes:

- Room
- Start
- End
- Type
- Reason
- Actor
- Audit metadata

A permanent operational condition and a time-bound block are different concepts.

## 14.4 Room presentation state

Derive the UI state from room condition, room blocks, allocations, stay dates, and payment state:

- Available
- Held
- Payment pending
- Confirmed
- Arriving today
- Occupied
- Checkout due
- Late checkout
- Cleaning
- Inspection
- Maintenance
- Owner blocked
- Out of service

Use a transactionally updated read model or cache. The source of truth remains the domain tables.

## 14.5 Date and time rules

- Reservation stay dates are property-local calendar dates.
- Store system timestamps as UTC `timestamptz`.
- Store the property IANA timezone.
- Treat hotel-night allocation as a half-open range: `[check_in_date, check_out_date)`.
- Two stays may share a boundary where one checks out on the date the next checks in.
- Check-in and checkout times are property settings used for operations and messaging.
- Cleaning buffers must be modeled explicitly and must not silently change guest stay dates.
- A room in `CLEANING` now may still be sellable for a future date if no block or allocation conflicts.

## 14.6 Availability rules

A room is available only when:

- It is active.
- Its condition and time-bound blocks permit sale for the requested period.
- No overlapping active hold or reservation allocation exists.
- Room type and capacity match the request.
- Guest and property policies permit the booking.
- Stay dates satisfy rate and minimum/maximum stay rules.
- Required operational buffer rules are satisfied.
- The requested rate plan is active.

Availability must be rechecked immediately before creating a hold and immediately before any late confirmation after a hold has expired.

## 14.7 Concurrency protection

PostgreSQL must protect inventory against overlapping allocations.

Recommended implementation:

- Enable `btree_gist`.
- Use a `daterange` representing `[check_in_date, check_out_date)`.
- Create an exclusion constraint on active allocations by room.
- Holds, payment-pending allocations, confirmed reservations, and checked-in stays consume inventory.
- Expired, rejected, and cancelled allocations do not.

Conceptual constraint:

```sql
EXCLUDE USING gist (
  room_id WITH =,
  stay_range WITH &&
)
WHERE (
  allocation_status IN (
    'HELD',
    'PAYMENT_PENDING',
    'PENDING_APPROVAL',
    'CONFIRMED',
    'CHECKED_IN'
  )
);
```

Codex must implement and test the exact constraint against the final schema and migration strategy.

## 14.8 Hold defaults

- Default hold duration: 10 minutes
- Property-configurable range: 5–30 minutes
- Hold starts when a specific allocation is reserved for approval or payment
- Hold expiry releases the allocation automatically
- Staff may extend a hold only through an authorized, audited command
- The UI must show the expiry time
- An active call is never disconnected because a hold expires
- If payment arrives after expiry, the backend must recheck availability and route conflict cases to staff; it must not blindly confirm

---

---

# 15. RATES, TAXES, POLICIES, AND KNOWLEDGE BASE

## 15.1 Rate service

The rate service computes:

- Base amount
- Night count
- Day adjustments
- Occupancy adjustment
- Extra person
- Extra bed
- Meal plan
- Tax
- Deposit
- Discount within authority
- Final total

The LLM cannot calculate final price independently.

## 15.2 Taxes

Store configurable tax rules.

Do not hard-code tax rates into the AI prompt.

Tax result must include:

- Tax name
- Rate
- Taxable base
- Tax amount
- Inclusive/exclusive
- Total

## 15.3 Policy service

Use typed responses:

```json
{
  "policy_key": "local_id_allowed",
  "answer": true,
  "customer_message": "Yes, this property accepts local ID.",
  "requires_staff_approval": false,
  "source_version": 4
}
```

## 15.4 Knowledge base

Sources:

- Property description
- Amenities
- Location
- Nearby landmarks
- Directions
- Parking
- Wi-Fi
- Food
- Services
- FAQs
- Published policies

Every item has:

- Property scope
- Category
- Title
- Structured value where possible
- Customer-facing answer
- Language variants
- Status
- Effective dates
- Source
- Version
- Last reviewer

Do not use open-web search during a live call.

## 15.5 Document-assisted onboarding

Owners may upload:

- Brochure
- Rate card
- Policy document
- Room list
- CSV
- Website content

AI may extract suggestions, but the owner must review and publish important data.

---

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

---

# 29. DATA MODEL AND DATABASE RULES

## 29.1 General rules

- PostgreSQL is the transactional source of truth.
- Use UUID primary keys.
- Use `created_at` and `updated_at`.
- Use UTC `timestamptz` for system events.
- Store the property IANA timezone.
- Use property-local `date` values for hotel stay dates.
- Store money in integer minor units with ISO currency.
- Use explicit version fields for optimistic concurrency.
- Soft-delete only where justified; otherwise archive or use terminal status.
- Audit events are immutable.
- Every tenant-owned record carries organization and/or property scope.
- Classify and protect PII.
- Use migrations for every schema change.

## 29.2 Core tables

### Identity and tenancy

- organizations
- properties
- users
- memberships
- roles
- permissions
- role_permissions
- membership_roles
- support_access_grants
- sessions
- mfa_methods

### Property setup

- buildings
- wings
- floors
- room_types
- rooms
- room_blocks
- amenities
- room_type_amenities
- room_images
- rate_plans
- rate_rules
- tax_rules
- policies
- policy_versions
- knowledge_items
- pronunciation_terms

### Guests and bookings

- guests
- guest_contacts
- enquiries
- reservations
- reservation_guests
- reservation_rooms
- holds
- room_allocations
- reservation_notes
- checkin_events
- checkout_events

### Payments

- payment_intents
- payment_transactions
- payment_webhook_events
- refund_requests
- refunds
- invoices

### Voice and messaging

- calls
- call_participants
- call_transcripts
- call_segments
- call_tool_invocations
- call_summaries
- handoff_requests
- conversations
- messages
- message_delivery_events
- templates
- prompt_versions
- voice_evaluation_runs
- provider_routes

### Automation and operations

- automation_settings
- automation_executions
- notifications
- tasks
- outbox_events
- inbox_deduplication
- usage_records
- usage_balances
- subscriptions
- plans
- plan_prices
- topup_packs
- subscription_payment_intents
- subscription_transactions
- subscription_webhook_events
- billing_invoices
- billing_credit_notes

### Security and administration

- audit_events
- feature_flags
- integration_connections
- provider_health
- incidents
- data_export_requests
- deletion_requests
- document_files
- document_access_events
- encryption_key_versions

## 29.3 Tenant isolation

Use defense in depth:

- Tenant claims in session/token
- Tenant context in every request
- Service-layer authorization
- Repository-level scoped queries
- PostgreSQL row-level security for tenant-owned production tables
- Database roles that cannot bypass RLS for normal application traffic
- Separate object-storage prefixes and authorization
- Audit logs
- Automated cross-tenant tests

If a table is intentionally exempt from RLS, record the reason in an ADR and protect it through explicit service rules.

## 29.4 PII and restricted data

Classify:

- Public
- Internal
- Confidential
- Sensitive
- Restricted identity document

Requirements:

- Normalize phone numbers to E.164.
- Encrypt raw phone numbers and sensitive identity fields using envelope encryption where appropriate.
- Use a keyed lookup hash for exact phone matching instead of deterministic plaintext exposure.
- Mask phone and document numbers in UI based on permission.
- Rotate encryption keys with version tracking.
- Never store card credentials.
- Separate private documents from public assets.
- Redact sensitive data from logs, traces, analytics, and LLM prompts.

## 29.5 Database integrity

Use database constraints for:

- Unique room number within a property
- Allocation overlap
- Valid stay dates
- Non-negative monetary values
- Valid status values
- Provider event uniqueness
- Idempotency-key uniqueness within scope
- Foreign-key tenant consistency where practical

Domain validation and database constraints must complement each other.

---
