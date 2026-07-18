# Compliance and Legal Gates

This file defines blocking decision records, not legal advice or a compliance
certification. Codex and other agents may implement configurable controls and
draft evidence, but only the named authorized human can accept a legal gate.

## `LEGAL-D-ACTIVATION`

Status: `unresolved`.

This M11 decision covers the exact recording/raw-audio and transcript notice and
consent model, privacy/retention/deletion terms, public/customer terms, property
and platform invoicing/GST/refund/support terms, and required DPA/data-transfer
readiness. It also records the permitted identity/Aadhaar handling boundary. It
does not approve n8n licensing or a provider slice.

## `LEGAL-M15-N8N-LICENSE`

Status: `unresolved`.

This separate M15 decision covers the exact self-hosted n8n commercial-use
model, customer-facing/product boundary, deployment topology, editor access,
StayZa-owned versus hotel-owned credentials, node/plugin licenses, backups,
support, and data handling. Written approval must cite the reviewed license or
commercial agreement and exact service model. It does not replace
`LEGAL-D-ACTIVATION`.

## Required record fields and consequences

Each decision records stable ID, status, scope, owner/decider, requested and due
boundary, evidence paths and hashes, decision date, rationale, constraints,
expiry/revalidation triggers, affected milestones/flags, and rollback or
blocked-state consequence. Chat approval without the accepted record and
evidence is insufficient.

A missing, unresolved, expired, stale, rejected, or out-of-scope decision keeps
the affected feature/provider/workflow disabled. n8n remains disabled and
`EVID-M15-N8N-HARDENING` remains `planned` until the exact deployed topology is
tested and the separate license decision is accepted.

## Other professional-review boundaries

Professional review is required before recording real calls, retaining raw
audio, collecting/extracting Aadhaar or other identity data, claiming identity
verification, publishing certifications or contractual SLAs, launching
cross-property guest memory, changing the guest-funds merchant model, setting
final public privacy/retention terms, or activating marketplace/corporate
modules. This revision changes none of those policies.
