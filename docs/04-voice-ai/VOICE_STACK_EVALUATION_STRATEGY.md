# Voice-stack evaluation strategy

## Decision status

**Research date:** 9 August 2026  
**Status:** candidate strategy; no production provider selected

Documentation and vendor demonstrations cannot establish the best speech stack
for Indian hotel calls. StayZa will select providers through blind tests on
consented, real telephone-path audio. Browser microphone demos, studio samples,
and vendor accuracy claims are insufficient production evidence.

The initial safety-oriented architecture is:

`telephony adapter -> streaming STT -> deterministic dialogue controller and LLM -> typed hotel tools -> streaming TTS -> telephony adapter`

The stages remain replaceable through provider adapters. A speech or language
model never owns room availability, price, tax, policy, payment, booking,
cancellation, refund, or success state.

## Candidate shortlist

### Telephony

- [Exotel AgentStream](https://docs.exotel.com/exotel-agentstream/advanced) is
  the India-focused first integration candidate. It provides bidirectional PCM
  audio but does not choose StayZa's STT or TTS provider.
- [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams/websocket-messages)
  is the portability challenger and provides playback `mark` and `clear`
  controls for interruption handling.
- [Telnyx media streaming](https://developers.telnyx.com/docs/voice/programmable-voice/media-streaming)
  remains a codec and commercial challenger.

PSTN audio may contain only narrowband information even when a provider emits
16 kHz PCM. Upsampling cannot recreate frequencies that the call path removed.

### Speech to text

- [Deepgram Flux and Nova-3](https://developers.deepgram.com/docs/models-languages-overview/)
  are the first Hinglish conversational candidates because multilingual
  English/Hindi and code-switching behavior are explicitly documented.
- [Google Chirp 3](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3)
  is the adaptation-focused challenger for `en-IN` and `hi-IN`.
- [OpenAI Realtime transcription](https://developers.openai.com/api/docs/guides/realtime-transcription)
  is evaluated for low-latency streaming and orchestration fit.
- [Sarvam Saaras](https://docs.sarvam.ai/api/getting-started/models/saaras)
  remains a challenger only. StayZa's earlier accent and recognition experience
  means it receives no preference without materially better blinded results.
- [Azure Speech language support](https://learn.microsoft.com/azure/ai-services/speech-service/language-support)
  supplies another Indian-English/Hindi baseline.

### Text to speech

Blind telephone tests will compare individual voices, not provider names:

- Azure Indian English and Hindi voices
- Google `en-IN` voices
- Sarvam Bulbul
- Cartesia Sonic
- ElevenLabs multilingual voices

Language support does not prove a native Indian accent. Native listeners must
rate naturalness, pronunciation, intelligibility, warmth, consistency, and
trust after the audio has passed through the intended telephone codec.

## Dialogue and transaction safety

- All hotel facts come from versioned StayZa or PMS tools.
- The controller collects one ambiguous field at a time and reads back critical
  names, dates, phone numbers, room types, counts, and rupee amounts.
- Booking and payment mutations use strict schemas, server-side tenant
  authorization, explicit confirmation, idempotency keys, and result
  verification.
- Mutation tool calls are serialized. A provider failover never automatically
  replays a non-idempotent write.
- Unclear or cut-off speech causes clarification or human handoff, never a
  guessed date, amount, room, or identity.
- Payment uses a secure link. StayZa does not collect or store card data through
  the voice conversation.
- Cancellation, refund, payment-impacting actions, and policy exceptions begin
  with human approval.

OpenAI's [voice-agent architecture guide](https://developers.openai.com/api/docs/guides/voice-agents)
distinguishes chained and speech-to-speech approaches. StayZa begins with the
chained path for inspectable transcripts, replaceable providers, typed tools,
and approval-heavy operations. A Realtime speech-to-speech mode may be tested
for low-risk FAQ calls after the safety baseline passes.

## Evaluation corpus

Public datasets such as
[Svarah](https://huggingface.co/datasets/ai4bharat/Svarah),
[IndicVoices](https://aclanthology.org/2024.findings-acl.639/), and
[Vistaar](https://github.com/AI4Bharat/vistaar) support preliminary tests. The
production gate requires a consented StayZa corpus recorded through real call
paths and stratified by:

- Indian English, Hindi, and Hinglish;
- Hyderabad/Telangana and common guest-region accents;
- lobby, TV, traffic, fan, speakerphone, packet-loss, overlap, and interruption
  conditions;
- Indian names, hotel names, dates, room types, phone numbers, and rupee
  amounts;
- fast, soft, elderly, stressed, and non-native speech.

## Measures and starting gates

These are internal starting targets, not claims of universal industry
accuracy:

- STT: WER/CER plus exact critical-entity accuracy, slot F1, endpoint
  truncation, and code-switch preservation.
- TTS: native-listener preference and ITU-style mean opinion scoring after
  telephone transcoding.
- Dialogue: task completion, correct tool and arguments, policy grounding,
  false-action rate, and handoff success.
- Simple FAQ speech-end to audible response: p95 at or below 1.2 seconds.
- Tool-backed response: p95 at or below 2 seconds.
- Barge-in playback stop: p95 at or below 250 milliseconds.
- Unauthorized or duplicate writes: zero.
- Explicit confirmation before mutations: 100%.
- Safe handoff when automation cannot proceed: 100%.

“99% accuracy” must always name its denominator: transcription, critical
entities, task completion, or transaction safety. StayZa targets effectively
100% mutation safety through confirmation, refusal, and handoff rather than by
claiming any STT, TTS, voice, or LLM is universally perfect.

## Cost boundary

Free tiers, local fixtures, prerecorded replay, and provider trials can fund
the bake-off. Real production telephony, STT, TTS, and model inference cannot
truthfully remain zero-cost. The first paid use is a tightly bounded one-hotel
canary with human takeover, usage ceilings, monitoring, and immediate rollback.
