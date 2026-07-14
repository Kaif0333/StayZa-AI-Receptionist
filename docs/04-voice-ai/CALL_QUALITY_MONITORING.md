# Call Quality Monitoring

## Per-call technical metrics

- Telephony connect latency
- Audio packet loss/jitter where available
- STT first/final transcript latency
- LLM first token/complete response
- Tool-call latency
- TTS first audio
- End-to-end turn latency
- Barge-in stop
- Transfer result
- Provider route and retries

## Per-call quality outcomes

- Intent correct
- Critical fields correct
- Clarification count
- Safe recovery
- Hallucination flag
- Guest frustration
- Booking/WhatsApp/handoff outcome
- Reviewer disposition

## Review sampling

- 100% failed/low-confidence/wrong-outcome calls
- Random successful sample
- New prompt/provider/language sample
- Property complaint sample

## Alerts

- Latency regression
- Critical-field error
- Provider error spike
- Handoff failure
- Abandonment spike
- Cost anomaly
- Native-language complaint

Raw audio/transcript review obeys consent, permissions, and retention.
