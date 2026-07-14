# Dependency and Version Policy

## Rules

- Pin lockfiles.
- Use supported runtime versions.
- Pin production AI model IDs.
- Prefer mature libraries with active maintenance.
- Avoid duplicate libraries for the same purpose.
- Review license and security before adding production dependencies.
- Document dependency reason and replacement path.
- Update in controlled batches.
- Test migrations and behavior.

## Cadence

- Critical security fixes: immediate controlled patch
- Routine dependencies: monthly
- Major framework upgrades: planned milestone
- Provider API deprecation: migration project with fallback

## Required artifacts

- JavaScript lockfile
- Python lockfile
- Container base image digest
- SBOM
- Third-party license register
- Renovation/update policy
