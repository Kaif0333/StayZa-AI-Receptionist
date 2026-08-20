# API Architecture and Endpoint Catalogue

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define REST, webhooks, internal services, idempotency, errors, and endpoint groups.

---

# 30. API ARCHITECTURE AND ENDPOINT CATALOGUE

## 30.1 API style

- REST for core resources and commands
- Provider webhooks for callbacks
- Server-Sent Events for one-way dashboard updates
- WebSockets only for true two-way realtime
- FastAPI-generated OpenAPI
- Version prefix `/api/v1`
- Consistent response and error contracts
- Idempotency for commands
- Explicit internal-service authentication

## 30.2 Endpoint groups

### Auth

- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/logout`
- `POST /auth/refresh`
- `POST /auth/verify`
- `POST /auth/verification/resend`
- `POST /auth/forgot-password`
- `POST /auth/reset-password`
- `POST /auth/mfa/challenge`
- `POST /auth/mfa/verify`
- `POST /auth/mfa/enrollment`
- `POST /auth/mfa/enrollment/confirm`
- `DELETE /auth/mfa/enrollment`
- `GET /auth/session`
- `GET /auth/admin/session`
- `GET /auth/sessions`
- `DELETE /auth/sessions/{session_id}`

Admin-audience password verification issues only a short-lived, server-stored
pre-authentication challenge. A full `admin` session is issued only after a
confirmed TOTP or single-use recovery code succeeds. App and admin access-token
audiences are not interchangeable. TOTP enrollment returns a manual-entry key
once in the response body; secrets and recovery codes must never be placed in
route/query URLs, logs, audit payloads, or persistent browser storage.

Registration and verification resend return generic `202 Accepted` responses
for both matching and nonmatching identifiers. Verification delivery intent is
committed in an encrypted transactional outbox with the pending identity and
token. Provider calls occur only after that transaction commits. Resend rotates
the outstanding single-use token and supersedes its queued delivery without
revealing whether an account exists. Local and test execution uses the labelled
non-delivery simulator; this contract does not claim production email or SMS.
Delivery adapters must place verification and password-reset bearer tokens in
the browser URL fragment (`#token=...`), never in a query parameter or path.
Fragments are excluded from HTTP requests, proxy/CDN access logs, and referrer
headers. The browser accepts the credential only from that fragment, removes it
from history before use, keeps it in memory only, and rejects legacy query-token
links.

### Organizations and properties

- `GET /organizations`
- `GET /organizations/{organization_id}`
- `PATCH /organizations/{organization_id}`
- `GET /organizations/{organization_id}/properties`
- `POST /organizations/{organization_id}/properties`
- `GET /properties/{id}`
- `PATCH /properties/{id}`

### Onboarding

- `GET /properties/{id}/onboarding`
- `PATCH /properties/{id}/onboarding/{step}`
- `POST /properties/{id}/onboarding/submit`
- `POST /properties/{id}/onboarding/test`
- `POST /admin/properties/{id}/approve-go-live`
- `POST /admin/properties/{id}/request-changes`

### Rooms and structure

- `POST /properties/{id}/rooms/bulk`
- `GET /properties/{id}/rooms`
- `PATCH /rooms/{id}`
- `POST /rooms/{id}/condition`
- `POST /rooms/{id}/blocks`
- `DELETE /room-blocks/{id}`
- `GET /properties/{id}/room-map`

### Rates, taxes, policies, and knowledge

- `GET /properties/{id}/rate-plans`
- `POST /properties/{id}/rate-plans`
- `PATCH /rate-plans/{id}`
- `GET /properties/{id}/tax-rules`
- `POST /properties/{id}/tax-rules`
- `GET /properties/{id}/policies`
- `POST /properties/{id}/policies/drafts`
- `POST /policy-versions/{id}/publish`
- `GET /properties/{id}/knowledge`
- `POST /properties/{id}/knowledge`

### Availability

- `POST /properties/{id}/availability/search`
- `POST /properties/{id}/quotes`

### Reservations

- `POST /reservations`
- `GET /reservations`
- `GET /reservations/{id}`
- `POST /reservations/{id}/hold`
- `POST /reservations/{id}/submit-for-approval`
- `POST /reservations/{id}/approve`
- `POST /reservations/{id}/manual-confirm`
- `POST /reservations/{id}/check-in`
- `POST /reservations/{id}/check-out`
- `POST /reservations/{id}/cancel-request`
- `POST /reservations/{id}/move-room`
- `POST /reservations/{id}/extend-request`

`manual-confirm` is permission-gated and valid only for an approved payment-requirement mode. It cannot bypass online-payment policy.

### Payments

