# Notification Matrix

| Event | Guest | Reception | Manager | Owner | StayZa Ops | Default channel |
|---|---:|---:|---:|---:|---:|---|
| Booking confirmed | Yes | Yes | Optional | Optional | No | WhatsApp + in-app |
| Payment pending | Yes | Optional | No | No | No | WhatsApp |
| Payment failed | Yes | Yes | Optional | No | Optional | WhatsApp + in-app |
| Hold expired | Yes | Optional | No | No | No | WhatsApp/in-app |
| Arrival reminder | Yes | Optional | No | No | No | WhatsApp |
| Checkout reminder | Yes | Yes | No | No | No | WhatsApp/in-app |
| Human handoff | Optional | Yes | Escalation | Escalation | Failure only | In-app + transfer/SMS |
| Low confidence | No | Yes | Optional | No | Review sample | In-app |
| Call provider failure | Optional | Yes | Yes | Optional | Yes | In-app + ops alert |
| Daily summary | No | No | Yes | Yes | No | WhatsApp/email |
| Usage 70/85/100% | No | Optional | Yes | Yes | Optional | In-app + email/WhatsApp |
| Subscription failure | No | No | Optional | Yes | Yes | Email + in-app |
| Security incident | As approved | As approved | As approved | Yes | Yes | Incident process |

Rules:

- Property settings can narrow optional notifications, not suppress mandatory safety notices.
- Deduplicate using event ID.
- Apply property timezone and language.
- Do not place restricted data in messages.
- Record delivery and permanent failure.
