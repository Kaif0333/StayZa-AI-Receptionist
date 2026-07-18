# On-call and support runbook

On-call becomes mandatory only when a funded live environment exists. Until then, this is activation criteria, not a claim of staffed production coverage.

## Readiness

Record primary/backup owner, hours and escalation, supported properties/languages/providers, contact paths, expected support capacity, legal/customer decision owner, incident commander, and rollback authority. Test access, paging, provider escalation, tenant-safe diagnostics, voice emergency pause, manual booking/payment reconciliation, backup restore, and customer communication before pilot activation.

Support access is disabled by default, property/organization-scoped, purpose-specific, read-only unless separately approved, time-bounded, recently step-up authenticated, separation-of-duties reviewed, fully audited, visible/revocable by the customer, and automatically expired. Never ask for or paste credentials, OTPs, full guest/payment data, recordings, or restricted documents into tickets.

## Response

Triage cost/provider/voice quality, booking/payment/tenant, malicious import, CI/supply-chain, prompt/data leakage, webhook/replay/SSRF, n8n, telemetry, backup, and support-capacity signals. Contain through admission control, provider/feature pause, grant revocation, quarantine, voice drain, rollback, or supervised/manual operation. Suspected credentials follow revoke/disable and rotate first.

Escalate customer/legal notification decisions with preserved redacted evidence. Do not infer payment or booking state from dashboards or screenshots; reconcile PostgreSQL and verified provider events. Expansion stops when coverage, caps, quality, evidence, or safe fallback is inadequate.
