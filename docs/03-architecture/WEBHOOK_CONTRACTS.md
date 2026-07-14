# Webhook Contracts

## General ingress

All provider webhooks enter through `hooks.stayza.ai`.

Required:

- HTTPS
- Raw-body capture where signature needs it
- Signature/timestamp validation
- Replay window
- Provider event ID uniqueness
- Idempotent normalization
- Fast acknowledgement
- Asynchronous processing
- Audit/trace ID
- Redacted logging

## Guest payment webhook

Verify:

- Provider
- Signature
- Event ID
- Merchant/property connection
- Payment reference
- Reservation
- Amount/currency
- Expected payment mode

## Platform billing webhook

Uses a separate endpoint, secret, idempotency scope, records, invoices, and reconciliation.

## Telephony webhook

Normalize:

- Call ID
- Number references
- Ring/connect/end
- Transfer
- Recording
- Failure reason
- Duration

Never trust client-supplied property scope without mapping from configured number/account.

## WhatsApp delivery webhook

Normalize:

- Message/template ID
- Recipient reference
- Sent/delivered/read/failed
- Error category
- Timestamp

## n8n execution result

n8n reports status only. It cannot alter booking or payment truth.

## Testing

Every webhook adapter must support duplicate, reordered, delayed, malformed, invalid-signature, and unknown-reference tests.
