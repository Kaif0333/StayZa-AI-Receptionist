# Load and Chaos Test Plan

## Load scenarios

- 20 concurrent voice sessions
- 500 room-map SSE clients across tenants
- Payment webhook burst
- WhatsApp delivery burst
- Hold-expiry worker load
- Daily summary scheduling
- Search/list pagination
- n8n execution queue

## Failure scenarios

- STT timeout
- LLM timeout/malformed structured output
- TTS failure
- Telephony disconnect
- Transfer failure
- Redis restart
- Celery worker death
- n8n unavailable
- Payment webhook duplicate/delay/reorder
- Database failover
- Object storage failure
- Provider quota exhaustion

## Pass conditions

- No cross-tenant data
- No double booking
- No unverified payment confirmation
- Side effects remain idempotent
- Queues recover
- Safe user message/fallback
- Alerts fire
- Recovery and cost are measured
