# Analytics Event Taxonomy

## Boundary and naming

Product analytics events use `domain.action` in past tense for completed
events. They are non-authoritative measurements, distinct from transactional
domain/outbox events and from the encrypted lead record. Analytics never
controls qualification, acceptance, activation, booking, payment, or inventory.

## Minimal M02 public funnel

Only the following public events are required. Properties are allowlisted and
coarse; omitted data cannot be added dynamically.

| Event | Purpose | Allowlisted properties | Owner | Retention | Consent state |
|---|---|---|---|---|---|
| `marketing.page_viewed` | Understand factual route reach | `route_key`, `device_class`, `bandwidth_class` | Product analytics owner | Approved M02 public-analytics period | Required before non-essential emission |
| `marketing.cta_selected` | Compare public CTA paths | `route_key`, `cta_key` | Product analytics owner | Approved M02 public-analytics period | Required before non-essential emission |
| `marketing.synthetic_demo_started` | Measure interest in the labeled demo | `route_key`, `demo_version`, `reduced_motion` | Product analytics owner | Approved M02 public-analytics period | Required before non-essential emission |
| `marketing.application_started` | Measure form starts without lead data | `form_key` | Product analytics owner | Approved M02 public-analytics period | Required before non-essential emission |
| `marketing.application_submitted` | Count accepted submissions without payload contents | `form_key`, `result_class` | Product analytics owner | Approved M02 public-analytics period | Required; durable lead consent is recorded separately |
| `marketing.application_failed` | Detect safe-form/degraded-path problems | `form_key`, `error_class`, `manual_fallback_offered` | Security and product owners | Shortest approved diagnostic period | Required before non-essential emission |
| `marketing.thank_you_viewed` | Measure completion without identifying the lead | `form_key` | Product analytics owner | Approved M02 public-analytics period | Required before non-essential emission |

Coarse room-count and call-volume estimates may exist only in the separately
protected lead record; they are still lead contents and do not enter analytics.
Event owners must document numerator, denominator, source, baseline method,
minimum sample, and decision action before using funnel results. Funnel
baselines and conversion targets are unresolved; no event count is a customer
or revenue claim.

## Prohibited analytics data

Public or authenticated analytics must never contain:

- name, **email**, **phone**, address, or other business-contact value
- **message text**, transcript, call audio, notes, or other **free text**
- **guest data**, identity data, booking details, or payment details
- room inventory, rates, policies, availability, credentials, or other
  **property operational data**
- form fields, attachments, qualification answers, or other **lead contents**
- URLs containing tokens, contact values, **query-string secrets**, or sensitive
  referrer data
- production secrets, provider payloads, raw errors, or unrestricted IDs

Session replay and heatmaps are disabled unless separately approved with
field-level suppression and evidence. No third-party analytics receives durable
lead contents. Tenant/property identifiers on later authenticated events must
be pseudonymous and scoped; public M02 events do not need them.

## Consent, retention, and failure behavior

- Record consent state and taxonomy version with every emitted event.
- Non-essential public analytics remains off before consent and stays off after
  withdrawal.
- Retention is the shortest approved period and must support deletion; a
  numeric period is not invented in this task.
- Logs, analytics, referrers, and metadata share the same sensitive-data
  exclusions.
- Analytics outage or denied consent cannot block public content, lead manual
  fallback, or application confirmation.
- Schema rejection fails closed and alerts the owner without falling back to an
  unrestricted payload.

Later authenticated events such as onboarding, availability, hold, booking,
call, handoff, messaging, automation, and usage measurements follow their
owning milestone, permission, tenant, consent, and retention contracts. They
are not evidence that M02 discovery, M16 readiness, or M17 activation passed.
