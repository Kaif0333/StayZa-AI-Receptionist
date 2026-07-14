# Milestone 0 Acceptance Report

**Evidence date:** 14 July 2026

**CI-validated implementation commit:** `5021544c45f8ec588ba8c967f995cef3e4341ae9`

**Overall state:** Awaiting manual accessibility and responsible-human review. Milestone 1 remains blocked.

## Exit-criterion map

| Milestone 0 criterion | State | Evidence |
|---|---|---|
| One command starts local stack | LOCAL PASS | `pnpm bootstrap` completed frozen installs, healthy Compose dependencies, private object-store bucket initialization, migration, and synthetic seed, then printed Marketing `:3000`, Hotel `:3001`, Admin `:3002`, API `:8000`, and MinIO `:9001` URLs. |
| CI passes | PASS | [GitHub Actions run 29352029841](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29352029841) passed repository integrity, quality/build, security/SBOM, and integration/browser acceptance for commit `5021544c45f8ec588ba8c967f995cef3e4341ae9`; GitGuardian also passed. |
| Three theme shells render | LOCAL PASS | 9 desktop screenshots cover three applications by three themes; 3 mobile screenshots and 6 Playwright journeys cover responsive/reduced-motion behavior. Axe reported zero serious or critical findings in all 9 theme combinations. |
| API/database health visible | LOCAL PASS | All five health endpoints returned safe responses; the live dependency integration test passed against PostgreSQL and Redis; migration downgrade/reapply passed. |

The PASS labels above are not final milestone acceptance. Manual accessibility review and responsible-human approval remain blocking.

## Bootstrap transcript summary

```text
StayZa local dependencies and synthetic data are ready.
Run pnpm dev, then open:
  Marketing: http://localhost:3000
  Hotel:     http://localhost:3001
  Admin:     http://localhost:3002
  API:       http://localhost:8000
  MinIO:     http://localhost:9001
```

Docker reported PostgreSQL, Redis, and MinIO healthy; the `stayza-local` bucket was created with private access.

## Impact assessment

- **Security and tenant impact:** No authentication, authorization, tenant selection, cross-tenant access, or product-domain mutation is introduced. No tenant or guest data is accepted. Health payloads do not expose credentials or internal connection details.
- **Privacy impact:** Repository fixtures, provider responses, and seed records are synthetic and local-only. No real hotel, staff, or guest personal data is present.
- **Migration and backfill:** `public.platform_metadata` is the only production-shaped table. `dev_seed.scenarios` is local-only and guarded by `APP_ENV=local`. There is no backfill.
- **Provider impact:** Telephony, STT, TTS, LLM, messaging, payment, billing, object-storage authority, and n8n callbacks are deterministic simulators. Their status is not evidence of external-provider availability.

## Rollback and disable path

- Stop application processes and local dependencies: `pnpm stop` or `make stop`.
- Roll back the migration: `uv run alembic downgrade base`.
- Revert a failing task commit without rewriting shared history.
- Destructive local-only reset, when explicitly intended: `pnpm reset -- --confirm-local-reset`.
- Preserve named volumes unless the explicit local reset is approved. No production rollback applies because Milestone 0 deploys nothing.

## Known limitations and declared gaps

- Five approved brand derivatives remain unavailable. The shells use only byte-preserved received JPG references and do not claim or depend on those derivatives.
- Two historical documentation audit reports remain unavailable in the received workspace and stay declared in the documentation manifest.
- Several machine catalogs intentionally describe future modules outside Milestone 0; they are specifications, not implemented behavior.
- No production provider credentials, cloud environment, production secrets, or real provider integrations are configured.
- No authentication, tenant isolation, booking, inventory, payment, billing, voice runtime, analytics, or operational product behavior is implemented.
- Manual keyboard order, visible-focus, 200% text zoom, and screen-reader review remain required before responsible-human acceptance.
- The final review head must retain green CI before merge; the recorded implementation run is green.

## Reviewer decision

- **Reviewer:** Awaiting responsible human review
- **Decision:** Not yet accepted
- **GitHub Actions run:** PASS — [run 29352029841](https://github.com/Kaif0333/StayZa-AI-Receptionist/actions/runs/29352029841), commit `5021544c45f8ec588ba8c967f995cef3e4341ae9`
- **Manual accessibility review:** Pending
- **Approval date:** Pending
- **Approval notes:** Milestone 1 must not begin until the reviewer completes the manual accessibility checks and explicitly accepts this evidence. The final review head must remain green before merge.
