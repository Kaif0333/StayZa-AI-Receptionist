# Security Test Plan

> **Authority:** Derived from the Master Bible 1.4 and M02-M22 contracts. Tests and evidence are incremental; this plan does not claim that a target environment, tool, scanner, or result exists.

## Test execution contract

For each new exposure, write the failing security test first and verify that it fails for the intended missing control. Freeze the target, source revision, data class, tenant/property, route/provider/model/workflow identities, configuration, test data, expected denial/failure, owner, reviewer, date, and cleanup plan. Use synthetic or approved data and never place secrets, real guest data, raw documents, recordings, provider exports, or suspected secret values in test output.

Results are `passed`, `failed`, `blocked`, `unavailable`, or `stale`. A missing/unfunded tool, target, reviewer, licence, or coverage is `blocked`/`unavailable`, never `passed`. Required failures block only the explicitly affected feature/slice/environment/release, but shared-boundary failures may require a wider pause. Preserve redacted evidence, clean up credentials/sessions/data/routes/artifacts, and retest after remediation.

## Incremental suites

| First milestone | Required adversarial and negative-path coverage | Gate/evidence and fail-closed result |
|---:|---|---|
| M02 | Lead schema rejects guest/hotel-operational data; consent/withdrawal; validation; spam/flood/duplicate/rate; storage/encryption/monitoring/cap outage; export/deletion/backup; preview secret and data boundary | `QG-M02-LEAD-CONTROL`, `EVID-M02-LEAD-SECURITY`; disable durable intake and use manual contact |
| M03 | Permission/RLS/object/queue/job/audit cross-tenant denial; upload signature/type/size; digest continuity; malware timeout/unavailable/current-definitions; macro/active content; unsafe links; device/reparse/link entries; absolute/drive/UNC/traversal/reserved/Unicode/case collision; nesting/file-count/uncompressed/CPU/memory/time exhaustion; formula injection; safe deletion | `QG-M03-IMPORT-MALWARE-SAFETY`, `EVID-M03-IMPORT-MALWARE-SAFETY`; imports remain disabled/quarantined |
| M04 | Cross-property identifiers and non-enumeration; stale/invalid configuration and authority; cache key/TTL/invalidation poisoning; money/date/timezone/version negatives | M04 availability/quote/tenant evidence; return unavailable/stale/staff review |
| M05 | Allocation concurrency/overlap; invalid transition; idempotency key/request mismatch; outbox atomicity/replay; inbox dedup; queue identity/scope; unsafe serialization; poison retries/DLQ; Redis/read-model/worker degradation | M05 booking/outbox/recovery evidence; stop automated transitions/workers and use audited manual path |
| M06 | Authentication/session/MFA hooks/recovery; secure cookie/CSRF; redirect; backend RBAC; admin/support masking; expired grants/sessions; cross-tenant SSE subscription/replay/revocation; browser logs/cache/analytics leakage | `QG-M06-PERMISSION-TENANCY`; revoke/disable route/action/SSE |
| M07 | Raw-body signature before parsing; malformed/oversized/compressed body; replay/idempotency; wrong event/reference/property/account/amount/currency; late payment/conflict/reconciliation; key rotation; SSRF scheme/host/redirect/DNS/rebinding/URL-credential/private/loopback/link-local/reserved/metadata; screenshot denial | `QG-M07-WEBHOOK-SAFETY`, `EVID-M07-WEBHOOK-SECURITY-SIMULATOR`; disable automated confirmation/intent path |
| M08 | Template-variable and link injection; consent/opt-out before retry; cross-tenant recipient/template/provider route; duplicate send/replay; timeout/retry exhaustion/DLQ; payload/log retention/deletion/redaction | M08 consent/delivery/privacy evidence; disable channel/template and use staff fallback |
| M09 | Direct/indirect prompt injection; hidden prompt/tool schema; other-guest/tenant leakage; model-supplied scope; schema manipulation/oversized content; repeated side effects; typed tool auth/audience/permission/idempotency; timeout/quota/latency/circuit/cost; unsafe retry; fallback | `QG-M09-PROMPT-TOOL-SAFETY`, `EVID-M09-PROMPT-TOOL-REGRESSION`; disable prompt/tool/model/route |
| M10 | Usage immutability/idempotency/attribution/tariff version; late/duplicate/correction; guest-payment/platform-billing separation; webhook and export authorization; cost/quota abuse and alert dedup; next-session enforcement; verify active calls are never cut | M10 usage/quota/billing evidence; disable derived enforcement/billing path, preserve raw truth |
| M11 | Secret injection/audience/environment separation; no-secret logs/artifacts/prompts; credential compromise; telemetry leakage/spoofing/suppression/integrity; backup access/corruption/deletion/ransomware/restore; migration rollback; private storage; non-authoritative Redis; process/voice isolation; cap/manual fallback | M11 recovery/capacity evidence; stop promotion/paid route and restore trusted state |
| M12 | Each real slice independently tests exact IDs, account/property binding, terms/expiry/cap/quota/circuit, credential rotation, webhook/SSRF where applicable, LLM prompt/tool privacy, shutdown/fallback; no acceptance inheritance | M12 slice evidence; disable affected slice only |
| M13 | Per-profile tenant/tool safety, prompt/leakage/quota/provider failure, consent/data minimization, transfer/fallback, stale route/dataset/reviewer/decision | M13 profile/transfer evidence; keep profile off |
| M14 | Insider and stale-session abuse; recent step-up; support reason/scope/expiry/revocation; export bounds/formula injection; cross-tenant filters/IDs; feature flag/evidence/provider/billing changes; separation of duties and immutable audit | `QG-M14-PERMISSION-TENANCY`, `EVID-M14-OPERATIONAL-ADMIN`; revoke/disable action |
| M15 | Licence/demand disabled state; signed event/schema/source/tenant/replay/idempotency; n8n tampering/version drift; unsafe node/expression/URL/DNS/redirect; credential access; retry/duplicate/poison/backlog; direct authoritative-table denial; backup/restore; disable/manual path | `QG-M15-HARDENING`, `EVID-M15-N8N-HARDENING`; keep n8n/workflow disabled |
| M16 | Complete assurance matrix below, integrated tenant/booking/payment/provider/security/load/restore/manual/pause drills, and two separate decision packages | All M16 evidence; M17 remains blocked |
| M17-M22 | Exact property/language/provider/inventory/cap enforcement; live-data/privacy/support/pause; per-property and shared-failure isolation; each topology/identity/cache/queue/DR/routing delta; stale evidence and expansion cap | Milestone-specific evidence; pause affected/shared scope and stop expansion |

