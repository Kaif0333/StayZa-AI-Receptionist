# Identity, Aadhaar, and Document Handling

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define default ID-at-check-in flow, hotel-configurable timing, upload security, masking, and post-MVP verification.

---

# 19. IDENTITY, AADHAAR, DOCUMENTS, AND PRE-CHECK-IN

## 19.1 Default MVP rule

Book first. Show accepted ID at check-in.

Do not require Aadhaar upload for a normal availability enquiry.

## 19.2 Hotel-controlled timing

- Before booking approval
- After payment
- Before arrival
- At physical check-in

## 19.3 Accepted documents

Configurable:

- Aadhaar
- Passport
- Driving licence
- Voter ID
- Other approved property document

Do not assume one document is universally mandatory.

## 19.4 Aadhaar handling

Until a dedicated compliance-reviewed flow is activated:

- Describe the feature as document upload or detail extraction.
- Do not claim official UIDAI authentication.
- Mask Aadhaar number.
- Restrict access.
- Log access.
- Delete according to approved retention.
- Prefer physical verification at reception.
- Do not expose full numbers in dashboard tables.

## 19.5 Document security

Required:

- Signed upload URL
- File type allowlist
- Size limits
- Malware scan
- Encryption
- Separate object storage path
- Least-privilege access
- Viewer watermark if practical
- Download disabled by default
- Auto deletion
- Audit log
- Guest consent and purpose notice

## 19.6 Pre-check-in module

Post-MVP:

- Secure link
- Guest details
- ID upload
- Arrival time
- Special requests
- Extracted-field review
- Staff verification
- Digital registration
- Retention and deletion
- Secure QR/offline verification only after legal and technical approval

---
