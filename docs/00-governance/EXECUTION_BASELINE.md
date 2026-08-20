# StayZa Execution Baseline

**Effective date:** 20 August 2026
**Repository:** `Kaif0333/StayZa-AI-Receptionist`  
**Stage:** Milestone 2 field discovery plus approved CR-0004 bounded-preparation Task 0
**Product implementation:** Milestones 0 and 1 accepted; Milestone 2 planned
with its field gates open; Milestone 3 remains planned, and its bounded
synthetic preparation lane is active through 11 November 2026 or an earlier
CR-0004 revalidation trigger

## Purpose

This file records the live repository state that an engineer or agent must use before planning a milestone. It describes what is physically present; it does not replace the Master Bible or create product requirements.

## Canonical authority

The canonical product source is `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`.

**Current approved Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`

Repository normalization did not modify that file. Apply the precedence in `docs/00-governance/SOURCE_OF_TRUTH.md`; do not use this baseline to override a higher-authority rule.

## Live repository map

| Path | Current role |
|---|---|
| `apps/` | Three Next.js Milestone 0 shells plus Milestone 1 authentication, hotel tenancy/session, and separate admin-MFA foundations; not final product websites |
| `services/backend/` | FastAPI modular-monolith foundation with Milestone 0 health/simulators and Milestone 1 authentication, tenancy, RBAC, support grants, and audit |
| `services/voice-agent/` | Voice instruction boundary; no runtime implementation yet |
| `infra/` | Local platform/infrastructure boundary; no production environment is approved |
| `n8n/` | Automation boundary; no product-critical authority and no production workflow activation |
| `docs/00-governance/` through `docs/12-future/` | Approved focused documentation taxonomy |
| `docs/implementation/` | Status, handoff checklist, and future repository-specific plans |
| `docs/source-of-truth/` | Canonical Master Bible and current repository review |
| `machine/` | Machine-readable aids and inventory manifest |
| `packages/brand/source/drive-originals/` | Nine received original JPG brand files |
| `packages/brand/derived/` | Reserved for checksum-verified approved derivatives; none present |

## Normalization decisions

- The accidental package-within-package wrapper was removed.
- The byte-identical outer Master Bible duplicate was removed; the canonical copy remains under `docs/source-of-truth/`.
- Root navigation and pointer documents remain at the root for GitHub and agent discoverability.
- The numbered focused-document taxonomy remains canonical because it is internally consistent and widely referenced.
- `docs/decisions/` and `docs/runbooks/` provide stable compatibility paths for older Master Bible references without duplicating authoritative content.
- Official brand originals keep their received filenames and bytes. Two differently named source files share the same checksum and are intentionally retained because the brand handoff treats them as distinct named artifacts.

## Received-package integrity observations

The original v3.1 documentation manifest did not match the received filesystem. It omitted six real root governance files and referenced eight unavailable artifacts. Repository normalization supplies a new current final review report, but the following received-package artifacts remain unavailable:

- `docs/source-of-truth/STAYZA_DOCUMENTATION_PACK_V3_AUDIT_REPORT.md`
- `docs/source-of-truth/STAYZA_DOCUMENTATION_PACK_V3_1_FINAL_AUDIT.md`
- Five approved derivative brand files listed as unavailable in `packages/brand/manifest.json`

The expected filenames, sizes, and checksums are retained in the manifests for later recovery. Missing files must not be reconstructed, downloaded, or claimed as present unless their provenance and checksum are verified.

The machine-readable files parse successfully, but several are partial mirrors rather than complete executable contracts. In particular, the current API error, notification, feature-flag, state-machine, and design-token files do not encode every detail in their focused Markdown specifications. Follow `machine/README.md`; the higher-authority narrative specifications govern until a milestone explicitly reconciles and tests a machine contract.

## Current implementation and authorization state

**As of 29 July 2026:**

- **Milestone 0** is implemented and accepted. Monorepo, local platform, health
  API, migrations, simulators, brand import, and three Next.js shells are
  complete and CI-green on `codex/milestone-00-local-platform`.
- **Milestone 1** implementation head is preserved at
  `codex/milestone-01-auth-tenancy-rbac`; its history is also already reachable
  from `main`. On 29 July 2026 the project owner stated
  `i accept milestone 1` for the Milestone 1 scope represented by recovery head
  `422e9e20efc4b7ac662066622697dcb4de2e54f1`, later incorporated in reviewed
  Milestone 2 tree `28b4b3c1266db91aec2f5582ff1f8819b1ff6beb`. In direct
  response to the requested local visual/manual review and keyboard, 200% zoom,
  and screen-reader checks, the owner then stated
  `i accept it and i tested it also` for tested tree
  `7109425dc341c6e6ce3e3057ebe8809080961902`. `HUM-M1-ACCESSIBILITY` and
  Milestone 1 are accepted.
- **Milestone 2 remains planned and unaccepted.** Its technical candidate is
  verified and its pre-revenue public-marketing showcase is deployed to Vercel,
  but its commercial discovery, M2-specific human review, legal/privacy,
  operational, field-performance, hosted-check, acceptance, and hotel-product
  production-activation gates remain open.
- **CR-0004 was implemented on 13 August 2026.** The owner separately accepted
  validated synchronized candidate
  `7341734e0c573c3113e108b8f7cc8367fcd84bd545acd1bb8c074cee8f2526f6`.
  Only its bounded synthetic Milestone 3 preparation lane is active, through
  11 November 2026 or an earlier revalidation trigger. Full M03 implementation
  and acceptance remain dependent on accepted M02; M04 remains blocked.
- **Repository recovery and public-marketing integration completed** through
  PRs `#17`, `#18`, and `#19`. The verified
  `codex/auth-production-readiness` candidate, local `main`, and `origin/main`
  are synchronized at `4afa383de3c8b0ea8cb5b6fe5e480965a87feda1`. No
  history rewrite or direct push to `main` is authorized. Treat `main` as
  server-unprotected until GitHub-hosted rules and secret settings are verified.
- **Revenue-gated roadmap documentation redesign** remains on
  `codex/revenue-gated-roadmap-redesign` at `83e4e87`.
  CR-0001 and ADR-0012 are both `Accepted`; the final synchronized candidate
  diff awaits responsible-human acceptance before CR-0001 may be marked
  `Implemented`.
- **A pre-revenue public-marketing showcase is authorized and deployed.** It is
  not a hotel-product production deployment. Live guest traffic, lead intake,
  provider activation, payments, bookings, inventory operations, and hotel
  production use remain prohibited until their own gates pass; final product
  go-live still requires the explicit `HUM-M16-GO-LIVE` decision gate.
- Founder-funded recurring software/provider spend remains ₹0 before revenue
  authorization. No real provider credentials, production secrets, or live
  telephony activations are in use.

## Original execution gate (documentation baseline reference)

The following gate applied at initial documentation baseline (14 July 2026):

1. Read the required sources in `START_HERE.md`.
2. Inspect the live repository again for changes.
3. Create a repository-specific plan for Milestone 0 only.
4. Stop for human review and approval.
5. Begin implementation only after approval, using tests and evidence defined by the milestone contract.

Production accounts, legal decisions, native-language approval, pilot properties, provider credentials, and production secrets remain external gates. No production-readiness, accuracy, uptime, security-certification, or provider-success claim is established by this documentation baseline.
