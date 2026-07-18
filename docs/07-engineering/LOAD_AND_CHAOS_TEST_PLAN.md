# Load and chaos test plan

Tests run with synthetic/consented fixtures, simulators, bounded spend, and a kill switch. They never generate unapproved live-provider traffic or real guest activity.

## Workloads and gates

- Preserve the M16 gate of at least 20 concurrent synthetic voice sessions across media, STT/LLM/TTS simulation, tool calls, metering, and graceful transfer/disconnect.
- Exercise quote/hold/reservation contention, PostgreSQL exclusion constraints, webhook bursts/replay, outbox/inbox, Celery queues/DLQ, SSE reconnects, messaging, usage reconciliation, exports, and import quarantine.
- Measure CPU, memory, event-loop/thread pressure, database locks/connections/replication/IO, Redis memory/eviction/latency, queue lag, storage throughput, provider quota/latency/error, voice turn latency, and cost per unit.
- Begin capacity expansion before sustained forecast exceeds 60% of tested safe capacity. Record the workload, sample, headroom, bottleneck, owner, and forecast source; a synthetic pass is not proof of live capacity.

## Fault catalogue

Inject database failover/lock contention/read-only state, Redis loss/staleness, queue retry storm/DLQ, storage denial/latency/corruption, provider timeout/quota/partial failure, webhook duplicate/reorder/replay/SSRF attempt, clock skew, telemetry loss/tampering, backup unavailability, malicious/oversized/archive-bomb import, prompt/tool abuse, and budget/quota exhaustion.

Expected behavior is fail closed for transactional truth, bounded retries with jitter, idempotent recovery, non-authoritative cache eviction, durable outbox/inbox, safe WhatsApp/human/manual fallback, independent voice pause/drain, no active-call cutoff, redacted alerts, and no cross-tenant leakage.

Evidence records revision, environment, topology, fixtures, scenario/seed, duration, concurrency, latency/error/utilization/cost, thresholds and source, fault timeline, recovery, data-integrity checks, rollback, artifacts/hashes, and verifier. M16 revalidates applicable fault paths after material topology/provider changes.
