# Environment Variable and Secret Specification

## Public configuration

Safe values may appear in `.env.example`:

- App environment/name
- Public application URLs
- Locale defaults
- Feature flags with non-sensitive values
- Local service ports

`NEXT_PUBLIC_STAYZA_AUTH_PHONE_ENABLED` is a build-time marketing-web capability
flag, not proof that SMS delivery exists. When omitted, development/test keeps
the local simulator phone path and a production build is email-only. Production
may expose phone onboarding only with the exact value `true` after the matching
backend delivery capability is approved and active; the backend remains
authoritative and rejects unsupported phone registration.

`DATABASE_PROVIDER`, `DATABASE_PROJECT_REFERENCE`, `DATABASE_RUNTIME_CONNECTION_MODE`,
`DATABASE_MIGRATION_CONNECTION_MODE`, and `DATABASE_TLS_CA_PATH` are non-secret
server configuration. They may be represented by safe placeholders, but they
are not browser-public variables and must never receive a `NEXT_PUBLIC_`
prefix.

### Browser, API, CORS, and cookie-site contract

The following values are one synchronized deployment contract, not independent
redirect preferences:

| Variable | Consumer | Required non-local value |
|---|---|---|
| `PUBLIC_MARKETING_URL` | FastAPI origin policy and email links | Exact HTTPS marketing origin |
| `PUBLIC_HOTEL_URL` | FastAPI app-audience origin policy | Exact HTTPS hotel-workspace origin |
| `PUBLIC_ADMIN_URL` | FastAPI admin-audience origin policy | Exact HTTPS admin origin |
| `PUBLIC_API_URL` | FastAPI topology validation | Exact, separate HTTPS API origin |
| `BROWSER_COOKIE_SITE_DOMAIN` | FastAPI topology validation | Approved owned site apex/suffix containing all four hosts |
| `CORS_ALLOWED_ORIGINS` | FastAPI credentialed CORS/CSRF | Explicit unique marketing, hotel, and admin origins; no wildcard |
| `NEXT_PUBLIC_STAYZA_API_URL` | All three Next.js builds | Exactly the deployed `PUBLIC_API_URL` |
| `NEXT_PUBLIC_STAYZA_HOTEL_URL` | Marketing authentication handoff | Exactly the deployed `PUBLIC_HOTEL_URL` |
| `NEXT_PUBLIC_STAYZA_MARKETING_URL` | Canonical marketing URL and hotel sign-out | Exactly the deployed `PUBLIC_MARKETING_URL` |

All four server origins must be distinct, HTTPS, and within
`BROWSER_COOKIE_SITE_DOMAIN`. This is mandatory because access, refresh, and
CSRF cookies are host-only on the API origin and `SameSite=Lax`; unrelated
platform preview domains are cross-site and cannot carry this authenticated
fetch contract. The configured site must be below a registrable public suffix;
shared hosting suffixes such as `vercel.app` and public suffixes such as
`co.uk` are rejected. Do not activate authentication on a topology such as a
`vercel.app` frontend calling an unrelated provider domain. Use approved
same-site custom hosts or keep authentication disabled.

Every `NEXT_PUBLIC_` value is compiled into a frontend artifact. Changing one
requires rebuilding and redeploying every affected app, then comparing the
rendered configuration with the backend environment record. A successful
frontend build alone does not prove backend CORS, DNS, TLS, cookie, or origin
alignment.

Only hotel-web enables automatic session refresh. Marketing and admin keep it
disabled while the audiences share one API-host cookie namespace. Public admin
activation and simultaneous app/admin sessions remain blocked until the
accepted namespace/isolation follow-up is complete.

### Authentication email contract

Local/test use `AUTH_EMAIL_PROVIDER=simulated` with both activation flags false;
it sends no message. A non-local verification-email candidate requires all of:

- `AUTH_EMAIL_ENABLED=true` and `AUTH_EMAIL_OPERATIONAL_READY=true` after the
  responsible-human provider/DNS/live-delivery gate;
