# M16 Independent Production-Readiness Assurance Dossier

Current result: `blocked / not assessed`.

No M16 gate currently passes. Every evidence item below is `planned`, and both
human decisions remain `unresolved`. This dossier defines what an independent
reviewer must assess; it is not evidence of execution, deployment, provider
selection, production readiness, or permission to begin M17.

## Gate summary

| Gate ID | Required result | Current result | Blocking behavior |
|---|---|---|---|
| `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | All required release, provenance, scanning, trust-boundary, and malware-revalidation evidence accepted | blocked / not assessed | Blocks M16 acceptance; later human reviews and M17 consequently remain blocked |
| `QG-M16-INTEGRATED-LOAD` | At least 20 concurrent synthetic conversations under the frozen workload with all required safety and performance thresholds met | blocked / not assessed | Blocks M16 acceptance and pilot activation |
| `QG-M16-RESTORE-OPERATIONS` | Restore, rollback, manual operation, RPO, RTO, incident, and provider-degradation exercises accepted | blocked / not assessed | Blocks M16 acceptance and pilot activation |
| `QG-M16-ACCESSIBILITY-CLIENTS` | Critical client and staff flows accepted on the required accessibility and low-cost-device matrix | blocked / not assessed | Blocks M16 acceptance; later go-live review and M17 consequently remain blocked |
| `QG-M16-DECISION-SEPARATION` | Complete evidence packages exist for two separate later human reviews; this gate does not accept either decision | blocked / not assessed | Blocks M16 acceptance; M17 separately remains blocked until both later decisions are current and accepted |

## Fixed evidence ownership

| Evidence ID | Required content | Owner | Current state | Expiry or revalidation trigger |
|---|---|---|---|---|
| `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | Dependency/license findings, SAST, container/IaC checks, SBOM, provenance, signed artifact identity, reproducible build, release rollback, and critical-finding disposition | Release and security owners | planned | Release input, dependency, build, signing, policy, or critical-finding change |
| `EVID-M16-DAST-API-SECURITY` | Authenticated and unauthenticated DAST/API results, tenant/RBAC abuse cases, webhook and SSRF/replay cases, prompt/tool boundaries, and finding dispositions | Application-security owner | planned | Exposed route, auth, trust-boundary, provider, or security-policy change |
| `EVID-M16-CI-TRUST-BOUNDARY` | Fork and untrusted-change behavior, secret isolation, permissions, environment protection, artifact lineage, and promotion controls | CI/release owner | planned | Workflow, runner, permission, secret, environment, or promotion change |
| `EVID-M16-UPLOAD-MALWARE-REVALIDATION` | Revalidation of `QG-M03-IMPORT-MALWARE-SAFETY` and `EVID-M03-IMPORT-MALWARE-SAFETY` against the release candidate and current scanning path | Import-security owner | planned | Parser, scanner, archive handling, import path, signature, or policy change |
| `EVID-M16-RISK-ACCEPTANCE` | Independent review, residual-risk register, compensating controls, owner, expiry, disable path, and the two separate human decisions | Independent reviewer and responsible human | planned | Expiry, incident, material change, control failure, or wider activation scope |

The evidence IDs are fixed. A link, test log, scan, ticket, or report is attached
to its owning ID and cannot be relabelled to satisfy another row. A `not-run` or
`blocked` report is not an evidence state and must not enter the evidence index.

## Exact M16 assurance matrix

Every row is independently dispositioned. Grouped evidence may link several
rows, but cannot omit, collapse, assume, or mark one as covered by another. The
current result for every row is `blocked / not assessed`.