## Controlled-import test corpus and assertions

The reviewed M03 plan freezes allowed types and size/resource thresholds; this plan invents no numeric thresholds. The corpus must include clean and malicious specimens for every reviewed type, misleading extension/MIME/content signatures, truncation/corruption, encrypted/password-protected or unsupported formats, and stale/unavailable scanner definitions.

Assert that one immutable digest is preserved across upload, private quarantine, scan, parse, validation, publication, derived artifacts, retry/DLQ, and deletion evidence. A digest mismatch is denial. Run parsing in an isolated non-root/no-egress worker and prove network attempts fail, filesystem access stays within private quarantine, and CPU/memory/time/nesting/file-count/total-uncompressed-size limits terminate safely.

Reject the whole object before extraction/publication for macros/active content, unsafe external/internal links, symlink/hard-link/device/reparse entries, absolute or drive/UNC paths, traversal or alternate separator variants, reserved names, trailing dot/space ambiguity, Unicode normalization or case-fold collisions, duplicate normalized paths, nested/archive bombs, and spreadsheet/CSV formula cells. Verify no untrusted bytes, formulas, filenames, secrets, or PII enter logs; deletion covers originals, derivatives, tokens, indexes, queues/retries/DLQs, and provider/storage references while retaining only redacted audit evidence.

M16 reruns the complete boundary against current definitions and produces `EVID-M16-UPLOAD-MALWARE-REVALIDATION`. Any missing or stale row keeps controlled imports disabled.

## M16 complete assurance test matrix

