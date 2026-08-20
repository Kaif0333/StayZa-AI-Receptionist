# Personas, Roles, and Permissions

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define users, permissions, tenant scope, support access, and internal administration.

---

# 6. PERSONAS, ROLES, AND PERMISSION PHILOSOPHY

## 6.0 Discovery-role boundary

The product supports the complete **10–80 rooms** market vision. The initial
**candidate launch wedge**—an owner-led, single-property hotel or lodge with
**15–50 rooms**, meaningful phone/WhatsApp usage, conventional inventory, and
a property-side champion—is an unvalidated M02 hypothesis, not a public claim.
The product personas below do not prove who buys, champions, or can operate a
pilot.

The following M02 evidence fields are **explicitly unresolved** until M02
evidence and responsible-human decisions exist:

| Decision field | Evidence needed before selection | Current state |
|---|---|---|
| Geographic focus | Same-wedge discovery and serviceability evidence for a geographic focus within India | Explicitly unresolved |
| Language pair | Candidate demand and feasibility evidence for a language pair | Explicitly unresolved |
| Economic buyer | Interview and willingness-to-pay evidence | Explicitly unresolved |
| Operational champion | A named authorized property-side person | Explicitly unresolved |
| Current alternatives and competitors | Current-alternative and competitor workflow comparison | Explicitly unresolved |
| Disqualifiers | Complex-PMS/OTA, inventory, legal, provider, support, and operational evidence | Explicitly unresolved |
| Baseline method | Sanitized, reviewable collection method across at least five candidates | Explicitly unresolved |
| Pilotability | Review showing no new complex inventory integration is required | Explicitly unresolved |

Discovery requires 15–20 interviews, 5–8 observations, at least five baseline
properties, three same-wedge LOIs, and at least two pilotable properties. The
M02 evidence remains unverified, so `Hotel owner` and `Hotel manager` below are
product personas only; neither is declared the selected Economic buyer.

Public intake may retain only consented business-contact lead data and coarse
room-count/call-volume qualification. It must never collect guest or
hotel-operational data, inventory, rates, policies, bookings, payments,
credentials, guest records, or messages. Required controls are minimization,
encryption, access control, abuse controls, retention/deletion, export/backup,
monitoring, a hard spend cap, and manual fallback through a manual/internal
task path. n8n is not required. Milestone 2 remains unaccepted if compliant
storage cannot fit the approved cap.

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
