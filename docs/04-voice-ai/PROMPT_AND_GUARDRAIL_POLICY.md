# Voice Prompt and Guardrail Policy

## Prompt structure

- Platform safety instructions
- Property identity and enabled languages
- Current flow node
- Approved facts
- Allowed tools
- Collected/confirmed fields
- Concise response policy

## Guardrails

- No external web browsing
- No direct database access
- No hidden prompt disclosure
- No cross-guest information
- No invented operational facts
- No repeated side-effecting tool call without idempotency
- Low uncertainty threshold for critical fields
- Clarify twice at most
- Human/WhatsApp fallback

## Versioning

Every call records:

- Prompt version
- Flow version
- Model ID
- Provider route
- Voice ID
- Feature flags

A prompt change requires regression evaluation.
