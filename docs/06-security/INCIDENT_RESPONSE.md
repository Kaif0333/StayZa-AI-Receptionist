# Incident Response Runbook

> **Authority:** Derived from the Master Bible 1.4 and milestone contracts. This is a staged response contract, not evidence that production monitoring, staffing, provider accounts, staging, or live systems exist.

## Non-negotiable response rules

- Protect people, tenant isolation, booking/inventory truth, and payment truth before availability or convenience.
- For suspected credential or secret disclosure, **revoke and rotate first** through the approved authority, then investigate and clean up. Do not print, copy, validate by replaying, or include the suspected value in a ticket, chat, command output, screenshot, or evidence.
- **deleting the file or commit is not remediation**. Deleting an alert, branch, artifact, log, or message is also not remediation; assume copies, caches, clones, artifacts, history, and logs may persist.
- Preserve evidence without retaining unnecessary PII, documents, recordings, prompts, provider payloads, or secret values. Use immutable identifiers, hashes/fingerprints, access-controlled references, and an evidence custodian.
- Do not let the LLM, n8n, UI, provider status, screenshot, or telemetry decide booking/payment truth or incident closure.
- When scope, authority, evidence, monitoring, rollback, or safe fallback is uncertain, fail closed: pause/disable the affected property, language, provider, workflow, upload, payment, release, or global path.

## Severity and command

- `SEV-1`: confirmed/suspected breach or cross-tenant exposure, booking/payment corruption, destructive compromise, or widespread outage with unsafe operation.
- `SEV-2`: major provider, payment, inventory, voice, telemetry, backup, supply-chain, or support degradation with a safe containment path.
- `SEV-3`: contained partial feature failure or limited security control degradation.
- `SEV-4`: minor issue with no current safety/data/transaction impact.

The incident lead owns coordination and timeline; the technical/domain owner owns containment and recovery; the security owner owns threat assessment and credential action; the evidence custodian preserves redacted evidence; the privacy/legal decision owner determines notification duties; the customer-communications owner issues approved communications. One person may cover roles in an early stage only when conflicts are recorded and required separation of duties is maintained for sensitive approval, access, risk acceptance, and closure.

## Stage-specific ownership

| Stage | Primary owner and responder boundary | Available containment |
|---|---|---|
| Local / CI / Preview | Engineering owner plus security reviewer | Stop job/preview, revoke test/CI identity, quarantine artifact/cache, delete synthetic environment after evidence, fix and rerun |
| Pre-revenue public | Product/commercial owner plus security/privacy reviewer | Disable lead submissions/analytics, preserve factual pages, use manual contact, revoke intake/runtime access |
| Customer-funded staging | Platform/reliability incident lead plus domain/security owner | Stop promotion/paid resources, disable slice, pause voice/workers/n8n, restore trusted test environment; no real guest notification is implied because approved test data only is allowed |
| Paid supervised pilot | Named pilot incident lead, security owner, hotel representative, support and privacy/legal decision owners | Property/language/provider/payment/workflow/global pause; stop new AI sessions; preserve active booking/payment truth; staff/WhatsApp/callback/manual operation |
| Revenue scale | On-call/incident lead plus affected property and shared-service owners | Isolate property or shared route, stop onboarding/expansion, activate status/customer communication and DR/manual operation according to accepted scope |

## Core process

