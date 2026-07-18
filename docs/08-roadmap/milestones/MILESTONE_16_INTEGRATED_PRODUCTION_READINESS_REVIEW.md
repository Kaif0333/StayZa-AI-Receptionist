# Milestone 16: Integrated production-readiness review

> **Authority:** Planned scope and acceptance contract derived from the StayZa Master Product & Development Bible.

| Field | Value |
|---|---|
| Stable ID | M16 |
| Stage | E |
| Status | `planned` |
| Type | `integrated_production_assurance` |
| Critical path | `true` |
| Environment | `production_like_assurance` |
| Provider mode | `funded_staging` |
| Spend class | `customer_funded` |
| Funding gate | `COM-D-FUNDS` |
| Owner | Production-readiness and security owner |
| Reviewers | Project owner; independent security reviewer; reliability reviewer; legal/privacy reviewer; accessibility reviewer; hotel-operations reviewer |

## Objective

Run an independent, fail-closed production-readiness review that enumerates and
evidences the complete release, supply-chain, security, recovery, load,
accessibility, legal, and manual-operation boundary before the two distinct
human decisions required for any paid supervised pilot.

## Required dependencies

- `M11` — customer-funded staging, deployment, recovery, observability, and cost controls are explicitly accepted.
- `M12` — every provider slice needed by the intended route is independently accepted and current.
- `M13` — the intended pilot language/profile and transfer gate are explicitly accepted and current.
- `M14` — insights, billing UI, and operational administration are explicitly accepted.
- `M15` — the minimal safe n8n boundary is explicitly accepted; when no workflow is justified, M15 acceptance must record a verified disabled/no-workflow disposition. An unaccepted M15 does not satisfy this dependency.

## Optional dependencies

- None.

Optional product breadth, scanners, or providers cannot replace any required assurance coverage.

## External and human gates

- None.

## Environment, provider, and spend boundary

Assurance runs in the customer-funded production-like boundary with controlled
test data and accepted slices. It does not itself authorize live guest traffic.
Where a required scanner, tool, licence, environment, reviewer, or coverage is
unfunded, unavailable, not deployed, expired, or stale, record that state and
block the applicable activation; absence is never a pass. Hard caps, expiry,
quota alerts, and provider/property/language/global disable paths remain active.

## Scope

The assurance matrix must enumerate and disposition every row below. A grouped
report may link evidence, but it may not omit, collapse away, or assume a row.

| Assurance row | Required planned proof and blocking behavior |
|---|---|
| Dependency security | Locked dependency review, vulnerability and licence disposition, update ownership, and fail-closed release rule. |
| Secret security | Secret scan, runtime injection, audience/environment separation, rotation/revocation drill, and no-secret artifact/log proof. |
| SAST | Applicable backend, frontend, voice, worker, infrastructure, and automation findings with reviewed severity dispositions. |
| DAST | Authenticated and unauthenticated deployed-route coverage with tenant and state-changing negative paths. |
| API security | Authentication, authorization, object/function access, schema, size, rate, idempotency, tenant, and error-leakage tests. |
| Container security | Base-image provenance, non-root/least privilege, package findings, image configuration, and runtime restrictions. |
| IaC security | Network, identity, storage, database, backup, secret, encryption, logging, and public-exposure checks as applicable. |
| SBOM | A release-bound software bill of materials for every shipped artifact and relevant service image. |
| Dependency provenance | Reproducible lock/source records and verification of dependency origin and integrity. |
| Artifact checksum | Release artifact and image checksums verified before promotion. |
| Artifact signature | Approved artifact/image signature creation and verification where the release process requires it. |
| Artifact attestation | Build/provenance attestations bound to source, workflow, dependencies, and immutable artifact identity. |
| CI trust boundary | Fork/PR permissions, protected environments, token scope, secret access, artifact handoff, and approval-boundary tests. |
| CI cache poisoning | Cache key, restore scope, provenance, untrusted-write, dependency, and artifact contamination tests. |
| Controlled-import malware revalidation | Revalidate `QG-M03-IMPORT-MALWARE-SAFETY`, quarantine, scanning, archive/path, formula-injection, tenant binding, audit, and safe deletion. |
| Webhook security | Raw-body verification before parsing, signatures, replay windows, idempotency, tenant/property/account binding, rotation, size, and redaction. |
| SSRF security | Scheme/host allowlists, redirect and DNS revalidation, URL credential rejection, private/loopback/link-local/reserved/metadata blocking, and DNS-rebinding tests. |
| Replay abuse | Webhook, command, message, payment, transfer, and workflow replay/deduplication tests across scoped idempotency boundaries. |
| Prompt leakage | Direct/indirect prompt injection, hidden-prompt/tool-schema extraction, tenant-bound context, data minimization, and output redaction tests. |
| Quota abuse | Per-property/provider/route caps, concurrency/rate abuse, alerts, cost attribution, active-call protection, and shutoff tests. |
| Insider abuse | Privileged admin/support access, dual review, reason/expiry, exports, flags, evidence changes, secrets, and audit tests. |
| Supply-chain abuse | Compromised dependency, build runner, artifact, image, provider SDK, workflow/node, and update-channel scenarios. |
| n8n tampering | Workflow/version drift, forged events, unsafe nodes/expressions, credential access, disabled-state bypass, retries, and no-authority tests. |
| Telemetry compromise | Log/trace/metric spoofing, sensitive-data leakage, alert suppression, integrity, access, retention, and degraded-observability tests. |
| Backup compromise | Unauthorized access, deletion, ransomware/corruption, secret exposure, immutable/offline controls as applicable, and restoration from trusted recovery points. |
| Residual-risk acceptance | Time-bounded, evidence-linked risks, owners, compensating controls, expiry/revalidation, blocked scope, and disable consequence. |

