# Access Review and Key Rotation

> **Authority:** Derived from the Master Bible 1.4 and milestone contracts. This document does not authorize production access, provider activation, retention/identity changes, or production secret rotation. Production rotation requires the approved responsible authority.

## Access principles

- Default deny, least privilege, explicit organization/property and service audience, no shared human accounts, and no standing support access.
- Frontend visibility is not authorization. Backend permission and PostgreSQL RLS/object/provider scope remain mandatory.
- Time-bounded support access is disabled by default, reason-specific, owner/authorized-manager granted where possible, read-only by default, visible, audited, revocable, and automatically denied at expiry.
- Recent step-up authentication is required for data exports, provider credentials, billing/integration changes, support grants, security/readiness evidence changes, activation controls, and emergency pause/resume. Step-up never widens scope or permission.
- Separation of duties prevents an actor from silently granting and approving their own privileged access, changing and accepting their own security evidence/risk, or creating and approving their own release/activation where independent review is required.
- Secrets and key material are never printed, copied to evidence, stored in Markdown/source/logs/screenshots/prompts/artifacts, or placed in n8n exports.

## Review triggers and gates

Review access before a surface first becomes applicable, before customer-funded staging (M11), before the applicable M16 acceptance, before the first paid supervised pilot (M17), and before every later property/topology/provider expansion. Re-review after role or employment change, tenant/property reassignment, support grant, privileged denial anomaly, incident, suspected credential-compromise, provider/account/model/route change, secret or encryption/signing-key rotation, restore/DR exercise, CI/workflow change, or material policy/topology change.

The implementation owner may set an operational cadence only through an approved plan/evidence source. This document invents no periodic-day target. A stale or missing review blocks the affected access, provider slice, promotion, restore, or activation.

## Access review inventory

| Surface | Review scope | Owner and separation | Required evidence / fail-closed action |
|---|---|---|---|
| StayZa and hotel human accounts | Identity status, MFA, sessions, memberships, organization/property scope, roles/permissions, recovery paths | Identity owner; manager/security reviewer for privileged roles | Remove inactive/excess access, revoke sessions, record denial/exception |
| Internal admin and support | Base permission, support grant reason/scope/expiry, step-up, guest-data masking, evidence/flag/export access | Support owner; tenant approver where possible; security reviewer | Expired/missing grant denied; revoke immediately on uncertainty |
| Application/database | Service identities, audiences, app roles, RLS non-bypass, migration/maintenance roles, direct access | Platform/database owners separated from domain approval | Cross-tenant/RLS tests and access log; block role or environment on failure |
| Object storage, imports, exports, backups | Bucket/prefix, quarantine, signed URL, export builder, deletion, backup/restore, key access | Data/DR owner plus independent reviewer for restricted restore/export | Deny guessed/cross-scope object; disable export/import/restore if scope or audit is missing |
| Redis, queue, outbox, inbox, DLQ, workers, Beat | Service audience, tenant/event scope, replay/repair permission, poison/DLQ visibility | Platform/domain owners; repair/replay reviewed | Stop/drain worker or replay path on unsafe scope |
| Providers and billing | Account/merchant/number/sender/model/voice/route, credential audience, webhook/reconciliation, guest/platform separation | Slice/domain owner and security/finance reviewer | Disable slice and revoke credential when binding/review is stale |
| CI/CD, source, registry, artifacts, caches | Human/bot access, token scopes, PR trust, protected environment, signing/provenance, cache write/read, release approval | Repository/release owner; independent security/release approval | Stop promotion, revoke runner/release identity, quarantine artifact/cache |
| Telemetry and incident evidence | Ingest/read/admin/alert suppression, PII/redaction, clock/integrity, finding access | Reliability/security owner; evidence custodian | Enter degraded/manual monitoring or block activation |
| n8n | Admin/editor, service credentials, network/database/storage, node/workflow allowlist, backup/restore | Automation owner, security and licensing reviewers | Keep n8n/workflow disabled; no hotel credentials absent approved licence path |
| Encryption/signing/secret systems | Custodians, use/decrypt/sign/rotate/recover permissions, environment/audience, break-glass | Key owner plus independent approver/recovery custodian | Disable use or promotion; invoke credential response without exposing values |

## Review procedure

