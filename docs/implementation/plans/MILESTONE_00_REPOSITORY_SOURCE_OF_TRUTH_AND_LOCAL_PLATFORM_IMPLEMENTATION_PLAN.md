# Milestone 0 Repository, Source of Truth, and Local Platform Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

**Goal:** Build a reproducible StayZa monorepo and local platform whose dependencies start with one command, whose FastAPI health/readiness contracts prove PostgreSQL and Redis connectivity, and whose three Next.js applications render the approved Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark shells.

**Architecture:** Use a pnpm/Turborepo workspace for three Next.js App Router applications and shared TypeScript packages, plus one uv-managed FastAPI modular-monolith package reused by future API, worker, and scheduler entry points. Docker Compose owns local PostgreSQL, Redis, and MinIO only; application processes run through pinned workspace commands so local development and CI exercise the same lockfiles. A local-only dev_seed PostgreSQL schema stores the deterministic demo scenario without creating premature Milestone 1–5 production domain tables.

**Tech Stack:** Node.js 24.18.0 LTS, pnpm 11.13.0, TypeScript 6.0.3, Next.js 16.2.10, React 19.2.7, Tailwind CSS 4.3.2, Vitest 4.1.10, Playwright 1.61.1, Python 3.13.14, uv 0.11.28, FastAPI 0.139.0, SQLAlchemy 2.0.51, Alembic 1.18.5, PostgreSQL 18.4, Redis 8.6.4, MinIO RELEASE.2025-09-07T16-13-09Z, Docker Compose, GitHub Actions.

## Global Constraints

- Implement Milestone 0 only; do not begin authentication, tenancy, room inventory, booking, payment, voice, messaging, n8n, or production deployment behavior.
- The canonical Master Bible must retain SHA-256 50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566.
- TypeScript uses strict mode and Python uses complete type checking for implementation modules.
- All direct JavaScript and Python dependencies are exact-version pinned and both lockfiles are committed.
- No production credentials, real guest data, external provider calls, or claims of provider success are permitted.
- PostgreSQL and Redis are required readiness dependencies; liveness must not depend on either.
- All provider states in Milestone 0 are deterministic simulators and must be labeled simulated in API responses.
- Brand originals remain byte-identical under packages/brand/source/drive-originals; unavailable derivatives must not be reconstructed or claimed present.
- UI colors are consumed through semantic tokens; feature components must not contain theme hex values.
- Theme controls use an icon plus visible text, preserve keyboard operation, respect reduced motion, and target WCAG 2.2 AA.
- Local demo data is synthetic and contains one organization, one property, two floors, ten rooms, three room types, rates, taxes, policies, three staff roles, sample enquiries, one sample booking, and sample calls.
- Every critical implementation step follows red, green, refactor and ends with focused validation.
- No production deployment, provider replacement, official logo replacement, language activation, privacy-policy change, or secret rotation is authorized by this plan.

## Version and Image Lock

The dependency snapshot was checked on 14 July 2026 against the official Node.js, Next.js, Python/PyPI, pnpm/npm, uv, PostgreSQL, and Docker Hub sources.

| Component | Pin |
|---|---|
| Node.js | 24.18.0 |
| Python | 3.13.14 |
| pnpm | 11.13.0 |
| uv | 0.11.28 |
| node image | node:24.18.0-bookworm-slim@sha256:6f7b03f7c2c8e2e784dcf9295400527b9b1270fd37b7e9a7285cf83b6951452d |
| python image | python:3.13.14-slim-bookworm@sha256:9d7f287598e1a5a978c015ee176d8216435aaf335ed69ac3c38dd1bbb10e8d64 |
| PostgreSQL | postgres:18.4-bookworm@sha256:7cfd7f5e307dbd8cf5d88761b22934c042a749362c0ab7efc41805572d58b3a3 |
| Redis | redis:8.6.4@sha256:aa6acc8e590894b180ebc89fdb701e9dd64fdd33cde018e4b6bf170d4fc3bbe9 |
| MinIO | minio/minio:RELEASE.2025-09-07T16-13-09Z@sha256:14cea493d9a34af32f524e538b8346cf79f3321eff8e708c1e2960462bd8936e |
| MinIO client | minio/mc:RELEASE.2025-08-13T08-35-41Z@sha256:a7fe349ef4bd8521fb8497f55c6042871b2ae640607cf99d9bede5e9bdf11727 |

Runtime sources:

- https://nodejs.org/en/about/previous-releases
- https://nextjs.org/docs/app/guides/upgrading/version-16
- https://www.python.org/downloads/
- https://docs.astral.sh/uv/getting-started/installation/
- https://www.postgresql.org/support/versioning/

## Ports and Local URLs

| Service | URL or port |
|---|---|
| Marketing web | http://localhost:3000 |
| Hotel web | http://localhost:3001 |
| Admin web | http://localhost:3002 |
| Backend API | http://localhost:8000 |
| OpenAPI | http://localhost:8000/docs |
| PostgreSQL | localhost:5432 |
| Redis | localhost:6379 |
| MinIO S3 | http://localhost:9000 |
| MinIO console | http://localhost:9001 |

## File Responsibility Map

| Area | Files | Responsibility |
|---|---|---|
| Toolchain | .node-version, .python-version, package.json, pnpm-workspace.yaml, pnpm-lock.yaml, pyproject.toml, uv.lock, turbo.json | Exact runtime, dependency, workspace, and task graph contracts |
| Commands | Makefile, scripts/platform.mjs, scripts/bootstrap-uv.ps1, scripts/bootstrap-uv.sh, .codex/setup.ps1, .codex/setup.sh, .codex/maintenance.ps1, .codex/maintenance.sh | Cross-platform bootstrap, dev, test, build, reset, security, migration, seed, and maintenance commands |
| Local services | .env.example, compose.yaml | Pinned PostgreSQL, Redis, MinIO, health checks, volumes, and local-only credentials |
| Backend | services/backend/src/stayza | FastAPI app, configuration, dependency probes, health responses, simulator registry |
| Migrations | alembic.ini, services/backend/alembic | Platform metadata migration and migration lifecycle |
| Synthetic seed | packages/test-data, services/backend/scripts/seed_local.py | Versioned no-PII demo scenario and local-only dev_seed storage |
| Brand | packages/brand/src, packages/brand/tests | Verified source-asset exports and manifest/hash enforcement |
| Tokens/UI | machine/design-tokens.json, packages/ui | Complete semantic token contract, generated CSS, theme provider, selector, and shell |
| Applications | apps/marketing-web, apps/hotel-web, apps/admin-web | Three minimal Next.js shells and theme-preview routes |
| Tests | tests/repository, tests/integration, tests/e2e, tests/load | Repository, dependency, API, visual/accessibility, and health-load contracts |
| CI/security | .github/workflows/ci.yml, scripts/security | Pinned CI actions, lint/type/test/build/security gates, and SBOM generation |
| Evidence | docs/implementation/evidence/milestone-00, docs/implementation/status.md | Acceptance output, screenshots, test report, risk/rollback record, reviewer gate |

---

### Task 1: Lock the toolchain and root workspace

**Files:**

- Create: .node-version
- Create: .python-version
- Create: package.json
- Create: pnpm-workspace.yaml
- Create: turbo.json
- Create: pyproject.toml
- Generate: pnpm-lock.yaml
- Generate: uv.lock
- Create: tests/repository/test_repository_contract.py
- Modify: .editorconfig
- Modify: .gitattributes
- Modify: .gitignore

**Interfaces:**

- Consumes: the version and repository contracts in the Global Constraints section.
- Produces: Node 24.18.0, Python 3.13.14, pnpm 11.13.0, uv 0.11.28, workspace package globs, and root task names used by every later task.

**Execution correction (14 July 2026):** The first isolated Windows checkout
proved that `.editorconfig`, `.gitattributes`, and `.gitignore` were being
materialized with CRLF despite the byte-level documentation manifest. The
repository contract now requires `* text=auto eol=lf`, verifies those root
files contain no CRLF bytes, and explicitly allowlists only `libxmljs2` for the
SBOM tool's pinned native build. Corepack's shim is installed under ignored
`.tools/bin` because the system Node directory is not writable without
administrator privileges.

- [x] **Step 1: Write the failing repository-contract test**

Create tests/repository/test_repository_contract.py:

~~~python
from __future__ import annotations

import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class RepositoryContractTest(unittest.TestCase):
    def test_runtime_and_workspace_files_are_pinned(self) -> None:
        self.assertEqual((ROOT / ".node-version").read_text().strip(), "24.18.0")
        self.assertEqual((ROOT / ".python-version").read_text().strip(), "3.13.14")

        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(package["packageManager"].split("+", 1)[0], "pnpm@11.13.0")
        self.assertEqual(package["engines"]["node"], "24.18.0")

        workspace = (ROOT / "pnpm-workspace.yaml").read_text(encoding="utf-8")
        for member in ("apps/*", "packages/*"):
            self.assertIn(member, workspace)

        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('requires-python = "==3.13.14"', pyproject)

    def test_required_lockfiles_exist(self) -> None:
        self.assertTrue((ROOT / "pnpm-lock.yaml").is_file())
        self.assertTrue((ROOT / "uv.lock").is_file())


if __name__ == "__main__":
    unittest.main()
~~~

- [x] **Step 2: Run the test and confirm the expected red state**

Run:

~~~powershell
python -m unittest tests.repository.test_repository_contract -v
~~~

Expected: FAIL because .node-version, .python-version, package.json, and the lockfiles do not exist.

- [x] **Step 3: Create the pinned root configuration**

Create .node-version:

