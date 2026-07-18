# Secure Software Development Lifecycle

> **Authority:** Derived from the Master Bible 1.4, ADR-0012, and milestone contracts. This document defines required controls; it does not claim that a scanner, signing service, protected GitHub setting, staging environment, or production system exists.

## Incremental rule

Security is owned when an exposure begins and is revalidated at M16. Every applicable milestone supplies a threat-model delta, data/tenant boundary, negative tests, dependency/licence review, secret review, observability/redaction, rollback/disable path, and evidence record. “Not applicable” requires an evidence-linked rationale and reviewer; unavailable required coverage blocks the feature, provider slice, environment, or release.

## Design and planning

- Identify deterministic authority, actors, assets, data classes, tenant/property scope, service audiences, provider/account binding, trust boundaries, abuse cases, and safe failure before implementation.
- Define explicit permissions, recent step-up authentication for sensitive actions, PostgreSQL RLS and object-storage boundaries, support rules, separation of duties, audit events, retention/deletion, and cross-tenant denial tests.
- Identify rate/quota/cost limits, timeout/circuit behavior, manual fallback, pause/kill switches, rollback, recovery, and evidence ownership.
- Review third-party provenance, licence, maintenance, data use/training, retention, region, quota, support, payment method, exit, and revalidation conditions. Documentation alone never selects or activates a provider.
- For controlled imports, define the reviewed type/size policy, content signatures, immutable digest binding, quarantine, isolated non-root/no-egress processing, bounded resources, current scanner definitions, active-content/link/path/archive/formula rejection, safe deletion, and the `QG-M03-IMPORT-MALWARE-SAFETY` evidence plan.

## Test-first development

- Write a failing test for the intended missing control before remediation for booking, payments, tenancy, permissions, usage, voice tools, imports, exports, webhooks, and other safety-critical changes.
- Keep business rules in deterministic domain/application services; routes, React components, workers, provider adapters, voice models, and n8n call authorized contracts.
- Use typed input/output schemas, centralized validation and output encoding, idempotency, database constraints, bounded parsing, safe serialization, and explicit failure states.
- Use only synthetic or approved data for the stage. No production data or secrets enter Local, CI, Preview, fixtures, screenshots, prompts, artifacts, or the OneDrive-synced repository/worktrees.
- Pin lockfiles, runtimes, exact model/voice IDs, provider SDK/API versions, approved n8n nodes, container base images by digest, and third-party automation by immutable commit or digest where used.
- Never print a secret or suspected secret. Reviewed scanner allowlisting is exact and narrow (rule, path, and fingerprint); broad path/rule suppression is prohibited.

## Change review and pull-request trust

Every pull request, including a same-repository teammate branch, is untrusted. Review the complete diff and generated/migration effects, not only the author summary. Protected surfaces require the recorded owner/reviewer. The review must cover:

- threat/data/tenant/permission changes and cross-tenant denial;
- deterministic booking/payment/inventory authority and idempotency;
- migration, backward compatibility, rollback/disable, degraded/manual operation;
- dependency, action, model, base-image, provider, n8n-node, and licence changes;
- secrets, logging/tracing/browser leakage, privacy/retention, accessibility, cost/quota, and evidence updates;
- tests that demonstrate negative paths and fail for the intended reason.

Repository CODEOWNERS and templates express review intent; actual branch/ruleset enforcement and private vulnerability-reporting enablement require external GitHub evidence and must not be inferred from files.

## CI trust and checks

PR jobs use least-privilege tokens, no production secrets or production audiences, non-persisted checkout credentials where unnecessary, untrusted-fork/same-repository isolation, and per-ref concurrency. Do not execute untrusted PR code in a privileged `pull_request_target` context. Separate trusted and untrusted caches/artifacts; keys include immutable dependency/tool inputs, untrusted jobs cannot populate trusted promotion caches, and promotion verifies content identity/provenance.

Apply, where relevant to the exact change and deployed surface:

- formatting, lint, strict types, unit/integration/property/concurrency tests, migrations, and builds;
- current and history/baseline secret scanning with no value output;
- dependency vulnerability, licence, provenance, and maintenance review;
- SAST for backend, frontend, voice, worker, infrastructure, and automation code;
- file/import malware and parser/adversarial tests;
- DAST and API security for deployed routes, including authn/authz, object/function access, schema/size/rate/idempotency, tenant, error leakage, webhook, SSRF, replay, prompt/tool, and quota abuse;
- container and IaC checks for provenance, non-root/least privilege, network, identity, storage, database, backup, secrets, encryption, logging, and exposure;
- accessibility, low-cost Android, slow-network, load, restore, and manual-operation checks where applicable.

Missing required tooling or coverage is recorded `blocked`/`unavailable`; it is not treated as success.

## Build, artifact, and promotion integrity

- Build from reviewed immutable source and lockfiles using pinned actions/toolchains/base digests and a least-privilege build identity.
- Produce a release-bound SBOM and provenance/build attestation for every shipped artifact and relevant image.
- Record the source revision, workflow identity, dependency inputs, builder, artifact checksum/digest, and environment-independent identity.
- Create and verify the approved artifact signature or attestation before promotion; verify checksum/digest again at each handoff.
- Use protected environments and responsible-human approval only after repository and external enforcement evidence exists. Environment secrets are injected at runtime from the approved non-synced secret system and are never handed back to PR jobs.
- Run controlled forward/rollback migrations and smoke/security checks; promotion stops on mismatch, stale evidence, unsafe migration, failed rollback, or missing monitoring/manual fallback.

## Findings and risk decisions

Unresolved critical/high findings block release unless the responsible human explicitly accepts a time-bounded risk exception. The record names the owner, exact finding/evidence, affected scope, compensating controls, expiry/revalidation trigger, reviewer, rollback/disable consequence, and why immediate remediation is not available. This document invents no remediation-day target; a numeric SLA needs a separately approved source and machine gate.

Deleting an alert, file, branch, or commit does not remediate a credential disclosure. Suspected disclosure triggers revoke/disable and rotate first through approved authority, then evidence-preserving investigation and history/artifact cleanup.

## M16 release assurance

The exact release candidate must pass `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` with required-evidence semantics and produce:

- `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` for dependency, secret, SAST, container, IaC, SBOM, provenance, checksum, signature/attestation, supply-chain, n8n, telemetry, backup, release, and verification;
- `EVID-M16-DAST-API-SECURITY` for DAST/API, tenant, webhook, SSRF, replay, prompt/tool leakage, and quota abuse;
- `EVID-M16-CI-TRUST-BOUNDARY` for permissions, environments, secret access, PR/fork trust, caches, artifacts, approval, and rollback;
- `EVID-M16-UPLOAD-MALWARE-REVALIDATION` for the complete M03 import boundary; and
- `EVID-M16-RISK-ACCEPTANCE` for matrix disposition and residual-risk decisions.

An independent reviewer prepares `HUM-M16-SECURITY-ACCEPTANCE`; the separate operational authority prepares `HUM-M16-GO-LIVE`. Neither record substitutes for the other, and neither is accepted by CI or this document.

## Operations and revalidation

Patch and dependency work follows the same review and evidence rules. Revalidate after material source, dependency, action, model/voice, provider terms, credential, data class, tenant boundary, topology, runtime, scanner definition, workflow, or policy change and at the milestone gates that consume the evidence. Drill access review, credential compromise, rotation/rollback, incident response, backup restore, audit integrity, manual operation, and emergency pause before applicable M16 acceptance. Preserve redacted evidence and close prevention actions without weakening immutable booking/payment/audit truth.
