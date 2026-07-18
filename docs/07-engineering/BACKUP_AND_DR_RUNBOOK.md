# Backup and disaster-recovery runbook

## Objectives and scope

For transactional data, preserve RPO ≤15 minutes and major-failure RTO ≤4 hours. These are internal acceptance objectives and require measured restore evidence before M16; documentation alone does not prove them. Scope includes managed PostgreSQL/PITR, private objects, configuration/prompt/flag versions, audit/outbox/inbox state, required provider references, and the encryption/signing material needed to recover safely.

## Backup controls

- Encrypt backups with access separated from application identities; restrict, audit, inventory, and retention-manage them under the approved privacy policy.
- Test PostgreSQL point-in-time recovery to an isolated environment and reconcile reservations, holds, allocations, payment events, usage, outbox/inbox, and tenant scope.
- Version private-object metadata and verify object digest, quarantine state, organization/property prefix, deletion/tombstone behavior, and backup expiry.
- Backups never become an unreviewed analytics/support copy and never expose secret or key values in logs/evidence.

## Restore drill

1. Declare owner, scenario, target recovery point, authorized isolated destination, and communication channel.
2. Contain writes and preserve source evidence; never overwrite the only copy.
3. Restore database and objects, then recover required encryption/signing keys through the approved secret authority or escrow procedure without exposing values to operators, commands, logs, or reports.
4. Verify schema/version, tenant/RLS/storage denial, inventory/payment invariants, key-version decrypt/sign checks, and provider reconciliation before any write admission.
5. Verify audit-log integrity, ordering/chain or immutability controls, actor/tenant scope, and clock assumptions: UTC source, drift/monotonic behavior, timezone conversion, and event ordering across recovered services.
6. Measure actual RPO/RTO, run smoke/negative tests, record deviations, and destroy the isolated restore safely.

Key loss, backup compromise, audit discontinuity, untrusted time, failed tenant denial, or inability to reconcile transactions blocks activation. Recovery uses rollback/disable and manual/supervised operation until independent review accepts the evidence.

Evidence includes revision/topology, backup and restore-point identifiers (never values), hashes, timestamps/time sources, measured RPO/RTO, key-version checks, invariant queries, denial tests, operator/reviewer, deviations, remediation, and revalidation trigger.