The integrated operational matrix must additionally:

- Rehearse forward and rollback migrations against the release candidate without losing tenant, booking, payment, usage, audit, or outbox truth.
- Measure backup restore, RPO, and RTO against the approved targets and record actual results, data-loss boundary, responsible owner, and remediation.
- Pass at least 20 concurrent synthetic voice sessions through the declared route/load harness with booking/payment authority, latency, transfer, quota, failure, and recovery evidence.
- Revalidate tenant isolation, RBAC/RLS, service identity/audiences, support access, audit, idempotency, concurrency, booking overlap, payment verification, and provider-account/property binding.
- Complete WCAG 2.2 AA target, keyboard, screen-reader, 200% zoom, reduced-motion, touch-target, long-label, color-independent status, low-cost Android, and slow-network checks.
- Review current legal, privacy, recording, retention, identity/Aadhaar, provider, payment, GST/invoicing, contract, public-claim, support-hour, cancellation, and refund boundaries without changing policy here.
- Drill property, language, provider, transfer, n8n, payment, and global rollback/emergency pause paths.
- Drill staff manual operation for calls, callbacks, WhatsApp, inventory reconciliation, booking approval, payment pending/reconciliation, room state, support, and customer communication.
- Drill detection, triage, escalation, containment, key rotation, provider outage, restore, customer communication, evidence preservation, and post-incident review.
- Freeze every required M17 pilot threshold and scope before asking for either human decision.
- Prepare `HUM-M16-SECURITY-ACCEPTANCE` as a distinct record naming the security owner, independent approver role, exact evidence IDs, accepted residual risks, compensating controls, expiry/revalidation trigger, blocked Milestone 17 scope, and rollback/disable consequence.
- Prepare `HUM-M16-GO-LIVE` separately with its operational owner, responsible approver role, exact readiness evidence, approved property/language/provider/inventory scope, expiry/revalidation trigger, blocked Milestone 17 scope, and rollback/disable consequence.
- Keep both decisions unaccepted until their responsible humans review them; neither decision may substitute for, imply, or approve the other.

## Explicit non-goals

- Authorizing production deployment, live guest traffic, Milestone 17, or either responsible-human decision through this contract or an automated test result.
- Recording missing, unfunded, unlicensed, undeployed, expired, or stale coverage as passed, not applicable without review, or accepted risk without the required record.
- Selecting/replacing a provider, enabling a language, changing public pricing, changing retention/recording/identity policy, or rotating production secrets outside an approved drill.
- Duplicating this assurance review inside every later hotel-cap milestone.
- Allowing a security acceptance to stand in for go-live acceptance or vice versa.

## Security, privacy, and tenant impact

- Run the independent threat/abuse and assurance matrix against the exact release candidate, identities, topology, routes, provider slices, flags, policies, and data classes proposed for M17.
- Preserve evidence integrity, provenance, checksum, access, redaction, reviewer independence, expiry, and immutable decision/audit history.
- Fail closed on unresolved critical booking/payment/tenant/security findings, missing required evidence, stale decisions, unsafe data handling, or unavailable rollback/manual operation.
- Restrict testing data and privileged tooling, protect findings and exploit details, and clean up test credentials, sessions, data, routes, and artifacts safely.
- Keep deterministic backend and PostgreSQL controls authoritative throughout every failure and adversarial scenario.

