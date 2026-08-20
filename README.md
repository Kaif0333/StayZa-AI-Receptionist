# StayZa Complete Development Documentation Pack

**Pack version:** 3.1  
**Generated:** 14 July 2026  
**Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
**Classification:** Strictly Confidential — StayZa Internal

This repository-ready documentation pack is designed for Codex, Claude Code, and approved human engineers. It converts the StayZa Master Bible into concise persistent instructions, focused specifications, architecture decisions, milestone contracts, prompts, templates, machine-readable references, and brand assets.

## Current repository state

**Milestone 0** is implemented and accepted. **Milestone 1** implementation is
complete. On 29 July 2026 the project owner stated `i accept milestone 1` for
the Milestone 1 scope represented by recovery head `422e9e20`, later
incorporated in reviewed tree `28b4b3c1`. In direct response to the requested
local visual/manual review and keyboard, 200% zoom, and screen-reader checks,
the owner then stated `i accept it and i tested it also` for tested tree
`7109425dc341c6e6ce3e3057ebe8809080961902`. This accepts
`HUM-M1-ACCESSIBILITY` and **Milestone 1**. **Milestone 2 remains planned and
unaccepted pending its own commercial, human, legal, operational, and
field-performance gates.** Implemented `CR-0004` activates only a bounded
synthetic Milestone 3 preparation lane through 11 November 2026 or an earlier
revalidation trigger. Full Milestone 3 remains dependent on accepted Milestone
2, and Milestone 4 remains blocked.

Repository recovery and public-marketing integration completed through PRs
`#17`, `#18`, and `#19`. The verified candidate, local `main`, and
`origin/main` are synchronized at
`4afa383de3c8b0ea8cb5b6fe5e480965a87feda1`. This does not accept Milestone 2
or activate hotel-product production. Treat `main` as server-unprotected until
its GitHub rules and secret settings have dated external evidence, and continue
to use reviewed pull requests rather than direct pushes.

The **revenue-gated roadmap documentation redesign** (CR-0001 / ADR-0012) is an
accepted design with a synchronized candidate on
`codex/revenue-gated-roadmap-redesign`. Its distinct final candidate acceptance
is still pending, so CR-0001 remains `Accepted`, not `Implemented`. Evidence is
at `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`.

The pre-revenue public-marketing showcase is authorized and deployed to Vercel
for founder-led hotel discovery. **No hotel-product production use, live guest
traffic, provider activation, payment, booking, or inventory operation is
authorized.**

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
8. `docs/00-governance/change-requests/CR-0004-assumption-gated-m03-preparation.md`
9. `docs/implementation/plans/MILESTONE_03_BOUNDED_SYNTHETIC_CONFIGURATION_PREPARATION_IMPLEMENTATION_PLAN.md`
10. `docs/implementation/plans/M03_PREPARATION_V1_SCHEMA_APPENDIX.md`
11. `docs/implementation/evidence/milestone-03-preparation/PLAN_APPROVAL.md`
12. `docs/implementation/plans/MILESTONE_02_PUBLIC_MARKETING_WEBSITE_IMPLEMENTATION_PLAN.md`
13. `docs/implementation/evidence/milestone-02/FIELDWORK_READINESS_REPORT.md`
14. The historical merge path in
    `docs/implementation/plans/2026-07-22-repository-recovery-and-milestone-01-closure.md`
15. Any closer nested `AGENTS.md` or `AGENTS.override.md`

## First action

Use the appropriate master start prompt:

- Codex: `STAYZA_MASTER_CODEX_START_PROMPT.md` (stable entry point for `docs/09-prompts/CODEX_MASTER_START.md`)
- Claude Code: `docs/09-prompts/CLAUDE_MASTER_START.md`

Milestones 0 and 1 are accepted. Milestone 2 fieldwork remains open. CR-0004 is
implemented, and its exact bounded synthetic M03 preparation bundle and approval
record are synchronized. The current repository action is approved Task 0
preservation and isolation; no preparation product code has begun. Do not
represent Milestone 2 or Milestone 3 as accepted, commercially validated, or
ready for hotel-product production; the existing Vercel surface remains a
pre-revenue public-marketing showcase only.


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
