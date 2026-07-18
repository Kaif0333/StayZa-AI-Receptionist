# Data Classification

> **Authority:** Derived from the Master Bible 1.4. Classification does not authorize collection, recording, identity processing, retention, provider disclosure, export, or production use. Apply the strictest class present to a mixed object and classify at field/payload level where practical.

## Classes

| Class | Definition and examples | Default handling |
|---|---|---|
| Public | Approved marketing copy/assets, published help/legal pages, explicitly approved public pricing hypotheses | Integrity review, approved publication, normal public caching; no private identifiers or unsupported claims |
| Internal | Repository documentation/code, synthetic fixtures without secrets, non-sensitive operational procedures, public-source architecture metadata | Authenticated workforce/repository access as applicable; no real guest data or production secrets |
| Confidential | Consented business leads; hotel rates/policies/configuration; staff business contacts; inventory metadata; call/message/usage metadata; subscription/cost/provider-health data; sanitized security/operations evidence | Tenant/purpose scope, least privilege, encryption, redacted telemetry, approved retention/export, audit for sensitive actions |
| Sensitive | Guest names/contact, booking/stay history, message content, transcripts, call/tool traces, staff authentication/security data, detailed invoices/payment references, support/incident content | Field minimization/masking, encryption/envelope encryption where appropriate, narrow permission, audited export/access, provider minimization, no browser/log/analytics leakage |
| Restricted | Identity documents/full Aadhaar or other document numbers, raw recordings where enabled, payment/provider credentials, secrets/OTPs, encryption/signing keys, protected raw payment/webhook data, high-impact security findings/exploit material, unrestricted backups/exports | Separate explicit permission and recent step-up, private storage, short-lived access, strong encryption/key separation, separation of duties, immutable audit, never ordinary logs/prompts/repository/evidence, fail closed |

Business leads remain distinct from guest data. They are Confidential and may contain only consented business-contact fields in the separately scoped pre-revenue intake. They must never be reused as synthetic hotel or guest fixtures.

## Environment placement

- Local/CI/Preview: synthetic Public/Internal data only, plus deliberately synthetic Confidential-shaped fixtures that cannot identify a real person/property and contain no secret. No production secrets, guest/hotel-operational data, provider exports, recordings, or copied payloads.
- Pre-revenue public: Public content plus separately scoped Confidential business-contact leads only. No guest, inventory/rate/policy, identity, payment, provider-credential, or hotel-operational data.
- Customer-funded staging: approved test data only, even with production-like controls. It is not permission for live guest or hotel-operational data.
- Paid supervised pilot and Revenue scale: only data classes, purposes, properties, providers, recording/retention settings, and support scope accepted by current gates and both M16 human decisions.
- OneDrive-synced repository/worktrees: source only. No real Confidential/Sensitive/Restricted payloads, ignored `.env`, production secrets, provider exports, recordings, sensitive screenshots, or runtime artifacts.

## Surface classification and authority map

The tenancy/control details for every row are authoritative in `MULTI_TENANCY_AND_RBAC.md`; this table assigns the minimum class and identifies the first exposure.

