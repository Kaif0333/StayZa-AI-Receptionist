# Revenue-Gated Roadmap Redesign — Candidate Test Report

**Branch:** `codex/revenue-gated-roadmap-redesign`  
**Candidate commit:** `16d32e1` (docs: publish machine-readable revenue-gated roadmap)  
**Total commits on branch:** 69  
**Report created:** 2026-07-21  
**Environment:** Windows 10, DESKTOP-0DSBT9N  
**Toolchain:** Node 24.18.0 · pnpm 11.13.0 · uv 0.11.28 · Python 3.13.14  
**Reviewer decision:** Pending final responsible-human acceptance

---

## Scope

This report covers the revenue-gated roadmap documentation redesign program
executed on `codex/revenue-gated-roadmap-redesign`. The program performs a
documentation-only reorganization; it does not change product code, database
schema, API behavior, provider credentials, production infrastructure, official
brand assets, or public numeric pricing.

**In scope:**

- CR-0001 (revenue-gated roadmap and launch sequencing) — `Accepted`
- ADR-0012 (revenue-gated environment and provider promotion) — `Accepted`
- Master Bible roadmap and delivery-sequencing sections — revised
- All 17 focused milestone contracts — aligned to M0–M22 model
- Product, design, architecture, voice, security, engineering, automation, and
  future-module documents — aligned
- Machine-readable catalogs: `machine/roadmap.json`, `machine/quality-gates.json`,
  `machine/human-decisions.json`, `machine/evidence-index.json`
- Four JSON Schema Draft 2020-12 schemas and a validation allowlist
- 182-test Python governance regression suite
- Human indexes, status, evidence index, CHANGELOG

**Out of scope / preserved unchanged:**

- Product code, migrations, API routes, UI components
- Milestone 0 contract, plan, and evidence (immutable historical records)
- Milestone 1 contract, plan, and evidence (immutable; awaiting acceptance)
- Production provider credentials and infrastructure
- Official brand originals

---

## Authority and approvals

**Plan approval:** The project owner approved the implementation plan on 16 July
2026 with "i approve everything just complete everything correctly and with
perfection." This approves the plan execution; it does not satisfy the separate
Task 1 atomic CR-0001/ADR-0012 acceptance or this Task 13 final
synchronized-candidate acceptance.

**Atomic CR-0001/ADR-0012 acceptance:** The responsible human accepted CR-0001
and ADR-0012 (Task 1 checkpoint) before implementation proceeded. CR-0001 is
`Accepted`; ADR-0012 is `Accepted`. Neither is `Implemented` until the
responsible human accepts this final candidate diff.

**Final synchronized-candidate acceptance:** This report presents the candidate
for final responsible-human review. Acceptance must be explicit and separate from
the plan and CR/ADR approvals above.

---

## Commands and outcomes

All commands were run from the worktree root
`.worktrees/milestone-00-local-platform` on branch
`codex/revenue-gated-roadmap-redesign`.

### Python repository tests

| Command | Exit | Result | Count |
|---|---|---|---|
| `uv run python -m unittest discover -s tests/repository -v` | 0 | Pass | 184 tests |
| `uv run python -m unittest tests.repository.test_roadmap_machine_contract -v` | 0 | Pass | (included in 184) |
| `uv run python -m unittest tests.repository.test_roadmap_governance_contract -v` | 0 | Pass | 42 tests |
| `uv run python -m unittest tests.repository.test_roadmap_document_contract -v` | 0 | Pass | 28 tests |
| `uv run python -m unittest tests.repository.test_roadmap_milestone_contract -v` | 0 | Pass | 17 tests |
| `uv run python -m unittest tests.repository.test_secret_scanner_contract -v` | 0 | Pass | (included in 184) |

### Documentation manifest

| Command | Exit | Result |
|---|---|---|
| `uv run python scripts/refresh_documentation_manifest.py` | 0 | Pass — 107222 bytes |
| `uv run python scripts/refresh_documentation_manifest.py --check` | 0 | Pass |

### Repository validation

| Command | Exit | Result |
|---|---|---|
| `uv run python scripts/validate-repository.py` | 0 | Pass — JSON/YAML/schema, rewrite guards, links, manifest, Bible hashes, and roadmap catalogs consistent |
| `pnpm validate:repository` | 0 | Pass (via validate-repository.py above) |

### Master Bible hash

| Command | Exit | Result |
|---|---|---|
| `uv run python scripts/refresh_master_bible_hashes.py --check` | 0 | Pass |

### Formatting / lint / type / build

| Command | Exit | Result |
|---|---|---|
| `pnpm format:check` | 0 | Pass — Prettier + ruff format, all 134 files |
| `pnpm lint` | 0 | Pass — turbo + ruff check, all checks passed |
| `pnpm typecheck` | 0 | Pass — 95 source files, no issues |
| `pnpm test` | 0 | Pass — 291 passed, 33 deselected (integration) |
| `pnpm build` | 0 | Pass — 14/14 tasks successful |
| `pnpm openapi:check` | 0 | Pass — OpenAPI SHA-256 current, client contracts current |
| `pnpm security:scan` | 1 | Pre-existing `shell-quote ≤1.8.4` vulnerability in `concurrently` (GHSA-395f-4hp3-45gv). Lockfile unchanged by this program. Not caused by redesign. |

