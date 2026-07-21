# StayZa Complete Development Documentation Pack

**Pack version:** 3.1  
**Generated:** 14 July 2026  
**Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`
**Classification:** Strictly Confidential — StayZa Internal

This repository-ready documentation pack is designed for Codex, Claude Code, and approved human engineers. It converts the StayZa Master Bible into concise persistent instructions, focused specifications, architecture decisions, milestone contracts, prompts, templates, machine-readable references, and brand assets.

## Current repository state

**Milestone 0** is implemented and accepted (branch
`codex/milestone-00-local-platform`). **Milestone 1** implementation is
complete (branch `codex/milestone-01-auth-tenancy-rbac`); manual
accessibility review (`HUM-M1-ACCESSIBILITY`) is the outstanding gate before
acceptance. **Milestone 2 product implementation is blocked** until M1 is
explicitly accepted.

The **revenue-gated roadmap documentation redesign** (CR-0001 / ADR-0012) is
a candidate on `codex/revenue-gated-roadmap-redesign`, commit `16d32e1`. It
awaits final responsible-human acceptance. The evidence report is at
`docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`.

**No production deployment is authorized.** The Master Bible SHA-256 after the
redesign is `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`.

Begin with `START_HERE.md`. The live execution state is in
`docs/00-governance/EXECUTION_BASELINE.md`. The machine-readable roadmap and
dependency-gate catalog are in `machine/roadmap.json` and
`machine/quality-gates.json`.

## Important limitation

No document pack can guarantee a flawless unattended production build. This pack reduces ambiguity and hallucination by enforcing:

- One source of truth
- Explicit decision precedence
- Milestone-by-milestone execution
- Test-driven critical logic
- Human approval gates
- Provider and legal revalidation
- Repository-local brand assets
- Evidence before completion claims

## Required reading order

1. `START_HERE.md`
2. `AGENTS.md` or `CLAUDE.md`
3. `DOCUMENTATION_INDEX.md`
4. `docs/00-governance/SOURCE_OF_TRUTH.md`
5. `docs/00-governance/EXECUTION_BASELINE.md`
6. `docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`
7. The active milestone contract in `docs/08-roadmap/milestones/`
8. The implementation plan generated after inspecting the actual repository
9. Any closer nested `AGENTS.md` or `AGENTS.override.md`

## First action

Use the appropriate master start prompt:

- Codex: `STAYZA_MASTER_CODEX_START_PROMPT.md` (stable entry point for `docs/09-prompts/CODEX_MASTER_START.md`)
- Claude Code: `docs/09-prompts/CLAUDE_MASTER_START.md`

The first agent task must plan **Milestone 0 only** and stop for review.


## Version 3.0 additions

- PRD and formal SRS
- User stories and requirements traceability
- Hotel configuration and notification catalogs
- Detailed UI component/form/copy specifications
- Data dictionary, webhook contracts, API errors, analytics taxonomy, feature flags, and integration contracts
- Voice flow catalog, prompt registry, call-quality and cost/latency budgets
- Secure SDLC, vendor risk, access/key rotation, dependencies/licenses, performance, load/chaos, migration, support, and operations
- Production-readiness review, scaling triggers, customer success, and final decision register
- Detailed specifications for all planned future modules
- Claude path-scoped rules and Codex configuration guidance


## Version 3.1 final production-policy additions

- API compatibility/versioning
- Database indexing/query policy
- Queue retry/dead-letter policy
- Data export/deletion runbook
- SLO versus SLA policy
- FinOps and cost controls
- SEO/public content strategy
- Runbook index
- Root pointer files for PRD, SRS, architecture, security, API, UI/UX, voice, and production readiness

# Future Module Specifications

Future modules are not part of the Front Desk MVP. They may begin only after the MVP/pilot evidence and an approved milestone/ADR.

Specifications:

- Group booking
- Digital pre-check-in
- Corporate booking
- Guest memory
- Guest services
- Housekeeping
- Maintenance
- Food and beverage
- PMS/OTA integrations
- Multi-property enterprise
- Marketplace/referrals
- Mobile applications
- Future implementation sequence

All modules reuse the shared organization, property, room, guest, reservation, staff, permission, event, notification, and audit platform. They remain separate specialist domains/agents.
