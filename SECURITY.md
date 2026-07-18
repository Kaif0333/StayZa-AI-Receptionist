# Security policy

StayZa is proprietary software. The canonical architecture, incident, testing, privacy, and disclosure rules live in `docs/06-security/`.

## Private vulnerability reporting

Do not disclose a suspected vulnerability, credential, guest record, provider payload, exploit, or screenshot in a public issue, discussion, pull request, commit message, or CI log. Use GitHub's private vulnerability-reporting / Security Advisory channel when the repository owner has enabled it. If that external setting is unavailable, contact `@Kaif0333` through an already-established private channel and share only the minimum redacted reproduction. Repository files do not prove that GitHub private reporting or branch/ruleset enforcement is enabled.

Include the affected revision and surface, impact, redacted reproduction, safe containment suggestion, and whether credentials or live data may be involved. Never send a working secret value. For suspected credential exposure, revoke or disable and rotate first through the approved authority; deleting a file or commit is not remediation.

## Response expectations

The security owner will acknowledge, triage, preserve evidence, and route legal/customer decisions according to `docs/06-security/INCIDENT_RESPONSE.md`. Do not test against live hotels, guests, providers, or production-like systems without written authorization. Good-faith reporting does not authorize data access, persistence, disruption, social engineering, or cost-generating traffic.

Critical/high unresolved findings block release unless the responsible human records a time-bounded risk exception with owner, expiry, compensating controls, evidence, and rollback. No remediation-time claim is made until a separately approved, machine-enforced target exists.
