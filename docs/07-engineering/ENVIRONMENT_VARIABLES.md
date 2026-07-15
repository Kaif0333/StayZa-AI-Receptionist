# Environment Variable and Secret Specification

## Public configuration

Safe values may appear in `.env.example`:

- App environment/name
- Public application URLs
- Locale defaults
- Feature flags with non-sensitive values
- Local service ports

## Secrets

Must come from an approved secret manager in staging/production:

- Database credentials
- Redis credentials
- Session/JWT keys
- MFA AES encryption keys, recovery-code peppers, and pre-auth challenge peppers
- Encryption keys
- Provider API keys
- Telephony credentials
- WhatsApp credentials
- Payment webhook secrets
- Object-storage secrets
- n8n encryption/signing secrets
- Monitoring credentials

## Rules

- No real secret in Markdown, prompts, source control, fixtures, images, logs, or screenshots.
- Local development uses clearly marked local-only values.
- Production secrets rotate and are versioned.
- JWT and MFA encryption key configurations retain explicit key IDs so old
  material can be read during an approved rotation while new material uses only
  the active key.
- Local/test authentication keys and synthetic internal credentials exist only
  under ignored `.runtime/auth/`; bootstrap never prints their contents.
- Codex/Claude uses simulators when secrets are unavailable.
- Deployment retrieves production secrets directly from the secret manager.
