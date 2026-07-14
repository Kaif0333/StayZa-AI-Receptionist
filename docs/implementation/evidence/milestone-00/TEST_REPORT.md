# Milestone 0 Test Report

**Evidence date:** 14 July 2026

**Locally tested implementation baseline:** `5dbcd986cf0aa9ab3861fb91605d4ff2d38e4f27`

**CI-validated branch head:** `e00495e1b2c1d483894650a207a05781810174e0`

**Evidence state:** Local gates and GitHub CI pass. The responsible human accepted Milestone 0 on 14 July 2026; no independent assistive-technology audit transcript was supplied.

## Environment

| Component | Verified value |
|---|---|
| Operating system | Microsoft Windows 10.0.26200 |
| Architecture | x64 |
| Docker Engine client/server | 29.1.3 / 29.1.3 |
| Docker Compose | v2.40.3-desktop.1 |
| Node.js | 24.18.0 |
| pnpm | 11.13.0 |
| Python through uv | 3.13.14 |
| uv | 0.11.28 |
| Browser | Playwright Chromium 1.61.1 |

`pnpm doctor` returned:

```json
{"docker":"available","node":"24.18.0","python":"3.13.14","pnpm":"11.13.0","uv":"0.11.28"}
```

## Required command results

The following commands were run from the dedicated `codex/milestone-00-local-platform` worktree with the pinned toolchain.

| Command | Result | Evidence summary |
|---|---:|---|
| `pnpm lint` | PASS | Turbo workspace lint, root ESLint, and Ruff all exited 0. |
| `pnpm format:check` | PASS | Prettier and Ruff formatting checks exited 0. |
| `pnpm typecheck` | PASS | Workspace TypeScript, Playwright TypeScript, and mypy across 20 Python sources exited 0. |
| `pnpm test` | PASS | 13 UI tests, 3 brand tests, and 37 selected Python tests passed; 1 integration test was deselected by the command's marker. |
| `pnpm build` | PASS | Marketing, hotel, and admin Next.js production builds completed. |
| `pnpm security:scan` | PASS | Tracked-file secret scan found no supported patterns; npm and Python audits found no known vulnerabilities; SBOM generation completed. |
| `pnpm test:integration` | PASS | 1 live PostgreSQL/Redis dependency test passed; 37 non-integration tests were deselected. |
| `pnpm test:e2e` | PASS | 6 Chromium journeys passed across three application shells. |
| `uv run pytest tests/repository/test_documentation_manifest_refresh.py -q` | PASS | The focused manifest-refresh contract passed; its four tests cover exact reconciliation, non-mutating drift checks, present-brand enforcement, and wrapper forwarding. |
| `pnpm bootstrap` | PASS | Frozen installs, Compose health, object-store initialization, migration, and synthetic seed completed; five local URLs were printed. |
| `pnpm load:test` | PASS | 250 bounded HTTP requests completed with zero failures. |

No command in this table is marked PASS unless it was run locally. POSIX syntax was checked with Git's `sh`, and the CI security job executed the POSIX SBOM wrapper successfully on Ubuntu. The broader setup and maintenance wrappers remain contract-tested rather than end-to-end executed on this Windows host.

## GitHub CI evidence

[GitHub Actions run 29352029841](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29352029841) completed successfully for commit `5021544c45f8ec588ba8c967f995cef3e4341ae9`:

- Repository integrity: PASS in 41 seconds.
- Quality and build: PASS in 1 minute 44 seconds.
- Security and SBOM: PASS in 45 seconds, including artifact upload.
- Integration and browser acceptance: PASS in 2 minutes 31 seconds.
- GitGuardian Security Checks: PASS.

## Security and software inventory

- Secret scan: zero supported secret-pattern findings in Git-tracked files.
- JavaScript audit: no known vulnerabilities at the moderate threshold after the pinned PostCSS override.
- Python audit: no known vulnerabilities; the local unpublished `stayza-backend` package was correctly reported as not auditable through PyPI.
- JavaScript CycloneDX SBOM: 577 components.
- Python CycloneDX SBOM: 90 components.
- SBOM files are generated under ignored `artifacts/` and uploaded by CI rather than committed.

## Migration evidence

- Initial current revision: `0001_platform_metadata (head)`.
- `uv run alembic downgrade -1`: exit 0; the only Milestone 0 revision was removed.
- `uv run alembic upgrade head`: exit 0.
- Final current revision: `0001_platform_metadata (head)`.
- `pnpm seed`: exit 0 after reapplication; only guarded, synthetic local data was written.
- Backfill: none.

## Safe health response examples

These responses were captured from the real local API after PostgreSQL, Redis, and object storage reported healthy. Latency fields are observations, not budgets.

```text
/health/live {"service":"stayza-backend","status":"live","version":"0.0.0"}
/health/ready {"status":"ready","checks":[{"name":"database","status":"up","latency_ms":89},{"name":"redis","status":"up","latency_ms":18}]}
/health/database {"name":"database","status":"up","latency_ms":7}
/health/redis {"name":"redis","status":"up","latency_ms":1}
/health/providers {"mode":"simulated","status":"up","providers":["telephony","stt","tts","llm","whatsapp","email","sms","guest_payment","platform_billing","object_storage","n8n_callback"]}
```

The responses expose no DSN, credential, hostname, stack trace, or raw provider error. Provider status is explicitly simulated.

## Browser, accessibility, and screenshot evidence

Playwright ran one worker against the marketing, hotel, and admin shells. It verified hydration, titles, visible synthetic-data labeling, all three theme controls, no Next.js error overlay, no console warnings/errors, reduced-motion behavior, and no horizontal overflow at 360 px.

Automated Axe scans covered all 9 application/theme combinations and found zero serious or critical violations. The 9 desktop screenshots are 1440x900:

- `marketing-cloud-light.png`, `marketing-warm-horizon-sunset.png`, `marketing-midnight-stay-dark.png`
- `hotel-cloud-light.png`, `hotel-warm-horizon-sunset.png`, `hotel-midnight-stay-dark.png`
- `admin-cloud-light.png`, `admin-warm-horizon-sunset.png`, `admin-midnight-stay-dark.png`

The responsive screenshots `marketing-mobile-dark.png`, `hotel-mobile-dark.png`, and `admin-mobile-dark.png` are 360x800. Runtime images are generated in `docs/implementation/evidence/milestone-00/runtime/` and remain ignored; `.gitkeep` preserves the evidence location.

## Bounded health smoke

This is a Milestone 0 HTTP smoke, not the later production voice/load gate.

| Path | Count | Failures | Median | p95 |
|---|---:|---:|---:|---:|
| `/health/live` | 200 | 0 | 234.75 ms | 559.89 ms |
| `/health/ready` | 50 | 0 | 101.15 ms | 859.04 ms |

## Coverage gaps and recommendation

- GitHub CI is green for the recorded implementation commit; require the final review head to remain green before merge.
- Browser automation currently covers Chromium only. Add Firefox/WebKit coverage when the product browser-support policy is approved.
- A responsible human still needs to complete the manual keyboard order, visible-focus, 200% text zoom, and screen-reader review. Automated 360 px and reduced-motion checks do not replace that gate.
- No authentication, tenancy, booking, payment, real provider, or production behavior exists in Milestone 0; later quality gates for those domains are not claimed.
- Code-coverage thresholds and production SLO/load evidence are later gates. The present load result is a bounded local health smoke only.

**Recommendation:** Milestone 1 may begin on a separate stacked branch. Keep `main` unchanged until the project owner authorizes the deferred merge, and require fresh CI and milestone-specific evidence for every stacked phase.
