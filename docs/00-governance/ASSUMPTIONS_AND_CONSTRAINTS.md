# Assumptions and Constraints

## Business constraints

- Founder-funded recurring external spend is ₹0 during local and synthetic
  development by default.
- The lack of a founder credit or debit card is an explicit provider-selection
  constraint. A provider that requires an unavailable payment method remains
  simulated until an eligible business payment facility exists.
- Unpaid, unavailable, or commercially ineligible providers are simulator-only.
  Free or credit-backed access may support synthetic feasibility work but does
  not establish production eligibility.
- Billable real guest traffic requires an executed paid-pilot order and eligible
  funding. Eligible funding is cleared, spendable cash net of GST liability,
  collection fees, expected credits or refunds, and refundable obligations.
- Before live guest traffic, eligible funding must cover setup charges plus
  125% of the P90 30-day incremental-cost forecast.
- StayZa platform fees may be collected by an approved bank transfer, UPI,
  invoice, or payment link only after verified settlement and reconciliation.
  Hotel guest-payment merchant credentials never collect StayZa fees.
- Pricing remains configurable and the current public numeric prices remain
  hypotheses until separately approved after evidence.
- StayZa does not hold guest room revenue in the MVP.

## Product constraints

- The full target remains independent Indian properties with approximately
  10–80 rooms. The 15–50-room, owner-led, single-property hotel/lodge candidate
  launch wedge is an evidence-labeled hypothesis until `COM-M2-ICP` and
  `COM-M2-LOI` pass.
- Booking must be simple for guests.
- The dashboard must be usable by non-technical staff.
- WhatsApp is important but cannot be mandatory for every guest.
- Identity is normally verified at check-in.
- All paid plans include core features.
- Human staff remain responsible for exceptions and physical operations.
- A pilot property must have a signed and tested inventory-authority
  arrangement. Reconciliation mode requires named staff approval before every
  confirmation.
- Public secondary research and synthetic fixtures are provisional design
  inputs, not hotel facts or Milestone 2 evidence. Only after `CR-0004` reaches
  `Implemented` may its bounded Milestone 3 preparation lane proceed, and that
  model must remain configurable, synthetic-only, reversible, and free of a
  hard-coded wedge, geography, room band, language mix, channel mix, staffing
  model, call volume, or willingness-to-pay assumption. Reviewed field
  reconciliation remains mandatory before Milestone 3 acceptance, and the lane
  expires or revalidates on every trigger recorded in `CR-0004`.

## Technical constraints

- Multi-tenant from the beginning.
- Provider-independent interfaces and deterministic simulators.
- Critical logic outside the LLM, n8n, and provider adapters.
- Real-time voice latency measured end-to-end and through the funded 8 kHz
  telephone route before activation.
- Production secrets are not expected to be available to cloud agents.
- External provider and legal facts carry dated evidence and are revalidated at
  activation time and on the recorded expiry or trigger.
- Preview and pre-revenue public environments contain no production secrets,
  guest data, or hotel-operational data.
- No production/provider/product activation is implied by documentation
  acceptance.