1. **Detect and validate safely:** create an incident ID; record reporter, time source, alert/reference, affected stage/surface, and confidence without replaying secrets or harmful payloads.
2. **Assign and classify:** name the incident lead, technical owner, security owner, evidence custodian, privacy/legal decision owner, customer-communications owner, and current severity.
3. **Contain:** revoke/disable compromised identities first; apply the narrowest safe kill switch; stop unsafe retries/automation; protect PostgreSQL booking/payment/audit truth and private storage.
4. **Preserve evidence:** capture immutable source/artifact/config/provider/workflow IDs, timestamps and clock assumptions, tenant/property scope, audit/event/fingerprint/checksum references, actions, actors, and access history. Restrict and log evidence access.
5. **Assess impact:** determine organizations/properties/people, data classes, rows/objects/events/providers, time window, authority integrity, confidentiality, availability, and whether the compromise is shared or isolated.
6. **Escalate and decide notification:** the privacy/legal decision owner evaluates contractual, legal/regulatory, provider, insurer, customer, guest, and law-enforcement duties. Record the decision, authority, time, audience, approved wording, and update cadence. Engineering does not invent a notification deadline.
7. **Eradicate and recover:** remove the cause, rotate/reissue identities, rebuild from trusted immutable source, restore trusted data if needed, reconcile inventory/payments/outbox/usage, validate tenant boundaries, and keep degraded/manual operation until evidence is current.
8. **Validate and resume:** run focused security/domain tests plus rollback, monitoring, cost/quota, manual path, and cross-tenant denial. Resume only the explicitly reviewed scope through the applicable human authority.
9. **Close and learn:** record root cause, timeline, control/evidence gaps, affected commitments, residual risk, owner, corrective actions, revalidation triggers, and post-incident review. Closure never deletes immutable business/security history.

## Scenario playbooks

| Trigger | Detection and immediate containment | Notification / evidence | Recovery and rollback |
|---|---|---|---|
| Cross-tenant row, object, export, provider, cache, queue, or support exposure | Revoke session/grant/service identity; pause affected and shared paths if isolation is uncertain; block exports/links; preserve RLS/audit/query/event evidence | Escalate as SEV-1; privacy/legal owner assesses affected tenants/people and notification | Correct scope/RLS/object/cache/event binding; invalidate links/caches; rerun complete cross-tenant denial/non-enumeration suite before resume |
| Wrong confirmed booking, overlap, invented availability/price/policy, or unverified payment | Pause booking/payment/voice for affected scope; preserve allocations, raw verified events, idempotency, outbox and audit; route to staff/manual reconciliation | Notify hotel operational owner immediately; privacy/legal/customer decision as impact requires | Reconcile authoritative PostgreSQL/provider state; audited repair only; rollback artifact/flag; never rewrite immutable history |
| webhook replay, forged signature, wrong binding, or SSRF | Disable affected webhook/fetch/provider slice; rotate webhook secret if compromise is suspected; stop unsafe replay/retry; protect raw event | Preserve redacted raw-event checksum/reference, signature-rule version, DNS/redirect resolution and idempotency evidence | Patch/reconfigure; test raw-body verification, replay, binding, size, DNS/redirect/rebinding/private-target controls; reconcile before enablement |
| prompt leakage, PII leakage, hidden prompt/tool extraction, or repeated tool effect | Disable prompt/flow/model/tool/route; revoke exposed service/session identity; stop side-effecting tools; use staff/WhatsApp/callback | Preserve redacted prompt/flow/model/tool/result IDs and tenant scope, not leaked content; privacy/legal/provider decision | Minimize context/output, fix tool auth/schema/idempotency, re-run M09/M12 regression; restore last accepted simulator/route |
| Provider, quota, or cost abuse | Stop new sessions/requests or disable affected paid slice; keep active calls safe and never cut them solely for quota; apply caps/circuit/manual fallback | Notify FinOps/domain owner and provider where approved; preserve usage/tariff/alert/cap/idempotency evidence | Reconcile usage/invoices, correct limits/identity/rate control, revalidate cap and next-session behavior before resume |
| CI or supply-chain compromise | Stop promotion; revoke runner/release/token credentials; quarantine caches/artifacts/images/SBOM/attestations; do not consume PR-built artifacts in trusted jobs | Security lead and repository owner preserve source/workflow/run/cache/artifact checksums and access evidence; external GitHub escalation where needed | Rebuild from reviewed immutable source on trusted runner, verify dependencies/provenance/checksum/signature/attestation, repeat M16 release and CI assurance |
| n8n tampering, forged event, credential access, unsafe node/expression, or disabled bypass | Disable workflow or all ingress; revoke/rotate affected n8n/service credentials; stop retries/workers; preserve non-authoritative status and outbox truth | Notify automation/security/licensing owner; preserve sanitized workflow/version/execution/audit references | Restore reviewed definitions/configuration, validate licence/network/node/tenant/replay/backup/no-authority controls, or remain disabled/manual |
| telemetry compromise, leakage, spoofing, or alert suppression | Restrict telemetry access/ingest, rotate affected credential, activate independent signals and manual monitoring, pause if safe operation cannot be observed | Preserve configuration/version/access/clock/integrity and alert-route evidence without sensitive payloads | Rebuild pipeline, validate redaction/integrity/alert delivery/degraded operation, reconcile incident timeline before relying on it |
| backup compromise, deletion, corruption, ransomware, or secret exposure | Isolate backup/restore identities and affected copies; revoke credentials; stop destructive jobs; protect trusted recovery points | Security/DR/privacy owners preserve catalog/checksum/access/clock/key-version evidence and decide customer/legal notification | Restore to isolated target from trusted point, verify RPO/RTO, tenant/booking/payment/audit integrity and required key recovery, rotate exposed keys, then controlled promotion |
| Credential/key compromise or repository secret finding | Disable/revoke the credential and dependent sessions/tokens immediately; rotate using the approved owner; quarantine affected artifacts/history/caches | Record rule/path/fingerprint and exposure window, never the value; assess provider/audience use and access logs | Validate new credential, revoke old/overlap after cutover, rebuild/redeploy, history scan, evidence preservation, rotation drill review and rollback plan |
| Malicious import or digest/deletion failure | Disable upload/parse/publish; isolate worker; quarantine object and derivatives; block tenant links; stop affected retry/DLQ | Preserve tenant-safe digest, scanner/rule/version/job/audit references only; notify data/security owner | Update definitions/control, verify no-egress/resource/path/archive/formula/deletion suite, delete safely, revalidate M03/M16 before enablement |
| OneDrive/repository exposure of prohibited data or runtime artifact | Stop syncing/sharing if authorized; restrict repository access; revoke any credentials; quarantine through the repository/security owner without opening unnecessary secret/runtime content | Preserve path, classification, fingerprint/checksum and Git history/artifact references, not content; assess every clone/cache/remote | Remove through approved history/artifact process only after revoke/rotation and evidence; relocate runtime/evidence to approved non-synced systems; rescan history |

