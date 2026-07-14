# Voice Cost and Latency Budget

## Latency target

Median response audio start: ≤1.2 seconds.  
95th percentile: ≤2.5 seconds.

Budget each stage:

- Turn detection
- STT finalization
- Flow/LLM decision
- Backend tool
- TTS first audio
- Transport

## Cost measurement

Per call record:

- Telephony seconds
- Voice-runtime session seconds
- STT seconds
- LLM tokens
- TTS characters/audio
- Recording
- Transfer
- Messaging continuation

## Optimization order

1. Remove unnecessary questions.
2. Cache approved static audio.
3. Move rich content/payment to WhatsApp.
4. Limit options to two.
5. Route simple tasks to cheaper bounded models.
6. Tune providers only after quality gates remain satisfied.

Cost optimization must never remove confirmation or safe fallback.
