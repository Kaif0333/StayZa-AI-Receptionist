# Milestone 3 provisional inputs from secondary research

**Input date:** 11 August 2026
**Authority:** non-binding design input
**Milestone 3 entry:** full implementation/acceptance blocked; implemented
CR-0004 bounded preparation authority active through 11 November 2026
**Data mode:** deliberately synthetic only

## Purpose and boundary

This register converts the public secondary research into reversible design
inputs for Milestone 3 planning. It is not a Milestone 3 implementation plan
and does not satisfy Milestone 2. Implemented `CR-0004` authorizes only its
bounded preparation work, subject to its expiry and revalidation triggers.

No entry below is a fact about a real hotel. No field should be populated with
an industry average as though it were a property value. Candidate-derived data
must remain outside Git and AI/chat systems in the approved restricted evidence
environment.

The configuration and safety requirements below primarily inherit authority
from the Master Bible and the Milestone 3 contract. Secondary research helps
prioritize and stress-test them; it does not create or replace their authority.

## Assumption classes

- `safety_invariant` — required regardless of the selected wedge.
- `provisional_model_input` — useful for flexible design but not a product
  decision.
- `synthetic_fixture_only` — allowed solely for local/CI examples.
- `field_unknown` — must have no production default.

## Provisional inputs

| ID | Class | Input | Confidence | Design treatment | Revalidation |
|---|---|---|---|---|---|
| PI-01 | `provisional_model_input` | Owner-led independent hotels are the first research cohort | Medium | Do not encode ownership type as a system restriction | Full M2 sample |
| PI-02 | `provisional_model_input` | Primary research band is 15–50 rooms, with 51–100 as a comparison stratum | Low–medium | Room model must scale without band-specific rules | Property baselines |
| PI-03 | `provisional_model_input` | Western Hyderabad is the first recruitment geography hypothesis | Medium | Use configurable address/timezone/currency; no corridor-specific logic | Interviews and candidate map |
| PI-04 | `provisional_model_input` | Owner/GM may be buyer; operations/front-office lead may be champion | Low | Keep commercial roles separate from RBAC roles | Buyer/champion evidence |
| PI-05 | `safety_invariant` | One explicit system must authoritatively supply each critical hotel fact | High | Store authority, freshness, version, and health for every fact domain | Every property review |
| PI-06 | `provisional_model_input` | OTA, website, phone, WhatsApp, agent, corporate, and walk-in paths coexist | Medium | Separate discovery, enquiry, and completion channel taxonomies | Representative baseline; 30 days preferable where feasible, not an M2 threshold |
| PI-07 | `field_unknown` | Call/WhatsApp volume, missed-call rate, conversion, and revenue impact | Unknown | No default, target, ROI, dashboard claim, or capacity assumption | Instrumented baseline |
| PI-08 | `field_unknown` | English/Hindi/Hinglish/Telugu call mix | Unknown | Store ordered BCP-47 language tags and separately evaluated code-mix profiles or flags, such as an English/Hindi Hinglish profile; enable no production language from this report | Recorded/native-reviewed corpus |
| PI-09 | `safety_invariant` | Payment screenshots and caller statements are not payment authority | High | Provider-event or authorized staff verification only | Payment milestone evidence |
| PI-10 | `safety_invariant` | Integration failure cannot fall back to guessed rates, rooms, policies, or state | High | Fail closed with visible degradation and human recovery | Failure tests |
| PI-11 | `provisional_model_input` | FAQ, structured enquiry, read-only availability, WhatsApp continuation, and handoff are the safest first workflows | Medium | Model configuration inputs now; keep live execution behind later milestone flags | Field frequency and acceptance |
| PI-12 | `field_unknown` | PMS/channel-manager adoption and data quality in the target segment | Unknown | Adapter-neutral authority model; manual configuration is explicit, versioned, and reviewable | Technical-pilotability review |
| PI-13 | `field_unknown` | Willingness to pay and preferred commercial unit | Unknown | No commercial default derived from public statistics | Buyer interviews and LOIs |
| PI-14 | `synthetic_fixture_only` | A small single-property hotel can exercise the full hierarchy in local/CI | High for test utility only | Use visibly synthetic names and values; never present as customer evidence | Replace/add fixtures as model evolves |

