# Performance Budget

## Marketing

- LCP ≤2.5 seconds at p75
- INP ≤200 ms
- CLS ≤0.1
- Static hero before 3D
- Lazy-load 3D/video
- Mobile fallback
- No essential action blocked by animation

## Hotel app

- Route shell interactive quickly on ordinary office laptops
- Common local interactions ≤200 ms perceived
- Normal API read p95 target <500 ms excluding providers
- Virtualize large lists
- Avoid full-page refresh for room updates
- Keep room grid usable for at least 500 rooms

## Guest booking

- Designed for constrained mobile
- Minimal JavaScript
- Optimized images
- One primary action
- Recover from interrupted payment/navigation

## Backend

- Database query budgets and indexes reviewed
- Connection pooling
- Queue backpressure
- Bounded provider timeouts
- Cache only derived/read data, never bypass transactional truth
