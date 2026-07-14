# Secure Software Development Lifecycle

## Design

- Threat model critical features.
- Classify data.
- Define tenant and permission boundaries.
- Define abuse cases and safe failure.
- Review third-party data terms and licenses.

## Development

- Branch protection
- Code review
- Typed validation
- Secret scanning
- Dependency pinning
- No production data in development
- Security tests with feature work

## CI

- SAST
- Dependency vulnerability scan
- Container scan
- IaC scan
- Secret scan
- Unit/integration/security tests
- SBOM generation

## Release

- Security sign-off for critical changes
- Migration/rollback
- Canary/feature flag
- Monitoring
- No unresolved critical/high findings without documented acceptance

## Operations

- Patch policy
- Access review
- Key rotation
- Vulnerability response
- Incident/postmortem
- Penetration test before enterprise expansion
