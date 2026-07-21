# StayZa Automated Work Tracking

This folder contains the internal operations automation requested for the StayZa Team Hub.
It is separate from the booking, payment, inventory, voice, and hotel-product state machines.
It must never control product-critical decisions.

## What is automated

### GitHub

The GitHub Actions workflow records approved activity from `Kaif0333/StayZa-AI-Receptionist`:

- commits from every branch
- pull requests opened, updated, and merged
- pull request reviews
- issues created, updated, and closed
- evidence links, branch names, files changed, additions, and deletions when GitHub exposes them

The actor is mapped to Airtable **Team Members** through the exact `GitHub Username` field. Only members whose `Activity Tracking Enabled` checkbox is selected are mapped as recorded contributors. Unknown users are stored as `Needs Mapping` instead of being silently attributed to another person.

### Append-only history rule

Contribution records form a permanent evidence ledger:

- tomorrow's contribution creates a new record; it never replaces yesterday's record
- the live workflow listens to pushes on every repository branch
- each commit uses its repository and SHA as the stable external event ID
- duplicate delivery of the same GitHub event is skipped
- a one-time history backfill scans every current branch and imports commits that existed before automation was enabled
- when one commit exists in several branches, its branch metadata is enriched without deleting or replacing the original contribution record

The Airtable interface includes **Daily Contribution History** and **Branch Contribution Explorer** pages for date, teammate, activity, department, and branch-level review.

### Google Workspace

The Google Apps Script collector supports:

- Google Workspace Admin Drive audit events for official company accounts
- Google Docs, Sheets, Slides, and Drive file metadata activity
- official Google Calendar meetings
- daily founder summaries to an approved Google Chat incoming webhook

The collector stores activity metadata and evidence links. It does not copy document contents or personal email bodies.

## Airtable resources already created

- Base ID: `appwJkB7cROLqT6ZM`
- Team Members table ID: `tblQv7egLD4OwmL1n`
- Automated Contributions table ID: `tblo9093J3DcvkB4k`
- Automation Health table ID: `tblHNEZRwbToGQAN5`
- Team Hub interface ID: `pbdbjgmdhwxt94kaX`

Do not store tokens, OAuth credentials, webhook secrets, private keys, or service-account JSON in Airtable or in the repository.

## Activate the GitHub tracker

Create a least-privilege Airtable Personal Access Token with record read/write access only to the StayZa Team Workspace base.

In GitHub, open:

`Settings -> Secrets and variables -> Actions -> New repository secret`

Create:

| Secret | Value |
|---|---|
| `AIRTABLE_TOKEN` | Airtable Personal Access Token |
| `GOOGLE_CHAT_WEBHOOK_URL` | Optional approved Google Chat incoming webhook |

The Airtable base and table IDs are already configured in the private workflows. `GITHUB_TOKEN` is supplied automatically by GitHub Actions and must not be manually copied into the repository.

Use **Actions -> StayZa Contribution Tracker -> Run workflow** to verify the token. A manual run validates configuration but intentionally does not create a contribution record.

The **StayZa Contribution History Backfill** workflow runs automatically when its implementation is first merged into `main`. It can also be run manually. It is idempotent, so rerunning it does not duplicate or replace historical contributions.

## Add developers

For every developer in Airtable Team Members:

1. Enter the exact GitHub username.
2. Confirm their work email.
3. Select **Activity Tracking Enabled** after informing them of the company-output tracking policy.
4. Give their GitHub account access to the private StayZa repository.
5. Require each person to use their own account. Shared GitHub accounts break attribution.

## Activate Google Workspace tracking

The complete setup requires a Google Workspace domain controlled by StayZa. A personal Gmail account cannot provide organization-wide Drive audit logs for all employees.

1. Create or connect the StayZa Google Workspace domain.
2. Create official employee accounts.
3. Put company documents in approved Shared Drives.
4. Create a Google Cloud project owned by the company.
5. Enable **Admin SDK API** and **Google Calendar API**.
6. Create a standalone Apps Script project owned by the Workspace admin.
7. Copy `google_workspace/Code.gs` and `google_workspace/appsscript.json` into that project.
8. In **Project Settings -> Script properties**, add:

| Property | Value |
|---|---|
| `AIRTABLE_TOKEN` | Airtable Personal Access Token |
| `AIRTABLE_BASE_ID` | `appwJkB7cROLqT6ZM` |
| `AIRTABLE_CONTRIBUTIONS_TABLE_ID` | `tblo9093J3DcvkB4k` |
| `AIRTABLE_TEAM_TABLE_ID` | `tblQv7egLD4OwmL1n` |
| `AIRTABLE_AUTOMATION_HEALTH_TABLE_ID` | `tblHNEZRwbToGQAN5` |
| `STAYZA_ALLOWED_DOMAIN` | Official Workspace domain, for example `stayza.in` |
| `STAYZA_CALENDAR_IDS` | Comma-separated approved company calendar IDs |
| `GOOGLE_CHAT_WEBHOOK_URL` | Optional approved Chat webhook |

9. Run `testStayZaConfiguration()`.
10. Run `syncDriveAuditActivities()` and approve the admin audit scope.
11. Run `syncCalendarMeetings()` and approve the Calendar scope.
12. Run `installStayZaTriggers()` once to create hourly Drive/Calendar syncs and the daily founder digest.

The executing account must be a Google Workspace administrator with permission to read Drive audit activity. Prefer a dedicated company-owned automation account rather than a founder's personal account.

## Privacy and governance

Track outcomes and evidence, not private behavior.

Allowed:

- company repository activity
- company Shared Drive file metadata
- official project meetings
- company task and delivery evidence
- approved company Chat notifications

Not allowed:

- screenshots every few minutes
- keystrokes or clipboard contents
- personal Gmail or personal Drive content
- browser history
- webcam or microphone surveillance
- location tracking unrelated to the job
- automatic employee scoring based only on commit count or lines changed

A large number of commits does not prove strong work. Founder reports must preserve evidence links and be reviewed in context.

## Failure behaviour

- Duplicate source event IDs are skipped.
- Unmapped GitHub or Google identities are marked `Needs Mapping`.
- Integration failures are written to **Automation Health**.
- A missing `AIRTABLE_TOKEN` causes safe skipping rather than a failed workflow.
- The history backfill never deletes contribution records.
- Google collectors update their last-sync cursor only after successful processing.

## Current activation state

The Airtable database, daily history dashboard, and branch explorer are active. The live GitHub tracker records future events after `AIRTABLE_TOKEN` is configured. The history backfill imports existing commits from every current branch when merged into `main`. Organization-wide Google tracking begins after Google Workspace administrator configuration.
