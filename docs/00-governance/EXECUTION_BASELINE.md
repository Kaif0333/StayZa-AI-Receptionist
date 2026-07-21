# StayZa Execution Baseline

**Effective date:** 14 July 2026  
**Repository:** `Kaif0333/StayZa-AI-Receptionist`  
**Stage:** Pre-implementation documentation baseline  
**Product implementation:** Not started

## Purpose

This file records the live repository state that an engineer or agent must use before planning a milestone. It describes what is physically present; it does not replace the Master Bible or create product requirements.

## Canonical authority

The canonical product source is `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`.

**Current approved Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`

Repository normalization did not modify that file. Apply the precedence in `docs/00-governance/SOURCE_OF_TRUTH.md`; do not use this baseline to override a higher-authority rule.

## Live repository map

| Path | Current role |
|---|---|
| `apps/` | Frontend instruction boundary; no application implementation yet |
| `services/backend/` | Backend instruction boundary; no backend implementation yet |
| `services/voice-agent/` | Voice instruction boundary; no runtime implementation yet |
| `infra/` | Infrastructure instruction boundary; no infrastructure implementation yet |
| `n8n/` | Automation instruction boundary; no workflows implemented yet |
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

**As of 21 July 2026:**

- **Milestone 0** is implemented and accepted. Monorepo, local platform, health
  API, migrations, simulators, brand import, and three Next.js shells are
  complete and CI-green on `codex/milestone-00-local-platform`.
- **Milestone 1** implementation is complete on the stacked branch
  `codex/milestone-01-auth-tenancy-rbac`. Automated accessibility gates are
  green. Manual keyboard navigation, 200% zoom, and screen-reader review by the
  responsible human (`HUM-M1-ACCESSIBILITY`) remains outstanding. Milestone 1
  acceptance is pending and must not be inferred from any prior approval.
- **Milestone 2 product implementation is blocked** until Milestone 1 is
  explicitly accepted by the responsible human.
- **Revenue-gated roadmap documentation redesign** is on
  `codex/revenue-gated-roadmap-redesign`, candidate commit `16d32e1`.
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
