# Requirements Traceability Matrix

> **Authority:** The Master Bible remains authoritative. This human-readable
> matrix mirrors `machine/requirements-traceability.json`; the JSON is
> structurally and referentially validated but cannot override the Bible, an
> accepted milestone contract, or an approved focused specification.

## State and identifier rules

No `REQ-001` through `REQ-021` identifier is renumbered, reused, or removed.
The requirement, area, and verification text is preserved from baseline commit
`52920e5`; only current milestone, gate, decision, evidence, implementation,
and evidence-state mappings are added. `implemented` describes repository
implementation, not milestone or human acceptance. Evidence states are
`verified`, `pending_human`, `planned`, `stale`, or `rejected`; `not-run` and
`blocked` are report-execution states only.

## Stable requirements

| Stable ID |
|---|
| REQ-001 |
| REQ-002 |
| REQ-003 |
| REQ-004 |
| REQ-005 |
| REQ-006 |
| REQ-007 |
| REQ-008 |
| REQ-009 |
| REQ-010 |
| REQ-011 |
| REQ-012 |
| REQ-013 |
| REQ-014 |
| REQ-015 |
| REQ-016 |
| REQ-017 |
| REQ-018 |
| REQ-019 |
| REQ-020 |
| REQ-021 |

The detailed mapping follows in the same stable order.

