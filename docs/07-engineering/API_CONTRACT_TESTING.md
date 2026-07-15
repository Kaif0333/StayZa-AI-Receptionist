# API and Provider Contract Testing

- Generate OpenAPI from FastAPI.
- Regenerate twice and require byte-identical output.
- Fail CI when `docs/api/openapi.json` or generated client types are stale.
- Validate clients against the schema.
- Snapshot critical response/error schemas.
- Cross-check operation permissions with `machine/roles-permissions.yaml` and
  implemented/reserved errors with `machine/api-error-catalog.yaml`.
- Test the cookie client for credentials, CSRF refresh, request/trace IDs, typed
  errors, abort propagation, and absence of token persistence.
- Use provider simulators.
- Replay recorded sanitized provider fixtures.
- Test timeout, retryable, permanent, malformed, and rate-limited behavior.
- Test webhook signatures and raw-body requirements.
- Prevent breaking changes without version/migration plan.