~~~text
24.18.0
~~~

Create .python-version:

~~~text
3.13.14
~~~

Create pnpm-workspace.yaml:

~~~yaml
packages:
  - apps/*
  - packages/*

catalog:
  next: 16.2.10
  react: 19.2.7
  react-dom: 19.2.7
  typescript: 6.0.3
  tailwindcss: 4.3.2
  "@tailwindcss/postcss": 4.3.2
  postcss: 8.5.19
  eslint: 9.39.5
  eslint-config-next: 16.2.10
  prettier: 3.9.5
  vitest: 4.1.10
  "@vitest/coverage-v8": 4.1.10
  "@testing-library/react": 16.3.2
  "@testing-library/jest-dom": 6.9.1
  "@testing-library/user-event": 14.6.1
  "@playwright/test": 1.61.1
  "@axe-core/playwright": 4.12.1
  next-intl: 4.13.2
  lucide-react: 1.24.0
  clsx: 2.1.1
  tailwind-merge: 3.6.0
  zod: 4.4.3
  "@types/node": 24.13.3
  "@types/react": 19.2.17
  "@types/react-dom": 19.2.3
  "@radix-ui/react-toggle-group": 1.1.15
  "@radix-ui/react-slot": 1.3.0
  class-variance-authority: 0.7.1
  jsdom: 29.1.1
~~~

Create package.json:

~~~json
{
  "name": "stayza",
  "version": "0.0.0",
  "private": true,
  "packageManager": "pnpm@11.13.0",
  "engines": {
    "node": "24.18.0"
  },
  "scripts": {
    "dev": "node scripts/platform.mjs dev",
    "bootstrap": "node scripts/platform.mjs bootstrap",
    "stop": "node scripts/platform.mjs stop",
    "reset": "node scripts/platform.mjs reset",
    "lint": "turbo run lint && uv run ruff check .",
    "format:check": "prettier --check . && uv run ruff format --check .",
    "typecheck": "turbo run typecheck && uv run mypy services/backend/src services/backend/tests",
    "test": "turbo run test && uv run pytest",
    "test:unit": "turbo run test:unit && uv run pytest -m unit",
    "test:integration": "node scripts/platform.mjs test-integration",
    "test:e2e": "node scripts/platform.mjs test-e2e",
    "test:voice": "node scripts/platform.mjs test-voice",
    "migrate": "uv run alembic upgrade head",
    "migration:down": "uv run alembic downgrade -1",
    "seed": "uv run python services/backend/scripts/seed_local.py",
    "build": "turbo run build",
    "security:scan": "node scripts/platform.mjs security-scan",
    "load:test": "node scripts/platform.mjs load-test"
  },
  "devDependencies": {
    "@cyclonedx/cyclonedx-npm": "6.0.0",
    "@playwright/test": "catalog:",
    "concurrently": "10.0.3",
    "eslint": "catalog:",
    "prettier": "catalog:",
    "turbo": "2.10.5",
    "typescript": "catalog:"
  }
}
~~~

Create turbo.json:

~~~json
{
  "$schema": "https://turborepo.com/schema.json",
  "ui": "stream",
  "tasks": {
    "dev": {
      "cache": false,
      "persistent": true
    },
    "lint": {
      "dependsOn": ["^lint"]
    },
    "typecheck": {
      "dependsOn": ["^typecheck"]
    },
    "test": {
      "dependsOn": ["^build"],
      "outputs": ["coverage/**"]
    },
    "test:unit": {
      "dependsOn": ["^build"],
      "outputs": ["coverage/**"]
    },
    "build": {
      "dependsOn": ["^build"],
      "outputs": [".next/**", "dist/**", "!.next/cache/**"]
    }
  }
}
~~~

Create pyproject.toml:

~~~toml
[build-system]
requires = ["hatchling==1.31.0"]
build-backend = "hatchling.build"

[project]
name = "stayza-backend"
version = "0.0.0"
requires-python = "==3.13.14"
dependencies = [
  "alembic==1.18.5",
  "asyncpg==0.31.0",
  "fastapi==0.139.0",
  "httpx==0.28.1",
  "pydantic-settings==2.14.2",
  "redis==8.0.1",
  "sqlalchemy==2.0.51",
  "uvicorn[standard]==0.51.0"
]

[dependency-groups]
dev = [
  "cyclonedx-bom==7.3.0",
  "mypy==2.3.0",
  "pip-audit==2.10.1",
  "pytest==9.1.1",
  "pytest-asyncio==1.4.0",
  "pytest-cov==7.1.0",
  "ruff==0.15.21"
]

[tool.hatch.build.targets.wheel]
packages = ["services/backend/src/stayza"]

[tool.pytest.ini_options]
addopts = "-ra --strict-config --strict-markers"
asyncio_mode = "auto"
testpaths = ["services/backend/tests", "tests"]
markers = [
  "unit: isolated tests without network or containers",
  "integration: tests requiring local dependencies"
]

[tool.ruff]
line-length = 100
target-version = "py313"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "ASYNC", "S"]

[tool.mypy]
python_version = "3.13"
strict = true
packages = ["stayza"]
mypy_path = "services/backend/src"
~~~

Append these generated/local paths to .gitignore:

~~~gitignore
.pnpm-store/
.turbo/
.tools/
.uv-cache/
artifacts/
docs/implementation/evidence/milestone-00/runtime/
~~~

- [x] **Step 4: Generate exact lockfiles**

Run:

~~~powershell
corepack enable
corepack prepare pnpm@11.13.0 --activate
pnpm install
uv lock --python 3.13.14
~~~

Expected: pnpm-lock.yaml and uv.lock are created; neither command resolves an unpinned direct dependency.

- [x] **Step 5: Run the repository contract**

Run:

~~~powershell
python -m unittest tests.repository.test_repository_contract -v
~~~

Expected: 2 tests pass.

- [x] **Step 6: Commit**

~~~bash
git add .node-version .python-version .gitignore package.json pnpm-workspace.yaml pnpm-lock.yaml turbo.json pyproject.toml uv.lock tests/repository/test_repository_contract.py
git commit -m "build: pin milestone zero toolchain"
~~~

### Task 2: Define local PostgreSQL, Redis, and object storage

**Files:**

- Create: .env.example
- Create: compose.yaml
- Create: tests/repository/test_compose_contract.py

**Interfaces:**

- Consumes: Docker Compose and the fixed ports in this plan.
- Produces: service names postgres, redis, minio, and minio-init; Docker health states; stayza-local object bucket; DATABASE_URL and REDIS_URL used by the backend.

**Execution correction (14 July 2026):** Docker Compose treats an exited
one-shot service as a failed `up -d --wait` operation even when that service
exits with code 0. `minio-init` therefore belongs to the `bootstrap` profile:
the three long-running dependencies are health-waited first, then the
initializer is run explicitly and must exit successfully.

- [x] **Step 1: Write the failing Compose contract test**

Create tests/repository/test_compose_contract.py:

~~~python
from __future__ import annotations

import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class ComposeContractTest(unittest.TestCase):
    def test_compose_configuration_is_valid(self) -> None:
        result = subprocess.run(
            ["docker", "compose", "--env-file", ".env.example", "config", "--quiet"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_required_services_and_digests_are_present(self) -> None:
        compose = (ROOT / "compose.yaml").read_text(encoding="utf-8")
        for service in ("postgres:", "redis:", "minio:", "minio-init:"):
            self.assertIn(service, compose)
        for digest in (
            "7cfd7f5e307dbd8cf5d88761b22934c042a749362c0ab7efc41805572d58b3a3",
            "aa6acc8e590894b180ebc89fdb701e9dd64fdd33cde018e4b6bf170d4fc3bbe9",
            "14cea493d9a34af32f524e538b8346cf79f3321eff8e708c1e2960462bd8936e",
            "a7fe349ef4bd8521fb8497f55c6042871b2ae640607cf99d9bede5e9bdf11727",
        ):
            self.assertIn(digest, compose)


if __name__ == "__main__":
    unittest.main()
~~~

- [x] **Step 2: Verify the red state**

Run:

~~~powershell
python -m unittest tests.repository.test_compose_contract -v
~~~

Expected: FAIL because .env.example and compose.yaml do not exist.

- [x] **Step 3: Create safe local configuration**

Create .env.example:

~~~dotenv
APP_NAME=StayZa
APP_ENV=local
APP_VERSION=0.0.0
DEFAULT_LOCALE=en-IN
PUBLIC_MARKETING_URL=http://localhost:3000
PUBLIC_HOTEL_URL=http://localhost:3001
PUBLIC_ADMIN_URL=http://localhost:3002
PUBLIC_API_URL=http://localhost:8000
POSTGRES_DB=stayza_local
POSTGRES_USER=stayza_local
POSTGRES_PASSWORD=stayza-local-postgres-only
DATABASE_URL=postgresql+asyncpg://stayza_local:stayza-local-postgres-only@localhost:5432/stayza_local
REDIS_PASSWORD=stayza-local-redis-only
REDIS_URL=redis://:stayza-local-redis-only@localhost:6379/0
MINIO_ROOT_USER=stayza_local
MINIO_ROOT_PASSWORD=stayza-local-minio-only
OBJECT_STORAGE_ENDPOINT=http://localhost:9000
OBJECT_STORAGE_BUCKET=stayza-local
OBJECT_STORAGE_ACCESS_KEY=stayza_local
OBJECT_STORAGE_SECRET_KEY=stayza-local-minio-only
PROVIDER_MODE=simulated
LOG_LEVEL=INFO
~~~

Create compose.yaml:

~~~yaml
name: stayza-local

services:
  postgres:
    image: postgres:18.4-bookworm@sha256:7cfd7f5e307dbd8cf5d88761b22934c042a749362c0ab7efc41805572d58b3a3
    environment:
      POSTGRES_DB: stayza_local
      POSTGRES_USER: stayza_local
      POSTGRES_PASSWORD: stayza-local-postgres-only
    ports:
      - "5432:5432"
    volumes:
      - stayza-postgres:/var/lib/postgresql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U stayza_local -d stayza_local"]
      interval: 5s
      timeout: 3s
      retries: 20
    restart: unless-stopped

  redis:
    image: redis:8.6.4@sha256:aa6acc8e590894b180ebc89fdb701e9dd64fdd33cde018e4b6bf170d4fc3bbe9
    command: ["redis-server", "--appendonly", "yes", "--requirepass", "stayza-local-redis-only"]
    ports:
      - "6379:6379"
    volumes:
      - stayza-redis:/data
    healthcheck:
      test: ["CMD", "redis-cli", "-a", "stayza-local-redis-only", "ping"]
      interval: 5s
      timeout: 3s
      retries: 20
    restart: unless-stopped

  minio:
    image: minio/minio:RELEASE.2025-09-07T16-13-09Z@sha256:14cea493d9a34af32f524e538b8346cf79f3321eff8e708c1e2960462bd8936e
    command: ["server", "/data", "--console-address", ":9001"]
    environment:
      MINIO_ROOT_USER: stayza_local
      MINIO_ROOT_PASSWORD: stayza-local-minio-only
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - stayza-minio:/data
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 5s
      timeout: 3s
      retries: 20
    restart: unless-stopped

  minio-init:
    image: minio/mc:RELEASE.2025-08-13T08-35-41Z@sha256:a7fe349ef4bd8521fb8497f55c6042871b2ae640607cf99d9bede5e9bdf11727
    depends_on:
      minio:
        condition: service_healthy
    entrypoint:
      - /bin/sh
      - -c
      - >
        mc alias set local http://minio:9000 stayza_local stayza-local-minio-only &&
        mc mb --ignore-existing local/stayza-local &&
        mc anonymous set none local/stayza-local
    restart: "no"

volumes:
  stayza-postgres:
  stayza-redis:
  stayza-minio:
~~~

- [x] **Step 4: Validate and start dependencies**

Run:

~~~powershell
docker compose --env-file .env.example config --quiet
docker compose --env-file .env.example up -d --wait
docker compose --env-file .env.example run --rm minio-init
docker compose ps
~~~

Expected: postgres, redis, and minio report healthy; minio-init exits with code 0.

- [x] **Step 5: Run the Compose contract**

~~~powershell
python -m unittest tests.repository.test_compose_contract -v
~~~

Expected: 2 tests pass.

- [x] **Step 6: Verify rollback**

Run:

~~~powershell
docker compose down
docker compose ps
~~~

Expected: no running StayZa Compose services; named volumes remain intact.

- [x] **Step 7: Commit**

~~~bash
git add .env.example compose.yaml tests/repository/test_compose_contract.py
git commit -m "build: add pinned local dependencies"
~~~

### Task 3: Implement FastAPI liveness and dependency health

**Files:**

- Create: services/backend/src/stayza/__init__.py
- Create: services/backend/src/stayza/config.py
- Create: services/backend/src/stayza/infrastructure/database.py
- Create: services/backend/src/stayza/infrastructure/redis.py
- Create: services/backend/src/stayza/health/models.py
- Create: services/backend/src/stayza/health/service.py
- Create: services/backend/src/stayza/health/router.py
- Create: services/backend/src/stayza/main.py
- Create: services/backend/tests/unit/test_health_service.py
- Create: services/backend/tests/unit/test_health_api.py

**Interfaces:**

- Consumes: DATABASE_URL, REDIS_URL, APP_NAME, APP_VERSION, and APP_ENV.
- Produces: GET /health/live, /health/ready, /health/database, /health/redis, and a HealthProbe protocol reused by real dependency probes and tests.

**Execution hardening (14 July 2026):** API tests use `httpx.ASGITransport`
instead of FastAPI's deprecated TestClient compatibility layer. The application
lifespan closes Redis and SQLAlchemy resources deterministically, and strict
typing uses explicit casts at Starlette's dynamic `app.state` boundary.

- [x] **Step 1: Write failing health-service tests**

Create services/backend/tests/unit/test_health_service.py:

~~~python
from __future__ import annotations

import pytest

from stayza.health.models import CheckStatus
from stayza.health.service import HealthService


class FakeProbe:
    def __init__(self, name: str, healthy: bool) -> None:
        self.name = name
        self.healthy = healthy

    async def check(self) -> CheckStatus:
        return CheckStatus(
            name=self.name,
            status="up" if self.healthy else "down",
            latency_ms=1,
        )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_readiness_is_ready_when_required_dependencies_are_up() -> None:
    service = HealthService(FakeProbe("database", True), FakeProbe("redis", True))
    result = await service.readiness()
    assert result.status == "ready"
    assert [check.name for check in result.checks] == ["database", "redis"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_readiness_is_not_ready_when_a_dependency_is_down() -> None:
    service = HealthService(FakeProbe("database", True), FakeProbe("redis", False))
    result = await service.readiness()
    assert result.status == "not_ready"
~~~

Create services/backend/tests/unit/test_health_api.py:

~~~python
from __future__ import annotations

from fastapi.testclient import TestClient

from stayza.main import create_app


def test_liveness_has_stable_safe_payload() -> None:
    client = TestClient(create_app())
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {
        "service": "stayza-backend",
        "status": "live",
        "version": "0.0.0",
    }
~~~

- [x] **Step 2: Verify the red state**

Run:

~~~powershell
uv sync --all-groups
uv run pytest services/backend/tests/unit/test_health_service.py services/backend/tests/unit/test_health_api.py -v
~~~

Expected: collection fails because stayza.health and stayza.main do not exist.

- [x] **Step 3: Implement typed health models and orchestration**

Create services/backend/src/stayza/health/models.py:

~~~python
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict


class CheckStatus(BaseModel):
    model_config = ConfigDict(frozen=True)

    name: str
    status: Literal["up", "down"]
    latency_ms: int


class ReadinessStatus(BaseModel):
    model_config = ConfigDict(frozen=True)

    status: Literal["ready", "not_ready"]
    checks: list[CheckStatus]
~~~

Create services/backend/src/stayza/health/service.py:

~~~python
from __future__ import annotations

import asyncio
from typing import Protocol

from stayza.health.models import CheckStatus, ReadinessStatus


class HealthProbe(Protocol):
    name: str

    async def check(self) -> CheckStatus:
        raise NotImplementedError


class HealthService:
    def __init__(self, database: HealthProbe, redis: HealthProbe) -> None:
        self._database = database
        self._redis = redis

    async def readiness(self) -> ReadinessStatus:
        checks = list(
            await asyncio.gather(self._database.check(), self._redis.check())
        )
        ready = all(check.status == "up" for check in checks)
        return ReadinessStatus(
            status="ready" if ready else "not_ready",
            checks=checks,
        )
~~~

- [x] **Step 4: Implement configuration and real probes**

Create services/backend/src/stayza/config.py:

~~~python
from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "StayZa"
    app_env: Literal["local", "test", "staging", "production"] = "local"
    app_version: str = "0.0.0"
    database_url: str = (
        "postgresql+asyncpg://stayza_local:"
        "stayza-local-postgres-only@localhost:5432/stayza_local"
    )
    redis_url: str = "redis://:stayza-local-redis-only@localhost:6379/0"
    provider_mode: Literal["simulated"] = "simulated"


@lru_cache
def get_settings() -> Settings:
    return Settings()
~~~

Create services/backend/src/stayza/infrastructure/database.py:

~~~python
from __future__ import annotations

from time import perf_counter

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from stayza.health.models import CheckStatus


class DatabaseProbe:
    name = "database"

    def __init__(self, engine: AsyncEngine) -> None:
        self._engine = engine

    async def check(self) -> CheckStatus:
        started = perf_counter()
        try:
            async with self._engine.connect() as connection:
                await connection.execute(text("SELECT 1"))
            status = "up"
        except Exception:
            status = "down"
        latency = max(0, round((perf_counter() - started) * 1000))
        return CheckStatus(name=self.name, status=status, latency_ms=latency)


def create_database_engine(url: str) -> AsyncEngine:
    return create_async_engine(url, pool_pre_ping=True)
~~~

Create services/backend/src/stayza/infrastructure/redis.py:

~~~python
from __future__ import annotations

from time import perf_counter

from redis.asyncio import Redis

from stayza.health.models import CheckStatus


class RedisProbe:
    name = "redis"

    def __init__(self, client: Redis) -> None:
        self._client = client

    async def check(self) -> CheckStatus:
        started = perf_counter()
        try:
            await self._client.ping()
            status = "up"
        except Exception:
            status = "down"
        latency = max(0, round((perf_counter() - started) * 1000))
        return CheckStatus(name=self.name, status=status, latency_ms=latency)


def create_redis_client(url: str) -> Redis:
    return Redis.from_url(url, decode_responses=True)
~~~

- [x] **Step 5: Implement stable HTTP contracts**

Create services/backend/src/stayza/health/router.py:

~~~python
from __future__ import annotations

from fastapi import APIRouter, Request, Response, status

from stayza.health.models import CheckStatus, ReadinessStatus

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live")
async def live(request: Request) -> dict[str, str]:
    settings = request.app.state.settings
    return {
        "service": "stayza-backend",
        "status": "live",
        "version": settings.app_version,
    }


@router.get("/ready", response_model=ReadinessStatus)
async def ready(request: Request, response: Response) -> ReadinessStatus:
    result = await request.app.state.health.readiness()
    if result.status == "not_ready":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result


@router.get("/database", response_model=CheckStatus)
async def database(request: Request, response: Response) -> CheckStatus:
    result = await request.app.state.database_probe.check()
    if result.status == "down":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result


@router.get("/redis", response_model=CheckStatus)
async def redis(request: Request, response: Response) -> CheckStatus:
    result = await request.app.state.redis_probe.check()
    if result.status == "down":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result
~~~

Create services/backend/src/stayza/main.py:

~~~python
from __future__ import annotations

from fastapi import FastAPI

from stayza.config import Settings, get_settings
from stayza.health.router import router as health_router
from stayza.health.service import HealthService
from stayza.infrastructure.database import DatabaseProbe, create_database_engine
from stayza.infrastructure.redis import RedisProbe, create_redis_client


def create_app(settings: Settings | None = None) -> FastAPI:
    active = settings or get_settings()
    app = FastAPI(title="StayZa API", version=active.app_version)
    database_probe = DatabaseProbe(create_database_engine(active.database_url))
    redis_probe = RedisProbe(create_redis_client(active.redis_url))
    app.state.settings = active
    app.state.database_probe = database_probe
    app.state.redis_probe = redis_probe
    app.state.health = HealthService(database_probe, redis_probe)
    app.include_router(health_router)
    return app


app = create_app()
~~~

Create empty __init__.py files under stayza, health, and infrastructure.

- [x] **Step 6: Run unit checks**

~~~powershell
uv run pytest services/backend/tests/unit/test_health_service.py services/backend/tests/unit/test_health_api.py -v
uv run ruff check services/backend
uv run mypy services/backend/src
~~~

Expected: all tests, lint, and strict typing pass.

- [x] **Step 7: Commit**

~~~bash
git add services/backend
git commit -m "feat(platform): add typed health contracts"
~~~

### Task 4: Add migration and synthetic local seed contracts

**Files:**

- Create: alembic.ini
- Create: services/backend/alembic/env.py
- Create: services/backend/alembic/script.py.mako
- Create: services/backend/alembic/versions/0001_platform_metadata.py
- Create: packages/test-data/package.json
- Create: packages/test-data/demo-property.v1.json
- Create: services/backend/scripts/seed_local.py
- Create: services/backend/tests/unit/test_demo_seed.py

**Interfaces:**

- Consumes: DATABASE_URL and APP_ENV.
- Produces: public.platform_metadata for migration identity and local-only dev_seed.scenarios with scenario key stayza-demo-v1.
- Does not produce authentication, tenant authorization, room availability, booking, payment, or call-domain authority.

**Execution hardening (14 July 2026):** A subprocess test proves the seed
refuses every non-local environment before opening a database connection. The
seed disposes its engine in a `finally` block, the test-data workspace importer
is recorded in `pnpm-lock.yaml`, and migration validation confirms downgrade
drops only `public.platform_metadata` while repeat seeding keeps one scenario.

- [x] **Step 1: Write the failing seed contract**

Create services/backend/tests/unit/test_demo_seed.py:

~~~python
from __future__ import annotations

import json
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
FIXTURE = ROOT / "packages/test-data/demo-property.v1.json"


@pytest.mark.unit
def test_demo_property_has_required_synthetic_shape() -> None:
    payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert payload["scenario_key"] == "stayza-demo-v1"
    assert len(payload["organizations"]) == 1
    assert len(payload["properties"]) == 1
    assert len(payload["floors"]) == 2
    assert len(payload["room_types"]) == 3
    assert len(payload["rooms"]) == 10
    assert {staff["role"] for staff in payload["staff"]} == {
        "owner",
        "manager",
        "receptionist",
    }
    serialized = json.dumps(payload).lower()
    assert "@demo.stayza.local" in serialized
    assert "@gmail.com" not in serialized
    assert "aadhaar" not in serialized
~~~

- [x] **Step 2: Verify the red state**

~~~powershell
uv run pytest services/backend/tests/unit/test_demo_seed.py -v
~~~

Expected: FAIL because demo-property.v1.json does not exist.

- [x] **Step 3: Create the exact synthetic fixture**

Create packages/test-data/package.json:

~~~json
{
  "name": "@stayza/test-data",
  "version": "0.0.0",
  "private": true,
  "exports": {
    "./demo-property": "./demo-property.v1.json"
  }
}
~~~

Create packages/test-data/demo-property.v1.json:

~~~json
{
  "scenario_key": "stayza-demo-v1",
  "synthetic": true,
  "organizations": [
    {"id": "org_demo_001", "name": "StayZa Demo Hospitality"}
  ],
  "properties": [
    {
      "id": "prop_demo_001",
      "organization_id": "org_demo_001",
      "name": "StayZa Demo Hotel",
      "timezone": "Asia/Kolkata",
      "currency": "INR"
    }
  ],
  "floors": [
    {"id": "floor_demo_001", "property_id": "prop_demo_001", "name": "Ground Floor"},
    {"id": "floor_demo_002", "property_id": "prop_demo_001", "name": "First Floor"}
  ],
  "room_types": [
    {"id": "type_demo_standard", "name": "Standard", "max_adults": 2},
    {"id": "type_demo_deluxe", "name": "Deluxe", "max_adults": 3},
    {"id": "type_demo_suite", "name": "Suite", "max_adults": 4}
  ],
  "rooms": [
    {"id": "room_demo_001", "floor_id": "floor_demo_001", "room_type_id": "type_demo_standard", "number": "101"},
    {"id": "room_demo_002", "floor_id": "floor_demo_001", "room_type_id": "type_demo_standard", "number": "102"},
    {"id": "room_demo_003", "floor_id": "floor_demo_001", "room_type_id": "type_demo_deluxe", "number": "103"},
    {"id": "room_demo_004", "floor_id": "floor_demo_001", "room_type_id": "type_demo_deluxe", "number": "104"},
    {"id": "room_demo_005", "floor_id": "floor_demo_001", "room_type_id": "type_demo_suite", "number": "105"},
    {"id": "room_demo_006", "floor_id": "floor_demo_002", "room_type_id": "type_demo_standard", "number": "201"},
    {"id": "room_demo_007", "floor_id": "floor_demo_002", "room_type_id": "type_demo_standard", "number": "202"},
    {"id": "room_demo_008", "floor_id": "floor_demo_002", "room_type_id": "type_demo_deluxe", "number": "203"},
    {"id": "room_demo_009", "floor_id": "floor_demo_002", "room_type_id": "type_demo_deluxe", "number": "204"},
    {"id": "room_demo_010", "floor_id": "floor_demo_002", "room_type_id": "type_demo_suite", "number": "205"}
  ],
  "rates": [
    {"room_type_id": "type_demo_standard", "nightly_minor": 320000},
    {"room_type_id": "type_demo_deluxe", "nightly_minor": 460000},
    {"room_type_id": "type_demo_suite", "nightly_minor": 680000}
  ],
  "taxes": [
    {"code": "DEMO_GST", "label": "Synthetic GST example", "rate_basis_points": 1200}
  ],
  "policies": [
    {"code": "DEMO_CHECK_IN", "text": "Synthetic check-in time is 2:00 PM."},
    {"code": "DEMO_CANCELLATION", "text": "Synthetic cancellation policy for local testing only."}
  ],
  "staff": [
    {"id": "staff_demo_owner", "role": "owner", "email": "owner@demo.stayza.local"},
    {"id": "staff_demo_manager", "role": "manager", "email": "manager@demo.stayza.local"},
    {"id": "staff_demo_reception", "role": "receptionist", "email": "reception@demo.stayza.local"}
  ],
  "enquiries": [
    {"id": "enquiry_demo_001", "channel": "voice", "status": "synthetic"}
  ],
  "bookings": [
    {"id": "booking_demo_001", "status": "synthetic_preview", "room_id": "room_demo_003"}
  ],
  "calls": [
    {"id": "call_demo_001", "status": "synthetic_completed", "language": "en-IN"}
  ]
}
~~~

- [x] **Step 4: Create the platform migration**

Create migration 0001_platform_metadata.py with upgrade SQL that creates public.platform_metadata(key text primary key, value jsonb not null, created_at timestamptz not null default now()) and inserts schema_version = "0001". The downgrade must drop only public.platform_metadata.

Use this exact Alembic revision identity:

~~~python
revision = "0001_platform_metadata"
down_revision = None
branch_labels = None
depends_on = None
~~~

Configure services/backend/alembic/env.py to read DATABASE_URL from Settings, replace the asyncpg driver with psycopg only if Alembic is switched to a synchronous driver, and otherwise execute migrations through AsyncEngine.run_sync. Do not embed credentials in alembic.ini.

- [x] **Step 5: Implement local-only seed storage**

Create services/backend/scripts/seed_local.py:

~~~python
from __future__ import annotations

import asyncio
import json
import pathlib

from sqlalchemy import text

from stayza.config import get_settings
from stayza.infrastructure.database import create_database_engine

ROOT = pathlib.Path(__file__).resolve().parents[3]
FIXTURE = ROOT / "packages/test-data/demo-property.v1.json"


async def seed() -> None:
    settings = get_settings()
    if settings.app_env != "local":
        raise RuntimeError("Local demo seed is permitted only when APP_ENV=local")
    payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
    if payload.get("synthetic") is not True:
        raise RuntimeError("Demo seed must be explicitly synthetic")
    engine = create_database_engine(settings.database_url)
    async with engine.begin() as connection:
        await connection.execute(text("CREATE SCHEMA IF NOT EXISTS dev_seed"))
        await connection.execute(
            text(
                "CREATE TABLE IF NOT EXISTS dev_seed.scenarios ("
                "scenario_key text PRIMARY KEY, "
                "payload jsonb NOT NULL, "
                "seeded_at timestamptz NOT NULL DEFAULT now())"
            )
        )
        await connection.execute(
            text(
                "INSERT INTO dev_seed.scenarios (scenario_key, payload) "
                "VALUES (:scenario_key, CAST(:payload AS jsonb)) "
                "ON CONFLICT (scenario_key) DO UPDATE "
                "SET payload = EXCLUDED.payload, seeded_at = now()"
            ),
            {
                "scenario_key": payload["scenario_key"],
                "payload": json.dumps(payload),
            },
        )
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed())
~~~

- [x] **Step 6: Run migration and seed validation**

~~~powershell
Copy-Item .env.example .env
docker compose up -d --wait
uv run alembic upgrade head
uv run python services/backend/scripts/seed_local.py
docker compose exec -T postgres psql -U stayza_local -d stayza_local -c "SELECT scenario_key FROM dev_seed.scenarios;"
~~~

Expected: Alembic reaches 0001_platform_metadata and PostgreSQL returns stayza-demo-v1.

- [x] **Step 7: Run unit checks and migration rollback/reapply**

~~~powershell
uv run pytest services/backend/tests/unit/test_demo_seed.py -v
uv run alembic downgrade base
uv run alembic upgrade head
uv run python services/backend/scripts/seed_local.py
~~~

Expected: fixture test passes; migration downgrades and reapplies; local seed remains repeatable.

- [x] **Step 8: Commit**

~~~bash
git add alembic.ini services/backend/alembic services/backend/scripts packages/test-data services/backend/tests/unit/test_demo_seed.py
git commit -m "feat(platform): add migration and synthetic seed"
~~~

### Task 5: Implement deterministic provider simulators

**Files:**

- Create: services/backend/src/stayza/providers/models.py
- Create: services/backend/src/stayza/providers/simulator.py
- Create: services/backend/src/stayza/providers/registry.py
- Modify: services/backend/src/stayza/health/router.py
- Create: services/backend/tests/unit/test_provider_simulator.py
- Create: services/backend/tests/unit/test_provider_health_api.py

**Interfaces:**

- Consumes: PROVIDER_MODE=simulated.
- Produces: ProviderKind, SimulatorMode, ProviderRequest, ProviderResult, ProviderSimulator.execute, and GET /health/providers.

**Execution hardening (14 July 2026):** The simulator returns a safe synthetic
outcome envelope rather than echoing arbitrary input payloads. A parameterized
test covers all six modes, including retryability, usage, and zero-cost rules;
provider health is tested as an exact explicitly simulated response.

- [x] **Step 1: Write failing simulator tests**

~~~python
from __future__ import annotations

import pytest

from stayza.providers.models import ProviderKind, ProviderRequest, SimulatorMode
from stayza.providers.simulator import ProviderSimulator


@pytest.mark.unit
@pytest.mark.asyncio
async def test_success_is_deterministic_and_labeled_simulated() -> None:
    simulator = ProviderSimulator()
    request = ProviderRequest(request_id="req_demo_001", payload={"synthetic": True})
    result = await simulator.execute(ProviderKind.LLM, request, SimulatorMode.SUCCESS)
    assert result.status == "success"
    assert result.simulated is True
    assert result.provider_request_id == "sim-llm-req_demo_001"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_timeout_is_a_typed_failure() -> None:
    simulator = ProviderSimulator()
    request = ProviderRequest(request_id="req_demo_002", payload={"synthetic": True})
    result = await simulator.execute(ProviderKind.TELEPHONY, request, SimulatorMode.TIMEOUT)
    assert result.status == "timeout"
    assert result.retryable is True
~~~

- [x] **Step 2: Verify the red state**

~~~powershell
uv run pytest services/backend/tests/unit/test_provider_simulator.py -v
~~~

Expected: import failure because stayza.providers does not exist.

- [x] **Step 3: Implement the exact provider and failure vocabulary**

ProviderKind must contain telephony, stt, tts, llm, whatsapp, email, sms, guest_payment, platform_billing, object_storage, and n8n_callback.

SimulatorMode must contain success, timeout, rate_limit, malformed_response, duplicate_webhook, and permanent_failure.

ProviderResult must expose:

~~~python
class ProviderResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    provider: ProviderKind
    status: Literal[
        "success",
        "timeout",
        "rate_limited",
        "malformed_response",
        "duplicate",
        "permanent_failure",
    ]
    simulated: Literal[True] = True
    retryable: bool
    provider_request_id: str
    usage_units: int
    cost_minor: int
    payload: dict[str, object]
~~~

ProviderSimulator.execute must map modes exactly:

| Mode | status | retryable | usage_units | cost_minor |
|---|---|---:|---:|---:|
| success | success | false | 1 | 0 |
| timeout | timeout | true | 0 | 0 |
| rate_limit | rate_limited | true | 0 | 0 |
| malformed_response | malformed_response | false | 1 | 0 |
| duplicate_webhook | duplicate | false | 1 | 0 |
| permanent_failure | permanent_failure | false | 0 | 0 |

No mode may sleep, access the internet, or use real provider credentials.

- [x] **Step 4: Add provider health**

GET /health/providers must return HTTP 200:

~~~json
{
  "mode": "simulated",
  "status": "up",
  "providers": [
    "telephony",
    "stt",
    "tts",
    "llm",
    "whatsapp",
    "email",
    "sms",
    "guest_payment",
    "platform_billing",
    "object_storage",
    "n8n_callback"
  ]
}
~~~

The endpoint must never return credentials, provider URLs, raw exceptions, or invented production availability.

- [x] **Step 5: Run focused verification**

~~~powershell
uv run pytest services/backend/tests/unit/test_provider_simulator.py services/backend/tests/unit/test_provider_health_api.py -v
uv run ruff check services/backend/src/stayza/providers services/backend/src/stayza/health
uv run mypy services/backend/src
~~~

Expected: all checks pass.

- [x] **Step 6: Commit**

~~~bash
git add services/backend/src/stayza/providers services/backend/src/stayza/health services/backend/tests/unit/test_provider_simulator.py services/backend/tests/unit/test_provider_health_api.py
git commit -m "feat(platform): add deterministic provider simulators"
~~~

### Task 6: Complete and validate the brand and semantic-token contracts

**Files:**

- Modify: machine/design-tokens.json
- Create: packages/brand/package.json
- Create: packages/brand/src/assets.ts
- Create: packages/brand/src/image.d.ts
- Create: packages/brand/tests/brand-manifest.test.ts
- Create: packages/brand/tsconfig.json
- Create: packages/ui/package.json
- Create: packages/ui/scripts/generate-tokens.mjs
- Create: packages/ui/src/styles/tokens.css
- Create: packages/ui/tests/design-tokens.test.ts
- Create: packages/ui/tsconfig.json

**Interfaces:**

- Consumes: packages/brand/manifest.json, the nine source JPG files, and the approved UI/UX theme values.
- Produces: @stayza/brand source asset exports, a complete machine token document, and generated CSS custom properties for three themes.

**Execution hardening (14 July 2026):** Brand tests recompute byte size and
SHA-256 for all nine originals, confirm all five derivatives remain absent, and
statically prevent derivative exports. Token generation is single-source,
deterministic, LF-terminated, checkable without writing, and type-checked in
strict package configurations.

- [x] **Step 1: Write failing brand and token tests**

The brand test must read packages/brand/manifest.json, verify every present asset exists, compare byte size and SHA-256, verify every absent asset does not exist, and assert exactly nine present originals plus five absent approved derivatives.

The token test must assert that cloudLight, warmHorizonSunset, and midnightStayDark each contain:

~~~text
page
pageSecondary
surface
surfaceRaised
textPrimary
textSecondary
textMuted
border
borderStrong
primary
primaryHover
success
warning
danger
roomAvailable
roomHeld
roomOccupied
focusRing
~~~

Run:

~~~powershell
pnpm --dir packages/brand test
pnpm --dir packages/ui test
~~~

Expected: FAIL because the packages and complete token keys do not exist.

- [x] **Step 2: Expand machine/design-tokens.json**

Keep the permanent brand colors unchanged. Use these exact theme additions:

| Token | Cloud Light | Warm Horizon Sunset | Midnight Stay Dark |
|---|---|---|---|
| pageSecondary | #F1F5FF | #F9EFE8 | #0A1527 |
| surfaceRaised | #F7F9FE | #FFF4EC | #15243A |
| textMuted | #748198 | #847A7B | #8796AC |
| borderStrong | #C8D5E8 | #DBC7BB | #344963 |
| primaryHover | #0632D6 | #0A3DCC | #6E8BFF |
| success | #067647 | #067647 | #49D17D |
| warning | #B54708 | #B54708 | #F7B955 |
| danger | #B42318 | #B42318 | #FF7A70 |
| roomAvailable | #067647 | #067647 | #49D17D |
| roomHeld | #B54708 | #B54708 | #F7B955 |
| roomOccupied | #0A3DFF | #164AEF | #5275FF |
| focusRing | #0A3DFF | #164AEF | #27DDF4 |

Keep every already-approved page, surface, text, border, and primary value exactly as written in docs/02-design/UI_UX_SPEC.md.

- [x] **Step 3: Export brand originals without copying or modifying them**

packages/brand/src/assets.ts must statically export StayZa Logo lockup.jpg, Stayza white Lockup.jpg, StayZa App icon.jpg, and StayZa Profile.jpg from source/drive-originals. No derivative path may be exported while its manifest present value is false.

packages/brand/package.json:

~~~json
{
  "name": "@stayza/brand",
  "version": "0.0.0",
  "private": true,
  "type": "module",
  "exports": {
    ".": "./src/assets.ts",
    "./manifest": "./manifest.json"
  },
  "scripts": {
    "test": "vitest run tests/brand-manifest.test.ts",
    "typecheck": "tsc --noEmit",
    "lint": "eslint .",
    "build": "tsc --noEmit"
  },
  "devDependencies": {
    "@types/node": "catalog:",
    "typescript": "catalog:",
    "vitest": "catalog:"
  }
}
~~~

- [x] **Step 4: Generate CSS from the machine token source**

packages/ui/scripts/generate-tokens.mjs must:

1. Read machine/design-tokens.json.
2. Convert camelCase keys to kebab-case variables prefixed with --.
3. Write :root and [data-theme="cloud-light"] from cloudLight.
4. Write [data-theme="warm-horizon-sunset"] from warmHorizonSunset.
5. Write [data-theme="midnight-stay-dark"] from midnightStayDark.
6. Support --check and exit nonzero if the committed CSS differs.
7. End generated CSS with one LF.

Do not maintain a second handwritten color map.

- [x] **Step 5: Verify tokens and brand integrity**

~~~powershell
pnpm install
pnpm --dir packages/ui generate:tokens
pnpm --dir packages/ui test
pnpm --dir packages/brand test
pnpm --dir packages/ui generate:tokens --check
~~~

Expected: all tests pass and generated tokens are current.

- [x] **Step 6: Commit**

~~~bash
git add machine/design-tokens.json packages/brand packages/ui
git commit -m "feat(ui): establish brand and theme token contracts"
~~~

### Task 7: Build the shared accessible theme shell

**Files:**

- Create: packages/ui/src/theme/theme-types.ts
- Create: packages/ui/src/theme/theme-provider.tsx
- Create: packages/ui/src/theme/theme-selector.tsx
- Create: packages/ui/src/theme/theme-preview.tsx
- Create: packages/ui/src/shell/app-shell.tsx
- Create: packages/ui/src/styles/shell.css
- Create: packages/ui/src/index.ts
- Create: packages/ui/tests/theme-provider.test.tsx
- Create: packages/i18n/package.json
- Create: packages/i18n/messages/en.json
- Create: packages/i18n/src/index.ts
- Create: packages/i18n/tsconfig.json
- Create: eslint.config.mjs
- Modify: package.json
- Modify: pnpm-workspace.yaml
- Modify: tests/repository/test_repository_contract.py

**Interfaces:**

- Consumes: generated tokens.css and approved English copy resources.
- Produces: StayZaTheme, ThemeProvider, ThemeSelector, ThemePreview, and AppShell used identically by all three applications.

**Execution correction and hardening (14 July 2026):** The current Next lint
stack declares TypeScript `>=4.8.4 <6.1.0`, and its React plugin supports ESLint
through major 9. The repository pins TypeScript 6.0.3 and ESLint 9.39.5 instead
of the incompatible original 7.0.2/10.7.0 pair. Theme state uses
`useSyncExternalStore` for hydration-safe system, storage, and cross-tab
synchronization. Radix renders native buttons with radiogroup/radio semantics,
visible labels, icons, `aria-checked`, roving keyboard focus, and persistent
reduced-motion-safe state feedback.

- [x] **Step 1: Write failing theme behavior tests**

Test these exact behaviors with Vitest, Testing Library, user-event, and jsdom:

- No stored value plus matchMedia dark selects midnight-stay-dark.
- Stored warm-horizon-sunset overrides matchMedia.
- Selecting Cloud Light sets document.documentElement.dataset.theme to cloud-light.
- The selector exposes buttons named Light, Sunset, and Dark.
- Each button contains an SVG icon and visible text.
- Reduced-motion does not remove visible state feedback.

Run:

~~~powershell
pnpm --dir packages/ui test
~~~

Expected: FAIL because theme components do not exist.

- [x] **Step 2: Implement the stable theme vocabulary**

Create theme-types.ts:

~~~typescript
export const stayZaThemes = [
  "cloud-light",
  "warm-horizon-sunset",
  "midnight-stay-dark",
] as const;

export type StayZaTheme = (typeof stayZaThemes)[number];

export const themeStorageKey = "stayza-theme";
~~~

ThemeProvider must:

- initialize from localStorage when the stored value is valid;
- otherwise map dark system preference to midnight-stay-dark and light to cloud-light;
- set document.documentElement.dataset.theme without a page reload;
- persist explicit selection;
- expose theme and setTheme through a typed context;
- use a hydration-safe client component.

- [x] **Step 3: Implement the selector and shell**

ThemeSelector uses Radix ToggleGroup and Lucide Sun, CloudSun, and Moon icons. Each item has visible text and an aria-label matching Light, Sunset, or Dark.

AppShell props:

~~~typescript
export interface AppShellProps {
  productName: "StayZa Marketing" | "StayZa Hotel" | "StayZa Admin";
  eyebrow: string;
  title: string;
  description: string;
  children?: React.ReactNode;
}
~~~

AppShell renders one header, one main landmark, one theme selector, a simulated-data badge, and no metrics, certifications, or customer claims.

- [x] **Step 4: Create translation resources**

packages/i18n/messages/en.json:

~~~json
{
  "common": {
    "simulatedData": "Synthetic demo data",
    "themeLabel": "Appearance",
    "light": "Light",
    "sunset": "Sunset",
    "dark": "Dark"
  },
  "marketing": {
    "eyebrow": "AI receptionist for hospitality",
    "title": "Answer Every Call. Capture Every Opportunity.",
    "description": "StayZa answers hotel calls, checks rooms, handles enquiries, and helps guests continue bookings through WhatsApp."
  },
  "hotel": {
    "eyebrow": "Hotel workspace preview",
    "title": "A calm front desk for every shift.",
    "description": "This Milestone 0 shell proves layout, themes, accessibility, and local platform health without implementing hotel operations."
  },
  "admin": {
    "eyebrow": "StayZa operations preview",
    "title": "Platform controls with stronger boundaries.",
    "description": "This Milestone 0 shell contains no customer data, support access, or production provider controls."
  }
}
~~~

- [x] **Step 5: Run focused tests**

~~~powershell
pnpm --dir packages/ui test
pnpm --dir packages/ui typecheck
pnpm --dir packages/ui lint
~~~

Expected: behavior, typing, and lint pass.

- [x] **Step 6: Commit**

~~~bash
git add packages/ui packages/i18n
git commit -m "feat(ui): add accessible three-theme shell"
~~~

### Task 8: Scaffold the three Next.js applications

**Files:**

- Create: apps/marketing-web
- Create: apps/hotel-web
- Create: apps/admin-web
- Create: tests/repository/test_app_contract.py

**Interfaces:**

- Consumes: @stayza/ui, @stayza/brand, and @stayza/i18n.
- Produces: three App Router applications, main shell routes, theme-preview routes, and ports 3000, 3001, and 3002.

- [x] **Step 1: Write the failing app contract**

The test must assert for each application:

- package.json exists and has private true;
- next is catalog:;
- React and React DOM are catalog:;
- TypeScript strict is true;
- src/app/layout.tsx, src/app/page.tsx, src/app/theme-preview/page.tsx, and src/app/globals.css exist;
- no source file contains a theme hex value;
- the configured dev ports are 3000, 3001, and 3002.

Run:

~~~powershell
python -m unittest tests.repository.test_app_contract -v
~~~

Expected: FAIL because the app directories do not exist.

- [x] **Step 2: Generate exact Next.js 16 applications**

~~~powershell
pnpm dlx create-next-app@16.2.10 apps/marketing-web --ts --tailwind --eslint --app --src-dir --import-alias "@/*" --use-pnpm --yes
pnpm dlx create-next-app@16.2.10 apps/hotel-web --ts --tailwind --eslint --app --src-dir --import-alias "@/*" --use-pnpm --yes
pnpm dlx create-next-app@16.2.10 apps/admin-web --ts --tailwind --eslint --app --src-dir --import-alias "@/*" --use-pnpm --yes
~~~

Replace generated dependency versions with catalog: entries from pnpm-workspace.yaml and remove starter images/copy.

- [x] **Step 3: Configure each application explicitly**

Each next.config.ts must use:

~~~typescript
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  transpilePackages: ["@stayza/brand", "@stayza/i18n", "@stayza/ui"],
};

export default nextConfig;
~~~

Each layout imports @stayza/ui/styles/tokens.css and local globals.css, sets lang="en-IN", and wraps children in ThemeProvider.

Each page imports its exact text section from @stayza/i18n and supplies the corresponding AppShell productName.

Each theme-preview page renders:

~~~tsx
import { ThemePreview } from "@stayza/ui";

export default function ThemePreviewPage() {
  return <ThemePreview />;
}
~~~

Application scripts:

| App | dev | start |
|---|---|---|
| marketing-web | next dev --port 3000 | next start --port 3000 |
| hotel-web | next dev --port 3001 | next start --port 3001 |
| admin-web | next dev --port 3002 | next start --port 3002 |

- [x] **Step 4: Verify all shells**

~~~powershell
pnpm install
python -m unittest tests.repository.test_app_contract -v
pnpm turbo run lint typecheck build
~~~

Expected: app contract passes and all three Next.js applications lint, type-check, and build.

- [x] **Step 5: Commit**

~~~bash
git add apps packages pnpm-lock.yaml tests/repository/test_app_contract.py
git commit -m "feat(web): scaffold StayZa application shells"
~~~

### Task 9: Implement the cross-platform command and bootstrap contract

**Files:**

- Create: Makefile
- Create: scripts/platform.mjs
- Create: scripts/bootstrap-uv.ps1
- Create: scripts/bootstrap-uv.sh
- Create: .codex/setup.ps1
- Create: .codex/setup.sh
- Create: .codex/maintenance.ps1
- Create: .codex/maintenance.sh
- Create: tests/repository/test_command_contract.py
- Modify: package.json

**Interfaces:**

- Consumes: Node/Corepack, uv, Docker, .env.example, workspace scripts, Alembic, and seed_local.py.
- Produces: bootstrap, dev, stop, reset, lint, typecheck, test, test-unit, test-integration, test-e2e, test-voice, migrate, migration, seed, build, security-scan, and load-test root commands.

- [x] **Step 1: Write the failing command contract**

test_command_contract.py must parse Makefile and package.json and assert every command named in Appendix M exists. It must run node scripts/platform.mjs doctor and assert:

~~~json
{
  "docker": "available",
  "node": "24.18.0",
  "python": "3.13.14",
  "pnpm": "11.13.0",
  "uv": "0.11.28"
}
~~~

The test may skip doctor only when STAYZA_SKIP_TOOLCHAIN_DOCTOR=1 is set in a documentation-only CI job.

- [x] **Step 2: Verify the red state**

~~~powershell
python -m unittest tests.repository.test_command_contract -v
~~~

Expected: FAIL because Makefile and scripts/platform.mjs do not exist.

- [x] **Step 3: Implement verified uv bootstrap scripts**

bootstrap-uv.ps1 downloads https://astral.sh/uv/0.11.28/install.ps1 to a temporary file, verifies SHA-256 09ac738e5c5eea1d94284b80ceb49b81097891218a79751d08116cd8552b492d, executes it only after the hash matches, then removes the temporary file.

bootstrap-uv.sh downloads https://astral.sh/uv/0.11.28/install.sh, verifies SHA-256 b7b3fe80cad1142a2a5794050b7db7b3291d1bac1423b0732571dd9366e8ca8b with sha256sum, executes it only after the hash matches, then removes the temporary file.

Neither script may disable TLS validation or modify repository files other than the uv-managed tool location.

- [x] **Step 4: Implement platform.mjs command behavior**

Use child_process.spawnSync with shell false and explicit argument arrays. Required behavior:

| Command | Exact behavior |
|---|---|
| doctor | verify Docker daemon, exact Node/pnpm/uv versions, and Python 3.13.14 available through uv |
| bootstrap | copy .env.example to .env only if absent; pnpm install --frozen-lockfile; uv sync --frozen --all-groups; docker compose up -d --wait; Alembic upgrade head; seed; print URLs |
| dev | docker compose up -d --wait; run API and turbo dev through concurrently with kill-others-on-fail |
| stop | docker compose down |
| reset | require explicit --confirm-local-reset; docker compose down -v; bootstrap |
| test-integration | start dependencies, run pytest -m integration |
| test-e2e | start dependencies, run Playwright |
| test-voice | print and exit 0 with “Milestone 0: no voice runtime; simulator contract only”, then run provider simulator unit tests |
| security-scan | run secret, dependency, filesystem, and SBOM commands defined in Task 11 |
| load-test | run tests/load/health_smoke.py against localhost:8000 |

Reject unknown commands with exit code 2 and print the supported command list.

- [x] **Step 5: Create Makefile and Codex wrappers**

Every Makefile target delegates to the matching package script or explicit Alembic command. Use a concrete example migration name:

~~~make
migration:
	uv run alembic revision --autogenerate -m "$(name)"
~~~

The target must fail when name is empty.

.codex/setup.ps1 and .codex/setup.sh install/verify uv, enable Corepack, activate pnpm 11.13.0, and run corepack pnpm bootstrap.

.codex/maintenance.ps1 and .codex/maintenance.sh run frozen dependency sync, migrate, lint, typecheck, test, and build without deleting volumes.

- [x] **Step 6: Verify bootstrap from a stopped stack**

On the current Windows machine, run the setup wrapper using PowerShell 7 or the available Windows PowerShell host:

~~~powershell
if (Get-Command pwsh -ErrorAction SilentlyContinue) {
  pwsh -File .codex/setup.ps1
} else {
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File .codex/setup.ps1
}
~~~

Bootstrap intentionally prepares dependencies, migrations, and synthetic data while `pnpm dev` owns long-running application processes. Start a bounded API process, request `http://127.0.0.1:8000/health/ready`, assert database and Redis are up, and stop that process after the probe.

Expected: bootstrap succeeds in one command and the bounded readiness probe returns ready with database and redis up, without leaving an orphan API process.

In CI/Linux, run:

~~~bash
make bootstrap
uv run uvicorn stayza.main:app --app-dir services/backend/src --host 127.0.0.1 --port 8000 &
api_pid=$!
trap 'kill "$api_pid"' EXIT
curl --retry 20 --retry-delay 1 --retry-connrefused --fail http://127.0.0.1:8000/health/ready
~~~

Expected: the same readiness contract passes.

- [x] **Step 7: Commit**

~~~bash
git add Makefile scripts .codex package.json tests/repository/test_command_contract.py
git commit -m "build: add cross-platform command contract"
~~~

### Task 10: Add integration, accessibility, visual, and load acceptance tests

**Files:**

- Create: services/backend/tests/integration/test_health_dependencies.py
- Create: playwright.config.ts
- Create: tests/e2e/theme-shells.spec.ts
- Create: tests/load/health_smoke.py
- Create: docs/implementation/evidence/milestone-00/runtime/.gitkeep
- Modify: package.json

**Interfaces:**

- Consumes: running dependencies, backend API, and three web applications.
- Produces: real dependency health evidence, three-mode screenshots for every app, WCAG automated smoke results, and a bounded health load result.

- [x] **Step 1: Write the failing integration test**

~~~python
from __future__ import annotations

import httpx
import pytest


@pytest.mark.integration
@pytest.mark.asyncio
async def test_readiness_reports_real_database_and_redis() -> None:
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        response = await client.get("/health/ready")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ready"
    assert {item["name"]: item["status"] for item in payload["checks"]} == {
        "database": "up",
        "redis": "up",
    }
~~~

Run before the API is started and expect a connection failure.

- [x] **Step 2: Write the Playwright acceptance test**

For marketing:3000, hotel:3001, and admin:3002:

- open /theme-preview;
- run Axe and assert zero serious or critical violations;
- verify headings and the Synthetic demo data label;
- capture cloud-light, warm-horizon-sunset, and midnight-stay-dark screenshots at 1440 by 900;
- repeat the primary shell at 360 by 800 and assert document.scrollWidth equals document.clientWidth;
- emulate reduced motion and assert all content remains visible.

Store runtime screenshots below docs/implementation/evidence/milestone-00/runtime and keep only reviewer-approved images in the final evidence commit.

- [x] **Step 3: Implement a bounded health load smoke**

health_smoke.py must send 200 requests with concurrency 20 to /health/live and 50 requests with concurrency 10 to /health/ready. It must fail on any non-200 response and print count, failures, median milliseconds, and p95 milliseconds. It must not claim this is the Milestone 14 voice/load gate.

- [x] **Step 4: Run acceptance suites**

~~~powershell
pnpm dev
pnpm test:integration
pnpm exec playwright install --with-deps chromium
pnpm test:e2e
pnpm load:test
~~~

Expected: dependency integration passes, nine desktop theme screenshots are produced, mobile shells do not overflow, Axe reports zero serious/critical violations, and health smoke has zero failures.

- [x] **Step 5: Commit**

~~~bash
git add services/backend/tests/integration playwright.config.ts tests/e2e tests/load package.json docs/implementation/evidence/milestone-00
git commit -m "test(platform): verify milestone zero acceptance"
~~~

### Task 11: Add pinned CI, security scans, and SBOMs

**Files:**

- Create: .github/workflows/ci.yml
- Create: scripts/security/scan-secrets.py
- Create: scripts/security/generate-sbom.ps1
- Create: scripts/security/generate-sbom.sh
- Modify: docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md
- Modify: package.json

**Interfaces:**

- Consumes: all root commands and lockfiles.
- Produces: required GitHub checks for docs integrity, JavaScript, Python, integration/E2E, security, build, and SBOM artifacts.

- [x] **Step 1: Write a failing workflow contract**

Extend test_repository_contract.py to parse .github/workflows/ci.yml as text and assert these pinned action SHAs:

~~~text
actions/checkout@93cb6efe18208431cddfb8368fd83d5badbf9bfd
actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444
astral-sh/setup-uv@37802adc94f370d6bfd71619e3f0bf239e1f3b78
~~~

Also assert the workflow invokes pnpm lint, pnpm typecheck, pnpm test, pnpm build, pnpm security:scan, and pnpm test:e2e.

Run and expect failure because ci.yml does not exist.

- [x] **Step 2: Create least-privilege CI**

ci.yml must use:

~~~yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: ci-stayza
  cancel-in-progress: false
~~~

Jobs:

1. repository: validate manifest, Markdown links, JSON/YAML, brand hashes, and no secrets.
2. quality: setup Node 24.18.0, activate pnpm 11.13.0, setup uv 0.11.28 with Python 3.13.14, frozen installs, lint, format check, typecheck, unit tests, build.
3. integration: start Compose dependencies, migrate, seed, run backend and web processes, run integration and Playwright tests, upload reviewer evidence only on failure.
4. security: run secret scan, pnpm audit with high threshold, pip-audit, and generate JavaScript/Python CycloneDX SBOMs.

No job receives repository write permission or production secrets.

- [x] **Step 3: Implement secret scanning**

scan-secrets.py scans tracked files from git ls-files -z and fails on private-key headers plus GitHub, AWS, OpenAI, Stripe, Google, Slack, and Twilio secret formats. It prints only path, line number, and pattern name; it never prints the matching secret.

Add unit tests with synthetic invalid tokens assembled from string fragments so the repository itself never contains a scanner-triggering literal.

- [x] **Step 4: Generate SBOMs from lockfiles**

JavaScript:

~~~bash
pnpm exec cyclonedx-npm --output-file artifacts/sbom-javascript.json --output-format JSON
~~~

Python:

~~~bash
uv run cyclonedx-py environment --output-file artifacts/sbom-python.json --output-format JSON
~~~

Both scripts create artifacts, validate non-empty component lists, and keep artifacts ignored locally while CI uploads them with the build record.

- [x] **Step 5: Update the license register**

Record every direct dependency, the four Compose images, purpose, source URL, license/terms, distribution implication, credential/data implication, approval state “Milestone 0 local/CI use”, and review date 14 July 2026.

Explicitly record MinIO as local-development object storage only and not the approved production storage selection.

- [x] **Step 6: Run CI-equivalent checks locally**

~~~powershell
pnpm lint
pnpm format:check
pnpm typecheck
pnpm test
pnpm build
pnpm security:scan
pnpm test:integration
pnpm test:e2e
~~~

Expected: every command exits 0; SBOMs contain components; no secret hit is printed.

- [x] **Step 7: Commit**

~~~bash
git add .github scripts/security package.json docs/07-engineering/THIRD_PARTY_LICENSE_REGISTER.md tests
git commit -m "ci: enforce milestone zero quality gates"
~~~

### Task 12: Record evidence, reconcile the manifest, and stop at review

**Files:**

- Create: scripts/refresh-documentation-manifest.ps1
- Create: scripts/refresh-documentation-manifest.sh
- Create: docs/implementation/evidence/milestone-00/TEST_REPORT.md
- Create: docs/implementation/evidence/milestone-00/ACCEPTANCE_REPORT.md
- Modify: machine/documentation-manifest.json
- Modify: docs/implementation/status.md
- Modify: docs/implementation/STAYZA_CODEX_HANDOFF_CHECKLIST.md
- Modify: CHANGELOG.md

**Interfaces:**

- Consumes: completed task commits and all validation output.
- Produces: reproducible manifest refresh, Milestone 0 evidence, explicit risks/deferred items, and a human acceptance gate.

- [x] **Step 1: Add manifest-refresh contract tests**

The refresh scripts must:

- exclude machine/documentation-manifest.json and .git;
- preserve pack metadata, received_manifest_notes, and known_missing_artifacts;
- sort paths ordinally with forward slashes;
- calculate exact byte size and lowercase SHA-256;
- write UTF-8 with LF;
- support --check without modifying files;
- fail if a declared present brand asset is missing;
- never remove a known-missing artifact without an explicit manifest edit.

Run --check before implementing and expect a failure after the new code/evidence files.

- [x] **Step 2: Create the test report**

TEST_REPORT.md records:

- OS, architecture, Docker, Node, pnpm, Python, and uv versions;
- exact commit;
- every command from Task 11;
- passed/failed/skipped counts;
- migration current revision and downgrade/reapply result;
- real /health/live, /health/ready, /health/database, /health/redis, and /health/providers safe response examples;
- screenshot filenames and accessibility results;
- health-smoke count, failures, median, and p95;
- coverage gaps and recommendation.

Do not write PASS for a command that was not run.

- [x] **Step 3: Create the acceptance report**

ACCEPTANCE_REPORT.md maps each Milestone 0 exit criterion:

| Criterion | Required evidence |
|---|---|
| One command starts local stack | clean bootstrap transcript and printed URLs |
| CI passes | GitHub Actions run URL and commit SHA |
| Three theme shells render | nine desktop screenshots plus mobile checks |
| API/database health visible | safe health response examples and integration tests |

Also record:

- security/tenant impact: no auth or tenant behavior yet; no tenant data accepted;
- privacy impact: synthetic local data only;
- migration/backfill: platform_metadata plus local-only dev_seed;
- rollback: stop, migration downgrade, and reset commands;
- known limitations: missing approved derivatives, partial machine catalogs outside M0, no provider credentials, no product domain behavior;
- reviewer approval field initially set to “Awaiting responsible human review”.

- [x] **Step 4: Update status and checklist truthfully**

Set Current milestone to “Milestone 0 implemented; awaiting acceptance” only after every required command and CI passes.

Check the handoff plan-created and Milestone 0 delivery boxes only when evidence proves them. Leave plan-approved unchecked until the user explicitly approves this plan; leave milestone acceptance unchecked until the reviewer accepts the evidence.

Do not begin Milestone 1.

- [x] **Step 5: Refresh and verify the repository manifest**

~~~powershell
pwsh -File scripts/refresh-documentation-manifest.ps1
pwsh -File scripts/refresh-documentation-manifest.ps1 --check
pnpm lint
pnpm typecheck
pnpm test
pnpm build
git diff --check -- . ":(exclude)*.md" ":(exclude)**/*.md"
git status --short
~~~

