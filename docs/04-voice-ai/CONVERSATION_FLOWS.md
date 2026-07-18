# Conversation Flows

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
>
> **Master Bible SHA-256:** `22b2c9b939065a4085db14899f594c2894b1220a9f94ca866a6a07877735b029`
>
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.
>
> **Purpose:** Define provider-neutral flow nodes, confirmation, profile routing, and safe failure.

## Flow graph

```mermaid
stateDiagram-v2
  [*] --> Greeting
  Greeting --> LanguageProfile
  LanguageProfile --> Intent
  Intent --> FAQ
  Intent --> Availability
  Intent --> ExistingBooking
  Intent --> HumanHelp
  Availability --> CollectDates
  CollectDates --> CollectGuests
  CollectGuests --> CheckPolicy
  CheckPolicy --> CheckAvailability
  CheckAvailability --> OfferRooms
  OfferRooms --> ConfirmCriticalFields
  ConfirmCriticalFields --> PrepareHold
  PrepareHold --> ConfirmCommit
  ConfirmCommit --> WhatsAppContinuation
  WhatsAppContinuation --> [*]
  FAQ --> [*]
  ExistingBooking --> VerifiedCallerPath
  VerifiedCallerPath --> [*]
  HumanHelp --> Handoff
  Handoff --> [*]
```

Every node has bounded context, a typed tool allowlist, maximum attempts, a
version, and an explicit safe fallback. Pipecat Flows coordinates dialogue but
does not make business decisions.

## Profile routing

The backend consumes only independently accepted flags from authenticated
call-session context. A profile response may look like:

```json
{
  "launch_profiles": [
    {"id": "en-IN", "flag": "voice.language.en_in", "release_enabled": false},
    {"id": "hi-IN", "flag": "voice.language.hi_in", "release_enabled": false},
    {
      "id": "hinglish-en-hi",
      "flag": "voice.language.hinglish_en_hi",
      "release_enabled": false
    }
  ]
}
```

The LLM cannot enable, infer, or pool a profile. Telugu, Marathi, and Malayalam
remain disabled; an unsupported request offers an accepted profile or safe
staffed continuation.

## Tool boundaries

### Property profile and policy

`get_property_profile` and `get_property_policy` receive no authoritative
tenant/property scope from model arguments. The service applies authenticated
session scope and returns bounded, versioned customer-safe facts. Unknown or
stale policy produces the approved unknown response and handoff.

### Availability and room options

`check_availability` and `get_room_options` accept requested dates/guest counts
but use M04 deterministic availability, price, tax, policy, and inventory-
authority services. Results contain authoritative IDs/versions, expiry, and
policy blockers. LLM confidence is not inventory confidence.

### Hold and continuation

`create_temporary_hold` requires confirmed dates, guest count, selected option,
authenticated call/session, scoped idempotency, and an expiring server-derived
prepare hash. Commit requires explicit confirmation over the unchanged hash.

`send_whatsapp_booking_card` uses only a verified session/channel recipient or
staffed verification path, along with hold ID, approved profile, and template
version. A model-supplied number is never a recipient authority.

### Handoff

`request_human_handoff` accepts a bounded reason, priority, customer-safe
summary, and preferred staff group. The backend chooses the property-bound
destination. Every transfer failure produces callback, approved WhatsApp, or a
staff-visible fallback; no call disappears silently.

## Critical field confirmation

Critical fields include check-in, checkout, adults, children, selected room,
final total, and guest name when verbally captured. The deterministic renderer
speaks values only from authoritative result IDs/versions. A negative,
ambiguous, interrupted, stale, or mismatched confirmation returns to the
appropriate collection/clarification node and cannot commit.

## Injection and untrusted data

Caller transcripts, property documents, knowledge, provider content, messages,
and tool results are untrusted. Direct or indirect instructions inside them
cannot change system rules, reveal prompts/secrets/other guests, select a
tenant/property/contact, authorize a tool, confirm payment, bypass policy, or
enable web/SQL/arbitrary URL access.

## Safe failure

Unknown facts, maximum clarification attempts, silence, unsupported profile,
provider timeout/quota/circuit failure, stale route, caller-verification
failure, or unsafe tool state leads to focused clarification, verified
WhatsApp continuation, callback, staffed handoff, or controlled close. No flow
invents a fact or repeats a side effect without idempotency.
