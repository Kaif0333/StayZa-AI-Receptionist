# Analytics Event Taxonomy

## Naming

Use `domain.action` in past tense for completed events. Product analytics events are distinct from domain outbox events, although they may be derived from them.

| Event | Purpose | Safe properties |
|---|---|---|
| `marketing.demo_submitted` | Lead conversion | No guest PII |
| `onboarding.step_completed` | Onboarding funnel | property_id, step |
| `room.created` | Setup | property_id, room_type |
| `availability.searched` | Demand | dates bucket, guests, result count |
| `quote.presented` | Conversion | room_type, amount bucket |
| `hold.created` | Booking funnel | source, expiry |
| `payment.link_opened` | Payment funnel | provider, source |
| `booking.confirmed` | Business outcome | source, room_type, value |
| `call.connected` | Voice | language, provider route |
| `call.completed` | Voice outcome | intent, outcome, duration |
| `handoff.requested` | Recovery | reason, priority |
| `whatsapp.booking_sent` | Channel | template, language |
| `automation.execution_failed` | Operations | workflow, error class |
| `usage.threshold_reached` | Billing | threshold, plan |

## Privacy

- Do not send raw transcripts, full phone, identity data, or unrestricted notes to product analytics.
- Tenant and property identifiers may be pseudonymous.
- Consent and retention apply.
- Metric definitions are versioned.
