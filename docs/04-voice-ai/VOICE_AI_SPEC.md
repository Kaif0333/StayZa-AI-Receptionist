# Voice AI Product Specification

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`
>
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.
>
> **Purpose:** Define provider-neutral caller behavior, safety, evaluation stages, and release gates.

## Revenue-gated sequence

- Milestone 9 is synthetic and recorded-audio evaluation only. It uses
  deterministic telephony/STT/text-LLM/TTS simulators plus licensed, manifest-hashed recorded fixtures to prove Pipecat/Flows, typed tools,
  conversation safety, failure handling, and reproducibility. It selects no
  provider, production route, or production language.
- Milestone 12 has six independently funded real-provider slices:
  telephony/transfer, streaming STT, exact-ID text LLM, streaming TTS,
  WhatsApp, and property payment. Passing one never activates another.
- Milestone 13 runs independent release evidence for `en-IN`, `hi-IN`, and
  Hinglish over the accepted real selected 8 kHz telephony route.

Real email and SMS remain simulated and disabled absent a separate approved
path. M09/M12 requirements in this document are planned evidence, not claims of
implementation or provider quality.

## Experience

Voice must be warm, professional, calm, concise, interruptible, low-latency,
clear with dates and rupee prices, and natural only for an independently
accepted routing profile. It must not be robotic, overenthusiastic, or
sales-aggressive. Native quality is unclaimed until M13 evidence exists.

Target call durations remain:

- simple information: 30–60 seconds;
- availability: 45–90 seconds;
- voice-to-WhatsApp booking: 60–120 seconds;
- full voice booking: 2–3 minutes; and
- complex or identity-sensitive exception: early safe handoff.

## Call behavior

- Keep the greeting under 10 seconds and ask intent early.
- Ask grouped but manageable questions and normally present at most two room options.
- Support VAD, barge-in/interruption, approximately 4–6 seconds of silence, no more than two reprompts, and a configured maximum-attempt fallback.
- Explicitly confirm every critical booking field; do not proceed on a negative or unclear confirmation.
- Move images, maps, long policies, and approved payment continuation to an eligible verified channel.
- Offer staffed verification, handoff, callback, WhatsApp continuation, or a controlled close when confidence or authority is insufficient.
- Never keep a confused caller in a long loop or silently lose a transfer.

## Supported intent boundary

The provider-neutral flow may handle general information, availability, price,
amenities, location/directions, check-in/out, published policy, new-booking
intake, existing-booking request, payment issue, late arrival, extension,
cancellation information, human help, wrong number/spam, no availability, and
group/corporate intake. Group/corporate requests and every unsupported or
exceptional operation go to staff.

Caller ID is not authentication. Existing-booking lookup, stay extension,
guest-specific disclosure, payment status, returning-guest preference, and any
other sensitive flow require an approved verified channel or staffed
verification path. Failure returns a generic non-enumerating response.

## Deterministic truth and speech

The runtime follows
`STT -> text LLM -> deterministic speech-plan and fact verifier -> critical-response renderer -> streaming TTS`.
The LLM may communicate, classify intent, propose typed slots, and request an
allowed tool; deterministic FastAPI services validate and PostgreSQL protects
truth.

No price, tax, policy, availability, booking, payment, cancellation, refund,
identity, or contact fact reaches TTS without an authoritative result ID and
version. The model and provider adapters cannot calculate or override these
facts, select tenant/property/contact scope, authorize a discount, or mutate
the database.

## Quality gates per routing profile

Each enabled `en-IN`, `hi-IN`, or Hinglish profile independently requires:

- at least 500 utterances and 100 complete booking conversations;
- at least 20 native reviewers and mean rating at least 4.3/5;
- at least 99% confirmed critical-field correctness;
- zero incorrect confirmed bookings;
- transfer success at least 95% over at least 50 controlled attempts, with zero silent loss and a fallback for every failure;
- median response-audio start at or below 1.2 seconds and p95 at or below 2.5 seconds; and
- profile-specific prompt/tool, tenant, truth, noise, accent, code-mixing, network, interruption, caller-verification, and rollback evidence.

Samples and reviewers never pool across profiles. Telugu, Marathi, and
Malayalam remain disabled.

## Evidence and disablement

- `EVID-M09-PROMPT-TOOL-REGRESSION`: `planned`
- `EVID-M09-PROVIDER-FAILURE-SIMULATION`: `planned`
- `EVID-M12-WEBHOOK-SECURITY-REAL-SLICE`: `planned`
- `EVID-M12-LLM-PROVIDER-ACTIVATION`: `planned`

All real provider, property, profile, transfer, WhatsApp, payment, and
auto-confirmation flags default off under the global emergency pause. A failed
or stale gate disables only the affected path and returns callers to the last
accepted simulator/profile, clarification, verified continuation, callback,
or staff without changing booking/payment truth. Quota exhaustion applies to
the next session; an active call is never cut for an ordinary allowance limit.
