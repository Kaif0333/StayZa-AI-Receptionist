# Vendor and Provider Risk Review

## Candidate-only rule

No vendor or provider becomes selected, mandatory, production-ready, or enabled
from this document. Each real M12 slice, future email/SMS path, n8n deployment,
and infrastructure service needs an independently accepted, current eligibility
record and a disabled-by-default tested fallback/exit path.

## Per-slice eligibility record

Record the stable decision ID and slice, vendor/product and exact service/model/
voice/account/region/version IDs, business role, activation owner, review date,
expiry/revalidation trigger, evidence IDs, and lifecycle/selection state. Also
record:

- payment-method and no-card feasibility, currency/tax, price, quota, rate and
  concurrency limits, INR hard cap, alert, and shutoff;
- data categories, purpose, region, retention/deletion, training/human-review
  use, encryption, access, subprocessors, export, and DPA/terms evidence;
- licensing/commercial-use constraints, support and incident process, service
  objectives, maintenance/lifecycle, portability, and termination;
- exact adapter/webhook/authentication contract, normalized errors, timeout,
  retry, idempotency, circuit state, observability, and evidence; and
- simulator/manual/hot-standby fallback, migration/export path, rollback owner,
  expiry consequence, and data/credential deletion verification.

Eligibility expires when the recorded date passes or when pricing, terms,
region, account/model/version, security posture, ownership, funding, route, or
data use changes. Missing or stale fields keep only that slice disabled.

## Covered classes

Telephony/transfer, STT, text LLM, TTS, WhatsApp, property payments, platform
billing, cloud/database/Redis/private storage, email/SMS, monitoring, and n8n
are reviewed separately. One accepted vendor product never proves another
slice, account, property, language profile, route, or data-use pattern.

For n8n, require separate `LEGAL-M15-N8N-LICENSE` approval and verified
`EVID-M15-N8N-HARDENING` for the exact topology. For the six M12 slices, preserve
their independent `PROVIDER-D-ELIGIBILITY:*` records and feature flags. A free
quota is not proof of commercial, privacy, payment-method, or production-data
eligibility.
