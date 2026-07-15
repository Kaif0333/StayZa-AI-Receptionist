.PHONY: auth-keys auth-seed auth-acceptance bootstrap dev doctor stop reset lint typecheck test test-unit test-integration test-e2e test-voice migrate migration migration-check seed build security security-scan openapi-generate openapi-check load-test

auth-keys:
	corepack pnpm auth:keys

auth-seed:
	corepack pnpm auth:seed

auth-acceptance:
	corepack pnpm auth:acceptance

bootstrap:
	corepack pnpm bootstrap

dev:
	corepack pnpm dev

doctor:
	corepack pnpm doctor

stop:
	corepack pnpm stop

reset:
	corepack pnpm reset -- --confirm-local-reset

lint:
	corepack pnpm lint

typecheck:
	corepack pnpm typecheck

test:
	corepack pnpm test

test-unit:
	corepack pnpm test:unit

test-integration:
	corepack pnpm test:integration

test-e2e:
	corepack pnpm test:e2e

test-voice:
	corepack pnpm test:voice

migrate:
	uv run alembic upgrade head

migration:
	@test -n "$(name)" || (echo 'Usage: make migration name="describe change"' >&2; exit 2)
	uv run alembic revision --autogenerate -m "$(name)"

migration-check:
	corepack pnpm migration:check

seed:
	uv run python services/backend/scripts/seed_local.py

build:
	corepack pnpm build

security-scan:
	corepack pnpm security:scan

security:
	corepack pnpm security

openapi-generate:
	corepack pnpm openapi:generate

openapi-check:
	corepack pnpm openapi:check

load-test:
	corepack pnpm load:test
