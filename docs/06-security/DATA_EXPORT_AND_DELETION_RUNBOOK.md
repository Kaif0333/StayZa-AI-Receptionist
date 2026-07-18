# Data Export and Deletion Runbook

> **Authority:** Derived from the Master Bible 1.4 privacy, retention, tenant, audit, and milestone contracts. This runbook does not change retention, recording, identity, Aadhaar, financial, legal-hold, or backup-expiry policy and introduces no retention period.
> **Current state:** Export/deletion evidence is milestone-owned and remains `planned` until the applicable implementation, authorization, execution, and review exist.

## Non-negotiable safety rules

- Verify the human/service identity, active session, organization/property membership, explicit permission, and recent step-up authentication before a sensitive export or deletion action.
- Scope from server-authoritative tenant/resource records, never client, model, provider, queue, URL, or free-text scope alone. A broad or ambiguous scope is denied.
- Apply data minimization and the highest class present. Secrets, credentials, encryption/signing keys, OTPs, hidden prompts, unrestricted security findings, and another tenant's data are never ordinary export contents.
- Use separation of duties for broad/restricted requests: requester, approver, builder/service, and evidence reviewer must not silently collapse into one unreviewed authority.
- Never stage an export, real guest data, provider export, recording, screenshot, ignored `.env`, or sensitive runtime artifact in the OneDrive-synced repository/worktrees.
- Export/deletion jobs, storage, queues, retries, DLQs, provider calls, links, and evidence remain tenant/property bound and auditable. Missing scope, permission, step-up, policy, storage, encryption, audit, deletion, or monitoring fails closed.
- Deletion never rewrites or silently removes immutable booking, payment, usage, audit, consent, incident, or legally/financially required truth. Approved minimization/anonymization and explicit hold status are used instead.
- Evidence records identifiers, versions, counts/checksums, outcomes, and redacted references—not exported/deleted content or secret values.

## Request record

Before work begins, create an immutable request containing:

- opaque request ID; request type (export, correction, deletion, or combined); requesting actor and verified subject/tenant relationship;
- organization, property/properties, data subject/purpose, resource types, fields, time/source boundaries, provider copies, and requested format;
- classification, consent/lawful-purpose status, applicable retention/legal/financial/incident hold, and any approved exclusion;
- base permission, step-up evidence reference, approver/reviewer, separation-of-duties disposition, owner, due/communication path from an approved source (not invented here);
- source versions/snapshot boundary, job and object IDs, expected backup/provider behavior, rollback/stop conditions, and audit/trace IDs.

If identity, authority, scope, policy, or hold is contested, set the request to blocked and route it to the privacy/legal and tenant owner. Do not partially process it.

## Export procedure

1. **Authorize:** Revalidate the requester, current membership, tenant/property, permission, recent step-up authentication, request/approval, and support grant if support is involved. Support cannot self-grant or self-export.
2. **Resolve scope:** Build a server-side manifest of tables/objects/providers and allowed fields at a consistent documented boundary. Explicitly exclude other tenants/properties, secrets, internal-only evidence, and data outside purpose.
3. **Classify and minimize:** Apply masking/redaction, separate recording/transcript/document/payment permissions, and approved legal/financial exclusions. Prefer structured facts and opaque references over raw payloads.
4. **Prevent spreadsheet abuse:** For CSV/spreadsheet formats, neutralize formula injection and dangerous delimiters/encodings without changing authoritative source data. Record the transform/version.
5. **Build asynchronously:** Use a least-privilege tenant-bound export worker and safe serialization. Queue payloads contain only request/object references. Enforce approved bounds and cancellation; never emit partial archives on error.
6. **Verify:** Reconcile manifest counts/resource IDs to authorized source records; run automated cross-tenant canaries/denial checks; verify no prohibited fields/secrets; calculate an artifact checksum and bind it to the manifest/request.
7. **Protect:** Encrypt the archive using approved facilities, store it in private temporary object storage with object-storage isolation, and issue only an authorized short-lived, single-purpose link after rechecking request/session/grant status. Do not send the archive through email, chat, logs, prompts, n8n, or source control.
8. **Deliver and monitor:** Audit link creation, access, failure, expiry, revocation, and deletion. Notify through an approved channel without attaching or echoing data. A billing suspension must not remove authorized export rights defined by policy.
9. **Expire and delete:** Revoke links/tokens and delete the staged archive, partials, manifests that contain direct data, worker temp files, object versions where controllable, indexes, caches, queues/retries/DLQs, and delivery references under the approved temporary-artifact policy. Retain only redacted execution evidence.

### Export failure and incident path

If tenant scope, manifest, checksum, encryption, storage, redaction, formula safety, delivery authorization, or audit is wrong/uncertain, stop the job, do not deliver partial output, revoke links, delete/quarantine temporary artifacts, preserve redacted evidence, and open an incident. A suspected cross-tenant export is SEV-1: revoke access/session/grant, contain affected storage/links, preserve evidence, and route notification decisions through the privacy/legal owner.

## Deletion procedure

