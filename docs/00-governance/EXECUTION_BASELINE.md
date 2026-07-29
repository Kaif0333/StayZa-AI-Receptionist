# StayZa Execution Baseline

**Effective date:** 29 July 2026
**Repository:** `Kaif0333/StayZa-AI-Receptionist`  
**Stage:** Repository recovery and Milestone 1 accessibility-evidence closure
**Product implementation:** Milestone 0 accepted; Milestone 1 owner-acceptance
statement recorded with accessibility evidence pending; Milestone 2 blocked

## Purpose

This file records the live repository state that an engineer or agent must use before planning a milestone. It describes what is physically present; it does not replace the Master Bible or create product requirements.

## Canonical authority

The canonical product source is `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`.

**Current approved Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`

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
  Milestone 2 tree `28b4b3c1266db91aec2f5582ff1f8819b1ff6beb`. Automated
  accessibility gates are green, but no per-journey keyboard-order,
  visible-focus, 200% zoom/reflow, or screen-reader observations were supplied.
  `HUM-M1-ACCESSIBILITY` therefore remains `pending_evidence`; Milestone 1
  remains awaiting human acceptance.
- **Milestone 2 product implementation is blocked** until Milestone 1 is
  accepted through the complete `HUM-M1-ACCESSIBILITY` decision. The reviewed
  Milestone 2 tree's inclusion of the Milestone 1 scope does not authorize a
  Milestone 2 merge or deployment.
- **Repository recovery** is active on
  `codex/repository-recovery-and-m1-closure`. `main` contains Milestone 1
  history and a premature Milestone 2 lead-intake slice despite the pending
  Milestone 1 gate. The correction proceeds forward through a reviewed pull
  request; no history rewrite is authorized. Treat `main` as unprotected until
  GitHub-hosted rules and secret settings are verified.
- **Revenue-gated roadmap documentation redesign** remains on
  `codex/revenue-gated-roadmap-redesign` at `83e4e87`.
  CR-0001 and ADR-0012 are both `Accepted`; the final synchronized candidate
  diff awaits responsible-human acceptance before CR-0001 may be marked
  `Implemented`.
- **No production deployment is authorized** by this baseline or by any
  milestone implementation completed to date. Production deployment requires
  the explicit `HUM-M16-GO-LIVE` decision gate.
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
