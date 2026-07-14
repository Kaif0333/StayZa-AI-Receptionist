# Complete Testing Strategy

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define test levels, critical cases, quality gates, and completion criteria.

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

---

# 36. TESTING STRATEGY

## 36.1 Test pyramid

- Unit
- Domain/service
- Repository/integration
- API
- Provider contract
- End-to-end
- Voice flow
- Load
- Security
- Accessibility
- Visual regression
- Backup/restore

## 36.2 Critical booking tests

- Two customers request last room simultaneously
- Hold expires while payment is in progress
- Duplicate webhook
- Payment arrives after hold expiry
- Staff manual booking conflicts
- Room moved
- Extension conflicts with next booking
- Cancellation
- No-show
- Timezone/date boundary
- DST-safe even though India does not use DST
- Property data isolation

## 36.3 Voice tests

- Language detection
- Code switching
- Barge-in
- Silence
- Date ambiguity
- Number ambiguity
- Names
- Noise
- Provider timeout
- LLM timeout
- TTS failure
- Transfer failure
- Prompt injection
- Unknown policy
- No availability
- Repeated clarification

## 36.4 Payment tests

- Invalid signature
- Duplicate event
- Wrong amount
- Wrong currency
- Unknown reference
- Successful payment
- Failed payment
- Refund
- Reconciliation mismatch

## 36.5 Accessibility

- Keyboard
- Screen reader semantics
- Focus
- Contrast
- 200% zoom
- Reduced motion
- Touch targets
- Error suggestions
- Mobile forms
- Long translations

## 36.6 Load

Test:

- 20 concurrent calls
- Dashboard requests
- Outbox throughput
- n8n queue
- Webhook spike
- Room-map SSE clients
- Database locks
- Worker recovery

---

---

# 44. DEFINITION OF DONE

StayZa MVP is not done until:

- Marketing site works.
- Account and billing work.
- Onboarding works.
- Ten rooms generate ten visual cards.
- Rates/policies work.
- Availability is deterministic.
- Holds prevent conflicts.
- Payment webhook confirms booking.
- WhatsApp continuation works.
- Voice flow works in enabled languages.
- Human transfer works.
- Dashboard updates live.
- n8n automation is configurable.
- Usage is measured.
- Audit works.
- Tenant isolation is tested.
- Backups restore.
- 20-call load test passes.
- Critical fields meet target after confirmation.
- Native voice rating passes.
- Pilot succeeds.
- No unresolved critical security issue.
- No fake public claims.

---