- `POST /payments/intents`
- `GET /payments/{id}`
- `POST /webhooks/payments/{provider}`
- `POST /payments/{id}/refund-request`
- `POST /payments/reconciliation/run` — internal/admin only

### Guests and documents

- `GET /guests`
- `GET /guests/{id}`
- `POST /documents/upload-intents`
- `GET /documents/{id}/view-url`
- `DELETE /documents/{id}`

Document view URLs are short-lived, permission-checked, and audited.

### Voice internal tools

- `GET /internal/voice/property-profile`
- `POST /internal/voice/policy`
- `POST /internal/voice/availability`
- `POST /internal/voice/hold`
- `POST /internal/voice/whatsapp`
- `POST /internal/voice/handoff`
- `POST /internal/voice/call-outcome`

### Calls

- `GET /calls`
- `GET /calls/{id}`
- `GET /calls/{id}/transcript`
- `POST /calls/{id}/recording-access`
- `POST /calls/{id}/review`

Recording access returns an audited, short-lived URL when recording is enabled and the actor has permission.

### Team

- `GET /organizations/{organization_id}/memberships`
- `POST /organizations/{organization_id}/invitations`
- `POST /invitations/accept`
- `PATCH /memberships/{id}`
- `PUT /memberships/{id}/roles`
- `DELETE /memberships/{id}`

Organization and property mutations require optimistic version preconditions.
Invitation creation requires an idempotency key, stores only keyed token/key
hashes, and returns no raw invitation token. Property-scoped managers can see and
assign only their authorized properties. Unassigned or cross-tenant resources
return the same non-disclosing `404`; a visible resource lacking a requested
mutation permission returns `403`.

### Support access and audit

- `GET /organizations/{organization_id}/support-grants`
- `POST /organizations/{organization_id}/support-grants`
- `DELETE /support-grants/{grant_id}`
- `GET /organizations/{organization_id}/audit-events`

Support grants require an idempotency key, exact organization/property scope, a
reason, start and expiry, and a specific internal support identity. The default
permission set is read-only. The restricted `property.edit` support permission
requires explicit selection and confirmation; platform, grant-management, team,
and session permissions are never delegable. Grant authority is re-read from
PostgreSQL on every support request, so future, expired, revoked, wrong-user, and
scope-mismatched grants fail immediately. Tenant audit results are bounded,
stably ordered, property-scoped, append-only, and recursively redacted.

### Messaging and automation

- `GET /properties/{id}/automations`
- `PATCH /properties/{id}/automations/{key}`
- `POST /internal/automation/events` — StayZa sends a signed event to n8n
- `POST /webhooks/n8n/execution-results` — n8n reports status to StayZa
- `GET /properties/{id}/message-templates`

### Analytics and billing

- `GET /properties/{id}/insights/overview`
- `GET /properties/{id}/insights/calls`
- `GET /properties/{id}/insights/bookings`
- `GET /properties/{id}/insights/usage`
- `GET /subscriptions/current`
- `POST /subscriptions/change-plan`
- `POST /subscriptions/topups`
- `POST /webhooks/platform-billing/{provider}`
- `GET /billing/invoices`
- `GET /billing/transactions`
- `POST /billing/payment-method/setup`

## 30.3 API rules

- Validate request and response schemas with Pydantic.
- Require `Idempotency-Key` for side-effecting commands where retry is possible.
- Attach request ID and trace ID.
- Paginate list endpoints.
- Use a consistent error schema.
- Never expose raw provider errors, SQL, or stack traces.
- Audit critical commands.
- Rate-limit auth, demo, booking, document, and webhook endpoints.
- Authenticate internal endpoints with service identities and audience restrictions.
- Use optimistic concurrency/version checks for staff edits.
- Make webhook endpoints independent of browser cookies.

## 30.4 Published Milestone 1 contract

`docs/api/openapi.json` is deterministically generated from the FastAPI/Pydantic
runtime schema. Every `/api/v1` operation carries StayZa extensions for its
authentication mode, tenant scope, permission strings, idempotency requirement,
and implemented safe error codes. Cookie security schemes document transport;
they do not expose or move tokens into JavaScript.

`packages/api-client` generates operation request/response types from that
artifact and permission/error types from the validated machine catalogs. Its
small handwritten fetch runtime always uses cookie credentials, keeps CSRF only
in memory, refreshes CSRF once after a validation rejection, propagates aborts,
and exposes request/trace IDs and typed safe errors. It has no bearer-token or
credential-persistence path. Cross-tab refresh coordination stores only a
non-secret random generation marker in `localStorage`; no token, CSRF value,
identity, or tenant data is stored there. Organization/property IDs in paths
are never treated as backend authority.

Run `pnpm openapi:generate` after an approved additive API change and
`pnpm openapi:check` in review/CI. A stale artifact or generated client fails the
check.

---
