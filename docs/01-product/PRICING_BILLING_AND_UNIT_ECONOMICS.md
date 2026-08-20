# Pricing, Billing, Usage, and Unit Economics

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `15adfd30892667f51e569b7e2e5bb26418d2d75dded4b4fc8756dbbf9b2a8fc8`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define guest payments, platform billing, public plan hypotheses, usage, and contribution measurement.

---

# 18. PAYMENTS AND FINANCIAL INTEGRITY

## 18.1 Merchant model

Preferred production model:

- Each hotel connects its own Razorpay, Cashfree, or approved gateway merchant account.
- Guest room revenue goes directly to the hotel.
- StayZa creates payment intents/links and tracks status.
- StayZa does not hold guest room revenue.
- Provider transaction fees belong to the hotel unless a contract states otherwise.

Gateway credentials must be encrypted, access-controlled, rotatable, and never exposed to the browser or n8n.

## 18.2 Payment flow

1. Backend validates reservation, hold, amount, currency, and payment requirement mode.
2. Backend creates a payment intent or link through the property’s adapter.
3. Store the internal reference, provider reference, amount, currency, and expiry.
4. Guest completes payment.
5. Gateway sends a webhook to `hooks.stayza.ai`.
6. Verify provider signature before parsing business meaning.
7. Enforce event and command idempotency.
8. Verify property, reservation, amount, currency, and provider reference.
9. Store the normalized event and the protected raw payload according to retention policy.
10. Update payment state.
11. Recheck hold/allocation validity.
12. Confirm the reservation transactionally only when the configured payment condition is satisfied.
13. Write audit and outbox events in the same transaction.
14. Send guest and hotel notifications asynchronously.

## 18.3 Confirmation by payment mode

- `FULL_PREPAYMENT`: required amount must be verified.
- `PARTIAL_DEPOSIT`: required deposit must be verified.
- `PAY_AT_PROPERTY`: authorized confirmation may occur without online payment.
- `NO_PREPAYMENT`: confirmation follows property policy and authorization.
- `MANUAL_STAFF_DECISION`: remains pending until authorized staff acts.

The voice agent and n8n cannot manually mark a payment successful.

## 18.4 Duplicate and delayed webhook handling

Use:

- Unique provider event ID
- Unique payment reference
- Idempotency key
- Row lock/transaction
- Safe replay
- Reconciliation job

If payment succeeds after a hold expires:

- Recheck the exact room or equivalent allocation.
- Confirm only if inventory remains valid.
- Otherwise create a conflict task for staff and inform the guest without promising a room.

## 18.5 Refunds

MVP rules:

- AI cannot refund.
- Receptionist cannot execute a refund.
- Authorized owner/manager may create a refund request.
- Reason and evidence are required.
- Backend calls the provider through an approved workflow.
- Provider webhook or reconciliation confirms the result.
- Reservation and payment history remain immutable/auditable.

## 18.6 Reconciliation

Scheduled reconciliation must:

- Compare recent gateway records with StayZa.
- Detect missing, duplicated, wrong-amount, or unknown transactions.
- Alert mismatches.
- Retry safe provider lookups.
- Never delete payment history.
- Produce an operational report.


## 18.7 StayZa platform subscription billing

Guest room payments and StayZa SaaS subscription payments are separate payment contexts.

Use two explicit abstractions:

- `PropertyPaymentProvider` — a hotel-owned merchant account used for guest room payments.
- `PlatformBillingProvider` — a StayZa-owned merchant account used for pilot fees, subscriptions, top-ups, and overages.

Rules:

- Never use a hotel’s merchant credentials to collect StayZa subscription revenue.
- Never use StayZa’s platform merchant account to receive hotel room revenue unless a future legally reviewed marketplace model is deliberately launched.
- Platform billing requires its own webhook signature, idempotency scope, invoices, GST fields, reconciliation, failed-payment handling, grace period, suspension, and reactivation workflow.
- Support UPI and other India-appropriate payment methods where the selected provider and merchant account permit them.
- Subscription access may enter a configurable grace period after failure, but active guest calls must not be terminated mid-call.
- Billing suspension must preserve hotel data and allow authorized export according to policy.
- The selected platform billing provider and merchant onboarding remain a pre-production commercial decision.

Required conceptual records:

- `subscription_payment_intents`
- `subscription_transactions`
- `subscription_webhook_events`
- `billing_invoices`
- `billing_credit_notes`

---

---

# 35. PRICING, BILLING, USAGE METERING, AND UNIT ECONOMICS

Every current plan, overage, and Founding Hotel value below remains an
unchanged configurable **commercial hypothesis** and excludes applicable GST.
Displaying these hypotheses **does not authorize automatic production activation**,
self-service go-live, provider spend, or a public pricing change.

## 35.0 Eligible funding and activation boundary

Eligible funding is cleared, spendable cash net of:

- GST liability
- collection fees
- expected credits or refunds
- refundable obligations

