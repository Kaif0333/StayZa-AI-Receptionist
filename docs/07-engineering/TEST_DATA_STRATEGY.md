# Test Data Strategy

## Rules

- Synthetic by default.
- No production guest data in development or AI evaluation tiers.
- Deterministic seed data.
- Tenant-isolation fixtures.
- Indian names, locations, phone formats, dates, tax/rate scenarios.
- Audio data must have consent/license and manifest.

## Required datasets

- Demo property with two floors and ten rooms
- Last-room concurrency
- Multiple rate/tax/policy versions
- Pay-at-property, deposit, and full-prepayment
- Payment duplicate/delay/failure
- Voice utterances and full conversations
- Low bandwidth/mobile UI
- Restricted document samples that are synthetic