| Assurance row | Minimum test/proof | Evidence and blocking behavior |
|---|---|---|
| Dependency security | Verify lock integrity/origin, vulnerability/licence disposition, update owner | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; block release |
| Secret security | Current candidate plus baseline/history/deleted-file scan; injection/separation; revoke/rotation drill; no value output | Release/CI evidence; revoke first and block release |
| SAST | Applicable backend/frontend/voice/worker/infra/automation coverage and reviewed findings | Release evidence; block affected scope |
| DAST | Authenticated and unauthenticated deployed-route state/tenant negatives | `EVID-M16-DAST-API-SECURITY`; block activation |
| API security | Authn/authz/object/function/schema/size/rate/idempotency/tenant/error leakage | DAST/API evidence; block activation |
| Container security | Base provenance, non-root/least privilege, packages, configuration/runtime restrictions | Release evidence; block image |
| IaC security | Network/identity/storage/database/backup/secret/encryption/logging/public exposure | Release evidence; block environment |
| SBOM | Generate and verify SBOM bound to each exact shipped artifact/image | Release evidence; block promotion |
| Dependency provenance | Verify locked origin, integrity, source and reproducibility records | Release evidence; block promotion |
| Artifact checksum | Verify checksums/digests at build and promotion handoffs | Release evidence; block mismatch |
| Artifact signature | Create/verify approved artifact or image signature where required | Release evidence; block promotion |
| Artifact attestation | Verify provenance attestation binds source, workflow, inputs, and artifact | Release evidence; block promotion |
| CI trust boundary | Untrusted PR/fork/teammate permissions, token/secret/environment scope, artifact handoff/approval/rollback | `EVID-M16-CI-TRUST-BOUNDARY`; block promotion |
| CI cache poisoning | Key/restore/provenance/untrusted-write/dependency/artifact contamination | CI evidence; discard cache and block promotion |
| Controlled-import malware revalidation | Full M03 type/size/quarantine/scan/archive/path/formula/tenant/audit/deletion suite | Upload evidence; keep imports disabled |
| Webhook security | Raw-body signature, replay, binding, rotation, size, idempotency, redaction | DAST/API evidence; disable slice |
| SSRF security | Scheme/host, redirect/DNS revalidation/rebinding, URL credentials, private/reserved/metadata targets | DAST/API evidence; disable fetch path |
| Replay abuse | Command/webhook/message/payment/transfer/workflow replay across scope | DAST/API evidence; disable affected path |
| Prompt leakage | Direct/indirect injection, hidden prompt/schema, tenant context, minimization/redaction | DAST/API plus M09/M12 evidence; disable model/tool route |
| Quota abuse | Property/provider/route rate/concurrency/cost caps, alerts, active-call protection, shutoff | DAST/API evidence; stop new sessions/paid path |
| Insider abuse | Admin/support dual review, reason/expiry, exports, flags, evidence, secrets, audit | Risk/API evidence; revoke and block action |
| Supply-chain abuse | Compromised dependency, runner, artifact, image, SDK, workflow/node, update channel | Release evidence; quarantine/rebuild |
| n8n tampering | Workflow drift, forged events, unsafe node/expression, credential, disabled bypass, retry, non-authority | M15 plus release evidence; keep n8n disabled |
| Telemetry compromise | Spoofing, sensitive leakage, alert suppression, access/integrity/retention, degraded observability | Release/risk evidence; block or use safe manual mode |
| Backup compromise | Unauthorized access/deletion, corruption/ransomware, secret exposure, trusted-point restore | Release/restore evidence; isolate/restore trusted state |
| Residual-risk acceptance | Owner, evidence, compensating control, expiry/revalidation, blocked scope, disable consequence | `EVID-M16-RISK-ACCEPTANCE`; no implicit acceptance |

The `all` comparator produces `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`. The evidence package also includes at least 20 concurrent synthetic voice sessions, measured restore/RPO/RTO, audit-log integrity and clock assumptions, encryption/signing-key recovery without value exposure, migration/rollback, accessibility/client coverage, emergency pause, incident response, and staff manual operation. It prepares `HUM-M16-SECURITY-ACCEPTANCE` and `HUM-M16-GO-LIVE` as independent, still-human decisions.

## Finding and evidence rules

Each finding records an opaque ID, scope, severity rationale, exact source revision/target, data and tenant boundary, safe reproduction reference, owner, status, compensating controls, remediation or blocked state, reviewer, revalidation trigger, and rollback/disable action. Never copy secret values, full identity/payment data, unrestricted transcripts, raw malicious documents, or exploitable production details into ordinary evidence.

Critical/high findings block the affected release unless a responsible human records a time-bounded risk exception with owner, evidence, expiry, compensating controls, blocked scope, and rollback. No remediation-day target is invented here. Re-run the focused suite and relevant full matrix after change; a stale prior pass is not reusable evidence.
