# StayZa Operations Manual

## Daily operations

- Provider health
- Call failure and latency
- Handoff queue
- Payment mismatch
- Booking conflicts
- Queue backlog
- Backup status
- Usage/cost anomaly
- Support tickets

## Property controls

- Pause/resume AI
- Change overflow route
- Disable a language/provider
- Revoke integration
- Grant support access
- Correct room/rate/policy data
- Export records

## Degraded modes

- Voice unavailable -> transfer/WhatsApp/callback
- Messaging unavailable -> queue and show status
- Analytics unavailable -> preserve transactional operation
- n8n unavailable -> core booking continues
- Payment unavailable -> preserve hold/manual staff workflow
- Dashboard degraded -> manual hotel operation and support

## Escalation

Use incident severity and on-call procedures. Never “fix” operational data directly in the database without an approved, audited repair command.
