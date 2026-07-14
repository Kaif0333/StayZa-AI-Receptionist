# Integration Contracts

Every integration has:

- Connection owner
- Tenant/property scope
- Credential class
- Capabilities
- Health
- Timeout
- Retry policy
- Rate-limit handling
- Circuit breaker
- Idempotency
- Usage/cost metering
- Data-region/privacy review
- Simulator
- Contract tests
- Revocation

## Hotel-owned connections

- Guest payment gateway
- Telephony number/account
- WhatsApp account where applicable
- PMS/OTA/accounting/CRM in future

Credentials stay in StayZa’s encrypted integration layer, not in browser or unapproved n8n workflows.

## StayZa-owned connections

- Platform subscription billing
- Approved LLM/STT/TTS accounts
- Email/SMS
- Observability
- Internal n8n service credentials

## Disconnect behavior

- Revoke/disable connection.
- Preserve audit and historical normalized records.
- Stop new operations safely.
- Display recovery instructions.
