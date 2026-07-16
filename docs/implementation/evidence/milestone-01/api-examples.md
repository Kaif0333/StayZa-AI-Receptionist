# Milestone 1 Redacted API Examples

These examples are **illustrative and redacted** representations of the
versioned OpenAPI contract and verified automated-test outcomes. Placeholder
identifiers, cookies, CSRF values, passwords, MFA codes, timestamps, and support
references **must not be executed as credentials**. No value below is a real
hotel, user, token, cookie, secret, or production endpoint.

Authoritative schemas and error metadata are in `docs/api/openapi.json` at
SHA-256
`c78f31170e314da18c6627166393f687c60429cf3bf55c63fe0515a1d1728a4c`.
All browser mutations require credentialed cookies, an allowed `Origin`, and a
signed double-submit `X-CSRF-Token`.

## CSRF bootstrap

Illustrative request:

```http
GET /api/v1/security/csrf HTTP/1.1
Origin: http://localhost:3001
```

Redacted response shape:

```http
HTTP/1.1 200 OK
Set-Cookie: stayza_csrf_binding=<redacted>; HttpOnly; Path=/; SameSite=Lax
Set-Cookie: stayza_csrf=<redacted>; Path=/; SameSite=Lax
X-Request-ID: <redacted-request-id>

{
  "csrf_token": "<redacted-csrf>",
  "expires_in": 3600
}
```

The readable CSRF value is not an authentication credential. It is signed and
bound to the anonymous/session context through the separate HttpOnly binding
cookie; the server requires the binding cookie, readable cookie, matching
header, and allowed origin.

## Hotel-user login

Illustrative request body:

```http
POST /api/v1/auth/login HTTP/1.1
Origin: http://localhost:3001
Content-Type: application/json
X-CSRF-Token: <redacted-csrf>
Cookie: stayza_csrf_binding=<redacted>; stayza_csrf=<redacted>

{
  "identifier": "synthetic-owner@example.invalid",
  "password": "<redacted-password>",
  "audience": "app"
}
```

Redacted success shape:

```http
HTTP/1.1 200 OK
Set-Cookie: stayza_access=<redacted>; HttpOnly; Path=/; SameSite=Lax
Set-Cookie: stayza_refresh=<redacted>; HttpOnly; Path=/; SameSite=Lax
Set-Cookie: stayza_csrf_binding=<redacted>; HttpOnly; Path=/; SameSite=Lax
Set-Cookie: stayza_csrf=<redacted>; Path=/; SameSite=Lax

{"status":"authenticated"}
```

Access and refresh values are never returned in JSON. Production uses Secure
`__Host-` cookie names and no `Domain` attribute.

## Owner organization context

Illustrative redacted response to `GET /api/v1/organizations` after app login:

```json
{
  "items": [
    {
      "id": "00000000-0000-4000-8000-000000000001",
      "legal_name": "Synthetic StayZa Hotel",
      "display_name": "Synthetic StayZa Hotel",
      "slug": "synthetic-stayza-hotel",
      "status": "active",
      "default_locale": "en-IN",
      "timezone": "Asia/Kolkata",
      "currency": "INR",
      "version": 1,
      "created_at": "2026-07-15T00:00:00Z",
      "updated_at": "2026-07-15T00:00:00Z"
    }
  ],
  "next_cursor": null
}
```

The browser derives hotel context only from this authorized response. IDs sent
by the client remain routing inputs; backend membership, permission, explicit
scope predicates, and forced RLS remain authoritative.

## Non-disclosing cross-tenant denial

Another tenant's actual property UUID and a random UUID both produce the same
verified shape:

```http
HTTP/1.1 404 Not Found

{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "The requested item was not found.",
    "field_errors": [],
    "retryable": false,
    "support_reference": "<redacted-reference>"
  }
}
```

The response does not disclose whether the target exists. A redacted denial
event is recorded through the narrow audit append boundary.

## Visible same-tenant permission denial

An assigned front-desk agent can view a property but cannot edit it. An
illustrative `PATCH /api/v1/properties/{property_id}` denial is:

```http
HTTP/1.1 403 Forbidden

{
  "error": {
    "code": "PERMISSION_DENIED",
    "message": "You do not have permission for this action.",
    "field_errors": [],
    "retryable": false,
    "support_reference": "<redacted-reference>"
  }
}
```

The integration test asserts HTTP 403, no unauthorized mutation, and a
`permission_denied` audit event.

## Refresh replay and family revocation

The old refresh token after one successful rotation produces:

```http
HTTP/1.1 401 Unauthorized

{
  "error": {
    "code": "AUTH_REFRESH_REUSE_DETECTED",
    "message": "This session is no longer active. Sign in again.",
    "field_errors": [],
    "retryable": false,
    "support_reference": "<redacted-reference>"
  }
}
```

The newly rotated winner is then rejected by `GET /api/v1/auth/session` with
HTTP 401 `AUTH_SESSION_REVOKED`. No raw token or token hash is logged in the
audit record.

## Administrator MFA and audience separation

Illustrative challenge request:

```http
POST /api/v1/auth/mfa/challenge HTTP/1.1
Origin: http://localhost:3002
X-CSRF-Token: <redacted-csrf>
Content-Type: application/json

{
  "identifier": "synthetic-admin@example.invalid",
  "password": "<redacted-password>",
  "audience": "admin"
}
```

Enumeration-safe response:

```json
{"status":"challenge_issued","expires_in":300}
```

Verification sends only `{"code":"<redacted-one-time-code>"}`. The opaque
pre-authentication challenge remains HttpOnly and is never returned in the
payload. After successful MFA, the admin-session endpoint returns the `admin`
audience. A request with that session to the hotel tenant-property API is
rejected with HTTP 401 `AUTH_SESSION_EXPIRED`; platform administrator status is
not tenant authorization.

## Support grant expiry

When durable grant state has expired, the authorization layer returns the safe
catalog error:

```http
HTTP/1.1 403 Forbidden

{
  "error": {
    "code": "SUPPORT_GRANT_EXPIRED",
    "message": "This support grant has expired. Request a new grant.",
    "field_errors": [],
    "retryable": false,
    "support_reference": "<redacted-reference>"
  }
}
```

Future, revoked, wrong-user, wrong-tenant, wrong-property, and missing-grant
states also deny immediately. The exact public code may be the narrower
`SUPPORT_GRANT_REQUIRED` where revealing grant state is not appropriate.

## Rate-limit response

The bounded login harness receives only generic authentication failures until
the Redis-backed limit returns:

```http
HTTP/1.1 429 Too Many Requests
Retry-After: <bounded-seconds>

{
  "error": {
    "code": "AUTH_RATE_LIMITED",
    "message": "Too many attempts. Try again shortly.",
    "field_errors": [],
    "retryable": true,
    "support_reference": "<redacted-reference>"
  }
}
```

Identifier dimensions are keyed pseudonymous fingerprints, not raw email or
phone values.
