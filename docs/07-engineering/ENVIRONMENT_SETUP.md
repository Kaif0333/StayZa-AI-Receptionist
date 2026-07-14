# Environment Setup

Codex must implement:

- `.env.example`
- `.codex/setup.sh`
- `.codex/maintenance.sh`
- Docker/Compose local dependencies
- Local PostgreSQL
- Local Redis
- Local object storage
- Seeded demo property
- Health endpoints
- One-command bootstrap

Required root commands:

- `make bootstrap`
- `make dev`
- `make stop`
- `make reset`
- `make lint`
- `make typecheck`
- `make test`
- `make test-unit`
- `make test-integration`
- `make test-e2e`
- `make test-voice`
- `make migrate`
- `make build`
- `make security-scan`
- `make load-test`

Production credentials must not be required for ordinary local development. Use provider simulators.
