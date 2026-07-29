# Privacy and Retention

**Current approved Master Bible SHA-256:** `b033843510613220548514af8504cb3ba3f7200e315460519402014085fdfc1d`

> **Authority:** Derived from the StayZa Master Product & Development Bible 1.4 and ADR-0012. The Master Bible wins on conflict.
> **Policy preservation:** This document does not change approved recording, retention, identity, Aadhaar, consent, or legal-review policy and introduces no retention-day value. Any such change requires the separately approved authority described in the Master Bible.

## Privacy principles

- Collect the minimum data needed for a declared purpose and environment.
- Bind every tenant-owned record, object, event, export, deletion request, and provider disclosure to organization/property scope.
- Use synthetic or specifically approved evaluation data until the paid supervised pilot is separately authorized.
- Encrypt data in transit and at rest; apply envelope encryption to restricted fields where appropriate; keep private files off public asset domains.
- Separate recording, transcript, document, payment, provider-credential, export, and support permissions.
- Redact or tokenize full identity numbers, payment credentials, OTPs, secrets, sensitive free text, broad-analytics phone numbers, restricted document content, and unnecessary PII before LLM/provider use.
- Missing consent, purpose, scope, permission, retention configuration, deletion evidence, or safe fallback fails closed.

## Environment and data boundary

| Stage | Permitted data | Prohibited data and behavior |
|---|---|---|
| Local | Synthetic fixtures and deterministic simulators | Production secrets, real guest or hotel-operational data, provider exports, recordings, or copied production payloads |
| CI | Ephemeral synthetic services and bounded/redacted evidence | Production credentials, real recipients, guest/hotel-operational data, or secret-bearing artifacts |
| Preview | Synthetic data only, promptly destroyed after review | Production secrets, guest data, hotel-operational data, or production-provider traffic |
| Pre-revenue public | Separately scoped, consented business-contact leads only | Guest data, room inventory/rates/policies, hotel-operational data, identity documents, provider credentials, or live guest traffic |
| Customer-funded staging | Approved test data only after Stage D gates | Real guest or hotel-operational data and live guest traffic |
| Paid supervised pilot | Only the approved property, language, provider, inventory, recording, retention, support, and live-data scope after M16 and both human decisions | Any unapproved tenant/property/profile/provider/purpose or data reuse |
| Revenue scale | Data within the latest accepted property cap and revalidated policy/evidence | Expansion or cross-property aggregation beyond accepted scope |

The OneDrive-synced repository and all worktrees are source-only. Real guest data, production secrets, provider exports, recordings, screenshots, ignored `.env` files, and runtime/test artifacts containing sensitive data must not be stored there. Future live secrets enter only an authorized runtime or protected CI environment from an approved non-synced secret system.

## Pre-revenue business leads

Business leads are a distinct confidential class, not guest fixtures and not authenticated hotel data. Intake may retain only reviewed business-contact fields with recorded purpose and consent. It requires server-side validation, spam/abuse and duplicate controls, encryption, least privilege, redacted telemetry, retention/deletion execution, authorized export/backup, monitoring, a hard spend cap, and a documented internal/manual fallback.

The form and storage layer must reject guest details, stay/booking data, room inventory/rates/policies, identity documents, payment data, provider credentials, and unrestricted free text that would turn the intake into an operational system. If compliant durable storage or deletion cannot operate inside the approved cap, disable intake and use the manual contact path; M02 remains unaccepted.

## Data lifecycle by category

Retention is configured within the approved minimum/maximum policy only after its source, purpose, owner, legal basis/consent, access, deletion mechanism, backup behavior, and evidence are reviewed. “Keep forever” and an unset value are not defaults.

