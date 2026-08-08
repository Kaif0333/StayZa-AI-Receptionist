# StayZa API Client

This private workspace package is the browser/server TypeScript client for the
versioned StayZa API contract.

- `contracts.generated.ts` comes from `docs/api/openapi.json` plus the validated
  permission and error catalogs. Do not edit it by hand.
- `client.ts` is the reviewed transport runtime. It sends cookies with
  `credentials: include`, manages signed CSRF values in memory, forwards abort
  signals, and returns request/trace identifiers.
- Access and refresh tokens remain HttpOnly cookies. This package never persists
  tokens, credentials, CSRF values, or account data in browser storage. Its
  cross-tab coordinator stores only a non-secret random generation marker in
  `localStorage`; the marker carries no authentication authority.
- Tenant IDs supplied in paths are routing inputs only; backend membership,
  permission checks, explicit scope predicates, and PostgreSQL RLS remain
  authoritative.

Use `pnpm openapi:generate` at the repository root after an approved API change,
and run `pnpm openapi:check` before publication.
