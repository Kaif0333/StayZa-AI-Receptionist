# Multi-tenancy, RBAC, and Audit Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define tenant isolation, permission checks, support access, audit events, and internal administration.

---

# 6. PERSONAS, ROLES, AND PERMISSION PHILOSOPHY

## 6.1 Primary personas

### Hotel owner

Needs:

- Revenue and booking visibility
- Property health
- AI performance
- Usage and cost
- Staff control
- Policy control
- Billing
- Daily summaries

### Hotel manager

Needs:

- Operational control
- Arrivals and checkouts
- Handoffs
- Rates and policies where authorized
- Staff coordination
- Reports
- Exceptions and approvals

### Receptionist

Needs:

- Room map
- Booking creation
- Guest lookup
- Check-in and checkout
- Payment status
- AI handoffs
- Calls
- Notes
- Quick room actions

### StayZa support

Needs:

- Property onboarding review
- Provider status
- Usage
- Call failures
- Temporary audited support access
- Feature flags
- Subscription status
- Diagnostics

### Guest

Needs:

- Fast answer
- Clear room choice
- Transparent price
- Minimal questions
- WhatsApp convenience
- Easy payment
- Confirmation
- Human help

## 6.2 MVP roles

- `ORG_OWNER`
- `PROPERTY_MANAGER`
- `FRONT_DESK_AGENT`
- `STAYZA_SUPPORT`
- `STAYZA_ADMIN`

Future roles:

- `HOUSEKEEPING_STAFF`
- `MAINTENANCE_STAFF`
- `FNB_STAFF`
- `CORPORATE_BOOKER`
- `CORPORATE_APPROVER`

## 6.3 Permission model

Use explicit permissions rather than role-name checks.

Example permissions:

- `property.view`
- `property.edit`
- `rooms.view`
- `rooms.manage`
- `rates.view`
- `rates.edit`
- `policies.view`
- `policies.edit`
- `bookings.view`
- `bookings.create`
- `bookings.modify`
- `bookings.cancel_unpaid`
- `bookings.request_paid_cancellation`
- `payments.view`
- `payments.create_link`
- `payments.refund_request`
- `guests.view`
- `guests.export`
- `calls.view`
- `calls.listen`
- `transcripts.view`
- `documents.view`
- `team.manage`
- `integrations.manage`
- `billing.manage`
- `ai.configure`
- `ai.pause`
- `reports.view`
- `reports.export`
- `support.grant_access`

The frontend may hide unavailable actions, but the backend must enforce every permission.

## 6.4 Support access

StayZa support access must be:

- Disabled by default.
- Granted by owner or authorized manager where possible.
- Time-limited.
- Reason-specific.
- Logged.
- Read-only unless a specific support action is approved.
- Revocable.
- Visible in the audit log.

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

---

# 31. MULTI-TENANCY, RBAC, AUDIT, AND INTERNAL ADMINISTRATION

## 31.1 Organization model

One organization may own multiple properties.

Subscription default:

- Per property

Enterprise may use organization-level contract.

## 31.2 Staff across properties

Membership may be:

- Organization-wide
- Property-specific

Permission scope must be explicit.

## 31.3 Audit event

Fields:

- Actor type
- Actor ID
- Organization
- Property
- Action
- Resource
- Before summary
- After summary
- Reason
- IP
- User agent
- Trace ID
- Timestamp

Sensitive data should be redacted.

## 31.4 Internal admin

Must support:

- Account status
- Onboarding
- Subscription
- Usage
- Call health
- Provider health
- Feature flags
- Support access
- Audit
- Incident
- Suspension
- Go-live approval

StayZa staff must not casually browse guest data.

---
