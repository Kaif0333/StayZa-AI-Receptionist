# Queue Retry and Dead-Letter Policy

## Retry classification

### Retryable

- Timeout
- Temporary provider 5xx
- Rate limit with backoff
- Short network failure
- Temporary database/Redis connectivity

### Non-retryable

- Invalid payload
- Permission failure
- Invalid signature
- Unknown tenant/resource
- Permanent provider rejection
- Policy violation

## Backoff

Use bounded exponential backoff with jitter. Every task has a maximum attempt count and deadline.

## Idempotency

Retries may never duplicate:

- Booking
- Payment capture/confirmation
- Refund
- Guest confirmation
- Room state mutation
- Usage charge

## Dead-letter behavior

After maximum attempts:

- Store failure reason and payload reference
- Alert appropriate owner
- Show operational task
- Preserve original event
- Support safe replay after correction

## Queue separation

Separate critical payment/booking, messaging, analytics, documents, and low-priority jobs so non-critical load cannot starve critical work.
