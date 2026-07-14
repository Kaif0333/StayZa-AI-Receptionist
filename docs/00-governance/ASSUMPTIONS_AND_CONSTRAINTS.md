# Assumptions and Constraints

## Business constraints

- Minimal/no founder-funded API spending before revenue
- Paid pilot or subscription before billable real guest traffic
- Initial customers are independent Indian properties
- Pricing remains configurable until pilot measurement
- StayZa does not hold guest room revenue in the MVP

## Product constraints

- Booking must be simple for guests
- Dashboard must be usable by non-technical staff
- WhatsApp is important but cannot be mandatory for every guest
- Identity is normally verified at check-in
- All paid plans include core features
- Human staff remain responsible for exceptions and physical operations

## Technical constraints

- Multi-tenant from the beginning
- Provider-independent interfaces
- Critical logic outside LLM and n8n
- Real-time voice latency must be measured end-to-end
- Production secrets are not expected to be available to cloud agents
- External provider and legal facts are revalidated at activation time
