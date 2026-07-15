# API Error Catalog

All errors use the standard error envelope and a safe support reference.

| Code | HTTP | Retryable | User message |
|---|---:|---:|---|
| `AUTHENTICATION_REQUIRED` | 401 | No | Sign in to continue. |
| `AUTH_INVALID_CREDENTIALS` | 401 | No | Email/phone or password is incorrect. |
| `AUTH_VERIFICATION_REQUIRED` | 403 | No | Verify your email or phone before signing in. |
| `AUTH_SESSION_EXPIRED` | 401 | No | Your session has expired. Sign in again. |
| `AUTH_SESSION_REVOKED` | 401 | No | This session is no longer active. Sign in again. |
| `AUTH_REFRESH_REUSE_DETECTED` | 401 | No | This session is no longer active. Sign in again. |
| `AUTH_RATE_LIMITED` | 429 | Yes | Too many attempts. Try again shortly. |
| `AUTH_RECOVERY_INVALID` | 400 | No | This password reset link is invalid or expired. |
| `AUTH_MFA_REQUIRED` | 401 | Yes | Complete verification to continue. |
| `AUTH_MFA_INVALID` | 401 | No | The verification code is invalid or expired. |
| `AUTH_VERIFICATION_INVALID` | 400 | No | This verification link is invalid or expired. |
| `CSRF_INVALID` | 403 | No | Refresh the page and try again. |
| `CSRF_VALIDATION_FAILED` | 403 | No | Refresh the page and try again. |
| `FORBIDDEN` | 403 | No | You do not have permission for this action. |
| `PERMISSION_DENIED` | 403 | No | You do not have permission for this action. |
| `RESOURCE_NOT_FOUND` | 404 | No | The requested item was not found. |
| `TENANT_SCOPE_VIOLATION` | 404 | No | The requested item was not found. |
| `TENANT_CONTEXT_REQUIRED` | 400 | No | Choose an organization or property and try again. |
| `METHOD_NOT_ALLOWED` | 405 | No | This request method is not allowed. |
| `REQUEST_REJECTED` | 400 | No | The request could not be accepted. |
| `VALIDATION_ERROR` | 422 | No | Correct the highlighted fields. |
| `RESOURCE_CHANGED` | 409 | Yes | This information changed. Refresh and try again. |
| `VERSION_CONFLICT` | 409 | Yes | This information changed. Refresh and try again. |
| `SUPPORT_GRANT_REQUIRED` | 403 | No | An active support grant is required for this action. |
| `SUPPORT_GRANT_EXPIRED` | 403 | No | This support grant has expired. Request a new grant. |
| `ROOM_NO_LONGER_AVAILABLE` | 409 | No | That room is no longer available for the selected dates. |
| `HOLD_EXPIRED` | 409 | No | The room hold has expired. Check availability again. |
| `INVALID_STATE_TRANSITION` | 409 | No | This action is not allowed in the current status. |
| `IDEMPOTENCY_CONFLICT` | 409 | No | This request key was already used for another action. |
| `PAYMENT_SIGNATURE_INVALID` | 400 | No | The payment update could not be verified. |
| `PAYMENT_AMOUNT_MISMATCH` | 409 | No | The received payment does not match the expected amount. |
| `PROVIDER_TEMPORARILY_UNAVAILABLE` | 503 | Yes | The service is temporarily unavailable. |
| `RATE_LIMITED` | 429 | Yes | Too many requests. Try again shortly. |
| `DOCUMENT_ACCESS_DENIED` | 403 | No | You do not have permission to view this document. |
| `INTERNAL_ERROR` | 500 | No | Something went wrong. Use the support reference if you contact us. |

Raw SQL, stack traces, secrets, provider internals, and cross-tenant identifiers are never returned.

`machine/api-error-catalog.yaml` labels each code as `implemented` or
`reserved`. Reserved codes are approved compatibility vocabulary for a later
flow and are not claimed as reachable until backend tests and OpenAPI metadata
move them to `implemented`.
