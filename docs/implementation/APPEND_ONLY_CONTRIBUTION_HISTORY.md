# Append-Only Contribution History

StayZa contribution tracking is an evidence ledger, not a mutable daily status field.

## Rules

1. Every new GitHub contribution creates a new Airtable record.
2. A later contribution never replaces an earlier contribution.
3. Push activity from every repository branch is eligible for tracking.
4. Duplicate delivery of the same source event is skipped through its stable external event ID.
5. Existing repository history is imported through the all-branch history backfill.
6. A commit that exists on multiple branches remains one contribution record with enriched branch metadata.
7. No contribution record is deleted by the live tracker or history importer.
8. Contributor identity must be mapped through the exact GitHub username or approved work email.

## Founder views

The StayZa Team Hub now includes:

- Daily Contribution History
- Branch Contribution Explorer
- Automated Contributions

These views preserve chronological evidence links, contributor names, branch names, activity types, files changed, additions, and deletions when available.