## Kill switches and safe fallbacks

Required switches are scoped by property, language/profile, provider slice, transfer, messaging channel/template, payment intent/automatic confirmation, upload/import, feature flag/admin action, n8n workflow/all ingress, release/promotion, and global voice emergency pause. A switch is permission- and recent-step-up protected, auditable, independently testable, default-deny on unreadable/stale state, and paired with a staff-visible fallback.

Fallbacks include static/manual lead contact, unavailable/staff-review quote, manual booking approval, payment-pending reconciliation, staff phone handling, WhatsApp/callback, approved alternate messaging, simulator, last accepted artifact/route, and isolated restore. Fallback never grants authority to n8n, a screenshot, a message, a transcript, Redis, or the LLM.

## Evidence and drills

Before the applicable M16 acceptance, run credential-compromise and rotation drill, webhook/replay/SSRF, prompt leakage/tool abuse, provider/cost, CI/supply-chain, n8n tampering, telemetry compromise, backup compromise/restore, cross-tenant, emergency-pause, customer-communication decision, evidence preservation, rollback, and manual-operation drills. Record owner, target/source revision, stage, scenario, expected containment, actual detection/containment/recovery times without inventing targets, result, gaps, reviewer, evidence IDs, expiry/revalidation, and disable consequence.

M16 incident evidence contributes to `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`, `EVID-M16-DAST-API-SECURITY`, `EVID-M16-CI-TRUST-BOUNDARY`, and `EVID-M16-RISK-ACCEPTANCE`. It cannot itself accept `HUM-M16-SECURITY-ACCEPTANCE` or `HUM-M16-GO-LIVE`.
