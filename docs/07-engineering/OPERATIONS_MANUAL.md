# Operations manual

No production environment currently exists by virtue of this manual. Apply only the sections authorized for the active seven-stage environment.

## Start-of-stage checks

Verify revision/artifact digest, environment/data class, property/provider scope, funding/caps/expiry, secret source, migrations, PostgreSQL/PITR, Redis non-authority, queues/outbox/inbox/DLQ, private storage/import quarantine, voice independent control, flags, metering, telemetry, support, incident owner, and rollback/manual mode. Missing or stale checks fail closed.

## Routine review

- booking inventory/hold/allocation integrity and payment/provider reconciliation;
- tenant denial and support grant age/scope;
- webhook signature/replay/SSRF and queue retry/DLQ health;
- provider latency/quota/circuit, voice quality/transfer, prompt/tool rejection, message delivery;
- usage/cost versus cap and contribution forecast;
- import quarantine/malware-definition/digest/bounds failures;
- CI/supply-chain/risk exceptions, n8n tamper/license boundary, telemetry/clock integrity, backup/PITR/restore and key-recovery evidence;
- support load, incident actions, activation flags, and capacity forecast below the 60% expansion trigger.

## Degraded and emergency operation

Stop new cost-generating or unsafe work, pause the narrow capability/provider/property, drain active calls, preserve evidence, and route to WhatsApp, callback, staffed transfer, or manual workflow. Keep PostgreSQL/verified provider events authoritative. Never use n8n, AI output, cache, telemetry, or screenshots to override truth. Reconcile idempotently before resuming.

Recovery requires owner/reviewer approval, root-cause containment, tenant/payment/inventory checks, refreshed caps/evidence, and a tested rollback. Record start/end, actors, scope, commands/actions, redacted evidence, decisions, customer/legal communications, residual risk, and revalidation.