Before live guest traffic, eligible funding must cover setup charges plus
**125% of the P90 30-day incremental-cost forecast**. The forecast includes:

- telephony, STT, LLM, TTS, WhatsApp, payment, email, SMS, and other required
  provider slices
- production infrastructure, database/backup, monitoring, storage, bandwidth,
  and observability
- messaging and payment-collection costs
- native review, test callers, and telephone-quality evaluation
- required legal, commercial, tax/GST, privacy, recording, and invoicing work
- incremental onboarding and support
- expected retries, failure recovery, credits, and refunds

The paid-pilot order must have a hard minute cap and no uncapped founder
liability. Every paid activation records an owner, INR cap, expiry, quota alert,
and shutoff or fallback. Unresolved, stale, unfunded, or expired inputs block
activation rather than becoming optimistic defaults.

An approved **StayZa-owned** bank transfer, UPI, invoice, or payment link may
collect a pilot/platform fee only with verified settlement, GST treatment,
reconciliation, refund/credit terms, and audit evidence. This does not require
automatic recurring billing and does not activate production by itself.

Hotel guest-payment accounts remain separate from StayZa platform fees:

- Hotel-owned merchant credentials collect guest room revenue.
- StayZa-owned settlement or `PlatformBillingProvider` credentials collect
  StayZa pilot, subscription, top-up, or overage revenue.
- Credentials, webhooks, idempotency scopes, invoices, reconciliation,
  permissions, refunds/credits, and audit records never cross these contexts.

## 35.1 Public plan commercial hypotheses

| Plan | Monthly price | AI minutes | Rooms | Staff users | Concurrent AI calls | Analytics history |
|---|---:|---:|---:|---:|---:|---:|
| Essential | ₹4,999 | 300 | 30 | 5 | 1 | 90 days |
| Growth | ₹9,999 | 700 | 100 | 15 | 2 | 12 months |
| Professional | ₹19,999 | 1,500 | 250 | 40 | 4 | 24 months |
| Enterprise | Custom | Custom | Custom | Custom | Custom | Custom |

All paid plans include the complete core Front Desk feature set. Limits must be enforced through configuration, not scattered conditionals.

## 35.2 Founding Hotel Pilot commercial hypothesis

Baseline:

- ₹4,999
- One property
- 150 live AI minutes
- 14-day supervised pilot
- Guided onboarding
- Staff training
- Performance report
- Credit treatment governed by the active sales offer

No free production traffic. Synthetic demos may be free.

This is the M17 one-property, 14-day supervised-pilot hypothesis with 150
included live AI minutes. It is distinct from the later two-to-three-property,
500–1,000-funded-minute M18 validation cohort. No value here proves willingness
to pay, conversion, pilotability, or accepted activation.

## 35.3 Overage commercial hypotheses

Configurable:

- Essential: ₹16/min
- Growth: ₹15/min
- Professional: ₹14/min

Review after real provider quotations and 500–1,000 pilot minutes.

## 35.4 Usage alerts and exhaustion behavior

Alerts:

- 70%
- 85%
- 100%

Property choice:

- Continue with overage
- Buy top-up
- Upgrade
- Overflow-only
- Route calls to staff

Never terminate an active call because a plan allowance is exhausted. Apply policy to the next new call/session.

## 35.5 Usage metering

Immutable granular records:

- Connected telephony seconds
- AI session seconds
- STT seconds
- TTS characters/audio
- LLM input/output tokens
- Recording
- WhatsApp category/message
- SMS
- Storage
- Provider retries where chargeable

Daily rollups support billing and dashboards. Provider invoices must be reconcilable to StayZa usage.

## 35.6 Data retention by plan

Baseline product defaults:

- Essential: transcript/analytics access up to 90 days; raw recording disabled or short-retained
- Growth: analytics up to 12 months; recording retention configurable within approved cap
- Professional: analytics up to 24 months; higher approved recording cap
- Enterprise: contract and compliance based

Security and legal limits override commercial retention promises.

## 35.7 Pass-through and third-party costs

Clearly disclose where applicable:

- Meta/BSP messaging charges
- Payment-gateway fees
- Additional phone numbers
- Custom integrations
- Premium voice/provider features
- High-retention storage

Do not create surprise charges.

## 35.8 Configurable launch-partner offers

Launch Partner pricing, bonus minutes, assisted onboarding, and price protection must be versioned commercial offers. Do not hard-code them into the core plan model.

## 35.9 Unit economics

For a property and period:

```text
recognized subscription revenue
+ overage and top-up revenue
- telephony cost
- STT cost
- TTS cost
- LLM cost
- messaging cost
- infrastructure allocation
- payment collection cost
- support allocation
= contribution
```

Contribution is not net profit. Salaries, marketing, legal, development, tax, and company overhead remain separate.

Review pricing after:

- Provider quotation
- 500–1,000 real pilot minutes
- Average call duration
- WhatsApp completion
- Booking conversion
- Support load
- Failure/retry cost
- Infrastructure cost

---