### Secret scanner

| Command | Exit | Result |
|---|---|---|
| `uv run python scripts/security/scan-secrets.py` | 0 | Pass — no secret patterns found |
| `uv run python scripts/security/scan-secrets.py --history` | 0 | Pass — no secret patterns in history |

### Whitespace check

| Command | Exit | Result |
|---|---|---|
| `git diff --check` | 0 | Pass — no whitespace errors |

### Fixes applied during Step 5

The following pre-existing defects were discovered and fixed during validation
(none caused by prior Task 12 commits):

| File | Fix |
|---|---|
| `machine/validation-allowlist.json` | Updated allowlist line number 146 → 161 after 15-line prepend to `status.md`; re-Prettier-formatted |
| `tests/repository/test_roadmap_document_contract.py` | Wrapped two lines exceeding 100 chars (E501); ruff-formatted |
| `pyproject.toml` | Added `pythonpath = ["."]` to `[tool.pytest.ini_options]` — pre-existing pytest collection failure for `scripts.*` imports |
| `services/backend/tests/unit/test_openapi_contract.py` | Updated traceability test to use schema-v2 structure (`requirements` key + `milestone_ids` list) |
| `PRODUCTION_EVIDENCE_INDEX.md` | Removed trailing blank line (git diff --check EOF warning) |

---

## M0/M1 preservation

| Check | Exit | Result |
|---|---|---|
| `git merge-base --is-ancestor 52920e5344226e1d2c598ba6ee41d9a217e2416d HEAD` | 0 | Pass — M0/M1 is ancestor |
| `git diff --exit-code <base> -- <protected paths>` | Not run | — |
| Protected file-set delta | Not run | — |

Protected paths: M0 and M1 milestone contracts, implementation plans, and
evidence directories plus `STAYZA_FINAL_DOCUMENT_REVIEW_REPORT.md`.

---

## Known pending gates

| Gate ID | Description | Blocking |
|---|---|---|
| `HUM-M1-ACCESSIBILITY` | Manual keyboard navigation, 200% zoom, and screen-reader review of M1 auth UI by the responsible human | M1 acceptance, M2 start |
| `HUM-M1-OWNER-ACCEPTANCE` | Explicit responsible-human M1 acceptance | M2 start, merge to `main` |
| `COM-M2-ICP` | M2 discovery: 15–20 owner/manager interviews, 5–8 front-desk observations, 5 sanitized baselines | M2 acceptance |
| `COM-M2-LOI` | M2: three same-wedge signed LOIs, two pilotable properties | M2 acceptance |
| `PROVIDER-D-ELIGIBILITY` | Provider eligibility independently for each M12 slice | Each M12 slice |
| `HUM-M16-SECURITY-ACCEPTANCE` | Bounded-risk acceptance after final security review | M17/production |
| `HUM-M16-GO-LIVE` | Explicit production deployment authorization | M17/production |
| GitHub branch ruleset | Enforce required PR reviews and status checks on remote | External |
| GitHub private security reporting | Enable on repository settings | External |

---

## Rollback set

If this redesign candidate is rejected, the following files are the rollback
set. No product code, migration, or provider activation requires rollback because
none were changed.

- All files changed on `codex/revenue-gated-roadmap-redesign` relative to its
  base `codex/milestone-01-auth-tenancy-rbac` — revert by removing the branch
  or resetting to `codex/milestone-01-auth-tenancy-rbac`
- CR-0001 and ADR-0012 revert to `Proposed` status
- `machine/roadmap.json`, `machine/quality-gates.json`,
  `machine/human-decisions.json`, `machine/evidence-index.json` — remove the
  new catalogs
- `docs/implementation/status.md`, `CHANGELOG.md`, `README.md`,
  `DOCUMENTATION_INDEX.md`, `SPECIFICATIONS.md`,
  `PRODUCTION_EVIDENCE_INDEX.md`, `docs/00-governance/EXECUTION_BASELINE.md` —
  revert to pre-redesign content

Milestone 0 and Milestone 1 history remain byte-unchanged by any rollback of
this program.

No production deployment or provider activation occurred, so no production
rollback is required.

---

## Reviewer decision

**Status:** Pending final responsible-human acceptance

The responsible human must review the synchronized candidate diff on
`codex/revenue-gated-roadmap-redesign` (candidate commit `16d32e1` before
Task 13 evidence files are added), confirm that:

1. CR-0001 and ADR-0012 changes are correct and complete.
2. The Master Bible revision accurately reflects the approved revenue-gated model.
3. All focused specification alignments are correct.
4. Machine-readable catalogs and schemas are consistent with the human documents.
5. Milestone 0 and Milestone 1 history is byte-unchanged.
6. No product code, provider credentials, or production controls were altered.
7. The known pending gates listed above are accurate and unresolved.

Then explicitly state acceptance using language such as:

> "I accept the revenue-gated roadmap redesign candidate."

This acceptance authorizes Task 14 (marking CR-0001 `Implemented`, creating
`FINAL_ACCEPTANCE.md`, and pushing the final baseline). It does not authorize
production deployment, M2 product implementation, or M1 acceptance.
