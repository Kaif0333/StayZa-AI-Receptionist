# Incident Response Runbook

## Severity

- SEV-1: breach, booking corruption, widespread outage
- SEV-2: major payment/inventory/provider degradation
- SEV-3: partial feature failure
- SEV-4: minor issue

## Process

1. Detect and assign incident lead.
2. Contain.
3. Preserve logs/evidence.
4. Protect booking/payment integrity.
5. Activate manual/fallback operation.
6. Assess affected tenants/data.
7. Communicate appropriately.
8. Restore safely.
9. Validate.
10. Complete postmortem.
11. Track corrective actions.

## Immediate pause triggers

- Cross-tenant data exposure
- Wrong confirmed booking
- Unverified payment confirmation
- Repeated policy hallucination
- Compromised provider credential
- Identity-document exposure
