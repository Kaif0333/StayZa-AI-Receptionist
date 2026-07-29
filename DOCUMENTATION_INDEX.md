# StayZa Documentation Index

## Authority

| Priority | Source | Purpose |
|---:|---|---|
| 1 | Safety, legal, privacy, tenant, booking, and payment integrity rules | Non-negotiable protection boundary |
| 2 | Master Bible | Product and engineering source of truth |
| 3 | Approved ADRs | Locked architecture decisions (includes ADR-0012) |
| 4 | Approved supplements | Controlled specification additions |
| 5 | Approved change requests | Accepted amendments (includes CR-0001, `Accepted`; not yet `Implemented`) |
| 6 | Active milestone implementation plan | Exact repository-specific execution plan |
| 7 | Focused specification documents | Task-specific views of the Bible |
| 8 | Code and automated tests | Implemented behavior and evidence |
| 9 | Mockups and exploratory notes | Non-authoritative inspiration |

A lower-priority source cannot silently override a higher-priority source. No
derivative index, machine catalog, or evidence summary may be elevated above its
governing human-authority document.

## Current implementation state

| Component | Status |
|---|---|
| Milestone 0 | Implemented and accepted |
| Milestone 1 | Implemented and accepted on 29 July 2026; `HUM-M1-ACCESSIBILITY` accepted by direct project-owner test-and-accept attestation |
| Milestone 2 | Planned; technical candidate verified, while commercial discovery, M2 human review, legal/privacy, lead operations, field performance, merge, and deployment gates remain open |
| Repository recovery | Active on `codex/repository-recovery-and-m1-closure`; existing PR heads are CI/GitGuardian green, while the final documentation head still requires hosted validation after commit/push and GitHub branch-protection/security settings remain externally unverified |
| Roadmap redesign (CR-0001 / ADR-0012) | Preserved head `83e4e87`; awaiting distinct final responsible-human candidate acceptance |
| Production deployment | **Not authorized** |

Key redesign artifacts:
- `docs/00-governance/change-requests/CR-0001-revenue-gated-roadmap-and-launch-sequencing.md`
- `docs/11-adrs/ADR-0012-revenue-gated-environment-and-provider-promotion.md`
- `docs/08-roadmap/ROADMAP.md` — revised M0–M22 dependency-driven roadmap
- `machine/roadmap.json` — machine-readable stage/dependency catalog
- `machine/quality-gates.json`, `machine/human-decisions.json`, `machine/evidence-index.json`
- `docs/implementation/evidence/roadmap-redesign/TEST_REPORT.md`

Active delivery artifacts:

- `docs/implementation/plans/2026-07-22-repository-recovery-and-milestone-01-closure.md`
- `docs/implementation/evidence/repository-recovery/`
- `docs/implementation/evidence/milestone-01/ACCEPTANCE_REPORT.md`
- `docs/08-roadmap/milestones/MILESTONE_02_FOUNDING_HOTEL_DISCOVERY_AND_LEAN_PUBLIC_EXPERIENCE.md`
- `docs/implementation/plans/MILESTONE_02_PUBLIC_MARKETING_WEBSITE_IMPLEMENTATION_PLAN.md`
- `docs/implementation/evidence/milestone-02/ACCEPTANCE_REPORT.md`
- `docs/implementation/evidence/milestone-02/FIELDWORK_READINESS_REPORT.md`
- `docs/implementation/templates/milestone-02/README.md`


## Directory map

- `docs/00-governance/` — authority, decisions, constraints, glossary, change control
- `docs/00-governance/change-requests/` — proposed and accepted controlled product change records
- `docs/01-product/` — vision, goals, requirements, scope, personas, journeys, pricing
- `docs/02-design/` — brand, UI/UX, information architecture, accessibility, motion
- `docs/03-architecture/` — system, domain, database, APIs, events, tenancy
- `docs/04-voice-ai/` — voice runtime, providers, flows, tools, evaluation
- `docs/05-automation-messaging/` — n8n, jobs, events, WhatsApp/email/SMS
- `docs/06-security/` — security, privacy, threat model, incident response
- `docs/07-engineering/` — repository, coding, setup, tests, CI/CD, deployment, runbooks
- `docs/08-roadmap/` — roadmap, milestone contracts, pilot, go-live
- `docs/09-prompts/` — controlled agent prompts
- `docs/10-templates/` — reusable documentation and evidence templates
- `docs/11-adrs/` — architecture decision records
- `docs/12-future/` — post-MVP specialist module specifications
- `docs/decisions/` — compatibility pointers for legacy Master Bible ADR paths
- `docs/runbooks/` — stable entry points into the detailed engineering runbooks
- `docs/implementation/` — current status, handoff checklist, and milestone plans
- `docs/source-of-truth/` — canonical Master Bible and live review report
- `machine/` — machine-readable decision aids; read `machine/README.md` before using them
- `packages/brand/source/drive-originals/` — received approved original brand assets
- `packages/brand/derived/` — approved generated derivatives, currently unavailable
- `packages/brand/manifest.json` — brand asset checksums and intended use

## Task-specific reading

### Frontend work

Read:

- `apps/AGENTS.md`
- `docs/02-design/`
- `docs/01-product/USER_JOURNEYS.md`
- relevant route and API documents

### Backend work

Read:

- `services/backend/AGENTS.md`
- `docs/03-architecture/`
- `docs/06-security/`
- active milestone contract

### Booking/payment work

Also read the closer `AGENTS.override.md`.

### Voice work

Read:

- `services/voice-agent/AGENTS.md`
- all `docs/04-voice-ai/`
- provider validation gates

### Automation work

Read:

- `n8n/AGENTS.md`
- `docs/05-automation-messaging/`
- n8n license boundary

### Infrastructure work

Read:

- `infra/AGENTS.md`
- deployment, observability, backup, incident, and release docs


## Version 3.0 detailed specifications

Start at `SPECIFICATIONS.md`.

Future modules are under `docs/12-future/`.

Claude Code uses `.claude/rules/` for path-scoped guidance. Codex uses the root and nested `AGENTS.md` hierarchy.
