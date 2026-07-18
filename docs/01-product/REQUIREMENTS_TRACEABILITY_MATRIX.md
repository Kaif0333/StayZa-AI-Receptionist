# Requirements Traceability Matrix

> **Authority:** The Master Bible remains authoritative. This human-readable
> matrix preserves the stable baseline requirement IDs and expresses their
> revenue-gated roadmap ownership. Machine traceability is structurally
> validated in its owning roadmap task.

## Stable requirement mapping

No ID is renumbered or reused. `Implemented` describes repository state only;
it does not imply human acceptance or verified future evidence.

| ID | Requirement | Owning milestone(s) | Primary area | Verification | Evidence state |
|---|---|---|---|---|---|
| REQ-001 | Tenant isolation | M01; revalidated M16 and M17 | services/backend | Security tenant tests and production-candidate revalidation | Implemented; M01 acceptance pending |
| REQ-002 | Ten rooms create ten cards | M03 configuration; M06 workspace | onboarding/rooms | Bulk-room integration and accessible UI tests | Planned and unverified |
| REQ-003 | No overlapping allocations | M05; revalidated M16 and M17 | bookings/database | PostgreSQL exclusion and concurrency tests | Planned and unverified |
| REQ-004 | Verified online payment only | M07; real-slice M12; revalidated M16 and M17 | payments | Signature, account binding, idempotency, amount, replay, and reconciliation tests | Planned and unverified |
| REQ-005 | Separate platform billing | M10; revalidated M16 and M17 | billing/payments | Merchant, credential, webhook, invoice, reconciliation, and permission separation tests | Planned and unverified |
| REQ-006 | Three semantic modes | M02 public preview; M06 hotel app; revalidated M16 | apps/packages/ui | Cloud Light, Warm Horizon Sunset, Midnight Stay Dark, visual, and accessibility tests | Planned and unverified |
| REQ-007 | Typed voice tools | M09; funded real slice M12; profile release M13 | voice-agent/backend | Authenticated typed-tool contract and prompt/tool regression tests | Planned and unverified |
| REQ-008 | Critical field confirmation | M09; M13; supervised M17 | voice flows/evals | Profile-specific audio conversation and release tests | Planned and unverified |
| REQ-009 | Human fallback | M09; M12; M13; M17 | telephony/handoffs | Transfer, callback, WhatsApp, silent-loss, and manual-recovery tests | Planned and unverified |
| REQ-010 | Minimal WhatsApp booking | M08; real slice M12; supervised M17 | messaging/guest web | Mobile, consent, delivery, retry, fallback, and provider contract tests | Planned and unverified |
| REQ-011 | n8n safety boundary | M15; revalidated M16 | automation | Signed/sanitized events, no-authority, license, hardening, disable, and manual-fallback tests | Planned and unverified |
| REQ-012 | Usage does not cut active calls | M10; enforced M17 | billing/voice | 70/85/100 alerts, cap, active-call, next-session, and fallback tests | Planned and unverified |
| REQ-013 | At least 20 concurrent synthetic calls | M16 | voice/infra | Frozen load, safety, transfer, quota, observability, and recovery evidence | Planned and unverified |
| REQ-014 | Backup restore | M11; measured revalidation M16 | infra/database | Backup, PITR, restore, RPO/RTO, corruption, migration, and manual-operation evidence | Planned and unverified |
| REQ-015 | Native voice approval | M13; revalidated M16 and M17 | voice eval | Profile-specific 8 kHz benchmark and responsible-human native review | Planned and unverified |
| REQ-016 | Secure authentication and revocable sessions | M01; revalidated M16 | services/backend/auth | Unit, Redis/PostgreSQL integration, replay, recovery, and expiry tests | Implemented; M01 acceptance pending |
| REQ-017 | MFA and application/admin audience separation | M01; revalidated M16 | services/backend/auth/mfa | Encrypted MFA, recovery-code, audience, and internal-session tests | Implemented; M01 acceptance pending |
| REQ-018 | Permission-based tenant RBAC | M01; revalidated M16 and M17 | services/backend/tenancy | Permission catalog, property scope, escalation, and cross-tenant tests | Implemented; M01 acceptance pending |
| REQ-019 | Time-bounded support access | M01; revalidated M16 and M17 | services/backend/support | No/future/expired/revoked/wrong-scope and concurrent idempotency tests | Implemented; M01 acceptance pending |
| REQ-020 | Append-only redacted audit evidence | M01; revalidated each applicable milestone | services/backend/audit | Redaction, tenant visibility, direct-SQL mutation, migration, and evidence-integrity tests | Implemented; M01 acceptance pending |
| REQ-021 | Deterministic OpenAPI and typed cookie client | M01; revalidated on contract change and M16 | docs/api and packages/api-client | Regeneration, schema/catalog drift, credentials, CSRF, ID, abort, and storage tests | Implemented; M01 acceptance pending |

## Revenue-gated product coverage

These focused Task 6 requirements do not replace or renumber the stable IDs.
They identify the milestone boundary that later machine traceability must link.

| Coverage | Owning gate | Required evidence state |
|---|---|---|
| No-login public experience and Synthetic demonstration | M02 | Planned and unverified; M02 implementation remains blocked by M01 acceptance |
| Candidate-wedge discovery, selected geography/language/buyer/champion/alternatives/disqualifiers/baselines | M02 / `COM-M2-ICP` | Explicitly unresolved; planned and unverified |
| Three same-wedge LOIs and at least two technically pilotable properties | M02 / `COM-M2-LOI` | Explicitly unresolved; planned and unverified |
| Consented, minimized, capped business-lead intake and manual fallback | M02 | Planned and unverified; storage-control failure blocks acceptance |
| Deterministic property/commercial configuration, separate from activation | M03 | Planned and unverified; M03 cannot start before accepted M02 |
| Pricing hypotheses, usage/cost, contribution, and separate platform billing | M10 | Planned and unverified; numeric prices unchanged |
| Independent security/readiness and human-decision packages | M16 | Planned and unverified; M16 does not authorize live traffic |
| One-property, 14-day, 150-minute paid supervised activation | M17 | Planned and unverified; blocked until M16 and both human decisions are accepted |

M02 implementation remains blocked, its discovery and LOI evidence is
unverified, and none of the M02–M17 rows above claims a completed interview,
observation, baseline, LOI, pilotability review, conversion result, provider
selection, production language, or live pilot.
