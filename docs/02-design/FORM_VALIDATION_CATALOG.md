# Form Validation Catalog

## Common

- Required fields use visible indication.
- Normalize phone to E.164.
- Email is optional unless workflow requires it.
- Trim and Unicode-normalize text.
- Reject control characters where inappropriate.
- Preserve user input after errors.
- Show field-level correction and top-level summary.

## Dates

- Check-in before checkout.
- Use property-local dates.
- Enforce minimum/maximum stay.
- Prevent past dates where inappropriate.
- Revalidate availability server-side.

## Rooms

- Room number unique within property.
- Range generator rejects collisions.
- Capacity values are positive and internally consistent.

## Money

- Integer minor units server-side.
- Currency required.
- Non-negative.
- Rate/tax effective dates valid.
- Client preview never substitutes server quote.

## Policies

- Required critical policies cannot remain unknown at go-live.
- Effective ranges cannot overlap incorrectly.
- Published version is immutable.

## Documents

- File type and size allowlist.
- Malware scan.
- Restricted access.
- Consent/purpose.
- No full ID number in filenames.

## Errors

Use plain correction:

- “Checkout must be after check-in.”
- “Room 104 already exists.”
- “That room was just booked. Choose another option.”

Avoid “Invalid input.”
