---
paths:
  - "services/backend/src/stayza/bookings/**/*.py"
  - "services/backend/src/stayza/payments/**/*.py"
---

# Booking and Payment Rules

- Protect room allocations with database constraints.
- Respect the approved state machines.
- Never confirm online payment from screenshots or frontend claims.
- Recheck inventory after expired-hold payment.
- Separate guest payments from StayZa platform billing.
- Write failing concurrency and idempotency tests first.
