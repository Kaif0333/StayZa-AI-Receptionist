# Milestone 1 Test Report

**Evidence date:** 15 July 2026

**Validated implementation commit:** `284a404d59b78077bfc33d126c8d04577fed1834`

**GitHub Actions run:** [29437375079](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29437375079)

**Evidence state:** The implementation and automated gates pass. Milestone 1
acceptance and the manual accessibility review remain pending with the
responsible human. This report does not authorize Milestone 2 or a merge to
`main`.

## Validated scope

The validated implementation includes registration and verification, login,
rotating sessions, recovery, mandatory internal-account MFA, organizations,
properties, memberships, property-scoped permission resolution, support
grants, immutable audit events, forced PostgreSQL RLS, Redis abuse controls,
versioned API contracts, a generated typed client, and accessible foundation
surfaces for marketing, hotel, and administrator applications.

Task 11 additionally proves deterministic local fixtures, exact local target
guards, clean migration rollback/reapply, real synthetic-account browser
journeys, bounded refresh/rate-limit behavior, secret-safe teardown, and CI
artifact generation.

## Task 12 red-to-green evidence

The Task 12 repository contract was added before these reports. Its first run
failed as expected: the five required reports and two directory markers were
absent, both ignore rules were absent, and the test could not find the mandatory
human-approval gate. Pytest recorded 10 failed checks, 5 passing tests, and 22
passing subtests. After the evidence package was created, the focused contract
passed 6/6 tests and 31 subtests. The complete non-integration run then passed
149 tests with 33 integration tests correctly deselected.

## Environment

| Component | Verified value |
|---|---|
| Host | Microsoft Windows, x64 |
| Node.js | 24.18.0 |
| pnpm | 11.13.0 |
| Python | 3.13.14 |
| uv | 0.11.28 |
| Docker client/server | 29.1.3 / 29.1.3 |
| Docker Compose | v2.40.3-desktop.1 |
| Browser | Playwright Chromium 1.61.1 |
| GitHub CLI used for exact-run inspection | 2.94.0 |

Repository-pinned executables were placed first on `PATH` for every final local
command. External provider credentials were neither required nor used.

## Exact-tree local verification

The following commands were executed against the uncommitted candidate that
became implementation commit `284a404d59b78077bfc33d126c8d04577fed1834`.

| Command | Result | Recorded outcome |
|---|---:|---|
| `pnpm install --frozen-lockfile` | PASS | All nine workspace projects resolved from the lockfile without drift. |
| `uv sync --frozen --all-groups` | PASS | Python runtime and test groups synchronized without lockfile changes. |
| `pnpm validate:repository` | PASS | JSON, links, manifests, Compose/workspace contracts, and tracked repository rules were consistent. |
| `pnpm format:check` | PASS | Prettier and Ruff accepted the exact candidate; 122 Python files were checked. |
| `pnpm lint` | PASS | Workspace ESLint plus Ruff completed without findings. |
| `pnpm typecheck` | PASS | TypeScript and strict mypy checks passed across 95 Python source/test files. |
| `pnpm test` on the Task 11 product candidate | PASS | All JavaScript workspace tests and 148 selected Python unit/repository/security tests passed; 33 integration tests were correctly deselected. |
| `pnpm openapi:check` | PASS | Generated contract remained byte-stable at SHA-256 `c78f31170e314da18c6627166393f687c60429cf3bf55c63fe0515a1d1728a4c`. |
| `pnpm build` | PASS | Turbo reported 14/14 successful package/application build tasks, including all three optimized Next.js applications. |
| `pnpm migration:check` | PASS | 2/2 migration safety/lifecycle tests passed against the exact guarded local database. |
| `pnpm test:integration` | PASS | 33/33 PostgreSQL/Redis integration tests passed; 148 non-integration tests were deselected. |
| `pnpm test:e2e` | PASS | 15/15 Chromium journeys passed with one worker against the real local API and synthetic accounts. |
| `pnpm security` | PASS | No supported tracked secret pattern and no known external dependency vulnerability were found; CycloneDX generation completed. |
| `pnpm auth:acceptance` | PASS twice | Both independent runs passed the bounded refresh, rate-limit, MFA, audience, and tenant-denial contract. |
| `pnpm reset --confirm-local-reset` | PASS | Empty local volumes were recreated, dependencies became healthy, migrations `0001`-`0005` applied, and the synthetic scenario was generated. |
| `pnpm auth:seed` | PASS twice after reset | Both reruns preserved the same scenario and regenerated the restricted runtime fixture without conflicts or credential output. |
| `pnpm stop` | PASS | Compose services and network were removed; ports 3000, 3001, 3002, 5432, 6379, 8000, 9000, and 9001 had no listeners. |

The Python dependency audit correctly skipped only the unpublished local
`stayza-backend==0.0.0` project because it is not available on PyPI. Resolved
third-party dependencies reported no known vulnerability.

After adding the Task 12 contract and documentation, the proportional
evidence-head rerun passed repository validation, manifest checking,
Prettier/Ruff, lint, strict typing, deterministic OpenAPI/client checks, all
JavaScript workspace tests, and 149 selected non-integration Python/repository
tests. Exact-head GitHub CI supplies the independent integration, browser,
build, migration, bounded-auth, security, and SBOM rerun after publication.

## Bounded authentication acceptance

The acceptance harness uses only the ignored synthetic fixture and fixed
bounds. Each of the two final runs proved:

- owner login, durable app session validation, and exactly one visible
  organization;
