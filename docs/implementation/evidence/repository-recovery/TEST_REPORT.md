# Repository recovery exact-tree test report

**Validation date:** 22 July 2026

**Implementation commit:** `a8501f0`

**Security commit:** `3f30df6`

**Branch:** `codex/repository-recovery-and-m1-closure`

**Environment:** clean detached worktree under `C:\tmp`; synthetic local data only

## Result

The repository-recovery implementation commit passes the local repository,
quality, build, migration, integration, browser, authentication, load, current
secret, history-secret, and SBOM gates listed below. Turbo was forced to bypass
its cache for the final lint, typecheck, package-test, and production-build run.

This report does not accept Milestone 1, call `main` protected, authorize hotel
use, or replace the external and responsible-human gates listed under
**Remaining blockers**.

## Pinned clean install

| Boundary | Result |
|---|---|
| Node.js / pnpm | Node `24.18.0`; pnpm `11.13.0`; frozen lockfile; 616 packages installed |
| Python / uv | Python `3.13.14`; uv `0.11.28`; frozen lockfile; 100 packages installed into a new `C:\tmp` environment |
| `pnpm-lock.yaml` SHA-256 | `18e9d862b9afd7b5a7c6f502dde27dc01b000c554100363822c5e5ddeb4391b7` |
| `uv.lock` SHA-256 | `95b2c8237f6a20432807afa7ee0219b06f520da9e3572d31dabb9b639f66b7eb` |

## Automated gates

| Gate | Exact result |
|---|---|
| Repository unit contracts | 190 passed |
| Repository validation | Passed: schemas, duplicate-key checks, rewrite guards, links, manifest, Bible hashes, and roadmap catalogs |
| Documentation manifest | Current and deterministic |
| OpenAPI/client drift | Passed; OpenAPI SHA-256 `c78f31170e314da18c6627166393f687c60429cf3bf55c63fe0515a1d1728a4c` |
| Compose configuration | Valid |
| Brand manifest | 3 passed |
| Formatting | Prettier passed; Ruff reported 139 files formatted |
| Lint | 7/7 forced Turbo targets plus root ESLint and Ruff passed; 0 cached |
| Type checking | 7/7 forced Turbo targets, Playwright TypeScript, and mypy over 95 source/test files passed; 0 cached |
| Non-integration suite | 315 Python/repository/automation tests passed; 33 integration tests deselected; JavaScript suites passed 26 assertions; 0 cached package tasks |
| Production builds | 14/14 tasks passed; all three Next.js applications compiled and prerendered; 0 cached |
| Migration lifecycle | 2/2 downgrade/reapply tests passed through `0005_support_audit_boundary` |
| Live integration | 33/33 PostgreSQL/Redis integration tests passed |
| Browser acceptance | 15/15 Chromium journeys passed, including live owner/admin authentication, app/admin audience separation, CSRF, MFA, recovery privacy, permissions, responsive reflow, reduced motion, three themes, and automated axe checks |
| Bounded authentication | Passed: six concurrent refresh attempts produced one rotation and replay denial; rate limiting, admin MFA, audience separation, and implicit tenant denial passed |
| Bounded health load | `/health/live`: 200/200 successful, median 173.91 ms, p95 435.53 ms; `/health/ready`: 50/50 successful, median 120.84 ms, p95 940.36 ms |

## Migration transition exercised

The first clean-tree bootstrap encountered a shared local Docker volume at the
premature `0006_business_leads` revision. Aggregate inspection showed zero rows
in every application table, including `business_leads`. The documented guarded
synthetic-local reset removed only the local StayZa Compose volumes, reapplied
revisions `0001` through `0005`, and reseeded the explicitly synthetic scenario.
Migration and integration gates then passed. No remote, shared, staging, pilot,
or production database was accessed.

## Security and supply-chain evidence

- Current candidate secret scan passed.
- Reachable Git history secret scan passed without printing suspected values.
- `pnpm audit --audit-level high` reported no known vulnerabilities.
- CycloneDX generation completed with 577 JavaScript and 100 Python components.
- An earlier recovery run against the identical `uv.lock` SHA-256 reported no
  known Python-package vulnerabilities. The exact clean-tree `pip-audit` rerun
  could not obtain a complete response: both its PyPI and OSV services were
  forcibly reset by the local network, including a retry with a 60-second
  timeout. Therefore exact-head hosted Python advisory validation remains a
  required CI check; the successful earlier result is not substituted for it.

### Production image optimizer smoke

`sharp 0.35.3` is intentionally pinned above Next.js 16.2.10's declared
optional `^0.34.5` range to cross the inherited libvips advisory boundary. To
test that compatibility exception directly, a temporary non-committed JPEG was
placed in each clean-worktree application's public test directory before the
forced production builds. Each production `next start` instance returned its
root and real image-optimizer request successfully:

| App | Root | `/_next/image` | Output |
|---|---:|---:|---|
| Marketing (`3000`) | 200 | 200 | `image/webp`, 5,480 bytes |
| Hotel (`3001`) | 200 | 200 | `image/webp`, 5,480 bytes |
| Admin (`3002`) | 200 | 200 | `image/webp`, 5,480 bytes |

All three controlled production-server sessions were stopped after the smoke.

## Independent review

An independent read-only recovery-diff review found no remaining material
candidate blocker. It specifically verified the workflow contracts for
multiline/quoted secret expressions, `toJSON(secrets)`, `secrets: inherit`,
mutable action references, unsafe checkout credentials, candidate-only
containment wording, and the 17/16 stale-ref exposure inventory. This was a
targeted review, not a penetration test or a claim that no vulnerability can
exist.

## Remaining blockers

1. Confirm GitGuardian commit `16d32e1`'s exact private occurrence path and
   fingerprint. Treat a different occurrence as a new credential incident.
2. At GitHub, disable the retired contribution workflows and review/remove the
   relevant Airtable and Google Chat secrets before any affected stale ref is
   pushed. Seventeen real remote heads still contain the tracker and 16 contain
   the backfill workflow.
3. Verify protected `main`, required exact check names, review rules, no force
   push/deletion, no ordinary administrator bypass, and repository/environment
   secret inventory with dated server-side evidence.
4. Publish this recovery to its same-name branch and require the exact final
   head's GitHub repository, quality, integration/browser, and security jobs to
   pass. The hosted Python advisory check must complete there.
5. A responsible human must complete and record keyboard order, visible focus,
   200% zoom/reflow, and screen-reader review, then explicitly accept or reject
   Milestone 1. Automated axe and browser results do not replace that decision.

Milestone 2 remains blocked until the recovery and Milestone 1 gates are
completed. No merge to `main` or production deployment is authorized by this
report.