## Configuration model requirements

The later Milestone 3 implementation plan should preserve these boundaries:

### Property structure

- Organization and property remain separate tenant-scoped entities.
- Buildings, wings, and floors are optional and cannot be required merely
  because a synthetic fixture uses them.
- Room type and physical room identity remain separate.
- Room identifiers are unique within the correct property scope and cannot
  cross organizations.
- Property-local timezone, currency, locale, and business-day boundaries are
  explicit.

### Commercial and policy configuration

- Amenities, meal plans, taxes, fees, deposits, check-in/check-out, occupancy,
  child/extra-bed, cancellation/no-show, ID, parking, accessibility, smoking,
  pet, and early/late policies are versioned facts.
- Draft, reviewed, published, effective-from, effective-to, owner, and audit
  state are explicit.
- “Unknown,” “not offered,” and “not configured” are distinct states.
- No rate, tax, discount, fee, refund, or exception is inferred by an LLM.

### Knowledge and contact configuration

- Directions, transport, restaurant hours, Wi-Fi, parking, local landmarks,
  emergency guidance, invoice help, and common guest questions are versioned.
- Every knowledge item records source, owner, review date, locale, and expiry or
  revalidation trigger.
- Escalation contacts are purpose-, property-, schedule-, and permission-bound.
- Languages use ordered BCP-47 tags; code-mix behavior such as Hinglish is a
  separate evaluated profile or flag, not a BCP-47 language tag. Neither is a
  hard-coded launch decision.

### Authority and integration state

- Each domain—inventory, rate, tax, policy, payment, reservation, and guest
  contact—records its authoritative source.
- Integration health and last successful synchronization are visible.
- Manual sources are never labeled realtime.
- Stale, conflicting, unavailable, or unreviewed state blocks dependent
  automated actions.
- Imports remain disabled until the Milestone 3 malware, archive, formula,
  quarantine, tenant-binding, deletion, and audit gates pass.

### Attribution and future instrumentation

Configuration should support distinct enumerations for:

- discovery source;
- enquiry channel;
- booking completion channel;
- OTA/platform identity;
- hotel-local business-hours classification; and
- human handoff destination and reason.

It must not ship synthetic conversion targets, missed-call rates, language
shares, OTA commissions, or ROI values as property defaults.

## Safe synthetic-fixture rules

Any later local/CI fixture must:

1. use a plainly fictional property, people, inventory, rates, policies, and
   contact details;
2. remain within local/CI/preview synthetic boundaries;
3. exercise optional hierarchy rather than define the only valid hierarchy;
4. include conflicting, stale, missing, denied, and cross-tenant negative
   cases;
5. include at least one manual-authority and one simulated-adapter state;
6. label every screen and artifact that might be mistaken for a live hotel; and
7. be deletable without touching accepted Milestone 0 or Milestone 1 data.

## Prohibited assumptions

The following may not be inserted as defaults, acceptance thresholds, or public
claims from secondary research:

- daily calls or enquiries;
- missed-call or lost-booking rate;
- occupancy, ADR, RevPAR, or average booking value;
- booking-channel percentages;
- front-desk headcount or shift coverage;
- PMS/channel-manager availability;
- language distribution;
- STT/TTS/LLM accuracy or latency;
- willingness to pay, ROI, or payback period;
- consent to call, message, or record; or
- pilotability, customer status, deployment, or intent.

## Future field-evidence reconciliation

When fieldwork becomes available:

1. compare the reviewed field sample with every `PI-*` entry;
2. record supporting, contradictory, and minority evidence;
3. update the accepted ICP/wedge only inside the approved decision process;
4. identify schema, fixture, UX, and workflow changes before Milestone 3
   acceptance;
5. keep migrations backward-safe and preserve tenant/audit history; and
6. remove or supersede any assumption that could cause unsafe automation.

## Disposition

- Secondary-research translation: `complete`
- Field validation: `not_started`
- Milestone 2 acceptance: `blocked`
- Milestone 3 full implementation authority: `not_granted`
- CR-0004 preparation authority: `implemented_until_2026-11-11_or_earlier_trigger`
- Production/customer data: `prohibited`
- Website claim change: `none`
