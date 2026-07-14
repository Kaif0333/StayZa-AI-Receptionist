# n8n Instructions

- n8n sends/synchronizes/reports after backend truth exists.
- It never controls availability, payment truth, reservation state, refunds, permissions, or live calls.
- Verify signed events and deduplicate.
- Fetch only safe payloads from StayZa APIs.
- Do not write booking/payment tables.
- Do not use hotel-owned third-party credentials without approved licensing/commercial terms.
- Export and version workflows; retain failure evidence.