| Assurance row | Required planned proof and blocking behavior | Owning fixed evidence | Current result |
|---|---|---|---|
| Dependency security | Locked dependency review, vulnerability and licence disposition, update ownership, and fail-closed release rule | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| Secret security | Secret scan, runtime injection, audience/environment separation, rotation/revocation drill, and no-secret artifact/log proof | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| SAST | Applicable backend, frontend, voice, worker, infrastructure, and automation findings with reviewed severity dispositions | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| DAST | Authenticated and unauthenticated deployed-route coverage with tenant and state-changing negative paths | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| API security | Authentication, authorization, object/function access, schema, size, rate, idempotency, tenant, and error-leakage tests | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Container security | Base-image provenance, non-root/least privilege, package findings, image configuration, and runtime restrictions | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| IaC security | Network, identity, storage, database, backup, secret, encryption, logging, and public-exposure checks as applicable | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| SBOM | A release-bound software bill of materials for every shipped artifact and relevant service image | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| Dependency provenance | Reproducible lock/source records and verification of dependency origin and integrity | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| Artifact checksum | Release artifact and image checksums verified before promotion | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| Artifact signature | Approved artifact/image signature creation and verification where the release process requires it | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| Artifact attestation | Build/provenance attestations bound to source, workflow, dependencies, and immutable artifact identity | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | blocked / not assessed |
| CI trust boundary | Fork/PR permissions, protected environments, token scope, secret access, artifact handoff, and approval-boundary tests | `EVID-M16-CI-TRUST-BOUNDARY` | blocked / not assessed |
| CI cache poisoning | Cache key, restore scope, provenance, untrusted-write, dependency, and artifact contamination tests | `EVID-M16-CI-TRUST-BOUNDARY` | blocked / not assessed |
| Controlled-import malware revalidation | Revalidate `QG-M03-IMPORT-MALWARE-SAFETY`, quarantine, scanning, archive/path, formula-injection, tenant binding, audit, and safe deletion | `EVID-M16-UPLOAD-MALWARE-REVALIDATION` | blocked / not assessed |
| Webhook security | Raw-body verification before parsing, signatures, replay windows, idempotency, tenant/property/account binding, rotation, size, and redaction | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| SSRF security | Scheme/host allowlists, redirect and DNS revalidation, URL credential rejection, private/loopback/link-local/reserved/metadata blocking, and DNS-rebinding tests | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Replay abuse | Webhook, command, message, payment, transfer, and workflow replay/deduplication tests across scoped idempotency boundaries | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Prompt leakage | Direct/indirect prompt injection, hidden-prompt/tool-schema extraction, tenant-bound context, data minimization, and output redaction tests | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Quota abuse | Per-property/provider/route caps, concurrency/rate abuse, alerts, cost attribution, active-call protection, and shutoff tests | `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Insider abuse | Privileged admin/support access, dual review, reason/expiry, exports, flags, evidence changes, secrets, and audit tests | `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE` | blocked / not assessed |
| Supply-chain abuse | Compromised dependency, build runner, artifact, image, provider SDK, workflow/node, and update-channel scenarios | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-CI-TRUST-BOUNDARY` | blocked / not assessed |
| n8n tampering | Workflow/version drift, forged events, unsafe nodes/expressions, credential access, disabled-state bypass, retries, and no-authority tests | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Telemetry compromise | Log/trace/metric spoofing, sensitive-data leakage, alert suppression, integrity, access, retention, and degraded-observability tests | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-DAST-API-SECURITY` | blocked / not assessed |
| Backup compromise | Unauthorized access, deletion, ransomware/corruption, secret exposure, immutable/offline controls as applicable, and restoration from trusted recovery points | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-RISK-ACCEPTANCE` | blocked / not assessed |
| Residual-risk acceptance | Time-bounded, evidence-linked risks, owners, compensating controls, expiry/revalidation, blocked scope, and disable consequence | `EVID-M16-RISK-ACCEPTANCE` | blocked / not assessed |

## Independent review checklist

### Release and security

- [ ] The exact product commit, generated manifest, lockfiles, SBOM, provenance,
  artifact digest, signature, environment, and promotion boundary are recorded.
- [ ] Dependency/license review, secret scanning, SAST, DAST/API, container/IaC,
  tenant isolation, RBAC, MFA, support access, audit, webhook, SSRF, replay,
  prompt injection, tool authorization, redaction, and n8n boundary checks are
  executed and independently reviewed.
- [ ] Critical findings are closed or recorded as explicit residual risks with
  owner, compensating control, expiry, disable path, and approver.
- [ ] Upload/import malware handling is revalidated under both the M03 and M16
  fixed evidence contracts.

### Reliability and operations

- [ ] Integrated load uses at least 20 concurrent synthetic conversations and a
  frozen traffic mix, provider mode, data class, spend cap, timing boundary, and
  safety assertion set.
- [ ] Backup restore, transactional RPO of 15 minutes or better, service/regional
  RTO of 4 hours or better, migration rollback, queue recovery, manual hotel
  operation, provider timeout/fallback, alert routing, and incident escalation
  are exercised and reviewed.
- [ ] Availability objectives remain internal engineering objectives: 99.9%
  monthly for the core transactional API and 99.5% monthly for both the hotel
  dashboard and voice answering path including accepted fallback.
- [ ] Cost, quota, usage, capacity, and provider-failure alarms have named owners
  and fail-closed activation behavior.

### Product, voice, privacy, and accessibility

- [ ] Booking, inventory, payment, refund, tenant, audit, critical-field,
  recovery, transfer, language-profile, retention, recording, deletion, and
  human-handoff gates are traced to current evidence.
- [ ] Critical web and staff flows have automated and manual accessibility
  results on the approved client/device matrix, including low-cost Android and
  constrained network conditions.
- [ ] Public wording, pricing, enabled languages, provider scopes, data
  processing, retention, recording, support, and pilot limits match current
  approvals without implied production claims.

## Residual-risk and exception record

Every proposed exception records the affected gate and evidence ID, exact risk,
scope, owner, independent reviewer, compensating controls, detection signal,
expiry, revalidation trigger, kill switch or disable path, rollback consequence,
and responsible-human disposition. Missing, expired, or rejected fields leave
the affected gate blocked. No exception may waive tenant isolation, verified
payment state, inventory truth, booking constraints, permissions, or audit.

## Separate human decisions

1. `HUM-M16-SECURITY-ACCEPTANCE` may be considered only after the independent
   reviewer has accepted the complete dossier and residual-risk record.
2. `HUM-M16-GO-LIVE` may be considered only after the security decision is
   current and accepted and the pilot-specific operational/commercial checks are
   current. It is a separate authorization, not a side effect of security review.

Either decision can expire or be withdrawn independently. A missing, expired,
or withdrawn decision disables new pilot intake and invokes the documented safe
rollback while preserving in-flight guest safety and authoritative records.
