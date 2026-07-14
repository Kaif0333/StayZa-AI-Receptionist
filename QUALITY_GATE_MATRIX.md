# Quality Gate Matrix

| Gate | Required evidence | Blocking |
|---|---|---:|
| Requirements | Traceability and approved plan | Yes |
| Build | Reproducible build/lockfiles | Yes |
| Unit | Critical domain tests | Yes |
| Integration | DB/provider-simulator contracts | Yes |
| E2E | Critical user journeys | Yes |
| Tenant/RBAC | Cross-tenant and permission tests | Yes |
| Payment | Signature/idempotency/reconciliation tests | Yes |
| Inventory | Concurrency/exclusion tests | Yes |
| Voice | Accuracy/latency/tool/safe-recovery tests | Yes for enabled language |
| Accessibility | Automated + manual critical-flow checks | Yes |
| Security | Scans and reviewed critical findings | Yes |
| Performance | Budgets/load results | Yes |
| Migration | Upgrade/rollback/data validation | Yes |
| Observability | Logs/metrics/traces/alerts | Yes |
| Backup/DR | Restore evidence | Yes before production |
| Documentation | Runbook/changelog/status/evidence | Yes |
| Pilot | Real hotel acceptance metrics | Yes before broad production |
| Legal/commercial | Required approvals/accounts | Yes |

A failed blocking gate prevents progression.
