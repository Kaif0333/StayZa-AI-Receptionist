---
paths:
  - "services/voice-agent/**/*.py"
  - "voice/**/*"
---

# Voice Rules

- Use Pipecat Flows and limited tools per node.
- No web browsing, arbitrary HTTP, SQL, or direct database writes.
- Confirm critical fields.
- Record prompt, flow, model, voice, and provider versions.
- Clarify twice at most before safe recovery.
