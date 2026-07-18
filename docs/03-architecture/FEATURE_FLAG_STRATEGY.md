# Feature Flag Strategy

## Flag classes

- Release
- Experiment
- Operational kill switch
- Provider route
- Language activation
- Commercial entitlement

## Canonical activation flags

These names are frozen for human-document consistency and later machine-contract
parity. Scope is stored as flag metadata, not interpolated into the flag name.
Every row below has default `off`; a missing, stale, or unreadable value is also
`off`.

| Canonical flag | Scope | Purpose |
|---|---|---|
| `voice.emergency_pause.global` | global | Stop new AI voice sessions and route them to the approved manual fallback. |
| `voice.property.enabled` | property | Permit an otherwise eligible property to accept new AI voice sessions. |
| `voice.language.en_in` | property and route | Release the independently accepted `en-IN` routing profile. |
| `voice.language.hi_in` | property and route | Release the independently accepted `hi-IN` routing profile. |
| `voice.language.hinglish_en_hi` | property and route | Release the independently accepted Hinglish routing profile. |
| `voice.provider_route.telephony_transfer` | property and route | Enable the accepted real telephony/transfer slice. |
| `voice.provider_route.streaming_stt` | property and route | Enable the accepted real streaming-STT slice. |
| `voice.provider_route.exact_id_text_llm` | property and route | Enable the accepted exact-ID text-LLM slice. |
| `voice.provider_route.streaming_tts` | property and route | Enable the accepted real streaming-TTS slice. |
| `voice.transfer.enabled` | property and staffed destination | Permit live transfer only after the destination and fallback pass. |
| `messaging.whatsapp.real_enabled` | property and provider connection | Enable the independently accepted real WhatsApp slice. |
| `payments.property.real_enabled` | property and merchant connection | Enable the independently accepted property-payment slice. |
| `booking.auto_confirmation.enabled` | property and inventory-authority mode | Permit deterministic backend auto-confirmation where the signed authority mode allows it. |
| `messaging.email.real_enabled` | property and provider connection | Enable real email only after a separately approved path; it is not an M12 slice. |
| `messaging.sms.real_enabled` | property and provider connection | Enable real SMS only after a separately approved path; it is not an M12 slice. |

Existing non-provider release flags remain available where their owning gates
apply, including `voice.recording`, `documents.upload`, `documents.ocr`,
`precheckin`, `group_booking`, `guest_memory`, `pms_integration.*`, and
`automation.workflow.*`. This task does not change recording, retention, or
identity policy.

## Evaluation order

For a new voice session, the backend evaluates the global pause first, followed
by property, language profile, provider-slice, transfer, messaging/payment, and
auto-confirmation eligibility. All required decisions, evidence, exact route
identities, expiry, and caps must be current. No child flag can override a
disabled parent or the global pause.

Quota exhaustion or a newly disabled route applies to the next new session.
An active call is never cut; it completes through the accepted route or a
tested safe handoff/continuation unless immediate containment is required for a
security or booking-integrity incident.

## Administration rules

- Server-side enforcement is authoritative; frontend visibility is not access control.
- Changes require an authorized actor, reason, scope, expiry/revalidation, and immutable audit.
- Every risky or real-provider flag has a tested shutoff/fallback and rollback version.
- Experiments cannot weaken tenant, consent, truth, payment, inventory, or safety gates.
- A stale flag or stale evidence fails closed to simulator, disabled, staffed, or manual operation.
