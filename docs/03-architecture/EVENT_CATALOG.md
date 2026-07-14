# Domain Events and Transactional Outbox

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define critical background jobs, event names, outbox guarantees, and schedules.

---

# 27. BACKGROUND JOBS, EVENTS, AND TRANSACTIONAL OUTBOX

## 27.1 Critical workers

Use Celery and Redis for:

- Hold expiry
- Payment reconciliation
- WhatsApp retry
- Invoice generation
- Call post-processing
- Transcript redaction
- Analytics aggregation
- Owner summary preparation
- Retention deletion
- Webhook retry
- Document scan
- Export generation

## 27.2 Celery Beat

Schedules:

- Hold expiry every minute
- Payment reconciliation every 5–15 minutes
- Arrival reminders
- Checkout reminders
- Daily summary
- Usage rollup
- Retention cleanup
- Backup verification
- Provider health checks

## 27.3 Event catalog

Core:

- `organization.created`
- `property.created`
- `property.onboarding_submitted`
- `property.go_live_approved`
- `room.created`
- `room.condition_changed`
- `enquiry.created`
- `hold.created`
- `hold.extended`
- `hold.expired`
- `payment.link_created`
- `payment.succeeded`
- `payment.failed`
- `payment.refunded`
- `booking.confirmed`
- `booking.cancelled`
- `guest.checked_in`
- `guest.checked_out`
- `call.started`
- `call.completed`
- `call.failed`
- `handoff.requested`
- `handoff.connected`
- `usage.threshold_reached`
- `subscription.payment_failed`

## 27.4 Outbox fields

- ID
- Organization ID
- Property ID
- Event type
- Aggregate type
- Aggregate ID
- Payload
- Occurred at
- Published at
- Attempt count
- Last error
- Idempotency key
- Trace ID

Outbox and domain change are saved in the same database transaction.

---
