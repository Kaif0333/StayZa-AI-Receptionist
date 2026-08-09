# Pre-main dependency and authentication-readiness verification

**Evidence date:** 9 August 2026
**Base commit:** `09acd635666f592e69a6cab1b43c455d7621bdf9`
**Scope:** authentication-readiness follow-up, blank optional-email configuration fix,
development-only experience evaluation toolkit, research records, and test-hardening

## Boundary

The 16 newly declared packages are exact-pinned development dependencies. No
application source imports them and the production bundles do not include an
approved implementation from them. The package and promotion controls are in
`docs/07-engineering/EXPERIENCE_DEPENDENCY_EVALUATION_REGISTER.md`.

This report is local synthetic verification. It does not claim remote Supabase,
Resend, SMS, staging, pilot, hotel production, or provider activation evidence.

## Pre-commit gates

| Gate | Result | Evidence |
|---|---:|---|
| Frozen pnpm install | PASS | 1,057 locked versions; minimum-release-age and supply-chain policy passed |
| `pnpm lint` | PASS | 7/7 workspace tasks plus repository ESLint and Ruff |
| `pnpm format:check` | PASS | Repository Prettier and Ruff formatting contract |
| `pnpm typecheck` | PASS | 7/7 TypeScript tasks; mypy passed 128 Python source files |
| `pnpm test` | PASS | 205 JavaScript tests and 444 selected Python tests; 62 integration tests deselected |
| `pnpm build` | PASS | 14/14 build tasks; admin 7/7, hotel 9/9, and marketing 36/36 page entries |
| Repository unit tests | PASS | 192/192 |
| Documentation manifest check | PASS | New research and evaluation records are present in the machine manifest |
| `pnpm validate:repository` | PASS | Repository and roadmap contracts agree |
| `pnpm openapi:check` | PASS | SHA-256 `eff2af8d3751c7a50a439af6b7859b9ae7b2f35c1f06110cf5ed2c9c5d4530d9` |
| Docker Compose configuration | PASS | `docker compose config --quiet` |
| Brand tests | PASS | 3/3 |
| Focused authentication-email tests | PASS | 30/30; blank simulator values normalize to `None`, while production Resend remains fail-closed |
| Candidate secret scan | PASS | No supported secret pattern in changed/untracked candidate files |
| History secret scan | PASS | No supported secret pattern in Git history |
| JavaScript advisory audit | PASS | 960 package names and 1,057 locked versions; no known vulnerability |
| Python advisory audit | PASS | No known external-package vulnerability; unpublished `stayza-backend` correctly skipped |
| SBOM generation | PASS | 864 JavaScript components and 102 Python components |
| `git diff --check` | PASS | No whitespace errors |

## Dependency controls verified

- All 16 additions are development dependencies in both manifests and lockfile
  importers.
- Sonner is pinned to 2.0.7; same-day 2.0.8 was rejected rather than exempted
  from minimum-release-age policy.
- Existing PostCSS/Vite paths retain NanoID 3.3.17. Assistant UI's exact three
  consumers resolve NanoID 6.0.1 through parent-scoped overrides.
- Each direct dependency has a versioned row in the license register and the
  evaluation register.
- No new package is imported by application source.

## Exact-commit runtime gates

The following gates ran from a clean detached worktree at
`f2e995decedd5f52cc118121d6743aef3acabd09` under Node 24.18.0 and pnpm
11.13.0.

| Gate | Result | Evidence |
|---|---:|---|
| Frozen pnpm install | PASS | Supply-chain policy passed; 954 packages installed or reused |
| Frozen uv synchronization | PASS | Python 3.13.14 environment; 102 packages |
| `pnpm bootstrap` | PASS | Containers healthy; migrations, local keys, private synthetic object bucket, and fixtures ready |
| `pnpm migration:check` | PASS | 2/2 upgrade/downgrade lifecycle tests |
| `pnpm test:integration` | PASS | 62 passed; 444 non-integration tests deselected |
| Chromium installation | PASS | Pinned Playwright Chromium available |
| `pnpm test:e2e` | PASS | 56 passed; 2 public-conversion checks intentionally skipped while that boundary remains disabled |
| `pnpm auth:acceptance` | PASS | Six concurrent refresh requests and bounded 14-attempt login limit passed |
| `pnpm load:test` | PASS | `/health/live` 200/200 and `/health/ready` 50/50; zero failures |
| `pnpm stop` | PASS | Cleanup ran from `finally`; no StayZa container or network remained |

The exact-commit runtime sequence exited zero. The subsequent evidence-only
commit changes this report and the generated documentation manifest; it does
not change application, dependency, runtime, migration, or test behavior.