1. Freeze the stage, systems, tenants/properties, roles, service audiences, provider accounts, environments, and evidence period.
2. Export or query the authoritative access inventory into an approved restricted evidence location; do not use the OneDrive-synced repository for secrets, real guest data, provider exports, recordings, or sensitive screenshots.
3. Reconcile each principal to a named owner, current purpose, least permission, organization/property/audience, source of approval, start/expiry/review trigger, MFA/step-up requirement, and last use.
4. Inspect direct and inherited roles, groups, tokens, service accounts, database bypass attributes, storage prefixes, support grants, CI environments, provider consoles, n8n, telemetry, backup/restore, signing, and break-glass access.
5. Remove or reduce unnecessary access; revoke active sessions/tokens/grants; verify expiry and tenant reassignment; investigate unexplained use and denied cross-tenant attempts.
6. Run focused permission/RLS/object/provider/queue/export/support denial tests. Validate audit completeness and separation of duties.
7. Record reviewer, result, removals, exceptions, residual risk, owner, expiry/revalidation, evidence reference, and disable/rollback consequence. Never record credentials or sensitive exported content.

Risk exceptions are human, time-bounded, evidence-linked, owned, compensating-control protected, reversible, and scoped. They do not convert missing M16 coverage into a pass.

## Credential and key inventory

Maintain opaque inventory metadata for session/JWT signing keys, restricted-field encryption/key-encryption keys, webhook signing secrets, provider API credentials, payment/messaging/telephony accounts, database/Redis/object-storage identities, worker/voice/n8n service credentials, CI/runtime/release tokens, artifact signing/attestation identities, telemetry credentials, and backup/restore keys. Record owner, purpose, environment/audience, tenant/provider binding where relevant, version/reference (never value), creation/activation status, overlap/retirement state, expiry/revalidation trigger, storage authority, consumers, last drill, and compromise/rollback path.

## Rotation and compromise procedure

Routine or planned rotation:

1. Obtain the required owner approval and freeze scope/consumers, including webhooks, jobs, workers, providers, restore paths, and rollback.
2. Create/activate new material only inside the approved non-synced secret/key system; record an opaque version/reference.
3. Configure dual-read/dual-verify or dual-key transition only where required, bounded, and safe. Never allow ambiguous signing authority or cross-environment reuse.
4. Deploy consumers through the controlled release path; verify audience, tenant/provider binding, health, webhook signature, encryption/decryption/signing, audit, and no-value telemetry.
5. Revoke/retire the old material after confirmed cutover; invalidate dependent sessions/tokens and stop unsafe retries as applicable.
6. Validate rollback without re-exposing compromised material. Roll back application/configuration to a safe key version or disable the path; do not reactivate a known-compromised credential.
7. Preserve redacted evidence and update inventory/revalidation status.

For suspected credential-compromise, revoke/disable and rotate first through the approved owner. Deleting a file, commit, alert, artifact, or log is not remediation. Assume history/clones/caches/artifacts may retain the value; scan exposure paths without printing it, rebuild/redeploy from trusted source, and reconcile provider/audit use.

## Encryption/signing key recovery and rollback

- Version envelope-encrypted data so approved keys can be rotated without destructive rewrite or loss of audit meaning.
- Keep decrypt, sign, rotate, and recover permissions distinct where practical. Break-glass use requires reason, recent step-up, dual review, narrow scope, and immutable audit.
- Backup/DR evidence proves recovery of required encryption and signing keys into an isolated restore target without exposing values, verifies tenant/booking/payment/audit integrity and clock assumptions, then destroys temporary access safely.
- Loss, corruption, unauthorized access, or uncertain provenance of a required key blocks restore/promotion or the affected feature. Do not generate replacement material that silently makes protected historical data unverifiable.

## Required drills and M16 evidence

Before applicable M16 acceptance, conduct an access-review drill, provider/webhook credential rotation drill, session/release identity revocation drill, encryption/signing-key recovery drill, credential-compromise response, evidence preservation, and rollback exercise. Include failure during overlap, stale consumer, provider rejection, worker retry, restore, audit failure, and lost/revoked old key scenarios.

Each rotation drill records target/version references, stage, owners and independent reviewer, expected behavior, actual result, affected consumers, audit/monitoring proof, rollback, cleanup, gaps, evidence IDs, and revalidation trigger—never secret values. Results contribute to M11 recovery evidence and `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` / `EVID-M16-RISK-ACCEPTANCE`. Missing/stale drill evidence blocks the applicable environment, release, provider, restore, or M17 scope.
