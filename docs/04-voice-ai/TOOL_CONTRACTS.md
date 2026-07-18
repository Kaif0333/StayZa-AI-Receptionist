# Voice Tool Contracts

The voice LLM may call only a versioned allowlist of typed internal tools:

- `get_property_profile`
- `get_property_policy`
- `check_availability`
- `get_room_options`
- `create_temporary_hold`
- `send_whatsapp_booking_card`
- `get_booking_status`
- `request_human_handoff`
- `record_call_outcome`

## Identity, scope, and authorization

Every call requires authenticated short-lived service identity, the intended
service audience, trace/call ID, and server-side authorization. Organization,
property, route, caller/recipient, and permission scope are derived from the
authenticated call-session context, never from model-supplied scope. Caller ID
is not authentication.

Model arguments may contain business inputs such as requested dates, but the
backend rejects cross-property identifiers and reauthorizes the session,
resource, and action. Workers reauthorize again when asynchronous work runs.

## Schema and output contract

- Every tool has a strict typed input and output schema with unknown fields rejected.
- Every tool enforces bounded output; results are minimized, redacted, and classified as untrusted data.
- Price, tax, availability, policy, booking, payment, identity, and contact results include an authoritative result identifier and version.
- Never return database models, arbitrary SQL/HTTP capability, secrets, unrestricted documents, or another guest's information.
- Timeouts, normalized errors, stale versions, and authorization denial fail closed to clarification or handoff.

## Side effects and confirmation

Side effects require scoped idempotency, request hashing, bounded retries, and
immutable audit. Booking mutations use `read -> prepare -> confirm -> commit`:
the backend prepares an expiring server-derived hash over the authoritative
resource/version and critical fields; commit requires explicit caller
confirmation and an unchanged, authorized hash. The model cannot manufacture
or extend that hash.

WhatsApp continuation uses a verified session/channel recipient or staffed
verification path, never a model-supplied number. Tools cannot choose
discounts, refunds, cancellations, payment state, inventory truth, or automatic
confirmation authority.

## Speech and activation gates

Tool results do not go directly to TTS. The deterministic speech-plan/fact
verifier validates authoritative references and the critical-response renderer
produces the spoken facts.

- `EVID-M09-PROMPT-TOOL-REGRESSION`: `planned`
- `EVID-M12-LLM-PROVIDER-ACTIVATION`: `planned`

Every tool/prompt/model/provider combination records version, approval,
regression dataset, rollback version, and disable flag. Missing or stale
evidence leaves side-effecting tools disabled and routes the caller safely.
