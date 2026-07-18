# Production operations runbook

Production has not been deployed or validated. These procedures remain conditional activation criteria until customer-funded staging, M16 assurance, `HUM-M16-SECURITY-ACCEPTANCE`, `HUM-M16-GO-LIVE`, and the paid supervised pilot gates are current and accepted.

Before any live activation, record the immutable revision/artifact, checksum/signature or attestation, environment/property/provider/data scope, eligible funding and caps, secrets authority, managed PostgreSQL/PITR and measured restore, encryption/signing-key recovery, private storage/import quarantine, Redis/queue topology, independent voice pause/drain, support/on-call, legal/privacy/recording decisions, observability, incident and rollback/manual paths.

Routine production operation, when authorized, follows `docs/07-engineering/OPERATIONS_MANUAL.md` and monitors cost/provider/voice quality, booking/payment/tenant truth, malicious imports, CI/supply chain, prompt/data leakage, webhook/replay/SSRF, n8n, telemetry/clock, backup/DR, support capacity, and emergency-pause state.

For degradation, stop new unsafe/cost-generating work, preserve redacted evidence, pause the narrow provider/feature/property, drain active calls, and use WhatsApp/callback/human/manual fallback. Reconcile PostgreSQL and verified provider events before resuming. Never infer payment confirmation from screenshots or allow AI/n8n/cache/telemetry to override transactional truth.
