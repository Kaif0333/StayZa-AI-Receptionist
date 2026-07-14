# Provider Simulator Specification

Every external provider adapter requires a deterministic simulator for local development and CI.

Required simulators:

- Telephony
- STT
- TTS
- LLM
- WhatsApp
- Email
- SMS
- Guest payment gateway
- StayZa platform billing
- Object storage
- n8n callback

Simulator requirements:

- Configurable success, timeout, rate limit, malformed response, duplicate webhook, and permanent failure
- Stable fixtures
- Provider request IDs
- Usage/cost fixtures
- No internet requirement
- No real guest data
- Contract tests shared with the production adapter where practical
