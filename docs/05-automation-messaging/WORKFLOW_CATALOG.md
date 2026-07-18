# Automation Workflow Catalog

## Ownership classes

- `core`: deterministic backend/Celery work that may coordinate authoritative
  domain services but cannot bypass them.
- `provider adapter`: typed delivery or provider boundary with normalized
  errors, idempotency, and no domain authority.
- `n8n`: optional Milestone 15 notification/reporting orchestration using signed,
  sanitized inputs; disabled until its legal and hardening gates pass.

## Catalog

| Workflow family | Owner | First milestone | Boundary |
|---|---|---:|---|
| Lead intake and acceptance | core | M02 | Durable minimized intake or approved founder path; never n8n-owned. |
| Hold expiry and reservation repair | core | M05 | PostgreSQL/domain-service authority through transactional outbox. |
| Property-payment reconciliation | core + provider adapter | M07 | Verified event intake; deterministic reconciliation owns state. |
| Message preparation, consent, and fallback | core | M08 | Produces an approved, versioned delivery command. |
| WhatsApp/email/SMS simulator delivery | provider adapter | M08 | Deterministic status/error scenarios only. |
| Real WhatsApp delivery/status | provider adapter | M12 | Independently funded WhatsApp slice only. |
| Real email/SMS delivery | provider adapter | future approval | Disabled; not part of M12. |
| Arrival/checkout/review notification orchestration | n8n | M15 | Optional only after proven demand; backend owns content and eligibility. |
| Owner summary/report distribution | n8n | M15 | Sanitized signed snapshot/reference; no unrestricted query access. |
| Provider/cost/operations alert fan-out | n8n | M15 | Notification only; cannot change provider route or caps. |

No n8n workflow owns lead acceptance, booking confirmation, availability,
payments, refunds, permissions, or live-call decisions. Names such as
`booking-confirmed` describe a notification triggered after a backend-confirmed
event; they do not authorize n8n to confirm a booking.

Every workflow has a stable ID/version, owner, input/output schema, minimum
tenant-bound data, authorization point, idempotency/deduplication scope, expiry,
retry/deadline, audit, evidence, disable flag, and rollback/manual fallback.
