# StayZa Product Requirements Document

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.
> **Source:** StayZa Master Product and Development Bible v1.4.
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.

## Product and outcome

StayZa is an India-first AI Front Desk and hotel-operations platform. The full
vision serves independent hospitality properties with **10–80 rooms**. Guests
receive concise, property-specific help; deterministic backend services own
availability, quotes, holds, payment state, and booking state; PostgreSQL
protects inventory; verified provider events protect online payments; humans
control exceptions and activation.

## Candidate launch wedge and unresolved decisions

The initial **candidate launch wedge** is an owner-led, single-property hotel or
lodge with **15–50 rooms**, meaningful phone/WhatsApp enquiry usage,
conventional inventory, and a property-side champion. It is an unvalidated
discovery hypothesis, not a validated public market claim.

The following fields are **explicitly unresolved** until M02 evidence exists
and responsible humans accept `COM-M2-ICP` and `COM-M2-LOI`:

| Decision field | Evidence required before selection | Current state |
|---|---|---|
| Geographic focus | Same-wedge discovery and serviceability evidence for a geographic focus within India | Explicitly unresolved |
| Language pair | Demand and feasibility evidence for a language pair | Explicitly unresolved |
| Economic buyer | Interview and willingness-to-pay evidence | Explicitly unresolved |
| Operational champion | A named authorized property-side person | Explicitly unresolved |
| Current alternatives and competitors | Current-alternative and competitor workflow comparison | Explicitly unresolved |
| Disqualifiers | Complex-PMS/OTA, inventory, legal, provider, support, and operating evidence | Explicitly unresolved |
| Baseline method | Sanitized, reviewable collection from at least five candidates | Explicitly unresolved |
| Pilotability | Technical review showing no new complex inventory integration is required | Explicitly unresolved |

Required M02 evidence is 15–20 interviews, 5–8 observations, sanitized
baselines from at least five candidate properties, three same-wedge signed
LOIs, and at least two technically pilotable properties. No interviews,
observations, baselines, LOIs, conversion results, or pilotability results are
claimed here. Evidence remains unverified and Milestone 2 remains unaccepted.

## Public experience and lead contract

Public marketing, product education, pricing, the Synthetic demonstration,
Founding Hotel applications, contact/help, and legal content require no login.
Login routes existing customers to the authenticated hotel application.
Application copy must not promise automatic production activation.

The public backend may persist only **consented business-contact lead data**
and qualification data. Coarse room-count and call-volume estimates are
allowed, but the intake **must never collect guest or hotel-operational data**,
including inventory, rates, policies, bookings, payments, credentials, guest
records, or messages. Lead delivery uses a **manual/internal task path**; n8n
is not required.

Durable storage requires data minimization, encryption, least-privilege access,
abuse controls, retention/deletion, export/backup, monitoring, a hard spend cap,
and a documented manual fallback. If compliant durable storage cannot operate
inside the approved hard cap, Milestone 2 remains unaccepted and intake must
fall back to the approved manual contact path.

## Revenue-gated release boundaries

- **M02:** discovery plus truthful, accessible, no-login public experience.
- **M03:** deterministic property and commercial configuration; no provider or
  go-live activation.
- **M10:** immutable usage/cost, plan hypotheses, and simulated StayZa platform
  billing separate from hotel guest payments.
- **M16:** fail-closed independent production-readiness review; it does not
  authorize live traffic.
- **M17:** one paid property, 14 days, up to the documented 150 included live AI
  minutes, supervised and reversible, only after both distinct M16 human
  decisions are accepted.

The current plan and Founding Hotel numbers remain commercial hypotheses. This
documentation does not authorize automatic activation, provider selection,
production language activation, public pricing changes, or live guest traffic.

## Experience and safety principles

- Minimum guest effort and mobile-first, low-bandwidth behavior.
- WCAG 2.2 AA target, keyboard and screen-reader operation, and 200% zoom.
- Explicit confirmation of every critical booking field.
- No unsupported customer, security, accuracy, uptime, certification, or
  revenue claims.
- Clarification, WhatsApp, callback, or human handoff whenever truth is
  uncertain.
- Human approval before live activation and immediate scoped pause/recovery.

## Success boundary

Success is measured through defined metric contracts and accepted evidence,
not raw volume or invented funnel targets. Safety, hotel value, guest effort,
voice quality, latency, cost, contribution, support load, and continuation are
reviewed only at their owning milestone gates.