- `AUTH_EMAIL_PROVIDER=resend`;
- secret-manager injection of `AUTH_EMAIL_RESEND_API_KEY`;
- verified `AUTH_EMAIL_FROM_ADDRESS`, bounded `AUTH_EMAIL_FROM_NAME`, optional
  `AUTH_EMAIL_REPLY_TO_ADDRESS`, and a bounded `AUTH_EMAIL_TIMEOUT_SECONDS`;
- an owned sending subdomain, SPF/DKIM, quota/cost alerts, monitoring, and real
  inbox, expiry, idempotency, resend, bounce, and rollback evidence.

The current provider adapter supports durable email account verification only.
Password recovery and membership invitations deliberately return a temporary
provider-unavailable response until their own durable outbox/UI paths exist.
Phone registration remains disabled in non-local builds until Indian DLT,
sender/template, provider, funding, and end-to-end SMS evidence are approved.
Verification outbox rows retain non-secret delivery state for idempotency, but
the current live row tombstones recipient and raw-token ciphertext as soon as it
enters a terminal delivered, superseded, or dead-letter state. This prevents
ordinary application retrieval; it is not cryptographic erasure of historical
MVCC, WAL, replica, or backup copies. Those residual encrypted copies remain
subject to the managed-database retention and encryption-key lifecycle.

## Secrets

Must come from an approved secret manager in staging/production:

- Database credentials
- Complete runtime and migration database URLs, because they contain credentials
- Redis credentials
- Session/JWT keys
- MFA AES encryption keys, recovery-code peppers, and pre-auth challenge peppers
- Encryption keys
- Provider API keys
- Telephony credentials
- WhatsApp credentials
- Payment webhook secrets
- Object-storage secrets
- n8n encryption/signing secrets
- Monitoring credentials

`REDIS_URL`, password/session/verification/rate-limit peppers, JWT private keys,
MFA encryption keys, lead encryption/lookup keys, provider credentials, and
database URLs are server-only. They must never use a `NEXT_PUBLIC_` prefix.
Public key paths, key IDs, and CA paths are non-secret configuration, but the
files and their integrity/rotation evidence remain controlled deployment
inputs.

Outside local/test, `REDIS_URL` must use `rediss://`, an explicit remote host and
port, dedicated authenticated credentials, and database `/0`. Query/fragment
connection overrides are rejected so certificate verification and hostname
checking cannot be weakened through the URL. Redis remains non-authoritative;
failure may degrade coordination or rate-limited features but cannot become
booking, inventory, payment, tenant, or audit truth.

The PostgreSQL CA certificate is public trust material rather than a credential,
but its deployment path and contents are integrity-controlled runtime
configuration. Replace it only through the same reviewed deployment process as
database configuration.

## Rules

- No real secret in Markdown, prompts, source control, fixtures, images, logs, or screenshots.
- Local development uses clearly marked local-only values.
- Production secrets rotate and are versioned.
- JWT and MFA encryption key configurations retain explicit key IDs so old
  material can be read during an approved rotation while new material uses only
  the active key.
- Local/test authentication keys and synthetic internal credentials exist only
  under ignored `.runtime/auth/`; bootstrap never prints their contents.
- Codex/Claude uses simulators when secrets are unavailable.
- Deployment retrieves production secrets directly from the secret manager.
- `DATABASE_URL` is the pooled `stayza_app` runtime credential.
  `MIGRATION_DATABASE_URL` is a different, direct migration-owner credential;
  the two roles, endpoints, and secret values must not be shared.
- API and worker deployments receive `DATABASE_URL` but never
  `MIGRATION_DATABASE_URL`. The controlled Alembic job receives
  `MIGRATION_DATABASE_URL` but never `DATABASE_URL`, JWT/MFA keys, authentication
  peppers, email-provider credentials, or other application secrets. The two
  minimal settings contracts are validated independently. An isolated
  deployment preflight may compare both credentials but must not launch either
  process or persist/print the values.
- Supabase staging/production sets the non-secret
  `DATABASE_PROJECT_REFERENCE`; both isolated contracts bind their own endpoint
  and username to that reference without reading the other credential.
- A Supabase project is used only as managed PostgreSQL unless a later approved
  ADR changes the architecture. Do not add Supabase Auth keys or move StayZa
  sessions, permissions, or tenant authorization into browser-side Supabase
  clients.