1. **Authorize and freeze scope:** Revalidate identity, current tenant/property authority, permission, recent step-up authentication, request, and approval. Record exact subject/resources/purpose and source snapshot/version.
2. **Resolve holds and immutable truth:** Privacy/legal/finance/security owners record any specific legal, financial, contractual, dispute, fraud, or incident hold and its exact fields/scope/review condition. Do not use a hold to retain unrelated data indefinitely.
3. **Stop new processing:** Withdraw consent/opt-out and disable purpose-dependent sends, retries, provider jobs, model use, exports, signed links, and integrations as applicable. Preserve booking/payment/inventory authority and safe hotel operation.
4. **Build a deletion manifest:** Enumerate primary rows, child/association rows, free text, documents/recordings/transcripts, import originals/derivatives, private objects/versions, search indexes, read models, caches, sessions/tokens, exports/links, queue/retry/DLQ items, analytics/telemetry identifiers, and provider/subprocessor copies contractually controllable.
5. **Execute deterministically:** Delete, anonymize, or minimize each item according to approved policy and holds. Use domain/data services and tenant-scoped jobs, not ad hoc direct database edits or n8n. Maintain referential, booking, payment, usage, audit, and evidence integrity.
6. **Revoke access and derivatives:** Revoke signed URLs, export links, sessions/tokens, support grants scoped to the data, provider references, and cached/read-model derivatives. Verify object-storage lifecycle and job queues.
7. **Handle providers:** Submit scoped provider deletion/exit requests only through accepted provider contracts; record opaque provider request/result references and exceptions. Provider failure leaves the request incomplete/blocked and visible—it is not silently accepted.
8. **Handle backups:** Remove data from active systems promptly according to the approved request. Encrypted backup copies age out through the approved backup-expiry policy; do not selectively rewrite backups in a way that breaks integrity. Block ordinary restoration into active use and reapply completed deletions after a restore before promotion.
9. **Verify independently:** Re-query under runtime tenant/RLS roles; test object/link denial, caches/indexes, queue/retry/DLQ absence, provider status, and no cross-tenant effects. Reconcile the manifest and failures. The requester cannot be the sole verifier for a restricted/broad deletion.
10. **Complete and communicate:** Record completion/partial/block status, excluded held/minimized records and authority, counts and opaque IDs/checksums, owner/reviewer, backup/provider pending boundary, audit references, and revalidation trigger. Notify the requester through the approved channel without echoing deleted data.

### Deletion failure and rollback

A delete is not complete while a required object, derivative, index, cache, queue/retry/DLQ, export, provider copy, link, or audit step remains unresolved. Stop associated processing, restrict access, create a staff-visible remediation item, preserve redacted evidence, and retry safely with idempotency. Never restore deleted content merely to simplify reconciliation. If an erroneous over-deletion affects transactional truth, stop affected operations, preserve evidence, restore to an isolated trusted target if authorized, reapply valid deletions, reconcile immutable booking/payment/audit facts, and promote only after tenant and integrity review.

## Special data rules

- **Pre-revenue leads:** Only consented business-contact fields belong in the lead store/export. Guest or hotel-operational data is prohibited. Deletion/export/backup failure disables intake and triggers the manual path.
- **Identity/Aadhaar/documents:** Ordinary availability does not require upload. Full numbers remain masked/restricted; use separate permission and audited short-lived access. This runbook does not authorize official UIDAI authentication or change identity policy.
- **Recording/transcript:** Apply the property-specific recording/announcement/consent policy unchanged. Recording and transcript permissions are separate; raw audio is disabled or short-retained by default within approved bounds. Export never enables recording.
- **Payment/billing:** Keep property guest-payment and StayZa platform-billing contexts separate. Do not delete immutable provider/payment/invoice/reconciliation facts that policy/law requires; minimize other fields where approved.
- **Security/credentials:** A tenant data export never includes passwords, hashes, API keys, webhook secrets, signing/encryption keys, CI tokens, internal hidden prompts, or unrestricted findings. Suspected disclosure follows revoke/disable and rotate first; deletion is not remediation.
- **Controlled imports:** Safe deletion covers quarantine, original bytes, derivatives, tokens, scan/parse artifacts, retries/DLQ, links, and active storage while retaining tenant-safe immutable digest and redacted audit evidence required by `EVID-M03-IMPORT-MALWARE-SAFETY`.

## Evidence and acceptance

Evidence includes the approved request/scope, permission and step-up references, support/separation disposition, source/policy versions, tenant-safe manifest, result counts/checksums, redaction/formula controls, storage/link access logs, provider/backup status, independent verification, incidents/exceptions, owner/reviewer, expiry/revalidation, and disable consequence.

M02 proves lead export/deletion; M03 proves import deletion; M08 proves messaging/provider deletion; M10 proves billing/usage export separation; M14 proves bounded tenant-safe administrative exports and support controls; M16 revalidates API/tenant/insider/backup/incident behavior through `EVID-M16-DAST-API-SECURITY` and `EVID-M16-RISK-ACCEPTANCE`. Missing or stale required evidence blocks the applicable intake, import, export, provider, release, or M17 activation.