## Required work method

- Create the exact M16 assurance plan after freezing the release candidate, pilot scope, evidence owners, tools, coverage, target sources, reviewers, dates, and safe testing boundaries.
- Write failing security/reliability/operational tests first for newly exposed behavior and verify each test fails for the intended missing control before remediation.
- Run the complete matrix; record passed, failed, blocked, unavailable, and stale states honestly with evidence references and no unsupported completion claim.
- Re-run focused and relevant full suites, migrations, builds, lint, strict types, dependency/secret/SAST/DAST/API/container/IaC checks, SBOM/provenance verification, load, restore, accessibility, and repository validation on the final candidate.

## Quantitative exit gates

- `QG-INHERITED-API-AVAILABILITY` — at least 99.9% monthly core transactional API availability as an internal engineering objective over the complete approved observation window with frozen exclusions.
- `QG-INHERITED-DASHBOARD-AVAILABILITY` — at least 99.5% monthly hotel dashboard availability as an internal engineering objective over the complete approved observation window with frozen exclusions.
- `QG-INHERITED-VOICE-ANSWERING-AVAILABILITY` — at least 99.5% monthly voice answering-path availability, including approved fallback, as an internal engineering objective over the complete approved observation window with frozen exclusions.
- `QG-INHERITED-BACKUP-RPO` — transactional-data RPO is 15 minutes or better across every frozen restore scenario and the approved recovery cadence.
- `QG-INHERITED-RESTORE-RTO` — service or regional-disaster RTO is 4 hours or better across every frozen restore/manual-operation scenario and the approved recovery cadence.
- `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` — comparator `all` with required-evidence semantics; every applicable dependency, secret, SAST, DAST, API, container, IaC, SBOM/provenance, artifact, CI, webhook, SSRF, replay, prompt, n8n, telemetry, backup, and residual-risk row passes or activation remains blocked.
- `QG-M16-INTEGRATED-LOAD` — at least 20 concurrent synthetic voice sessions pass the frozen safety, latency, transfer, quota, authority, observability, and recovery thresholds on the release candidate.
- `QG-M16-RESTORE-OPERATIONS` — migration rehearsal, measured restore/RPO/RTO, rollback, emergency pause, manual operation, support, and incident drills pass the approved targets.
- `QG-M16-ACCESSIBILITY-CLIENTS` — the approved accessibility, low-cost Android, 360-pixel, slow-network, loading, denied, degraded, and recovery matrix passes.
- `QG-M16-DECISION-SEPARATION` — complete evidence packages exist for two separate human reviews; M17 remains blocked until both later decisions are current and accepted.

## Required evidence

- `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` — planned: dependency, secret, SAST, container, IaC, SBOM, provenance, artifact checksum/signature/attestation, supply-chain, n8n, telemetry, backup, release, and verification evidence.
- `EVID-M16-DAST-API-SECURITY` — planned: DAST, API authn/authz, tenant, webhook, SSRF, replay, prompt/tool leakage, quota abuse, and deployed-route security evidence.
- `EVID-M16-CI-TRUST-BOUNDARY` — planned: workflow identity/permissions, protected environment, secret access, fork/PR, cache-poisoning, artifact handoff, approval, and rollback evidence.
- `EVID-M16-UPLOAD-MALWARE-REVALIDATION` — planned: M03 controlled-import type/size policy, quarantine, malware, archive/path, formula-injection, tenant binding, audit, deletion, unavailable-coverage, and disable evidence.
- `EVID-M16-RISK-ACCEPTANCE` — planned: complete matrix disposition, unavailable/unfunded blocks, independent review, residual risks, compensating controls, owners, expiry/revalidation, distinct security/go-live decision packages, and rollback consequences.

## Rollback and disable path

Block M17; disable the affected property, language, provider slice, workflow,
payment, transfer, upload, release, or global path; revoke/rotate compromised
credentials; return to the last accepted artifact/route or simulators and
staff manual operation; restore trusted data when required; preserve evidence
and booking/payment truth; and repeat the affected assurance before promotion.

## Ownership and acceptance

- Owner: Production-readiness and security owner.
- Reviewers: Project owner, independent security reviewer, reliability reviewer, legal/privacy reviewer, accessibility reviewer, and hotel-operations reviewer.
- Acceptance authority: Project owner / responsible human may accept M16 only after every required row and evidence item is current; M16 acceptance still does not accept either M17 entry decision.
- Next milestone boundary: M17 remains blocked until both `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` are separately current and accepted.