- six simultaneous refresh requests yielded exactly one HTTP 200 and five HTTP
  401 `AUTH_REFRESH_REUSE_DETECTED` responses;
- the winning rotated session then returned HTTP 401
  `AUTH_SESSION_REVOKED`, proving family-wide compromise handling;
- invalid login attempts reached HTTP 429 within a ceiling of 14 attempts and
  produced only 401/429 outcomes;
- the administrator completed a separate TOTP MFA journey and received only an
  `admin` audience session; and
- that administrator's request to the hotel tenant-property API returned HTTP
  401 `AUTH_SESSION_EXPIRED`, proving that an admin audience is not implicit
  tenant authority.

The bounds are a deterministic security/competition test, not production
capacity or SLO evidence.

## Browser and accessibility automation

The 15-test Chromium run covered two live synthetic-account journeys and 13
deterministic UI/security journeys. It verified persistent labels and linked
errors, keyboard submission, duplicate-submit prevention, CSRF, app/admin
audience separation, opaque MFA continuation, safe recovery copy, session
expiry recovery, API-derived tenant context, permission recovery, 320 CSS-pixel
reflow, reduced motion, all three StayZa themes, and automated Axe checks.

The automated checks reported no serious or critical Axe violation in the
covered theme/surface matrix. Credentialed live tests explicitly disable
screenshots, traces, and video so passwords, MFA values, and session cookies do
not enter CI artifacts. The preserved `screenshots/` directory is ignored and
contains no claimed review image.

Manual keyboard-order, visible-focus, browser 200% zoom, and screen-reader
review have not been recorded by the responsible human. Automated keyboard and
320-pixel reflow checks do not replace that acceptance step.

## Migration and data-model verification

The migration lifecycle started at head `0005_support_audit_boundary`,
downgraded to `0001_platform_metadata`, and reapplied to head. During the
downgraded state, all 16 Milestone 1 tables and the internal/support boundary
functions were absent while the accepted Milestone 0 table remained. Reapply
restored the exact prior state, including 18 permissions, 5 roles, and 31 role
permission mappings. A second upgrade remained idempotent.

Downgrade and local authentication tooling reject nonlocal, malformed, or
unexpected database/Redis targets before Docker or a data sink is invoked.
Errors do not include connection URLs, passwords, or SQL parameter values.
Full detail is in [rollback-report.md](rollback-report.md).

## API and machine-contract verification

- `docs/api/openapi.json`: 34 paths, 40 operations, 50 schemas; deterministic
  SHA-256 recorded above.
- `docs/implementation/evidence/milestone-01/auth-tenancy.dbml`: reviewed
  Milestone 1 relational model.
- `machine/roles-permissions.yaml`: exact five-role permission and scope
  catalog matched by the database integration tests.
- `machine/api-error-catalog.yaml`: implemented and reserved error contracts
  reconciled with runtime and typed client.
- `machine/requirements-traceability.json`: authentication, MFA, tenancy,
  support, audit, and API/client requirements remain mapped.
- Redacted, non-runnable examples are in [api-examples.md](api-examples.md).

## Security verification

- Tracked-file secret scan: zero supported findings.
- JavaScript and Python dependency audits: zero known resolved external-package
  vulnerabilities.
- CycloneDX inventory: 577 JavaScript and 100 Python components.
- Independent final security diff review: 21/21 changed paths, five surfaces,
  zero deferred coverage, zero canonical findings, eight sealed artifacts
  verified twice.
- Sealed snapshot:
  `codex-security-snapshot/v1:sha256:325fee332c6980b570d0516260c1f3c3e6c9846db1fb3c64aacb2190c349facb`.

The exhaustive review identified a privileged-operator-only local-tooling
candidate. It did not meet the reportable vulnerability policy because it
required control of the process environment plus valid remote credentials and
created no privilege escalation. The code was nevertheless hardened
test-first: 26 expected failures proved the missing guards, then focused and
full suites proved exact database/Redis local-target validation at command and
sink boundaries. The candidate remains only as a rejected, voluntarily
remediated audit record.

## Exact-commit GitHub CI

[GitHub Actions run 29437375079](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29437375079)
completed successfully for exact implementation commit
`284a404d59b78077bfc33d126c8d04577fed1834`:

- Repository integrity: PASS in 39 seconds.
- Security and SBOM: PASS in 47 seconds, including CycloneDX artifact upload.
- Quality and build: PASS in 2 minutes 32 seconds.
- Integration and browser acceptance: PASS in 3 minutes 32 seconds, including
  migration rehearsal, 33 integration tests, 15 browser tests, bounded auth
  acceptance, and deterministic teardown.
- GitGuardian Security Checks: PASS.

The evidence-package commit must also retain green exact-head CI before review;
its SHA and run are reported in the pull request/handoff after the commit
exists. This report cannot truthfully self-reference a future containing
commit.

## Known limitations

- These are local synthetic and CI results. No production deployment, real
  hotel account, production secret, or external email/SMS provider was used.
- Browser automation currently covers Chromium, not the future approved
  cross-browser support matrix.
- The marketing, hotel, and admin surfaces are Milestone 1 foundations, not the
  final product websites or operational dashboards.
- No independent assistive-technology audit or responsible-human manual
  accessibility transcript is recorded.
- The bounded concurrency and throttle checks are security acceptance tests,
  not production load, soak, capacity, or SLO evidence.
- No production rollback was performed because production deployment is not
  authorized in this milestone.
- Milestone 2 and merge to `main` remain blocked on explicit responsible-human
  acceptance and separate merge authorization.
