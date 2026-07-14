# Access Review and Key Rotation

## Access review

Monthly during early production:

- StayZa admin accounts
- Hotel owner/manager accounts
- Support grants
- Provider consoles
- Cloud/IAM
- Database access
- Object storage
- n8n
- CI/CD

Remove inactive and excessive access.

## Key rotation

Rotate:

- Session/JWT keys
- Encryption keys using versioned envelope encryption
- Webhook secrets
- Provider API keys
- Database/Redis credentials
- n8n signing/encryption keys

Rotation requires:

- Dual-read/dual-key transition where necessary
- Audit
- Test
- Rollback
- No secret in documentation
