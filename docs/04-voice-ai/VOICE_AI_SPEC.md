# Voice AI Product Specification

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define caller experience, supported intents, duration targets, quality metrics, and activation gates.

---

# 20. VOICE AI PRODUCT REQUIREMENTS

## 20.1 Experience

Voice must be:

- Native-sounding for each enabled language.
- Warm.
- Professional.
- Calm.
- Concise.
- Interruptible.
- Low-latency.
- Clear with dates and prices.
- Natural with code-mixing.
- Not robotic.
- Not overenthusiastic.
- Not sales-aggressive.

## 20.2 Target call durations

- Simple information: 30–60 seconds
- Availability: 45–90 seconds
- Voice-to-WhatsApp booking: 60–120 seconds
- Full voice booking: 2–3 minutes
- Complex exception: early handoff

## 20.3 Call behavior

- Greeting under 10 seconds.
- Ask intent early.
- Ask grouped but not overwhelming questions.
- Present at most two room options by default.
- Confirm critical details once.
- Move images, maps, long policies, and payment to WhatsApp.
- Support barge-in.
- Wait approximately 4–6 seconds for silence.
- Reprompt at most twice.
- Offer human or WhatsApp fallback.
- Do not keep a confused caller in a long loop.

## 20.4 Supported intents

- Availability
- Price
- Amenities
- Location
- Directions
- Check-in/out
- Policy
- New booking
- Existing booking
- Payment issue
- Late arrival
- Extension
- Cancellation information
- Human help
- Wrong number
- Irrelevant/spam
- No availability
- Group booking intake
- Corporate booking intake

Group and corporate requests are captured and handed to staff in MVP.

---

---

# 24. ACCURACY, LATENCY, EVALUATION, AND RELEASE GATES

## 24.1 Accuracy definition

Do not use a single vague “accuracy” metric.

Track:

- Word error rate
- Critical entity accuracy
- Intent accuracy
- Tool-call accuracy
- Policy answer accuracy
- Booking completion
- Safe recovery
- Hallucination rate
- Wrong-confirmation rate
- Human rating
- Task success

## 24.2 Required target

Critical field correctness after confirmation:

- At least 99%

Transactional:

- Zero double bookings in test suite
- Zero unverified payment confirmations
- Zero unauthorized refunds
- Zero direct LLM inventory mutations

## 24.3 Dataset

Per language:

- At least 500 utterances
- At least 100 complete booking conversations
- Multiple speakers
- Noise conditions
- Telephony encoding
- Dates and prices
- Names and locations
- Code mixing

## 24.4 Voice rating

At least 20 native speakers per language blind-rate:

- Accent authenticity
- Naturalness
- Warmth
- Clarity
- Hospitality tone
- Number pronunciation
- Code mixing
- Telephone quality

Minimum average:

- 4.3/5

## 24.5 Latency

Targets:

- Median time to first response audio ≤ 1.2 seconds
- 95th percentile ≤ 2.5 seconds
- Barge-in stop perceptibly fast
- Tool call timeouts explicit
- Fallback on provider degradation

## 24.6 Evaluation types

- Unit tests
- Flow-node tests
- Scripted voice-agent tests
- Tool-call assertions
- Semantic response assertions
- Audio regression
- Provider A/B benchmark
- Load tests
- Human review
- Pilot monitoring

## 24.7 Language activation

A language remains disabled if it fails any critical release gate.

---
