# WhatsApp, Email, and SMS Specification

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define guest and staff messaging channels, templates, localization, privacy, and delivery safety.

---

# 25. WHATSAPP, EMAIL, SMS, AND GUEST MESSAGING

## 25.1 WhatsApp role

WhatsApp is the preferred continuation channel for:

- Room photos
- Booking card
- Payment link
- Confirmation
- Arrival reminder
- Location
- Policy summary
- Human chat

## 25.2 WhatsApp templates

Required templates:

- Booking card
- Payment reminder
- Booking confirmed
- Booking failed/expired
- Arrival reminder
- Late-arrival confirmation
- Checkout reminder
- Review request
- Human handoff
- Callback confirmation
- Owner daily summary
- Usage alert

Templates must be localized.

## 25.3 Message safety

- Do not send sensitive full ID numbers.
- Do not expose internal notes.
- Respect opt-out.
- Prevent duplicate sends with event ID.
- Store provider delivery status.
- Retry temporary failures.
- Alert persistent failures.

## 25.4 Email

Use for:

- Invoices
- Detailed reports
- Staff invites
- Password/security notices
- Subscription notices
- Export completion

## 25.5 SMS

Use only when:

- WhatsApp is unavailable.
- Payment link requires fallback.
- Critical staff alert is configured.

---
