# Milestone 1 Task 10 Test Report

Date: 15 July 2026

Branch: `codex/milestone-01-auth-tenancy-rbac`

Scope: accessible authentication and protected-application foundation

## Result

Task 10 passes its local red-green, component, browser, integration, production
build, repository-integrity, security, and exact-product-commit GitHub CI
gates. This report does not accept Milestone 1 and does not authorize a merge
to `main`.

## Implemented surfaces

- Shared persistent-label text/password fields, linked hints and errors,
  auto-focused error summaries, pending submit controls, semantic loading,
  empty, error, and permission states, and protected navigation/context shell.
- Marketing hotel-account login with MFA continuation, owner registration,
  enumeration-safe recovery, password reset, and account verification.
- Hotel session gate, API-derived organization/property context, account
  sign-out, session listing/revocation, property listing, and permission-aware
  team foundation.
- Separate admin login, mandatory opaque MFA challenge verification, and a
  protected security-status surface that exposes no hotel data.
- Browser-only Next.js proxy safeguards; FastAPI remains the session, audience,
  tenant, permission, and support-grant authority.

## Red-to-green evidence

The focused red run intentionally failed all five new shared UI tests because
the components and exports did not yet exist. The repository contract also
reported all 22 required Task 10 surface files missing. After implementation:

- `packages/ui/tests/auth-foundation.test.tsx`: 5/5 passed.
- `tests/repository/test_milestone_one_contract.py`: 13 tests and 143 subtests
  passed, including every Task 10 file contract.

## Verification matrix

| Gate | Result |
|---|---|
| `pnpm format:check` | Passed; Prettier and Ruff formatting current |
| `pnpm lint` | Passed across all workspaces, E2E, scripts, and Python |
| `pnpm typecheck` | Passed; TypeScript plus mypy across 93 Python files |
| `pnpm test` | Passed; all workspace tests and 110 non-integration Python/repository/security tests |
| `pnpm test:integration` | Passed; 30 PostgreSQL/Redis tests including RLS/RBAC/session/MFA/support boundaries |
| `pnpm test:e2e` | Passed; 13/13 Chromium journeys |
| `pnpm build` | Passed; marketing, hotel, and admin optimized Next.js builds |
| `pnpm openapi:check` | Passed; SHA-256 `c78f31170e314da18c6627166393f687c60429cf3bf55c63fe0515a1d1728a4c` |
| `pnpm validate:repository` | Passed; JSON, links, and manifest consistent |
| manifest `--check` | Passed |
| `pnpm security:scan` | Passed; no supported tracked secrets or known dependency vulnerabilities |
| CycloneDX SBOM | Passed; 577 JavaScript and 100 Python components |

The Python dependency audit correctly skips only the unpublished local package
`stayza-backend==0.0.0`; it reports no known vulnerability for resolved external
dependencies.

## Browser and accessibility coverage

The new Playwright suite proves:

- persistent labels/instructions, password show/hide, keyboard submission, and
  duplicate-submit prevention;
- credentialed CSRF mutation requests and explicit app/admin audiences;
- app MFA continuation and separate mandatory admin MFA challenge flow;
- generic password-recovery copy and absence of raw reset/MFA tokens from
  rendered text and browser storage;
- expired-session redirect with safe return URL;
- API-derived hotel context and plain-language permission recovery;
- 320 CSS-pixel reflow (200% desktop-zoom equivalent), reduced-motion styles,
  all three StayZa themes, and zero serious/critical axe violations.

Live `agent-browser` verification additionally confirmed meaningful marketing,
hotel-redirect, and admin content, no Next.js error overlay, no runtime page
errors, and no horizontal overflow at 390 × 844.

## Security issue found during verification

The first browser run exposed a pre-hydration native-form edge case that could
place an MFA code in a GET query string. The fix adds a shared hydration signal,
keeps secret-bearing submit buttons disabled until React is attached, and uses
POST as the defensive native fallback. The admin MFA journey passed after the
fix, and the full 13-test browser suite passed.

The GitGuardian email reviewed immediately before Task 10 was a false positive
on two public API error-code constants, not a privacy or credential leak. The
false-positive remediation commit passed all four GitHub CI jobs in run
`29415345499`; the mailbox and incident state were not modified.

## Publication evidence

Task 10 product commit
`17f75e27bf1c11bbcef948f4dc9fe5b79498f950` passed all four required GitHub
Actions jobs in exact-commit run `29419324482`:

- repository integrity;
- quality and build;
- security and SBOM; and
- integration and browser acceptance.

The branch remains a stacked draft pull request against
`codex/milestone-00-local-platform`; neither this evidence nor the successful
run authorizes a merge.

## Limitations and next gate

- Task 10 browser API responses are deterministic route simulations because
  Task 11 owns complete local hotel-user fixtures and their command contract.
  The same backend boundaries independently pass 30 live integration tests.
- Manual assistive-technology review and responsible-human Milestone 1
  acceptance remain required in Task 12.
- GitGuardian's third-party pull-request check still reports the historical
  false-positive match. Resolving that external incident state requires an
  explicit human decision; internal repository and dependency security gates
  are green.