Expected: manifest check and validation pass; only intended evidence/document updates remain unstaged.

- [x] **Step 6: Commit the evidence boundary**

~~~bash
git add scripts/refresh-documentation-manifest.ps1 scripts/refresh-documentation-manifest.sh docs/implementation machine/documentation-manifest.json CHANGELOG.md
git commit -m "docs: record milestone zero evidence"
~~~

- [x] **Step 7: Publish for human acceptance**

~~~bash
git push origin codex/milestone-00-local-platform
git status --short --branch
~~~

Expected: the dedicated remote branch matches local HEAD, the working tree is clean, and `main` remains unchanged until responsible-human review and merge approval.

Stop. Report the commit, CI URL, evidence paths, declared gaps, and the exact approval needed. Do not create or implement a Milestone 1 plan until Milestone 0 is explicitly accepted.

## Migration and Backfill Summary

- Production-shaped migration: public.platform_metadata only.
- Local-only bootstrap data: dev_seed.scenarios, guarded by APP_ENV=local and never used as booking or tenant authority.
- Backfill: none.
- Forward command: uv run alembic upgrade head.
- Rollback command: uv run alembic downgrade base.
- Local destructive reset: pnpm reset -- --confirm-local-reset; never expose this command in staging or production automation.

## Security, Privacy, and Tenant Impact

