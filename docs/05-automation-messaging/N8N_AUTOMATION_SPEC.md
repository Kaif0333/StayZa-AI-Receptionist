# n8n Automation Specification

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define n8n’s approved role, licensing boundary, safety limits, deployment, and hotel configuration.

---

# 26. n8n AUTOMATION ARCHITECTURE

## 26.1 Decision

Use self-hosted n8n as StayZa’s customizable automation and integration layer.

License boundary:

- Use n8n as an internal workflow engine and integration service.
- Do not expose the n8n editor to hotel customers.
- Do not white-label or resell n8n itself as the StayZa product.
- Under the current Sustainable Use License, do not use self-hosted n8n to collect or operate with a hotel customer’s own third-party credentials unless StayZa has written licensing confirmation or an appropriate commercial n8n agreement.
- Hotel-owned payment, telephony, WhatsApp, PMS, OTA, CRM, or accounting credentials must remain in StayZa’s encrypted integration layer and approved provider adapters unless the n8n licensing path is explicitly approved.
- n8n may receive sanitized events and use StayZa-owned service credentials for approved internal automations.
- Revalidate the current n8n Sustainable Use License before changing this commercial usage pattern.

n8n does not control:

- Availability
- Booking confirmation
- Payment verification
- Refunds
- Room overlap
- Price calculation
- Permission decisions
- Live voice flow

## 26.2 Architecture

```mermaid
flowchart LR
  A[FastAPI Domain Event] --> B[Transactional Outbox]
  B --> C[Event Publisher]
  C --> D[Celery Critical Worker]
  C --> E[n8n Webhook]
  E --> F[Load Property Automation Settings]
  F --> G[Send / Sync / Report]
  G --> H[Execution Result API]
```

## 26.3 Hotel settings UI

Owners configure:

- Booking confirmation
- Payment reminder
- Arrival reminder
- Checkout reminder
- Review request
- Handoff alert
- Low-confidence alert
- Daily summary
- Weekly report
- Monthly report
- Usage alerts
- Channels
- Recipients
- Timing
- Language

They do not use the n8n editor.

## 26.4 Master workflows

- `booking-confirmed`
- `booking-payment-pending`
- `booking-hold-expired`
- `booking-cancelled`
- `arrival-reminder`
- `late-arrival-alert`
- `checkout-reminder`
- `review-request`
- `handoff-requested`
- `ai-low-confidence`
- `call-failed`
- `daily-owner-summary`
- `weekly-property-report`
- `monthly-usage-report`
- `usage-threshold`
- `onboarding-incomplete`
- `property-go-live`
- `subscription-renewal`
- `subscription-payment-failed`
- `demo-lead-follow-up`
- `pilot-feedback`
- `support-ticket`
- `provider-outage-alert`
- `cost-anomaly-alert`

## 26.5 Workflow requirements

Every workflow:

- Receives event ID.
- Validates signature.
- Loads property settings.
- Checks enabled status.
- Applies timezone.
- Applies language.
- Uses approved template.
- Records delivery.
- Retries temporary errors.
- Avoids duplicates.
- Reports permanent failure.
- Does not directly write booking tables.

## 26.6 Deployment

Initial:

- n8n main
- n8n worker
- PostgreSQL
- Redis queue
- HTTPS
- Encrypted credentials
- Restricted admin access
- Workflow backups
- Execution retention policy
- Separate staging and production

---