| Surface / record | First milestone | Minimum class | Scope and handling note |
|---|---:|---|---|
| Public marketing/help/legal/assets | M02 | Public | Publication approval and integrity; public surface cannot expose authenticated operations |
| Business lead and consent/opt-out | M02 | Confidential; Sensitive if an unexpected personal free-text field is accepted | Separate lead tenant/purpose; reject guest/hotel-operational fields; restricted staff access, deletion/export evidence |
| Organization/property/membership/permission/support grant/session/MFA | M01/M03 | Confidential to Restricted | Organization/property and identity scope; support reason/expiry; auth secrets are Restricted |
| Property, room, rate, tax, policy, knowledge, inventory authority | M03/M04 | Confidential | Property scoped; versions/audit; no cross-property IDs or cache leakage |
| Import original, archive entry, derived file, scanner result | M03 | Treat original/derived content as Restricted until classified; result Confidential/Sensitive | Private quarantine, immutable digest, isolated scan/parse, no content in logs; safe deletion |
| Cache/Redis/read model | M04 onward | Same as source, minimized | Tenant-safe key, bounded TTL/version; non-authoritative; never use Restricted plaintext as a convenience cache |
| Quote, hold, reservation, allocation, guest/contact, audit | M04/M05 | Confidential to Sensitive | Property/guest purpose; PostgreSQL authority/RLS; immutable transition/audit truth |
| Queue, task, outbox, inbox, retry, DLQ | M05 onward | Same as payload, minimized | Tenant/purpose/audience/idempotency bound; redact error/DLQ; no unrestricted content |
| Browser/admin/SSE/client state | M06 | Same as selected response, minimized | Permission masking; no Sensitive/Restricted browser logs/analytics/cache; tenant-scoped revocation |
| Payment intent/transaction/webhook/invoice/refund/reconciliation | M07 | Sensitive; credentials and protected raw event Restricted | Separate property-payment context, immutable provider event/reference, verified-event authority |
| Message/template/recipient/consent/delivery/provider payload | M08 | Confidential to Sensitive | Tenant/recipient/purpose/consent scope; content/redaction/retention; opt-out stops retries |
| Audio/recording/transcript/prompt/tool/result/evaluation review | M09/M13 | Sensitive; raw recording or hidden/system/security material Restricted | Recording policy unchanged; approved data only; model/provider minimization; separate permissions |
| Usage/cost/quota/plan/offer/platform billing/export | M10 | Confidential to Sensitive | Immutable tenant attribution; guest/platform billing separation; bounded authorized export |
| Runtime secrets, provider credentials/account/model/voice/route config | M11/M12 | Restricted | Approved non-synced secret system, audience/environment/account binding, rotation and audit |
| Feature flag, activation/pause, readiness/security evidence, risk decision | M14/M16 | Confidential; exploit/secret-bearing material Restricted | Recent step-up, separation of duties, immutable review/audit; UI is non-authoritative |
| Support access and incident case | M06/M14 | Confidential to Restricted | Time-bounded reason/scope, masking, step-up for grant/use as applicable, evidence custodian |
| n8n event/workflow/execution/credential reference | M15 | Confidential; credential material Restricted | Sanitized/minimized tenant event, isolated service, no plaintext secrets or authoritative data access |
| Logs/metrics/traces/alerts | Each milestone | Internal/Confidential; Sensitive only when strictly necessary | Redacted/minimized, access/integrity/clock controls; never secret/Restricted payload by default |
| Export archive | M02/M10/M14 | Highest class included, normally Restricted while staged | Recent step-up, tenant manifest, encryption, private temporary storage, short-lived delivery, expiry/revocation |
| Backup/restore copy | M11 | Highest class in source, Restricted access | Encrypted, separate restore permission, trusted-point/integrity/key recovery, approved expiry policy |

## Controls by class

| Control | Public | Internal | Confidential | Sensitive | Restricted |
|---|---|---|---|---|---|
| Authorization | Publication approval | Workforce/repository need | Explicit tenant/purpose permission | Narrow field/action permission | Separate named permission, recent step-up, separation of duties |
| Encryption | TLS/integrity as served | TLS; approved storage | Transit and at rest | Transit/at rest; envelope encryption where appropriate | Strong encryption, key version/custody separation, private storage |
| Display/logging | Approved published content | No secrets or real PII | Mask identifiers; redacted logs | Minimize/mask; no ordinary browser/analytics/error payload | Never ordinary logs/prompts/screenshots; opaque references only |
| Provider/AI sharing | Public-purpose only | Approved tool purpose | Reviewed minimum and terms | Strong minimization/redaction and exact purpose | Prohibited unless separately authorized and technically protected |
| Export | Public download | Authorized work product | Tenant permission and audit | Recent step-up, bounded/redacted/encrypted | Recent step-up, explicit approval/separation, private short-lived delivery |
| Retention/deletion | Publication/version policy | Approved business need | Configured purpose policy | Shortest approved necessary boundary | Strict approved boundary, legal/incident holds explicit, deletion evidence |
| Monitoring | Integrity/abuse | Access/change | Access/export/anomaly | Access/use/export/leakage | Every access/use/rotation/export/deletion with high-signal alerting |

## Classification workflow

1. Name the business purpose, source, data subjects, tenant/property, first milestone/environment, exact fields/payloads, recipients/providers, and authoritative system.
2. Assign the highest applicable class and record whether a less-sensitive derivative can replace the source.
3. Define permission, recent step-up, RLS/storage/cache/queue/support/separation/audit, provider terms, retention/deletion/backup, incident, and fail-closed behavior.
4. Add cross-tenant denial, redaction, export, deletion, and misuse tests before implementation.
5. Reclassify when fields, free text, files, prompts, provider routes, joins/aggregates, export scope, or threat/evidence changes. Missing classification blocks collection or activation.

Aggregates are not automatically safe: small cohorts, identifiers, timestamps, provider references, or joined dimensions may expose a tenant/person. Review re-identification and authorization before treating a derivative as Internal or Public.
