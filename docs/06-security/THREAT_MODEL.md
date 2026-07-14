# StayZa Threat Model

## Assets

- Room inventory
- Reservations
- Payments
- Guest PII
- Calls/transcripts/recordings
- Identity documents
- Hotel credentials
- Provider credentials
- Subscription and usage data
- Brand and intellectual property

## Trust boundaries

- Public browser
- Authenticated hotel app
- Internal admin
- Telephony provider
- Voice runtime
- External AI providers
- Payment gateways
- WhatsApp/email/SMS
- n8n
- PostgreSQL/Redis/object storage
- Support personnel

## Major threats and controls

### Cross-tenant access

Controls:

- Tenant claims
- Service authorization
- Row-level security
- Scoped storage
- Tests and audit

### Double booking

Controls:

- Exclusion constraint
- Transactions
- Holds
- Idempotency
- Concurrency tests

### Fake payment

Controls:

- Signature verification
- Amount/reference checks
- Reconciliation
- Screenshot rejection

### Prompt injection/data leakage

Controls:

- Flow-limited tools
- No web/SQL
- Tenant-bound tool APIs
- Redaction
- Refuse hidden prompt/data requests

### Credential theft

Controls:

- Secret manager
- Envelope encryption
- rotation
- no secrets in agent prompts/logs
- limited n8n credentials

### Document abuse

Controls:

- Signed uploads
- malware scan
- access audit
- masking
- short retention

### Admin/support misuse

Controls:

- MFA
- time-limited support access
- reason and audit
- least privilege
