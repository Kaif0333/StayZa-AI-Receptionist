# Voice Tool Contracts

The voice LLM may call only typed internal tools.

Required tools:

- `get_property_profile`
- `get_property_policy`
- `check_availability`
- `get_room_options`
- `create_temporary_hold`
- `send_whatsapp_booking_card`
- `get_booking_status`
- `request_human_handoff`
- `record_call_outcome`

## Contract rules

- Validate every input server-side.
- Require property and service identity.
- Require idempotency for side effects.
- Return normalized, bounded output.
- Include source/version for policy and price facts.
- Do not expose database models.
- Do not permit arbitrary SQL or HTTP.
- Do not permit the LLM to choose unauthorized discounts, refunds, cancellations, or payment states.