| ID | Requirement | Milestones | Quality gates | Human/provider decisions | Evidence | Area | Verification | Implementation | Evidence state |
|---|---|---|---|---|---|---|---|---|---|
| `REQ-001` | Tenant isolation | `M01`, `M16`, `M17` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M17-PILOT-BOUNDARY` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M01-SECURITY-MATRIX`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | services/backend | Security tenant tests | implemented | pending_human |
| `REQ-002` | Ten rooms create ten cards | `M03`, `M06` | `QG-M03-CONFIGURATION-INTEGRITY`; `QG-M06-PRIMARY-ROOM-VIEW` | `CR-0004` | `EVID-M03-PREP-SYNTHETIC-CONFIGURATION`; `EVID-M03-CONFIGURATION`; `EVID-M06-USABILITY-WORKSPACE` | onboarding/rooms | Bulk room integration + UI test | planned | planned |
| `REQ-003` | No overlapping allocations | `M05`, `M16`, `M17` | `QG-M05-ZERO-ALLOCATION-OVERLAP`; `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M17-INVENTORY-AUTHORITY` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M05-BOOKING-INTEGRITY`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | bookings/database | Concurrency/exclusion tests | planned | planned |
| `REQ-004` | Verified online payment only | `M07`, `M12`, `M16`, `M17` | `QG-M07-WEBHOOK-SAFETY`; `QG-M07-ZERO-UNVERIFIED-CONFIRMATION`; `QG-M12-WEBHOOK-REAL-SLICE`; `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M17-SUPERVISED-PROGRESSION` | `PROVIDER-D-ELIGIBILITY`; `PROVIDER-D-ELIGIBILITY:property-payment`; `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M07-WEBHOOK-SECURITY-SIMULATOR`; `EVID-M07-PAYMENT-BOOKING-INTEGRITY`; `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | payments | Webhook/signature/idempotency tests | planned | planned |
| `REQ-005` | Separate platform billing | `M10`, `M16`, `M17` | `QG-M10-BILLING-SEPARATION`; `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M17-PILOT-BOUNDARY` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M10-PLANS-PLATFORM-BILLING`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | billing/payments | Merchant-context tests | planned | planned |
| `REQ-006` | Three modes | `M02`, `M06`, `M16` | `QG-M02-ACCESSIBILITY`; `QG-M06-ACCESSIBILITY`; `QG-M16-ACCESSIBILITY-CLIENTS` | `HUM-M1-ACCESSIBILITY`; `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M02-BRAND-ACCESSIBILITY`; `EVID-M06-ACCESSIBILITY-THEMES`; `EVID-M16-RISK-ACCEPTANCE` | apps/packages/ui | Visual/accessibility tests | planned | planned |
| `REQ-007` | Typed voice tools | `M09`, `M12`, `M13` | `QG-M09-PROMPT-TOOL-SAFETY`; `QG-M12-LLM-ACTIVATION`; `QG-M13-PROFILE-QUALITY`; `QG-M13-TELEPHONE-ROUTE` | `PROVIDER-D-ELIGIBILITY`; `PROVIDER-D-ELIGIBILITY:exact-id-llm` | `EVID-M09-PROMPT-TOOL-REGRESSION`; `EVID-M12-LLM-PROVIDER-ACTIVATION`; `EVID-M13-TELEPHONE-PROFILES` | voice-agent/backend | Contract tests | planned | planned |
| `REQ-008` | Critical field confirmation | `M09`, `M13`, `M17` | `QG-M09-CRITICAL-FIELD-CORRECTNESS`; `QG-M13-PROFILE-QUALITY`; `QG-M17-SUPERVISED-PROGRESSION` | `HUM-M16-GO-LIVE` | `EVID-M09-EVALUATION-HARNESS`; `EVID-M13-TELEPHONE-PROFILES`; `EVID-M17-PAID-SUPERVISED-PILOT` | voice flows/evals | Audio conversation tests | planned | planned |
| `REQ-009` | Human fallback | `M09`, `M12`, `M13`, `M17` | `QG-M09-FALLBACK-INTEGRITY`; `QG-M12-SLICE-INDEPENDENCE`; `QG-M13-TRANSFER`; `QG-M17-PAUSE-RECOVERY` | `PROVIDER-D-ELIGIBILITY`; `PROVIDER-D-ELIGIBILITY:telephony-transfer`; `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M09-PROVIDER-FAILURE-SIMULATION`; `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`; `EVID-M13-HUMAN-TRANSFER`; `EVID-M17-PAID-SUPERVISED-PILOT` | telephony/handoffs | Transfer/fallback e2e | planned | planned |
| `REQ-010` | Minimal WhatsApp booking | `M08`, `M12`, `M17` | `QG-M08-DELIVERY-IDEMPOTENCY`; `QG-M08-CONSENT-OPTOUT`; `QG-M08-FALLBACK-RECOVERY`; `QG-M12-WEBHOOK-REAL-SLICE`; `QG-M17-PAUSE-RECOVERY` | `PROVIDER-D-ELIGIBILITY`; `PROVIDER-D-ELIGIBILITY:whatsapp`; `HUM-M16-GO-LIVE` | `EVID-M08-MESSAGING-CONTRACT`; `EVID-M08-CONSENT-DELIVERY`; `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`; `EVID-M17-PAID-SUPERVISED-PILOT` | messaging/guest web | Mobile e2e | planned | planned |
| `REQ-011` | n8n safety boundary | `M15`, `M16` | `QG-M15-NON-AUTHORITY`; `QG-M15-HARDENING`; `QG-M15-MANUAL-FALLBACK`; `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `LEGAL-M15-N8N-LICENSE`; `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M15-N8N-HARDENING`; `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-CI-TRUST-BOUNDARY`; `EVID-M16-RISK-ACCEPTANCE` | automation | No DB credential/write tests | planned | planned |
| `REQ-012` | Usage not cutting active calls | `M10`, `M17` | `QG-M10-USAGE-ALERTS`; `QG-M10-ACTIVE-CALL-PROTECTION`; `QG-M17-PILOT-BOUNDARY` | `HUM-M16-GO-LIVE` | `EVID-M10-QUOTA-ACTIVE-CALL`; `EVID-M17-PAID-SUPERVISED-PILOT` | billing/voice | Threshold integration test | planned | planned |
| `REQ-013` | 20 concurrent calls | `M16` | `QG-M16-INTEGRATED-LOAD`; `QG-INHERITED-VOICE-ANSWERING-AVAILABILITY` | `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-RISK-ACCEPTANCE` | voice/infra | Load test | planned | planned |
| `REQ-014` | Backup restore | `M11`, `M16` | `QG-M11-RECOVERY`; `QG-INHERITED-BACKUP-RPO`; `QG-INHERITED-RESTORE-RTO`; `QG-M16-RESTORE-OPERATIONS` | `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M11-DEPLOYMENT-RECOVERY`; `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-RISK-ACCEPTANCE` | infra/database | Restore evidence | planned | planned |
| `REQ-015` | Native voice approval | `M13`, `M16`, `M17` | `QG-M13-PROFILE-QUALITY`; `QG-M13-DISABLED-BY-DEFAULT`; `QG-INHERITED-VOICE-ANSWERING-AVAILABILITY`; `QG-M17-SUPERVISED-PROGRESSION` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M13-TELEPHONE-PROFILES`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | voice eval | Human benchmark report | planned | planned |
| `REQ-016` | Secure authentication and revocable sessions | `M01`, `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M01-TESTS`; `EVID-M01-SECURITY-MATRIX`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE` | services/backend/auth | Unit, Redis/PostgreSQL integration, replay, recovery, and expiry tests | implemented | pending_human |
| `REQ-017` | MFA and application/admin audience separation | `M01`, `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M01-TESTS`; `EVID-M01-DATA-MODEL`; `EVID-M01-SECURITY-MATRIX`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE` | services/backend/auth/mfa | Encrypted MFA, recovery-code, audience, and internal-session tests | implemented | pending_human |
| `REQ-018` | Permission-based tenant RBAC | `M01`, `M16`, `M17` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M17-PILOT-BOUNDARY` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M01-TESTS`; `EVID-M01-SECURITY-MATRIX`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | services/backend/tenancy | Permission catalog, property scope, escalation, and cross-tenant tests | implemented | pending_human |
| `REQ-019` | Time-bounded support access | `M01`, `M16`, `M17` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M17-PILOT-BOUNDARY` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `EVID-M01-TESTS`; `EVID-M01-SECURITY-MATRIX`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE`; `EVID-M17-PAID-SUPERVISED-PILOT` | services/backend/support | No/future/expired/revoked/wrong-scope and concurrent idempotency tests | implemented | pending_human |
| `REQ-020` | Append-only redacted audit evidence | `M01`, `M16`; revalidate every applicable milestone | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M01-TASK-10-TESTS`; `EVID-M01-TESTS`; `EVID-M01-DATA-MODEL`; `EVID-M01-SECURITY-MATRIX`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE` | services/backend/audit | Redaction, tenant visibility, direct SQL mutation, and migration tests | implemented | pending_human |
| `REQ-021` | Deterministic OpenAPI and typed cookie client | `M01`, `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | `EVID-M01-API-EXAMPLES`; `EVID-M01-TASK-10-TESTS`; `EVID-M01-TESTS`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-RISK-ACCEPTANCE` | docs/api and packages/api-client | Regeneration, schema/catalog drift, credentials, CSRF, ID, abort, and storage tests | implemented | pending_human |

## Roadmap decision, gate, and evidence coverage

The rows below mirror every M00-M22 decision, quantitative-gate, and evidence
link in `machine/roadmap.json`. M00 and M01 are implemented, accepted, and
verified. M02-M22 remain planned. The implemented `CR-0004` preparation
exception is active through 11 November 2026 or an earlier revalidation trigger;
it does not accept M02 or M03 or create an M04 dependency edge.

| Milestone | Decision IDs | Quality gate IDs | Evidence IDs | Implementation | Evidence state |
|---|---|---|---|---|---|
| `M00` | None | None | `EVID-M00-ACCEPTANCE`; `EVID-M00-TESTS` | implemented | verified |
| `M01` | `HUM-M1-ACCESSIBILITY` | None | `EVID-M01-ACCEPTANCE`; `EVID-M01-TASK-10-TESTS`; `EVID-M01-TESTS`; `EVID-M01-API-EXAMPLES`; `EVID-M01-DATA-MODEL`; `EVID-M01-ROLLBACK`; `EVID-M01-SECURITY-MATRIX` | implemented | verified |
| `M02` | `HUM-M1-ACCESSIBILITY`; `COM-M2-ICP`; `COM-M2-LOI` | `QG-M02-DISCOVERY-SAMPLE`; `QG-M02-LOI-SAMPLE`; `QG-M02-WEB-PERFORMANCE`; `QG-M02-ACCESSIBILITY`; `QG-M02-LEAD-CONTROL` | `EVID-M02-DISCOVERY`; `EVID-M02-LOI`; `EVID-M02-PUBLIC-EXPERIENCE`; `EVID-M02-LEAD-SECURITY`; `EVID-M02-BRAND-ACCESSIBILITY` | planned | planned |
| `M03` | `CR-0004` | `QG-M03-CONFIGURATION-INTEGRITY`; `QG-M03-IMPORT-MALWARE-SAFETY`; `QG-M03-CROSS-TENANT-DENIAL` | `EVID-M03-PREP-SYNTHETIC-CONFIGURATION`; `EVID-M03-CONFIGURATION`; `EVID-M03-IMPORT-MALWARE-SAFETY`; `EVID-M03-RECOVERY` | planned | planned |
| `M04` | None | `QG-M04-AVAILABILITY-TRUTH`; `QG-M04-QUOTE-TRUTH`; `QG-M04-TIMEZONE-TENANCY` | `EVID-M04-AVAILABILITY-QUOTATION`; `EVID-M04-INVENTORY-AUTHORITY`; `EVID-M04-TENANT-TIMEZONE` | planned | planned |
| `M05` | None | `QG-M05-ZERO-ALLOCATION-OVERLAP`; `QG-M05-IDEMPOTENT-STATE-TRANSITIONS`; `QG-M05-OUTBOX-RECOVERY`; `QG-M05-TENANT-DEGRADED-OPERATION` | `EVID-M05-BOOKING-INTEGRITY`; `EVID-M05-IDEMPOTENCY-OUTBOX`; `EVID-M05-TENANT-RECOVERY` | planned | planned |
| `M06` | None | `QG-M06-PRIMARY-ROOM-VIEW`; `QG-M06-ACCESSIBILITY`; `QG-M06-MOBILE-RECOVERY`; `QG-M06-PERMISSION-TENANCY` | `EVID-M06-USABILITY-WORKSPACE`; `EVID-M06-ACCESSIBILITY-THEMES`; `EVID-M06-MOBILE-DEGRADED`; `EVID-M06-PERMISSION-ADMIN` | planned | planned |
| `M07` | None | `QG-M07-WEBHOOK-SAFETY`; `QG-M07-ZERO-UNVERIFIED-CONFIRMATION`; `QG-M07-MOBILE-BOOKING-RECOVERY`; `QG-M07-TENANT-IDEMPOTENCY` | `EVID-M07-WEBHOOK-SECURITY-SIMULATOR`; `EVID-M07-PAYMENT-BOOKING-INTEGRITY`; `EVID-M07-MOBILE-BOOKING` | planned | planned |
| `M08` | None | `QG-M08-DELIVERY-IDEMPOTENCY`; `QG-M08-CONSENT-OPTOUT`; `QG-M08-FALLBACK-RECOVERY`; `QG-M08-TENANT-RETENTION` | `EVID-M08-MESSAGING-CONTRACT`; `EVID-M08-CONSENT-DELIVERY`; `EVID-M08-PRIVACY-TENANCY` | planned | planned |
| `M09` | None | `QG-M09-CRITICAL-FIELD-CORRECTNESS`; `QG-M09-ZERO-UNAUTHORIZED-TRUTH`; `QG-M09-SYNTHETIC-LATENCY`; `QG-M09-FALLBACK-INTEGRITY`; `QG-M09-PROMPT-TOOL-SAFETY` | `EVID-M09-PROMPT-TOOL-REGRESSION`; `EVID-M09-VOICE-RUNTIME`; `EVID-M09-EVALUATION-HARNESS`; `EVID-M09-PROVIDER-FAILURE-SIMULATION` | planned | planned |
| `M10` | None | `QG-M10-USAGE-IMMUTABILITY`; `QG-M10-USAGE-ALERTS`; `QG-M10-ACTIVE-CALL-PROTECTION`; `QG-M10-BILLING-SEPARATION`; `QG-M10-CONTRIBUTION-RECONCILIATION` | `EVID-M10-USAGE-COST`; `EVID-M10-QUOTA-ACTIVE-CALL`; `EVID-M10-PLANS-PLATFORM-BILLING`; `EVID-M10-CONTRIBUTION-RECONCILIATION` | planned | planned |
| `M11` | `COM-D-FUNDS`; `LEGAL-D-ACTIVATION` | `QG-M11-STAGE-D-ENTRY`; `QG-M11-RECOVERY`; `QG-M11-CAPACITY-COST`; `QG-M11-ZERO-LIVE-DATA` | `EVID-M11-STAGING-ENTRY`; `EVID-M11-DEPLOYMENT-RECOVERY`; `EVID-M11-CAPACITY-OBSERVABILITY` | planned | planned |
| `M12` | `PROVIDER-D-ELIGIBILITY`; `PROVIDER-D-ELIGIBILITY:telephony-transfer`; `PROVIDER-D-ELIGIBILITY:streaming-stt`; `PROVIDER-D-ELIGIBILITY:exact-id-llm`; `PROVIDER-D-ELIGIBILITY:streaming-tts`; `PROVIDER-D-ELIGIBILITY:whatsapp`; `PROVIDER-D-ELIGIBILITY:property-payment` | `QG-M12-SLICE-INDEPENDENCE`; `QG-M12-WEBHOOK-REAL-SLICE`; `QG-M12-LLM-ACTIVATION`; `QG-M12-BOUNDED-PRIMARY-ROUTE` | `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`; `EVID-M12-LLM-PROVIDER-ACTIVATION` | planned | planned |
| `M13` | None | `QG-M13-PROFILE-QUALITY`; `QG-M13-TRANSFER`; `QG-M13-TELEPHONE-ROUTE`; `QG-M13-DISABLED-BY-DEFAULT` | `EVID-M13-TELEPHONE-PROFILES`; `EVID-M13-HUMAN-TRANSFER` | planned | planned |
| `M14` | None | `QG-M14-INSIGHT-RECONCILIATION`; `QG-M14-PERMISSION-TENANCY`; `QG-M14-ACCESSIBLE-OPERATIONS`; `QG-M14-NO-UNAUTHORIZED-ACTIVATION` | `EVID-M14-INSIGHTS-BILLING`; `EVID-M14-OPERATIONAL-ADMIN` | planned | planned |
| `M15` | `LEGAL-M15-N8N-LICENSE` | `QG-M15-NON-AUTHORITY`; `QG-M15-HARDENING`; `QG-M15-MANUAL-FALLBACK`; `QG-M15-QUEUE-BY-EVIDENCE` | `EVID-M15-N8N-HARDENING` | planned | planned |
| `M16` | None | `QG-INHERITED-API-AVAILABILITY`; `QG-INHERITED-DASHBOARD-AVAILABILITY`; `QG-INHERITED-VOICE-ANSWERING-AVAILABILITY`; `QG-INHERITED-BACKUP-RPO`; `QG-INHERITED-RESTORE-RTO`; `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `QG-M16-INTEGRATED-LOAD`; `QG-M16-RESTORE-OPERATIONS`; `QG-M16-ACCESSIBILITY-CLIENTS`; `QG-M16-DECISION-SEPARATION` | `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE`; `EVID-M16-DAST-API-SECURITY`; `EVID-M16-CI-TRUST-BOUNDARY`; `EVID-M16-UPLOAD-MALWARE-REVALIDATION`; `EVID-M16-RISK-ACCEPTANCE` | planned | planned |
| `M17` | `HUM-M16-SECURITY-ACCEPTANCE`; `HUM-M16-GO-LIVE` | `QG-M17-PILOT-BOUNDARY`; `QG-M17-SUPERVISED-PROGRESSION`; `QG-M17-INVENTORY-AUTHORITY`; `QG-M17-PAUSE-RECOVERY` | `EVID-M17-PAID-SUPERVISED-PILOT` | planned | planned |
| `M18` | None | `QG-M18-COHORT-BOUNDARY`; `QG-M18-CONTRIBUTION`; `QG-M18-CONTINUATION`; `QG-M18-STAFF-SATISFACTION`; `QG-M18-GO-REVISE-STOP` | `EVID-M18-COMMERCIAL-VALIDATION` | planned | planned |
| `M19` | None | `QG-M19-GREEN-WEEKS`; `QG-M19-VOICE-UTILIZATION`; `QG-M19-CONTRIBUTION-SUPPORT`; `QG-M19-FROZEN-EXPANSION-THRESHOLDS`; `QG-M19-ACTIVATION-CAP` | `EVID-M19-FIVE-HOTEL-READINESS` | planned | planned |
| `M20` | None | `QG-M20-FROZEN-EXPANSION-THRESHOLDS`; `QG-M20-CAPACITY-RELIABILITY`; `QG-M20-SUPPORT-CONTRIBUTION`; `QG-M20-ACTIVATION-CAP` | `EVID-M20-TEN-HOTEL-READINESS` | planned | planned |
| `M21` | None | `QG-M21-FROZEN-EXPANSION-THRESHOLDS`; `QG-M21-SCALE-DR`; `QG-M21-SAFE-COST-ROUTING`; `QG-M21-STABLE-OPERATIONS`; `QG-M21-ACTIVATION-CAP` | `EVID-M21-TWENTY-HOTEL-READINESS` | planned | planned |
| `M22` | None | `QG-M22-ONE-MODULE`; `QG-M22-SIMULATOR-FIRST`; `QG-M22-FUNDED-PILOT`; `QG-M22-CONTROLLED-SCALE` | `EVID-M22-FUTURE-MODULE-CYCLE` | planned | planned |

