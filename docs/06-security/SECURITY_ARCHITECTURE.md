# Security Architecture

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define authentication, authorization, tenant isolation, encryption, audit, support access, and incident controls.

---

# 31. MULTI-TENANCY, RBAC, AUDIT, AND INTERNAL ADMINISTRATION

## 31.1 Organization model

One organization may own multiple properties.

Subscription default:

- Per property

Enterprise may use organization-level contract.

## 31.2 Staff across properties

Membership may be:

- Organization-wide
- Property-specific

Permission scope must be explicit.

## 31.3 Audit event

Fields:

- Actor type
- Actor ID
- Organization
- Property
- Action
- Resource
- Before summary
- After summary
- Reason
- IP
- User agent
- Trace ID
- Timestamp

Sensitive data should be redacted.

## 31.4 Internal admin

Must support:

- Account status
- Onboarding
- Subscription
- Usage
- Call health
- Provider health
- Feature flags
- Support access
- Audit
- Incident
- Suspension
- Go-live approval

StayZa staff must not casually browse guest data.

---

---

# 32. SECURITY, PRIVACY, RETENTION, AND INCIDENT HANDLING

## 32.1 Security baseline

- TLS everywhere
- Secure, HTTP-only cookies
- Explicit CSRF protection for cookie-authenticated changes
- Argon2id password hashing
- Mandatory MFA for StayZa administrators
- Strongly recommended/required owner MFA for billing, integrations, exports, and sensitive settings
- Secret manager
- No secrets in repository, image, logs, or n8n exports
- Least privilege
- Dependency, container, and secret scanning
- Rate limiting
- Input validation and output encoding
- File validation and malware scanning
- Signed URLs
- Encryption at rest and in transit
- Envelope encryption for restricted fields
- Encrypted backups
- Audit trails
- Session revocation
- Webhook signature verification
- Key rotation procedure
- Separate production and staging credentials

## 32.2 Recording and transcription

Property configuration may allow:

- No recording
- Recording with the required announcement/consent
- Transcript only
- Recording retained for an approved period

Rules:

- Legal and privacy review before production.
- Recording setting must be property-specific.
- A failed announcement/consent step must follow the approved safe behavior.
- Recording and transcript permissions are separate.
- Access is audited.
- Signed access URLs are short-lived.
- Raw audio should be disabled or short-retained by default.

## 32.3 Retention

Retention must be configurable within StayZa-approved minimums and maximums.

Examples:

- Raw audio: disabled or short period
- Transcript: operationally necessary period
- Call metadata: longer for audit/analytics
- Raw ID: shortest approved period
- Payment/audit records: financial/legal requirement
- Provider logs: minimized
- Deleted tenant data: removed from active systems and handled through backup expiry policy

The system must run deletion jobs and retain evidence that the policy was executed.

## 32.4 Redaction

Redact or tokenize:

- Full identity numbers
- Payment credentials
- OTPs
- Secrets
- Sensitive free text
- Full phone numbers in broad analytics
- Restricted document content
- Unnecessary PII before sending data to LLMs

## 32.5 Data rights and operational requests

Support:

- Authorized export
- Correction
- Deletion request
- Retention override where legally required
- Consent/opt-out history
- Request status and audit

## 32.6 Incident severity

- `SEV-1`: breach, booking corruption, widespread outage
- `SEV-2`: major provider, payment, or inventory degradation
- `SEV-3`: partial feature failure
- `SEV-4`: minor issue

## 32.7 Incident process

1. Detect.
2. Contain.
3. Preserve evidence.
4. Notify internal incident owner.
5. Disable or isolate affected integration if required.
6. Restore safe fallback.
7. Assess customers and data affected.
8. Communicate according to legal/contractual obligations.
9. Remediate.
10. Complete postmortem.
11. Track prevention actions.

## 32.8 Legal review gate

Before advanced identity verification, Aadhaar workflows, long recording retention, or public compliance claims:

- Obtain professional India-focused legal/privacy review.
- Verify current law, regulator guidance, and provider terms.
- Update contracts, privacy notice, consent, retention, and product copy.
- Do not describe extraction as official identity authentication unless it actually meets the approved process.

---
