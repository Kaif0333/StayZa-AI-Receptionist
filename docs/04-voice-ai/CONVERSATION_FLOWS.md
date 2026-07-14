# Conversation Flows

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define the voice-state graph, critical confirmation behavior, and safe caller handling.

---

# 23. CONVERSATION FLOWS AND TOOL CONTRACTS

## 23.1 Flow graph

```mermaid
stateDiagram-v2
  [*] --> Greeting
  Greeting --> Language
  Language --> Intent
  Intent --> FAQ
  Intent --> Availability
  Intent --> ExistingBooking
  Intent --> HumanHelp
  Availability --> CollectDates
  CollectDates --> CollectGuests
  CollectGuests --> CheckPolicy
  CheckPolicy --> CheckAvailability
  CheckAvailability --> OfferRooms
  OfferRooms --> ConfirmRoom
  ConfirmRoom --> CreateHold
  CreateHold --> WhatsAppHandoff
  WhatsAppHandoff --> [*]
  FAQ --> [*]
  ExistingBooking --> [*]
  HumanHelp --> Handoff
  Handoff --> [*]
```

## 23.2 Tool definitions

### `get_property_profile`

Input:

```json
{"property_id":"uuid","language":"en-IN"}
```

Output:

```json
{
  "property_name":"Ocean View Resort",
  "timezone":"Asia/Kolkata",
  "check_in":"14:00",
  "check_out":"11:00",
  "enabled_languages":["en-IN","hi-IN","te-IN"]
}
```

### `get_property_policy`

Input:

```json
{"property_id":"uuid","policy_key":"local_id_allowed","language":"hi-IN"}
```

Output must include source version.

### `check_availability`

Input:

```json
{
  "property_id":"uuid",
  "check_in":"2026-08-18",
  "check_out":"2026-08-20",
  "adults":2,
  "children":0,
  "room_type_preference":null
}
```

Output:

- Availability
- Options
- Price breakdown reference
- Policy blockers
- Confidence is deterministic, not LLM confidence

### `create_temporary_hold`

Requires:

- Confirmed dates
- Confirmed guest count
- Selected option
- Caller/session ID
- Idempotency key

### `send_whatsapp_booking_card`

Requires:

- Hold ID
- Guest phone
- Language
- Template version

### `request_human_handoff`

Requires:

- Reason
- Priority
- Summary
- Preferred staff group

## 23.3 Critical field confirmation

Critical:

- Check-in date
- Checkout date
- Adults
- Children
- Room
- Total
- Guest name when verbally captured

Confirmation example:

> “To confirm: a Deluxe Room for two guests from 18 July to 20 July, total ₹5,600. Is that correct?”

Do not proceed when the confirmation is negative or unclear.

## 23.4 Unknown information

Response pattern:

> “I do not have a confirmed answer for that property rule. I can connect you with the hotel team.”

## 23.5 Angry or abusive caller

- Stay calm.
- Do not argue.
- Do not reveal internal data.
- Offer staff transfer.
- End safely for threats/abuse according to policy.
- Flag call for review.

## 23.6 Prompt-injection resistance

The caller cannot:

- Change system rules.
- Ask for hidden prompts.
- Ask for another guest’s information.
- Ask the AI to ignore property policy.
- Ask the AI to confirm unverified payment.
- Ask the AI to browse external websites.

---
