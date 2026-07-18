# Incremental risk register

**Current approved Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`

Risks are owned where exposure begins and revalidated at M16. Status must distinguish planned, mitigated with verified evidence, accepted through a current time-bounded exception, and blocked.

| Risk | Starts | Primary control / stop condition |
|---|---|---|
| Public business-lead abuse or data leakage | M02 | minimize consented business contacts, forbid guest/operational data, rate/cost cap; stop intake |
| Malicious, oversized, macro, archive-bomb, traversal, collision, or formula import | M03 | digest-bound private quarantine and isolated no-egress scan/parse; imports disabled without `EVID-M03-IMPORT-MALWARE-SAFETY` |
| Cross-tenant/property leakage across DB, Redis, queues, storage, exports, flags, support | M01 onward | explicit scope, RLS/storage isolation, step-up, denial tests, audited time-bounded support; revoke/pause |
| Inventory staleness, overlap, replay, or worker duplication | M04–M05 | PostgreSQL truth/constraints, outbox/inbox/idempotency, non-authoritative cache; block confirmation |
| Webhook forgery/replay/SSRF or payment conflict | M07 | raw-body signature/time/replay validation, durable intake, egress denial, provider reconciliation; never trust screenshots |
| Messaging/voice prompt, tool, PII, quota, or transfer failure | M08–M13 | verified session/tool scope, redaction, regression/quality/cost gates, independent voice pause and human fallback |
| Provider cost abuse or unfunded live traffic | M02 onward | eligible funding, setup + 125% P90 coverage, hard caps, admission control, no active-call cutoff |
| CI/dependency/cache/artifact supply-chain compromise | current / M16 | untrusted PR isolation, pinning, history scan, provenance/SBOM/checksum/attestation; block promotion |
| n8n credential/license/boundary tampering | M15 | legal gate, isolation, no transactional/live-call authority, tamper detection; disable n8n |
| Insider, evidence/flag manipulation, or support misuse | M14 onward | recent step-up, separation of duties, immutable audit, time-bounded grants; revoke and investigate |
| Telemetry compromise, clock error, or alert blindness | M11 onward | redaction/access/integrity tests, independent truth, clock checks; treat telemetry as untrusted |
| Backup compromise, key loss, or failed restore | M11 onward | encrypted scoped backup/PITR, key recovery, audit integrity, measured RPO/RTO; block live activation |
| Support overload or unsafe degraded operation | M17 onward | cohort caps, staffing, manual runbook, emergency pause, capacity review; stop expansion |

Each entry records owner, affected environment/property/provider, likelihood/impact rationale, controls, evidence IDs, residual risk, exception owner/expiry, detection, rollback/disable consequence, and revalidation trigger. No risk is closed by deleting an alert, file, or commit.
