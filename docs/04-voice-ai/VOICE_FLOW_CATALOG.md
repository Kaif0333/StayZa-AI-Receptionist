# Voice Flow Catalog

## Caller verification boundary

The rule is explicit: caller ID is not authentication. A provider-authenticated call and configured
number can establish the StayZa organization/property route, but cannot prove
the caller is the guest or authorize disclosure.

Existing-booking lookup, stay extension, payment-status disclosure,
cancellation intake tied to a guest, returning-guest information, contact
changes, and every other guest-specific flow require an approved verified channel or staffed verification path.
Without one, give a generic
non-enumerating response that neither confirms nor denies a booking or guest,
then offer safe callback, verified WhatsApp continuation, or staff handoff.

This documentation does not add a paid OTP service. A future verification
method needs its own funding, security/privacy, abuse, delivery, expiry,
recovery, and responsible-human approval. Never send guest or booking details
to a model-supplied WhatsApp number; the recipient must come from an approved
verified session/channel record or authorized staff correction.

## Catalog

| Flow | Objective | Allowed tools | Verification and safety/fallback |
|---|---|---|---|
| `general_information` | Answer approved amenities, location, and public policy facts. | `get_property_profile`, `get_property_policy` | Unknown/stale fact -> generic answer and staff; no guest data. |
| `availability` | Collect dates/guests and query deterministic inventory. | `check_availability`, `get_room_options` | Ambiguity -> clarify; authoritative result ID/version required before speech. |
| `new_booking` | Confirm an option, prepare/commit a hold, and offer continuation. | `create_temporary_hold`, `send_whatsapp_booking_card` | Explicit critical-field confirmation plus expiring server hash; conflict -> recheck/alternative. |
| `existing_booking` | Handle a guest-specific booking request. | `get_booking_status`, `request_human_handoff` | Approved verified channel or staffed verification path; failure -> generic non-enumerating response. |
| `late_arrival` | Explain public policy and capture a request. | `get_property_policy`, `request_human_handoff` | No guarantee beyond authoritative policy; booking-specific change needs verification/staff. |
| `extension` | Capture extension intent and backend-check future inventory/rate/policy. | `get_booking_status`, `check_availability`, `request_human_handoff` | Verification plus deterministic result required; conflict/approval -> staff, no promise. |
| `cancellation_information` | Explain public policy and route guest-specific intake. | `get_property_policy`, `request_human_handoff` | AI never cancels/refunds; guest-specific request needs verification/staff. |
| `payment_issue` | Give generic guidance or disclose an authorized normalized status. | `get_booking_status`, `request_human_handoff` | Screenshot is untrusted; status disclosure needs verification/staff and verified provider state. |
| `group_booking_intake` | Collect bounded rooms/guests/dates/purpose for staff. | `request_human_handoff` | No price/inventory promise or unrestricted negotiation. |
| `human_help` | Connect to configured staff or safe continuation. | `request_human_handoff` | Backend chooses property-bound destination; failed transfer -> callback/verified WhatsApp/staff-visible task with zero silent loss. |

Every flow is versioned, regression-evaluated, disabled by default until its
profile/route gates pass, bounded to minimum context/tools, and reversible to
the last accepted simulator or staffed fallback.
