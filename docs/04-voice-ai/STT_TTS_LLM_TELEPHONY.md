# STT, TTS, Text LLM, and Telephony Benchmark Strategy

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`
>
> **Research status:** benchmark input only; no production selection or activation.
>
> **checked_at: 2026-07-18**

## Decision boundary

Every route below has lifecycle status `candidate` and selection state
`not_selected`. This ordering is an M12 benchmark plan, not provider acceptance,
quality evidence, commercial eligibility, privacy approval, or language
release. Dynamic facts must be revalidated from the cited official source
before a funded test and again before activation. Any fact not established by
the cited source is `unknown_pending_revalidation`.

The M09 no-investment default is the deterministic simulator and licensed recorded fixtures,
with manifest hashes and approved use rights. No paid or
unavailable candidate can block M09. Unpaid endpoints whose terms permit model
training or human review receive synthetic, non-sensitive data only—never
guest, hotel-operational, confidential, credential, or production data.
The default has ₹0 incremental recurring spend. A free quota is not no-card or no-billing eligibility;
account, payment-method, region, privacy, quota, and commercial terms remain
part of the independently funded slice gate.

## Streaming STT candidate register

| Provider / candidate | Exact ID for future evidence | Benchmark role | Lifecycle | Selection | Official source(s) | Checked at |
|---|---|---|---|---|---|---|
| AssemblyAI Universal-3.5 Pro Realtime | `unknown_pending_revalidation` | Funded benchmark arm for Indian-English/Hindi/Hinglish telephone strata; exact locale, streaming, pricing, quota, data terms, region, and account eligibility remain gated. | `candidate` | `not_selected` | https://www.assemblyai.com/docs/faq/language-support-for-real-time-transcription ; https://www.assemblyai.com/docs/streaming/api-spec/streaming-websocket ; https://www.assemblyai.com/blog/universal-3-5-pro-realtime ; https://www.assemblyai.com/pricing ; https://www.assemblyai.com/docs/data-retention-and-model-training | 2026-07-18 |
| Deepgram Flux multilingual and Nova-3 | `unknown_pending_revalidation` | Independent funded challenger/hot-standby benchmark; exact model/locale/encoding, pricing, data program, quota, and region remain gated. | `candidate` | `not_selected` | https://developers.deepgram.com/docs/flux/language-prompting ; https://developers.deepgram.com/docs/flux/configuration ; https://developers.deepgram.com/docs/encoding ; https://developers.deepgram.com/docs/the-deepgram-model-improvement-partnership-program ; https://deepgram.com/pricing | 2026-07-18 |
| ElevenLabs Scribe v2 Realtime | `scribe_v2_realtime` | Additional funded streaming benchmark arm; language, account, price, quota, data, region, and 8 kHz quality still require slice evidence. | `candidate` | `not_selected` | https://elevenlabs.io/docs/api-reference/speech-to-text/v-1-speech-to-text-realtime | 2026-07-18 |

AWS, Google speech/Chirp STT, Azure Speech, OpenAI realtime-whisper,
Speechmatics, or another route may enter the register only after dated official
eligibility is attached. Until then every capability, exact ID, price, quota,
region, retention, training, and commercial term is
`unknown_pending_revalidation`; each named route remains `candidate` and
`not_selected`.

STT evaluation covers exact 8 kHz/G.711 route audio, Indian names/localities,
dates, rupee prices, room terms, accent/code mixing, noise, packet impairment,
barge-in, endpointing, partial/final timing, confidence behavior, and safe
failure. A score from one routing profile cannot release another.

## Streaming TTS candidate register

| Provider / candidate | Exact model and voice ID for future evidence | Benchmark role | Lifecycle | Selection | Official source(s) | Checked at |
|---|---|---|---|---|---|---|
| Gemini 2.5 Flash TTS | `unknown_pending_revalidation` | Funded Indian-native human-likeness/pronunciation arm per profile. | `candidate` | `not_selected` | https://docs.cloud.google.com/text-to-speech/docs/gemini-tts ; https://cloud.google.com/text-to-speech/pricing | 2026-07-18 |
| Azure Speech locale voices / Dragon HD | `unknown_pending_revalidation` | Funded locale-specific challenger; exact Indian locale/voice/streaming/region eligibility remains gated. | `candidate` | `not_selected` | https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support ; https://learn.microsoft.com/en-us/azure/ai-services/speech-service/high-definition-voices | 2026-07-18 |
| Google Chirp 3 HD | `unknown_pending_revalidation` | Funded locale/voice challenger; exact current Indian voice IDs and streaming route remain gated. | `candidate` | `not_selected` | https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd ; https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types?hl=en ; https://cloud.google.com/text-to-speech/pricing | 2026-07-18 |
| Cartesia current TTS models | `unknown_pending_revalidation` | Funded low-latency challenger; exact model lifecycle, locale, voice rights, and route remain gated. | `candidate` | `not_selected` | https://docs.cartesia.ai/build-with-cartesia/tts-models/latest ; https://docs.cartesia.ai/build-with-cartesia/tts-models/api-changes | 2026-07-18 |
| ElevenLabs current TTS models | `unknown_pending_revalidation` | Funded human-likeness challenger; exact model/voice, streaming, account, and data terms remain gated. | `candidate` | `not_selected` | https://elevenlabs.io/docs/overview/models | 2026-07-18 |
| Smallest Lightning 3.1 Pro | `unknown_pending_revalidation` | Funded Indian-voice/latency challenger; exact voice, endpoint lifecycle, commercial and data terms remain gated. | `candidate` | `not_selected` | https://docs.smallest.ai/waves/model-cards/text-to-speech/lightning-v-3-1-pro ; https://docs.smallest.ai/waves/api-reference/api-reference/text-to-speech/synthesize-lightning-v-31-speech | 2026-07-18 |

Blind-test voices separately for `en-IN`, `hi-IN`, and Hinglish over the exact
telephone route. Deterministically normalize rupees, dates, numbers, room IDs,
phone fragments, and policy wording. Pre-render emergency/control prompts and
never switch voices mid-utterance. Custom or cloned voices remain disabled
until speaker rights/consent, legal review, and the applicable TTS-slice and
profile gates pass.

## Text-LLM candidate register

| Provider / candidate label | Exact ID for future evidence | Benchmark role | Lifecycle | Selection | Official source(s) | Checked at |
|---|---|---|---|---|---|---|
| Gemini 3.5 Flash | `unknown_pending_revalidation` | Funded conversation benchmark arm; existence/exact stable ID, pricing, terms, strict tools, region, and production data eligibility require revalidation. | `candidate` | `not_selected` | https://ai.google.dev/gemini-api/docs/models ; https://ai.google.dev/gemini-api/docs/pricing ; https://ai.google.dev/gemini-api/terms ; https://ai.google.dev/gemini-api/docs/function-calling | 2026-07-18 |
| Gemini 3.1 Flash Lite | `unknown_pending_revalidation` | Funded low-latency benchmark arm with the same unresolved eligibility fields. | `candidate` | `not_selected` | https://ai.google.dev/gemini-api/docs/models ; https://ai.google.dev/gemini-api/docs/pricing ; https://ai.google.dev/gemini-api/terms ; https://ai.google.dev/gemini-api/docs/function-calling | 2026-07-18 |
| OpenAI GPT-5.6 Terra/Luna candidate labels | `unknown_pending_revalidation` | Funded challenger only if an exact current model and suitable strict-output/data terms are revalidated. | `candidate` | `not_selected` | https://developers.openai.com/api/docs/guides/function-calling#strict-mode ; https://developers.openai.com/api/docs/guides/your-data | 2026-07-18 |
| Anthropic Claude Sonnet 5 / Haiku 4.5 candidate labels | `unknown_pending_revalidation` | Funded challenger only if exact current IDs and suitable structured-output/data terms are revalidated. | `candidate` | `not_selected` | https://platform.claude.com/docs/en/about-claude/models/overview ; https://platform.claude.com/docs/en/build-with-claude/structured-outputs | 2026-07-18 |

Schema compliance is not factual correctness. Text LLMs may classify intent,
propose typed slots, choose from an allowlist, clarify, summarize, and draft
bounded non-critical wording. They never own inventory, price, tax, policy,
payment, booking, discount, cancellation, refund, identity, contact, tenant,
or permission truth. No live web, arbitrary URL, SQL, code execution,
unrestricted retrieval, model-supplied property/contact, or unbounded tool
output is permitted.

## Telephony candidate register

| Provider / route | Exact account/number/route IDs | Benchmark role | Lifecycle | Selection | Official source(s) | Checked at |
|---|---|---|---|---|---|---|
| Exotel AgentStream | `unknown_pending_revalidation` | Candidate Indian inbound streaming/transfer arm; account access, number, region, encoding, concurrency, recording control, webhooks, transfer, support, price, and commercial eligibility require funded evidence. | `candidate` | `not_selected` | https://developer.exotel.com/docs/agentstream/developer-guide | 2026-07-18 |
| Exotel SIP capability | `unknown_pending_revalidation` | Optional route candidate; current access/status and every commercial/technical field require revalidation. | `candidate` | `not_selected` | https://developer.exotel.com/docs/sip-trunking/overview | 2026-07-18 |

No telephony marketing page or successful call establishes transfer safety.
Acceptance requires at least 95% success over at least 50 controlled attempts,
zero silent loss, a tested staffed destination, and an approved fallback for
every failure.

## Sarvam challenger boundary

Sarvam is an optional India-focused challenger only, run blinded if the owner
funds and approves it after direct failed empirical accent/recognition
experience with Saaras/Bulbul. It has no preference or incumbent status and
does not select or replace any route. Sarvam Bulbul documentation is benchmark
input at https://docs.sarvam.ai/api/getting-started/models/bulbul (checked
2026-07-18). Exact Saaras/Bulbul IDs, STT/TTS eligibility, pricing, quota,
terms, region, and quality are `unknown_pending_revalidation`. Status remains
`candidate`; selection remains `not_selected`.

## Funding, routing, and evidence

M12 activates only independently accepted slices with exact identities,
owner, INR cap, expiry, quota alert, terms/region, normalized errors, latency,
usage/cost, circuit state, rollback, webhook/prompt evidence, and tested
shutoff/fallback. Route health, cost, or quota may affect the next new session
only within accepted flags. An active call is never cut for ordinary quota
exhaustion.

M13 release records exact telephony, STT, text-LLM, TTS/voice, prompt, flow,
dataset, network, and 8 kHz route identities per profile. Documentation
research alone cannot select, replace, or activate a provider or language.
