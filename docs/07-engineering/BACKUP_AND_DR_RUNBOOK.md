# Backup and Disaster Recovery Runbook

## Required

- Encrypted automated PostgreSQL backup
- Point-in-time recovery
- Separate failure domain
- Object storage lifecycle/versioning
- n8n workflow export
- Infrastructure/config backup
- Secret-recovery process
- Quarterly or more frequent restore test

## Initial objectives

- RPO: 15 minutes or better
- RTO: 4 hours or better for a major service/region failure

## Restore test evidence

- Backup identifier
- Restore environment
- Start/end time
- Data validation
- Tenant isolation validation
- Application smoke tests
- Issues and remediation
