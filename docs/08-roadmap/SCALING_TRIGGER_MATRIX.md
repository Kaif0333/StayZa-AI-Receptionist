# Scaling Trigger Matrix

| Trigger | Action |
|---|---|
| More than 5 active hotels | Multi-instance API/voice, stronger on-call, provider fallback |
| Sustained >60% voice concurrency | Add capacity before next property |
| DB p95 or locks degrade | Index/query review, pool/capacity plan |
| Queue age exceeds threshold | Add workers/backpressure/investigate |
| Provider error/latency exceeds gate | Route fallback or disable language |
| Contribution falls below target | Review scripts, routing, pricing, support cost |
| More than 10 hotels | Formal SLOs, stronger DR, customer success process |
| More than 20 hotels | Enterprise architecture review and next-stage roadmap |

Scaling is triggered by measured utilization and reliability, not customer count alone.
