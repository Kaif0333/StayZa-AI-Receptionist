---
paths:
  - "n8n/**/*.{json,md}"
  - "services/backend/src/stayza/automations/**/*.py"
---

# Automation Rules

- n8n acts only after backend truth exists.
- Verify signatures and deduplicate.
- No direct booking/payment database writes.
- No hotel-owned third-party credentials without approved licensing.
- Export workflows without secrets.
