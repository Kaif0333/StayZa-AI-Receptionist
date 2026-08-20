# Observability runbook

**Current approved Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`

Observability supports detection and response; it is not an alternate source of booking, payment, identity, or audit truth. Logs, metrics, traces, recordings, prompts, and artifacts follow minimization, tenant scoping, access control, retention, and redaction. Never emit credentials, OTPs, full payment/identity data, raw restricted documents, unrestricted transcripts, or suspected secret values.

## Stage-aware signals

| Exposure | Required signals and action |
|---|---|
| Local / CI / Preview | contract failures, dependency/secret/supply-chain findings, preview access/expiry, synthetic cost; destroy ephemeral state and block merge |
| Pre-revenue public | lead consent/abuse/rate, bot and spend cap, data-class violations; stop intake and preserve redacted evidence |
| Configuration/import | quarantine, signature/digest mismatch, malware/stale definitions, archive/path/formula/bounds rejection; keep private and fail closed |
| Booking/payment/tenant | inventory staleness, overlap/lock, hold expiry, webhook signature/replay/SSRF, payment conflict, RLS/storage/cache/queue denial; pause affected write path |
| Messaging/voice/provider | latency, quality, disconnect, transfer, prompt/tool rejection, provider quota/cost/circuit, metering drift; degrade, drain, or route to human/WhatsApp |
| Automation/admin/support | n8n boundary violation/tampering, flag/evidence changes, step-up failures, support grant age/scope, separation-of-duties; revoke grant or pause capability |
| Telemetry/backup/DR | collection gaps, access/tamper, clock drift, backup/PITR/restore/key failure; treat telemetry as untrusted and block activation |

Alerts include environment, organization/property pseudonymous scope, surface, severity, trace/correlation ID, first/last seen, owner, runbook, cap/kill switch, and evidence link. Paging groups duplicates and bounds cardinality/cost. Detection tests prove alerts fire and redact; silence or dashboard presence alone is not proof.

During degradation, prefer safe admission control, feature/provider pause, independently controlled voice drain, human/WhatsApp/manual fallback, rollback, and reconciliation. Active calls are never cut solely for cost. Restore normal operation only after authoritative state, tenant denial, cost/quota, telemetry integrity, and rollback evidence are current.
