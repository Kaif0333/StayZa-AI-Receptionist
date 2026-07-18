# Local development runbook

Use a dedicated non-synced clone or worktree. A OneDrive-synced repository/worktree is source-only because current bootstrap/test/build commands can create ignored `.env`, `.runtime`, databases, caches, `artifacts`, `test-results`, screenshots, logs, and other runtime state. Do not execute those commands there; relocate the checkout and runtime volumes first.

Local work uses only synthetic seeded data, licensed/consented fixtures, local PostgreSQL/Redis/object-storage simulation, and provider simulators. There must be no production secrets or real guest data, hotel-operational data, provider exports, recordings, or screenshots. Future live secrets come only from an approved non-synced secret system into an authorized runtime.

In the compliant checkout, verify pinned toolchains, install locked dependencies, run the repository bootstrap, apply migrations, and use focused package commands described by the root scripts. Start with a failing critical-domain test, then run applicable repository contracts, format/lint/type/unit/integration/end-to-end/accessibility/build/security checks. Run both `python scripts/security/scan-secrets.py` and the history mode before release review; neither prints suspected values.

Local reset/stop must be explicit and confined to the known non-synced runtime. Never point a recursive deletion or database reset at an arbitrary path. Record limitations rather than copying live data or credentials to unblock a test.
