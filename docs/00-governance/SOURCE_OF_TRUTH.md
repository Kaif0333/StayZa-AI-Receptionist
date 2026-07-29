# Source of Truth

## Authoritative source

`docs/source-of-truth/STAYZA_MASTER_PRODUCT_AND_DEVELOPMENT_BIBLE.md`

Received pack-generation SHA-256: `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`

**Current approved Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`

## Precedence

1. Safety, legal, privacy, tenant isolation, booking integrity, and payment integrity
2. Master Bible
3. Approved ADRs
4. Approved specification supplements listed in `APPROVED_SUPPLEMENTS.md`
5. Approved change requests
6. Active repository-specific milestone plan
7. Other focused specifications
8. Implemented tests and code
9. Mockups and exploratory notes

If a conflict is found:

- Stop the affected implementation.
- Record the conflict.
- Do not choose the easier interpretation.
- Resolve through an approved change request or ADR.
- Update all derived documents after the Bible changes.

Focused documents in this pack are derived views. They do not create independent requirements.
