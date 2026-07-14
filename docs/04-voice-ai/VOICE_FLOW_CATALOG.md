# Voice Flow Catalog

| Flow | Objective | Allowed tools | Safety/fallback |
|---|---|---|---|
| general_information | Answer approved amenities/location/policy facts | get_property_profile, get_property_policy | Unknown fact -> staff |
| availability | Collect dates/guests and check live inventory | check_availability, get_room_options | Low confidence -> clarify |
| new_booking | Confirm option, create hold, send WhatsApp | create_temporary_hold, send_whatsapp_booking_card | Conflict -> recheck/offer alternative |
| existing_booking | Verify caller and summarize authorized booking | get_booking_status | Verification failure -> staff |
| late_arrival | Explain published rule and create staff task if needed | get_property_policy, request_human_handoff | No guarantee beyond policy |
| extension | Collect request and backend-check future inventory | get_booking_status, check_availability, request_human_handoff | Conflict/approval -> staff |
| cancellation_information | Explain policy and create request | get_property_policy, request_human_handoff | AI does not cancel paid booking |
| payment_issue | Check normalized status and guide safely | get_booking_status, request_human_handoff | Screenshot not authoritative |
| group_booking_intake | Collect rooms/guests/dates/purpose | request_human_handoff | No unrestricted negotiation |
| human_help | Transfer/callback/WhatsApp | request_human_handoff | Fallback on transfer failure |

Every flow is versioned, evaluated, feature-flagged, and limited to the minimum context/tools required.
