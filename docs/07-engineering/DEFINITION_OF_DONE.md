# Incremental definition of done

**Current approved Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`

A milestone is done only when its own contract is accepted; later capabilities are not prerequisites unless declared dependencies. For every applicable surface, the owner records:

| Control | Required result |
|---|---|
| Security | Threats, abuse cases, secrets, dependencies, negative tests, and unresolved findings are reviewed |
| Privacy | Data class, consent, minimization, retention, export/deletion, logging, backup, and legal gates are explicit |
| Tenant isolation | Organization/property scope, permission, RLS/storage/cache/queue boundary, cross-tenant denial, support rule, and audit pass |
| Metering | Idempotent usage attribution, quota, cost cap, reconciliation, and safe exhaustion behavior pass |
| Observability | Redacted health, quality, cost, security, and business signals have owners and response paths |
| Accessibility | Applicable keyboard, screen-reader, contrast, responsive, language, and low-literacy acceptance passes |
| Rollback | Disable/pause, migration rollback or repair, manual/degraded operation, and recovery are tested |
| Evidence | Exact revision/environment/provider/data class, commands, outputs, evidence IDs, verifier, date, expiry, and limitations are recorded |

`Not applicable` requires written rationale and reviewer; missing evidence is not equivalent to not applicable. Required coverage that cannot run is blocked, not passed.

Business-critical behavior is deterministic and test-first: inventory has no confirmed overlap, payment truth comes only from verified provider state, every critical booking field is explicitly confirmed, tenancy/permissions fail closed, retries are idempotent, and AI/n8n cannot acquire transactional authority. No fake claim, unresolved critical/high security finding, unapproved live-data path, stale funding decision, or missing rollback may ship.

M16 revalidates the complete integrated assurance set, including ≥20 concurrent synthetic voice sessions, restore/RPO/RTO, release supply chain, import malware safety, webhook/SSRF/replay, prompt/tool, tenant denial, provider/cost, DAST/API security, and independent security/go-live decisions.