## Required security evidence traceability

Every row is planned with a null evidence path in the machine evidence index.
No row claims that a scanner, target, provider, environment, reviewer, or result
exists.

| Evidence ID | Owning milestone | Gate linkage | Decision linkage | Primary authority | State |
|---|---|---|---|---|---|
| `EVID-M03-IMPORT-MALWARE-SAFETY` | `M03` | `QG-M03-IMPORT-MALWARE-SAFETY` | None | Security Test Plan incremental M03 suite; Bible M03 | planned |
| `EVID-M07-WEBHOOK-SECURITY-SIMULATOR` | `M07` | `QG-M07-WEBHOOK-SAFETY` | None | Security Test Plan incremental M07 suite; Bible payment authority | planned |
| `EVID-M09-PROMPT-TOOL-REGRESSION` | `M09` | `QG-M09-PROMPT-TOOL-SAFETY` | None | Security Test Plan incremental M09 suite; Bible LLM responsibilities | planned |
| `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE` | `M12` | `QG-M12-WEBHOOK-REAL-SLICE` | `PROVIDER-D-ELIGIBILITY:telephony-transfer`; `PROVIDER-D-ELIGIBILITY:whatsapp`; `PROVIDER-D-ELIGIBILITY:property-payment` | Security Test Plan incremental M12 suite; Bible M12 | planned |
| `EVID-M12-LLM-PROVIDER-ACTIVATION` | `M12` | `QG-M12-LLM-ACTIVATION` | `PROVIDER-D-ELIGIBILITY:exact-id-llm` | Security Test Plan incremental M12 suite; Bible M12 | planned |
| `EVID-M15-N8N-HARDENING` | `M15` | `QG-M15-HARDENING` | `LEGAL-M15-N8N-LICENSE` | Security Test Plan incremental M15 suite; Bible M15 | planned |
| `EVID-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | Security Test Plan M16 assurance matrix; Bible M16 | planned |
| `EVID-M16-DAST-API-SECURITY` | `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | Security Test Plan M16 assurance matrix; Bible M16 | planned |
| `EVID-M16-CI-TRUST-BOUNDARY` | `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | Security Test Plan M16 assurance matrix; Bible M16 | planned |
| `EVID-M16-UPLOAD-MALWARE-REVALIDATION` | `M16` | `QG-M03-IMPORT-MALWARE-SAFETY`; `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | Security Test Plan controlled-import corpus and M16 assurance matrix; Bible M16 | planned |
| `EVID-M16-RISK-ACCEPTANCE` | `M16` | `QG-M16-RELEASE-SUPPLY-CHAIN-ASSURANCE` | `HUM-M16-SECURITY-ACCEPTANCE` | Security Test Plan M16 assurance matrix; Bible M16 | planned |

## Boundary

All future requirement evidence remains planned and unverified until its
indexed artifact and required acceptance become current. This matrix records
mappings, not completion. It selects no provider, enables
no production language, approves no spend, authorizes no real guest data, and
does not permit automatic confirmation. Missing, stale, unresolved, unfunded,
or rejected prerequisites keep the affected path disabled or simulator/manual.
