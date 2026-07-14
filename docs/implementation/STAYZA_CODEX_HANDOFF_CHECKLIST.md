# StayZa Codex Handoff Checklist

## Pre-planning baseline

- [x] Root `AGENTS.md` and nested instruction boundaries are present.
- [x] `START_HERE.md`, documentation index, source-of-truth rules, and execution baseline are present.
- [x] Canonical Master Bible checksum is verified.
- [x] Current final review report is present.
- [x] Implementation status and plans directory are present.
- [x] Received original brand assets are repository-local and checksum-recorded.
- [x] Missing received-package artifacts are declared rather than fabricated.
- [x] Repository-specific Milestone 0 implementation plan is created.
- [x] Milestone 0 plan and delivered evidence are reviewed and accepted by the responsible human.

## Milestone 0 deliverables before feature implementation

- [x] `.env.example` contains names and safe examples only, never secrets.
- [ ] `.codex/setup.sh` and `.codex/maintenance.sh` are implemented and tested.
- [x] Local PostgreSQL, Redis, object storage, and provider simulators are defined.
- [x] Root bootstrap, lint, type-check, test, migration, build, security, and load-test commands are implemented.
- [x] CI, dependency pinning, secret scanning, and evidence locations are established.
- [ ] Missing approved brand derivatives are recovered from an authorized source or regenerated and visually approved before visual implementation depends on them.

## Every milestone

- [ ] Load only the active milestone and applicable focused specifications.
- [ ] Resolve equal-authority conflicts through change control or an ADR.
- [ ] Use failing tests first for critical booking, payment, tenancy, permission, usage, and voice-tool behavior.
- [ ] Run focused and relevant full validation suites.
- [ ] Record security, accessibility, migration, rollback, provider, and operational evidence.
- [ ] Update `docs/implementation/status.md` with completed scope, tests, risks, deferrals, assumptions, and evidence.
- [ ] Stop at the milestone acceptance gate.

No unchecked item may be reported as completed. Missing credentials or external approvals must be marked as simulated, deferred, or blocked.

The POSIX setup and maintenance scripts are implemented and contract-tested, but remain unchecked until they execute successfully on Linux CI. Missing derivatives are also intentionally unchecked because they have not been recovered or visually approved; Milestone 0 does not depend on them.
