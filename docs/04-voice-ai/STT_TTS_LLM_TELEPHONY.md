# STT, TTS, LLM, and Telephony Strategy

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define planned providers, routing, fallbacks, commercial validation, and production restrictions.

---

# 22. STT, TTS, LLM, TELEPHONY, AND PROVIDER ROUTING

Provider choices are production defaults, not permanent lock-in. All dynamic provider facts must be revalidated before live activation.

## 22.1 Provider-adapter interfaces

Create:

- `STTProvider`
- `TTSProvider`
- `LLMProvider`
- `TelephonyProvider`
- `WhatsAppProvider`
- `PaymentProvider`
- `EmailProvider`
- `SMSProvider`
- `StorageProvider`

Every adapter supports:

- Health check
- Timeout
- Retry classification
- Usage/cost reporting
- Error normalization
- Provider request ID
- Circuit-breaker state
- Model/voice identifier
- Data-region metadata where relevant

## 22.2 STT production baseline

Initial candidates:

- Google Cloud Speech-to-Text V2 as the reference baseline
- ElevenLabs Scribe Realtime as a per-language challenger
- Azure Speech as fallback/challenger

Target locales:

- `en-IN`
- `hi-IN`
- `te-IN`
- `mr-IN`
- `ml-IN`

Use adaptation or keyterms for:

- Property names
- Room types
- Guest names
- Cities and localities
- Landmarks
- Aadhaar
- Check-in and checkout
- Deluxe
- Suite
- Villa
- Property-specific terminology

Select the production primary separately for each language through StayZa’s telephony-audio benchmark. Do not assume one STT provider is best for all languages.

## 22.3 TTS production baseline

Initial candidates:

- Google Cloud Chirp 3 HD locale-specific voices
- ElevenLabs TTS challenger after revenue/approved commercial access
- Azure locale-specific neural voices as fallback/challenger

Blind-test multiple voices per locale. Candidate voice names are evaluation inputs, not guaranteed final choices.

The final voice may differ by language while preserving the StayZa persona:

- Native
- Warm
- Calm
- Professional
- Clear with numbers and dates
- Natural with approved code-mixing
- Suitable over telephone audio

## 22.4 LLM baseline

Primary live conversation model:

- Provider: Gemini API
- Fixed model ID: `gemini-3.5-flash`

Background and lower-risk tasks:

- Provider: Gemini API
- Fixed model ID: `gemini-3.1-flash-lite`

Premium challenger/fallback after revenue:

- A current stable OpenAI model or another approved model selected through benchmark, privacy review, latency, and cost analysis

Rules:

- Never use a moving `latest` alias in production.
- Pin exact model IDs.
- Record model ID per call.
- Use low creativity and bounded response length.
- Require typed tool schemas and structured output where supported.
- Do not enable web browsing, code execution, or unrestricted retrieval in live calls.
- Real guest data must use provider terms suitable for production privacy.
- Free tiers are limited to synthetic development/evaluation unless their production data terms are explicitly approved.

## 22.5 LLM responsibilities

Allowed:

- Intent understanding
- Entity interpretation
- Natural response wording
- Selecting an allowed tool
- Clarification
- Summary
- Translation within approved languages

Not allowed:

- Inventory truth
- Final price
- Tax calculation
- Payment truth
- Refund or cancellation decision
- Policy invention
- Discount authorization
- Direct database mutation
- External internet research during a call

## 22.6 Telephony

Primary production candidate:

- Exotel AgentStream for real-time bidirectional call audio, subject to account access, technical test, capacity, and commercial quotation

Optional/fallback routes:

- Exotel or another approved SIP/telephony route behind `TelephonyProvider`
- A compatible secondary provider for resilience

Exotel SIP trunking must be treated as a capability requiring revalidation; where official documentation labels it Alpha or limited access, it cannot be assumed production-ready without written confirmation and testing.

Required capabilities:

- Indian virtual number
- Incoming call routing
- Bidirectional audio streaming
- Human transfer
- Call status webhook
- Recording control
- Concurrency
- DTMF where needed
- Number masking where appropriate
- Regional reliability
- Commercial support
- Observable provider call IDs

## 22.7 Provider routing and failover

Routing inputs:

- Language
- Property configuration
- Provider health
- Latency
- Quota
- Cost
- Quality benchmark
- Data-region rule
- Experiment/feature flag

Failover rules:

- A failure before speaking may switch provider transparently.
- A mid-call switch must preserve flow state and avoid repeating side-effecting tools.
- If safe continuation is not possible, transfer or offer WhatsApp/callback.
- Overflow must route to staff or a configured fallback; it must not silently reject the call.
- Circuit breakers prevent repeatedly calling a degraded provider.

## 22.8 Provider benchmark policy

Before enabling a language, test:

- Clean and 8 kHz telephone audio
- Traffic and reception noise
- Weak mobile-network audio
- Male and female speakers
- Age diversity
- Regional accents
- Code mixing
- Names
- Dates
- Prices
- Room terms
- Barge-in
- Long and short pauses

Store versioned datasets, provider configuration, results, and reviewer approval.

## 22.9 Free-tier and funding policy

Free tiers are for:

- Synthetic development
- Internal demos
- Provider comparison

Real hotel activation requires funded, production-appropriate providers. Pilot or subscription revenue must be collected before enabling billable live traffic when founder funding is unavailable.

---
