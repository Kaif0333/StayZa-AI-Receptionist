# Call Quality Monitoring

## Per-call technical metrics

- Telephony ring/connect/audio latency and exact route/number/encoding
- Audio packet loss, jitter, reconnect, and weak-network classification where available
- STT partial/final latency, exact model ID, errors, and route changes
- Text-LLM first token/complete response, exact model ID, tool and verifier latency
- Critical-response renderer and TTS first audio, exact model/voice ID
- End-to-end turn latency and barge-in stop
- Transfer attempt, destination class, connect/silent-loss/fallback outcome
- Provider retries, normalized errors, quota, circuit state, usage, and cost
- Prompt, flow, tool, dataset, fixture, and canonical feature-flag versions

## Per-call quality and safety outcomes

- Intent and independently confirmed critical fields correct
- Clarification and maximum-attempt behavior
- Authoritative result IDs/versions present before critical TTS
- Safe recovery and caller-verification path
- Hallucination, prompt/tool injection, cross-tenant, redaction, and leakage disposition
- Booking/WhatsApp/callback/handoff outcome and repeated-side-effect check
- Guest frustration and native-review disposition where consent permits

## Stage and profile separation

Label every record as M09 simulator/recorded fixture, M12 funded slice, M13
real selected-route 8 kHz evaluation, staging forecast, pilot actual, or scale.
Keep `en-IN`, `hi-IN`, and Hinglish results separate; do not aggregate away a
failing profile or route.

## Review sampling

- 100% of failed, low-confidence, wrong-outcome, transfer-failure, silent-loss, security, or complaint calls
- Random successful sample within the approved consent/retention boundary
- 100% of a newly introduced prompt/provider/voice/profile route until its approved sampling gate changes
- Property complaint and cost/quota anomaly samples

## Alerts and disablement

Alert on critical-field or wrong-confirmation error, provider/latency regression,
handoff failure or silent loss, abandonment, cross-tenant/security signal,
quota/circuit/cost anomaly, and native-language complaint. Alerts identify the
affected property/profile/route without exposing unnecessary PII.

The authorized owner can disable the exact property, profile, provider slice,
transfer route, or global voice path. Ordinary quota exhaustion applies to the
next session and never cuts an active call. Monitoring does not change booking
or payment truth.

Raw audio/transcript/reviewer access follows the unchanged property consent,
permissions, redaction, recording, retention, and deletion policy.
