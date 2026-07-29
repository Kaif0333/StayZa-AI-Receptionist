# Open Questions and External Validation Gates

These are not missing product requirements. They are unresolved or
pending-evidence decisions controlled by external systems or responsible
humans. A gate remains open until its complete evidence is accepted; no row
below is marked resolved.

| Gate ID | Owner | Due boundary | Required evidence | Expiry/revalidation | Blocked state or rollback consequence |
|---|---|---|---|---|---|
| `HUM-M1-ACCESSIBILITY` | Project owner / responsible human | Before Milestone 1 status promotion and Milestone 2 entry | Owner statement `i accept milestone 1` recorded 29 July 2026 for recovery head `422e9e20`, later incorporated in reviewed tree `28b4b3c1`; per-journey keyboard order, visible focus, 200% zoom/reflow, and screen-reader observations remain required | Revalidate if the reviewed Milestone 1 UI changes materially | Milestone 1 remains awaiting human acceptance and Milestone 2 remains blocked; do not rewrite Milestone 1 history |
| `COM-M2-ICP` | Product/commercial owner | Before Milestone 2 acceptance | 15–20 owner/manager interviews, 5–8 observations, sanitized baseline data from at least five properties, selected wedge/geography/language/buyer/champion/disqualifiers and baseline method | Revalidate on wedge, geography, buyer, or language-focus change | Milestone 2 remains unaccepted; revert public ICP claims to hypothesis language |
| `COM-M2-LOI` | Product/commercial owner | Before Milestone 2 acceptance and therefore before Milestone 3 entry | Three signed same-wedge LOIs, including at least two properties pilotable without a new complex inventory integration | Revalidate if an LOI expires, is withdrawn, or the wedge changes | Milestone 2 remains unaccepted and Milestone 3 entry remains blocked |
| `COM-D-FUNDS` | Finance/commercial owner | Before Milestone 11 entry | Executed paid-pilot order, cleared eligible funding, setup charges, 125% of the P90 30-day forecast, hard minute cap, settlement/reconciliation evidence | Revalidate before each funded activation and when forecast, liability, refund, or funding changes | Customer-funded staging/live provider activation remains blocked; disable paid capacity if funding falls below the gate |
| `LEGAL-D-ACTIVATION` | Legal/privacy owner and responsible human | Before Milestone 11 entry | Privacy, recording, terms, data processing, invoicing/GST, support hours, cancellation, refund, and approved test-data decisions | Expires on relevant law, policy, data-flow, offer, or vendor change | Milestone 11 entry and live-data use remain blocked; roll back to synthetic/test data |
| `PROVIDER-D-ELIGIBILITY` | Provider/commercial/security owners | Before each applicable Milestone 12 provider slice | Dated eligibility, quote, KYC/credentials, data use, retention, region, support, quota, payment method, exit, spend cap, contract tests, and rollback evidence | Revalidate at the recorded expiry and on price, quota, terms, model/voice, region, or provider change | The affected slice stays simulated or is disabled; no substitute provider is inferred |
| `LEGAL-M15-N8N-LICENSE` | Legal/licensing owner | Before Milestone 15 n8n deployment | Written license decision for the exact commercial use, credential model, hosting topology, and permitted workflows | Revalidate on n8n license, topology, credential ownership, or use-case change | n8n remains undeployed/disabled; core booking operation continues without it |
| `HUM-M16-SECURITY-ACCEPTANCE` | Independent security reviewer and responsible human | Before Milestone 17 entry | Current M03/M07/M09/M12/M15/M16 blocking evidence, residual-risk decisions, compensating controls, named owner, expiry, and disable path | Expires on material threat, architecture, provider, release artifact, or evidence change | Milestone 17 remains blocked; pause affected property/language/provider or the global system |
| `HUM-M16-GO-LIVE` | Project owner / responsible human | Before Milestone 17 entry | Frozen pilot targets, final human-decision register, inventory authority, provider slices, staff transfer, emergency pause, support and rollback drills | Revalidate on material pilot scope, property, language, provider, inventory, or target change | Paid pilot remains blocked or returns to supervised test/shadow mode |

Other accounts and facts—cloud/region, telephony numbers and concurrency,
WhatsApp Business/templates, property guest-payment merchants, email/SMS,
monitoring, secret management, native voice approval, hotel rates/policies, and
public claims—must be linked to the applicable stable gate rather than recorded
as an unowned checklist item.

`LEGAL-M15-N8N-LICENSE` is the machine-resolvable license decision for the
approved Milestone 15 scope. It does not replace, narrow, broaden, or satisfy
`LEGAL-D-ACTIVATION`.