- No authentication or tenant authorization is introduced in Milestone 0.
- API routes expose health and simulated provider status only.
- Health responses contain no DSN, credentials, host internals, stack traces, or raw provider errors.
- All sample data is synthetic, local-only, and explicitly labeled.
- Production secrets remain absent; CI uses no production environments.
- Tenant isolation remains a blocking Milestone 1 requirement and must not be claimed as implemented.

## Accessibility and Brand Acceptance

- Automated Axe smoke allows zero serious or critical findings.
- Manual review covers keyboard order, visible focus, 200% zoom, 360 px width, reduced motion, icon plus text, and all three modes.
- Source JPGs may be used only as byte-preserved preview imports.
- The five absent derivatives remain blockers for any later visual requirement that depends on them.
- Any new vector or optimized derivative requires separate visual approval and a manifest update.

## Observability and Health Contract

- Liveness proves only that the API process can answer.
- Readiness proves PostgreSQL and Redis at the time of the request.
- Provider health is explicitly simulated and cannot be presented as external-provider availability.
- Request IDs, metrics exporters, traces, alerts, and production SLO evidence remain later milestone work unless required to diagnose Milestone 0 itself.

## Rollback and Disable Path

- Stop local processes and dependencies with pnpm stop or make stop.
- Revert the task commit that introduced the failing increment.
- Downgrade the platform metadata migration before reverting its code.
- Preserve named volumes unless the explicit local reset command is approved.
- A theme can be disabled by removing it from stayZaThemes and regenerating CSS, but this requires plan amendment because all three modes are a Milestone 0 acceptance criterion.
- No production rollback is defined because this milestone does not deploy to production.

## External Inputs and Approvals

- Required now: responsible human approval of this implementation plan.
- Required at milestone exit: reviewer acceptance of evidence and GitHub CI.
- Not required for Milestone 0: provider credentials, production cloud, legal review, native-language approval, pilot hotel data, payment accounts, telephony accounts.
- Known non-blockers: two unavailable historical audit reports and five unavailable approved brand derivatives, provided no unavailable derivative is claimed or required by the implemented shell.

## Self-Review Result

- Spec coverage: monorepo, instructions/docs preservation, local PostgreSQL/Redis/object storage, CI, all five health endpoints, brand import, complete semantic tokens, three theme shells, one-command bootstrap, migration, synthetic seed, security, accessibility, evidence, and rollback are mapped to tasks.
- Placeholder scan: the plan contains no TBD, TODO, “implement later”, generic error-handling instruction, unnamed test request, or undefined interface.
- Type consistency: HealthProbe, HealthService, CheckStatus, ReadinessStatus, ProviderKind, SimulatorMode, ProviderRequest, ProviderResult, StayZaTheme, ThemeProvider, ThemeSelector, ThemePreview, and AppShell names are stable across producing and consuming tasks.
- Boundary check: no Milestone 1 authentication/tenancy or later booking/payment/voice authority is included.
