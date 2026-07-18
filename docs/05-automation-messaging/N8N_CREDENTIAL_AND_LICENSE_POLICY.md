# n8n Credential and License Policy

## Decision states

- `LEGAL-D-ACTIVATION`: `unresolved`; it covers the M11 recording, privacy,
  terms, invoicing/GST, refund, support, and DPA boundary.
- `LEGAL-M15-N8N-LICENSE`: `unresolved`; it separately covers the exact n8n
  commercial-use and credential-handling model.
- `EVID-M15-N8N-HARDENING`: `planned`.

Neither legal decision substitutes for the other. Each record requires an
owner, due boundary, supporting evidence, decision date, expiry or revalidation
trigger, scope, and blocked-state/rollback consequence. No chat message,
assumption, community interpretation, or generic vendor page is approval.

## Credential boundary

n8n is an internal StayZa automation engine. Hotel customers never receive the
editor and StayZa does not white-label or resell n8n. Hotel-owned telephony,
WhatsApp, payment, PMS, OTA, CRM, accounting, email, or SMS credentials remain
in StayZa's encrypted provider-adapter layer unless written licensing approval
explicitly permits the exact alternative.

n8n may use only approved StayZa-owned service credentials for an allowlisted
workflow. It receives signed, sanitized, minimum-data events. Payloads,
execution records, logs, exports, backups, screenshots, tickets, and source
control never contain plaintext secrets or unnecessary guest/provider data.

## Key custody, recovery, and rotation

The n8n credential-encryption key has a named human custodian, an authorized
non-synced secret-system location, least-privilege runtime injection, access
audit, rotation trigger, and documented emergency disable path. An encrypted,
versioned encryption-key backup is held separately from workflow/database
backups with split recovery authority where practical.

Before activation, a measured restore drill must prove that an approved operator
can restore the exact workflow/database/key set, validate credential usability,
and return to a known-good version without displaying or exporting credential
values. Recovery evidence records artifact identifiers, versions, timestamps,
actors, results, and rollback; it records no secret value. Rotation validates
new-key use and old-key rejection, with a tested rollback that does not re-enable
a suspected compromised key.

Missing license approval, key custody, encryption-key backup, recovery evidence,
restore drill, or credential-boundary proof keeps n8n disabled.
