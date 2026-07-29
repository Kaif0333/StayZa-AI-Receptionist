# StayZa Automated Work Tracking Implementation

**Status:** Draft implementation for human review  
**Scope:** Internal company operations only  
**Product milestone impact:** None; this does not authorize or begin StayZa product implementation

> **Security supersession (22 July 2026):** The GitHub Actions tracker and
> history-backfill topology below is not approved for activation because it can
> combine teammate-controlled branch code with repository secrets. The recovery
> candidate deletes the tracked workflows, while affected stale refs remain
> frozen until GitHub-side disablement and secret review are proven. The
> exporters may run only from a reviewed revision in a trusted external/local
> boundary until a replacement design is separately approved and verified.

## Objective

Create an evidence-linked, privacy-respecting system that records approved company work from GitHub and Google Workspace into the StayZa Airtable Team Hub with minimal manual reporting.

## Architecture

```text
GitHub repository events
        |
        v
GitHub Actions tracker -----------+
                                   |
Google Workspace Admin audit log  |
Google Calendar approved calendars| 
        |                          |
        v                          v
Google Apps Script ----------> Airtable Automated Contributions
                                   |
                                   +--> Automation Health
                                   |
                                   +--> Google Chat founder alerts/digests
```

## System boundaries

This automation may record:

- StayZa repository commits, pull requests, reviews, and issues
- official Google Workspace Drive metadata events
- official project meetings from approved calendars
- evidence links and deterministic summaries
- integration failures and last-successful-sync timestamps

It must not record:

- screenshots, webcam, microphone, keystrokes, clipboard, or browser history
- personal Gmail or personal Drive contents
- document bodies for productivity scoring
- private location data unrelated to work
- automated employee rankings based only on commit count, additions, deletions, or time online

## Airtable data model

### Automated Contributions

Each record contains:

- source event identity for deduplication
- timestamp
- mapped teammate identity
- source and activity type
- project/repository/file context
- deterministic summary
- evidence link
- optional GitHub file-change statistics
- mapping and manager-verification state

### Automation Health

Each integration exposes:

- enabled state
- readiness
- sync frequency
- last successful sync
- last error
- remaining setup requirements
- secret variable names only

No secret values are stored in Airtable.

## Identity mapping

GitHub uses the exact `GitHub Username` in Airtable Team Members.
Google Workspace uses the exact official `Work Email`.
Only teammates with `Activity Tracking Enabled` are automatically treated as mapped contributors.
Unknown identities are recorded as `Needs Mapping` and are never silently attributed to another employee.

## Activation gates

### GitHub

- Airtable Personal Access Token created with least privilege
- required repository secrets configured
- automation pull request reviewed and merged
- each developer's GitHub username mapped in Airtable
- activity-tracking policy communicated to the team

### Google Workspace

- company-controlled Google Workspace domain
- official employee accounts
- approved Shared Drives and calendars
- Admin SDK and Calendar API enabled
- Google Apps Script owned by a company automation/admin account
- Admin audit and Calendar scopes approved
- Script Properties configured
- installable triggers created

## Acceptance checks

1. An unmapped GitHub user creates a test issue and Airtable records `Needs Mapping`.
2. After mapping the username and enabling tracking, a new test issue records the correct employee.
3. Duplicate GitHub delivery attempts do not create duplicate contribution records.
4. A pull request merge produces an evidence link and merged activity type.
5. A Workspace-admin Drive audit event produces a company-file metadata record.
6. An approved calendar event produces a meeting evidence record.
7. A failed integration writes an error to Automation Health and does not advance its sync cursor.
8. Founder digest explicitly warns that counts are evidence signals, not performance rankings.

## Rollback

- Disable the GitHub Actions workflow or remove its Airtable secrets.
- Delete the Apps Script installable triggers.
- Revoke the Airtable token and Google Chat webhook.
- Disable `Activity Tracking Enabled` for affected team members.
- Preserve existing contribution evidence unless a privacy or legal deletion request requires removal.

## Approval record

The founder requested implementation of this internal automation on 16 July 2026. The code remains on a review branch and should be merged only after the configuration and privacy boundaries above are accepted.
