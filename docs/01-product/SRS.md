# StayZa Software Requirements Specification

## 1. System context

StayZa consists of:

- Public marketing application
- Hotel customer application
- Internal admin application
- FastAPI modular backend
- PostgreSQL/Redis/Celery platform
- Pipecat voice runtime
- Telephony, STT, LLM, TTS adapters
- WhatsApp/email/SMS messaging
- Guest and platform payment adapters
- n8n internal automation
- Object storage, observability, CI/CD, and infrastructure

## 2. Functional requirements

### FR-AUTH

- Register and verify owners.
- Authenticate and revoke sessions.
- Support MFA for administrators and sensitive owner actions.
- Enforce organization/property membership and permissions.
- Time-limit and audit support access.

### FR-ONBOARD

- Autosave stepwise hotel setup.
- Bulk-create rooms and floors.
- Configure room types, amenities, rates, taxes, policies, AI behavior, staff, and integrations.
- Validate readiness and support StayZa approval.

### FR-INVENTORY

- Render one selectable room card per room record.
- Derive room presentation state from condition, blocks, allocations, dates, and payments.
- Prevent overlapping active allocations.
- Support grid, calendar, list, and timeline views.

### FR-BOOKING

- Search availability.
- Produce deterministic quotes.
- Create expiring holds.
- Support approval, payment-pending, confirmed, check-in, checkout, no-show, and cancellation-request flows.
- Preserve audit and idempotency.

### FR-PAYMENT

- Separate hotel guest-payment and StayZa platform-billing contexts.
- Verify signed webhooks.
- Reject wrong amount/currency/reference.
- Reconcile delayed or missing events.
- Require authorized audited refunds.

### FR-VOICE

- Handle enabled languages.
- Detect intent and collect required fields.
- Confirm dates, guests, room, and amount.
- Use typed tools only.
- Support barge-in, silence, fallback, and transfer.
- Record provider/prompt/flow versions.

### FR-MESSAGING

- Send pre-filled WhatsApp booking cards.
- Deliver confirmation, reminders, handoff alerts, summaries, and usage notices.
- Localize and deduplicate.
- Respect opt-out and privacy.

### FR-ANALYTICS

- Measure calls, enquiries, holds, payments, bookings, conversion, handoffs, quality, usage, and cost.
- Use documented metric definitions.
- Provide owner/manager views and exports according to permission.

## 3. Non-functional requirements

See `docs/03-architecture/NON_FUNCTIONAL_REQUIREMENTS.md`.

## 4. External interfaces

- Telephony streaming/status/transfer
- STT streaming
- LLM text/function calling
- TTS streaming
- WhatsApp templates/delivery
- Guest payment gateway
- Platform billing gateway
- Email/SMS
- Object storage
- n8n signed event/callback

## 5. Data requirements

See `DATA_DICTIONARY.md`, `DATABASE_SCHEMA.md`, and `DATA_CLASSIFICATION.md`.

## 6. Safety requirements

- No cross-tenant access
- No confirmed room overlap
- No unverified online payment confirmation
- No direct LLM/n8n booking mutation
- No unauthorized refund/cancellation
- No public unsupported claims

## 7. Verification

Every requirement must map to a milestone, test, and evidence entry in the requirements traceability matrix.