| Category | Collection and use boundary | Access and disclosure | Retention and deletion behavior |
|---|---|---|---|
| Business leads | Consented business-contact purpose in separately scoped M02 intake | Least-privilege product/commercial staff; never guest/provider fixtures | Execute configured deletion/export/backup behavior; disable intake if it cannot be evidenced |
| Property configuration, inventory, rates, tax, policy | Authorized hotel setup and deterministic operations | Authorized property roles and bounded support only | Version/audit requirements survive ordinary configuration changes; delete/retain only under approved tenant/legal policy |
| Import files and derivatives | Reviewed M03 type/size policy; private quarantine and immutable digest | Scanner/parser job and explicitly authorized reviewer only | Delete quarantine, derivatives, retry/DLQ references, and links through the safe-deletion contract; retain redacted execution evidence |
| Guest/contact/booking data | Approved booking, stay, messaging, support, and legal purpose | Property-scoped authorized roles; minimized provider disclosures | Remove/anonymize from active systems when approved; preserve legally required financial/audit facts in minimized form |
| Identity documents and Aadhaar-related fields | Not required for ordinary availability; property-controlled timing only after approved flow | Separate restricted permission, masking, audited short-lived access | Raw identity data uses the shortest approved period; deletion follows approved policy and legal hold |
| Payment and invoice records | Deterministic payment/billing and reconciliation purpose | Separate guest-payment/platform-billing roles and provider contexts | Never delete or rewrite immutable financial/audit truth as a shortcut; minimize or anonymize other fields where approved |
| Message content and provider payloads | Purpose- and consent-bound communication | Intended property/recipient/channel operators only | Apply channel/content/metadata retention and provider deletion; opt-out stops applicable retry |
| Audio, transcript, prompt, and tool traces | Synthetic/approved evaluation or separately approved live-call purpose | Recording and transcript permissions remain separate; provider sharing minimized | No recording, transcript only, or recording with required announcement/consent according to property policy; raw audio disabled or short-retained by default within approved bounds |
| Usage, cost, telemetry, and analytics | Operations, reconciliation, abuse, reliability, and evidence | Minimized tenant views and authorized cohort aggregates | Prefer metadata over content; remove direct identifiers where not necessary; preserve required immutable/audit records |
| Credentials, keys, and security findings | Authorized security/runtime purpose only | Narrow administrators and automated audiences | Never export as tenant data or evidence content; revoke/rotate/delete via the credential lifecycle |
| Backups | Recovery of approved source systems | Restricted restore roles with separation of duties | Active deletion is recorded immediately; backup copies age out through approved encrypted backup-expiry policy rather than unsafe selective rewriting |

## Recording, transcripts, identity, and Aadhaar

Property configuration may allow no recording, transcript only, recording with the required announcement/consent, or recording retained for an approved period. The setting is property-specific. A failed announcement/consent step follows the approved safe behavior. Recording and transcript permissions are separate; access is audited; signed access URLs are short-lived. This document does not authorize production recording.

Book first and show accepted ID at check-in by default. Do not require Aadhaar upload for an ordinary availability enquiry and do not assume one identity document is universally mandatory. Until a dedicated compliance-reviewed flow is activated, describe the capability only as document upload or detail extraction; never claim official UIDAI authentication. Mask Aadhaar numbers, restrict and audit access, prefer physical reception verification, and delete according to approved retention. Advanced verification, long recording retention, or public compliance claims require current India-focused legal/privacy review and approved product/contract/copy changes.

## Consent, correction, export, and deletion

- Record consent/notice version, purpose, channel, actor, timestamp, withdrawal, and opt-out history where applicable.
- Withdrawal stops future purpose-dependent processing and retry; it does not silently rewrite legally required payment/audit history.
- Correction changes authorized mutable data through versioned/audited commands; it never overwrites immutable provider, booking, payment, usage, or security evidence.
- Export and deletion follow `DATA_EXPORT_AND_DELETION_RUNBOOK.md`, require explicit authorization and recent step-up authentication for the sensitive action, and are tenant/property scoped.
- A legal/financial/incident hold records the authority, exact scope, owner, review condition, and audit; it retains only what the hold requires and does not become an indefinite default.
- Completion requires evidence across primary records, object storage, indexes/read models, caches, queues/retries/DLQs, provider copies where contractually controllable, links/tokens, and the backup-expiry boundary.

## Provider and AI disclosure

Before transmitting data to any provider, record the exact slice, purpose, fields, tenant/property, region, retention/training terms, subprocessor/contract status, model/route ID where relevant, cost/quota boundary, and deletion/exit mechanism. Send only the minimum fields. No provider acceptance, free-tier availability, or successful request establishes privacy eligibility. Expired or changed terms disable the slice pending revalidation.

Prompts and tools receive tenant-bound, purpose-limited context with secrets and unnecessary PII excluded. Output is minimized and redacted. Other guests, tenants, hidden prompts, tool schemas, internal notes, and unrestricted transcripts are never disclosed in response to model instructions.

## Evidence and accountability

Each applicable milestone owns its privacy evidence when exposure begins: M02 lead consent/minimization/export/deletion, M03 import quarantine/deletion, M06 browser/admin masking, M07 payment raw-event handling, M08 messaging consent/retention, M09 voice evaluation privacy, M10 secure billing exports, M11 secret/backup/telemetry boundaries, M12 provider terms, M14 admin/support/export controls, M15 n8n data minimization, and M16 complete revalidation.

Evidence records contain the owner, scope, policy/version, result, reviewer, status (`planned`, `verified`, or `stale`), expiry/revalidation trigger, redacted references, and disable consequence. Evidence must not contain deleted content, secret values, full identifiers, raw documents, unrestricted transcripts, or exploit payloads. Missing or stale blocking evidence prevents activation.
