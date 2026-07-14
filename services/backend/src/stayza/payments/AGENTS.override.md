# Payment Domain Override

- Online payment success requires verified provider event/reconciliation.
- Screenshots are never authoritative.
- Guest room payments and StayZa subscription billing are separate contexts.
- Verify signature, event ID, amount, currency, reservation/property, and idempotency.
- Encrypt/rotate merchant credentials.
- Refunds require authorized audited workflow.
- Never expose provider secrets or raw errors.
