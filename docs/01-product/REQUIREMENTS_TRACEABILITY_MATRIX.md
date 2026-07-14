# Requirements Traceability Matrix

| ID | Requirement | Milestone | Primary area | Verification |
|---|---|---|---|---|
| REQ-001 | Tenant isolation | Milestone 1 | services/backend | Security tenant tests |
| REQ-002 | Ten rooms create ten cards | Milestone 3 | onboarding/rooms | Bulk room integration + UI test |
| REQ-003 | No overlapping allocations | Milestone 5 | bookings/database | Concurrency/exclusion tests |
| REQ-004 | Verified online payment only | Milestone 6 | payments | Webhook/signature/idempotency tests |
| REQ-005 | Separate platform billing | Milestone 6 | billing/payments | Merchant-context tests |
| REQ-006 | Three modes | Milestone 7 | apps/packages/ui | Visual/accessibility tests |
| REQ-007 | Typed voice tools | Milestone 8 | voice-agent/backend | Contract tests |
| REQ-008 | Critical field confirmation | Milestone 9 | voice flows/evals | Audio conversation tests |
| REQ-009 | Human fallback | Milestone 10 | telephony/handoffs | Transfer/fallback e2e |
| REQ-010 | Minimal WhatsApp booking | Milestone 11 | messaging/guest web | Mobile e2e |
| REQ-011 | n8n safety boundary | Milestone 12 | automation | No DB credential/write tests |
| REQ-012 | Usage not cutting active calls | Milestone 13 | billing/voice | Threshold integration test |
| REQ-013 | 20 concurrent calls | Milestone 14 | voice/infra | Load test |
| REQ-014 | Backup restore | Milestone 14 | infra/database | Restore evidence |
| REQ-015 | Native voice approval | Milestone 15 | voice eval | Human benchmark report |

This matrix is expanded as repository-specific requirements and tests are created. No requirement is considered complete without evidence.
