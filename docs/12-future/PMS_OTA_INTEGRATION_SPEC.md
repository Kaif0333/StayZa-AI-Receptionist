# PMS and OTA Integration Candidate

Broad PMS/OTA connectivity is a future M22 module. This specification defines
boundaries and a narrow inventory-truth exception; it does not select a vendor,
authorize credentials, promise compatibility, or make an external system
authoritative without a signed and tested arrangement.

## Default boundary

Before M22, a pilot should use one of the simpler accepted inventory arrangements
when possible: StayZa authoritative for a scoped room/channel set, Dedicated
pilot inventory, or Reconciliation/manual approval. File import, screens,
screenshots, email, staff chat, an LLM response, or n8n output never supplies live
transactional truth.

## Narrow inventory-truth exception

A narrow inventory-truth exception may be considered before the broad M22 module
only when a selected, otherwise eligible paid-pilot property cannot operate
safely under the other arrangements and requires a specific external system for
current inventory truth. The exception is separately reviewed and does not
activate broad PMS/OTA integration.

The review must freeze:

- the one property, external system, account, API/version, rooms, rate plans,
  channels, operation set, dates, environment, and data classes in scope;
- the external authority model and the exact read, hold, reserve, confirm,
  release, cancel, and reconcile semantics used by StayZa;
- authentication, tenant/property binding, permissions, encryption, secret
  ownership, provider/legal eligibility, retention, audit, webhook/polling
  verification, replay/idempotency, timeout, rate-limit, and spend boundaries;
- concurrency, stale-data, partial-failure, duplicate/out-of-order event,
  maintenance, outage, migration, reconciliation, and manual fallback cases;
- property-specific simulator and sandbox tests followed by the minimum accepted
  real slice, with all samples and thresholds frozen before observation; and
- owner, independent reviewer, approver, expiry, revalidation triggers, kill
  switch, rollback, guest/property communication, and closeout.

Automatic confirmation is allowed only when the accepted transactional
integration proves current availability and commits the reservation atomically
under the defined authority contract. Otherwise the request remains
`PENDING_APPROVAL` for named property staff. A timeout, ambiguous response,
unverified event, stale snapshot, or reconciliation gap always fails closed.

## Broad M22 module scope

If later selected, the broad module must complete the exact seven-step M22 cycle
as one module at a time. It must cover adapter contracts, certification or
partner terms, tenant isolation, property mapping, room/rate/channel identity,
inventory and reservation state machines, idempotency, outbox/reconciliation,
observability, support, migration, security, privacy, cost, simulators, paid
supervised pilot, and evidence-controlled scale.

## Explicit non-goals

- No automatic multi-vendor rollout, marketplace promise, real-time-sync claim,
  or compatibility count.
- No PMS/OTA control of StayZa tenant permissions, guest payment verification,
  refunds, model/tool authorization, or human exceptions.
- No live credentials in documentation, n8n, browser clients, test fixtures, or
  cloud-agent assumptions.
- No treating a narrow exception as reusable evidence for another property,
  provider, API version, operation, region, or data scope.

## Failure and rollback

On ambiguity, outage, security event, contract expiry, scope change, or control
failure, block new automatic confirmation for the affected scope, preserve
authoritative committed records, move eligible requests to staffed approval,
reconcile both systems, notify named owners, revoke/rotate scoped credentials as
approved, and require fresh review before reactivation.
