# API Error Catalog

All errors use the standard error envelope and a safe support reference.

| Code | HTTP | Retryable | User message |
|---|---:|---:|---|
| `AUTH_INVALID_CREDENTIALS` | 401 | No | Email/phone or password is incorrect. |
| `AUTH_MFA_REQUIRED` | 401 | Yes | Complete verification to continue. |
| `FORBIDDEN` | 403 | No | You do not have permission for this action. |
| `RESOURCE_NOT_FOUND` | 404 | No | The requested item was not found. |
| `TENANT_SCOPE_VIOLATION` | 404 | No | The requested item was not found. |
| `VALIDATION_ERROR` | 422 | No | Correct the highlighted fields. |
| `RESOURCE_CHANGED` | 409 | Yes | This information changed. Refresh and try again. |
| `ROOM_NO_LONGER_AVAILABLE` | 409 | No | That room is no longer available for the selected dates. |
| `HOLD_EXPIRED` | 409 | No | The room hold has expired. Check availability again. |
| `INVALID_STATE_TRANSITION` | 409 | No | This action is not allowed in the current status. |
| `IDEMPOTENCY_CONFLICT` | 409 | No | The same request key was used with different data. |
| `PAYMENT_SIGNATURE_INVALID` | 400 | No | The payment update could not be verified. |
| `PAYMENT_AMOUNT_MISMATCH` | 409 | No | The received payment does not match the expected amount. |
| `PROVIDER_TEMPORARILY_UNAVAILABLE` | 503 | Yes | The service is temporarily unavailable. |
| `RATE_LIMITED` | 429 | Yes | Too many requests. Try again shortly. |
| `DOCUMENT_ACCESS_DENIED` | 403 | No | You do not have permission to view this document. |

Raw SQL, stack traces, secrets, provider internals, and cross-tenant identifiers are never returned.
