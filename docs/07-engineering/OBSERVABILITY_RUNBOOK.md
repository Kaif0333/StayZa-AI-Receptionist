# Observability and Reliability Runbook

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define logs, metrics, traces, alerts, objectives, degraded operation, backups, and recovery.

---

# 34. OBSERVABILITY, RELIABILITY, BACKUPS, AND DISASTER RECOVERY

## 34.1 Logs

Structured logs include:

- Request ID
- Trace ID
- Organization/property reference
- Service
- Event
- Provider
- Latency
- Outcome
- Error category

Do not log raw secrets, full document numbers, payment credentials, or unrestricted transcripts.

## 34.2 Metrics

Track:

- HTTP latency/error
- Database latency/locks/connections
- Queue depth and job failure
- Voice sessions and concurrency
- STT/LLM/TTS latency
- Time to first audio
- Barge-in responsiveness
- Transfer success
- Provider error/quota
- Booking and payment success
- Reconciliation mismatch
- Hold expiry
- Webhook retry
- n8n failure
- Cost per call and booking

## 34.3 Tracing

Use OpenTelemetry-compatible traces across:

- Telephony session
- Voice stages
- Tool calls
- API
- Database
- Provider
- Message delivery

Trace attributes must avoid unredacted PII.

## 34.4 Alerts

Critical examples:

- Payment webhook failure spike
- Allocation/exclusion violation
- Database unavailable
- Voice or telephony outage
- Cross-tenant access attempt
- Backup failure
- Call failure spike
- Transfer failure spike
- Cost/quota anomaly
- Outbox backlog

## 34.5 Backups

- Automated encrypted database backups
- Point-in-time recovery
- Separate failure domain/account where practical
- Object versioning/lifecycle rules
- n8n workflow export
- Configuration and infrastructure backups
- Secret recovery procedure
- Scheduled restore tests

## 34.6 Internal reliability objectives

Initial internal targets:

- Core transactional API availability: 99.9% monthly
- Hotel dashboard availability: 99.5% monthly
- Voice answering path availability: 99.5% monthly, including approved fallback
- Confirmed allocation overlap: zero
- Recovery Point Objective: 15 minutes or better for transactional data
- Recovery Time Objective: 4 hours or better for a regional/service disaster in the initial stage

These are engineering objectives, not public contractual SLAs until StayZa has the operational team and contracts to support them.

## 34.7 Degraded operation

When a non-critical service fails:

- Preserve bookings and payments.
- Queue notifications.
- Show a clear degraded status.
- Allow manual hotel operation.
- Reconcile later.

When voice fails:

- Transfer, overflow, WhatsApp, or callback according to property configuration.

---
