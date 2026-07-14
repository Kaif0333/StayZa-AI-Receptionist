# Voice Runtime Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define the Pipecat runtime, service boundaries, session state, flow versioning, and failure handling.

---

# 21. VOICE RUNTIME ARCHITECTURE

## 21.1 Core runtime

Use:

- Python
- Pipecat
- Pipecat Flows
- Cascaded streaming `STT -> text LLM -> TTS`
- Telephony transport adapter
- FastAPI internal tool service
- Redis for ephemeral session coordination
- PostgreSQL for durable call records and outcomes

Pipecat Flows is used to divide the conversation into focused nodes with limited context and tools. It is not a substitute for deterministic business rules.

## 21.2 Live-call pipeline

```mermaid
flowchart LR
  A[Caller] --> B[Telephony Provider]
  B --> C[Pipecat Transport]
  C --> D[VAD / Turn Detection]
  D --> E[STT Router]
  E --> F[Pipecat Flow Node]
  F --> G[LLM Router]
  G --> H[StayZa Typed Tools]
  H --> I[FastAPI Domain Services]
  I --> J[PostgreSQL / Redis]
  G --> K[TTS Router]
  K --> C
  C --> B
  B --> A
```

## 21.3 Separation of concerns

The voice service handles:

- Audio streaming
- VAD
- Turn detection
- STT
- Flow state
- Text LLM conversation
- TTS
- Barge-in
- Session state
- Typed tool calls
- Transfer coordination
- Provider route
- Latency and usage measurement

The backend handles:

- Property data
- Availability
- Rates
- Policies
- Holds
- Reservations
- Payments
- Permissions
- Audit
- Notifications

## 21.4 Session state

Ephemeral state:

- Call ID
- Organization/property ID
- Caller phone reference
- Detected language
- Current flow node
- Collected entities
- Confirmation status
- Active hold
- Handoff state
- Provider route
- Latency metrics
- Prompt/flow version

Durable storage:

- Call metadata
- Transcript according to retention
- Summary
- Extracted entities
- Tool calls and normalized results
- Outcomes
- Failures
- Consent/recording notice
- Cost/usage
- Provider/model route
- Prompt and flow version

## 21.5 Flow-version discipline

Every production call records:

- Flow version
- Prompt version
- STT provider/model
- LLM provider/model
- TTS provider/voice
- Telephony provider
- Feature flags

A new flow or prompt must pass regression evaluation before rollout and should support percentage-based or property-specific deployment.

## 21.6 No direct database access

Voice workers call authenticated internal APIs. They do not write reservation, payment, policy, or room tables directly.

## 21.7 Safe failure

When a required voice component fails:

- Try the approved fallback only if it can continue safely and within latency limits.
- Never replay a tool command without idempotency.
- Do not silently switch language or voice in a confusing manner.
- Offer human transfer, callback, or WhatsApp continuation.
- Record the failure route and cost.

---
