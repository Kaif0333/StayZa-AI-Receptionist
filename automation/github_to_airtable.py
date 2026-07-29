#!/usr/bin/env python3
"""Send approved GitHub repository activity to the StayZa Airtable Team Hub.

The tracker records evidence of company work (commits, pull requests, reviews and
issues). It deliberately does not monitor screens, keystrokes, personal browsing,
or activity outside the repository that runs this workflow.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from typing import Any

AIRTABLE_API = "https://api.airtable.com/v0"
GITHUB_API = "https://api.github.com"
SENSITIVE_ENV_NAMES = (
    "AIRTABLE_TOKEN",
    "GITHUB_TOKEN",
    "GOOGLE_CHAT_WEBHOOK_URL",
)


def utc_now() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def redact_sensitive_text(message: str, *sensitive_values: str | None) -> str:
    """Remove known credentials and secret-bearing webhook/query data from text."""
    sanitized = str(message)
    values = [*sensitive_values, *(os.getenv(name) for name in SENSITIVE_ENV_NAMES)]
    for value in sorted(
        {item for item in values if item and len(item) >= 4}, key=len, reverse=True
    ):
        sanitized = sanitized.replace(value, "[REDACTED]")
    sanitized = re.sub(
        r"https://chat\.googleapis\.com/[^\s]+",
        "Google Chat webhook [REDACTED]",
        sanitized,
        flags=re.IGNORECASE,
    )
    return re.sub(
        r"([?&](?:key|token|access_token|api_key)=)[^&\s]+",
        r"\1[REDACTED]",
        sanitized,
        flags=re.IGNORECASE,
    )


def request_json(
    method: str,
    url: str,
    *,
    headers: dict[str, str] | None = None,
    body: dict[str, Any] | None = None,
    timeout: int = 30,
    endpoint_label: str = "remote service",
) -> dict[str, Any]:
    parsed_url = urllib.parse.urlsplit(url)
    if (
        parsed_url.scheme != "https"
        or not parsed_url.netloc
        or parsed_url.username is not None
        or parsed_url.password is not None
    ):
        raise RuntimeError(f"Refusing unsafe URL for {endpoint_label}")

    data = None if body is None else json.dumps(body).encode("utf-8")
    request_headers = {"Accept": "application/json", **(headers or {})}
    if data is not None:
        request_headers["Content-Type"] = "application/json"
    request = urllib.request.Request(  # noqa: S310 - HTTPS is enforced above.
        url=url,
        data=data,
        headers=request_headers,
        method=method,
    )
    try:
        with urllib.request.urlopen(  # noqa: S310 - HTTPS is enforced above.
            request, timeout=timeout
        ) as response:
            payload = response.read().decode("utf-8")
            try:
                return json.loads(payload) if payload else {}
            except json.JSONDecodeError:
                raise RuntimeError(f"Invalid JSON received from {endpoint_label}") from None
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} from {endpoint_label}") from None
    except urllib.error.URLError:
        raise RuntimeError(f"Network error contacting {endpoint_label}") from None


def airtable_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def airtable_url(base_id: str, table_id: str, suffix: str = "") -> str:
    encoded_table = urllib.parse.quote(table_id, safe="")
    return f"{AIRTABLE_API}/{base_id}/{encoded_table}{suffix}"


def list_airtable_records(
    token: str,
    base_id: str,
    table_id: str,
    *,
    params: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    offset: str | None = None
    while True:
        query = dict(params or {})
        if offset:
            query["offset"] = offset
        url = airtable_url(base_id, table_id)
        if query:
            url += "?" + urllib.parse.urlencode(query)
        response = request_json(
            "GET",
            url,
            headers=airtable_headers(token),
            endpoint_label="Airtable API",
        )
        records.extend(response.get("records", []))
        offset = response.get("offset")
        if not offset:
            break
    return records


def escape_formula(value: str) -> str:
    return value.replace("\\", "\\\\").replace("'", "\\'")


def record_exists(
    token: str,
    base_id: str,
    table_id: str,
    external_event_id: str,
) -> bool:
    formula = "{External Event ID}='" + escape_formula(external_event_id) + "'"
    records = list_airtable_records(
        token,
        base_id,
        table_id,
        params={"filterByFormula": formula, "maxRecords": "1"},
    )
    return bool(records)


def create_airtable_record(
    token: str,
    base_id: str,
    table_id: str,
    fields: dict[str, Any],
) -> None:
    request_json(
        "POST",
        airtable_url(base_id, table_id),
        headers=airtable_headers(token),
        body={"fields": fields, "typecast": True},
        endpoint_label="Airtable API",
    )


def update_airtable_record(
    token: str,
    base_id: str,
    table_id: str,
    record_id: str,
    fields: dict[str, Any],
) -> None:
    request_json(
        "PATCH",
        airtable_url(base_id, table_id, f"/{record_id}"),
        headers=airtable_headers(token),
        body={"fields": fields, "typecast": True},
        endpoint_label="Airtable API",
    )


def load_team_map(
    token: str,
    base_id: str,
    team_table_id: str,
) -> dict[str, dict[str, Any]]:
    records = list_airtable_records(token, base_id, team_table_id)
    members: dict[str, dict[str, Any]] = {}
    for record in records:
        fields = record.get("fields", {})
        username = str(fields.get("GitHub Username", "")).strip().lower()
        enabled = bool(fields.get("Activity Tracking Enabled"))
        if username and enabled:
            members[username] = fields
    return members


def github_headers(token: str | None) -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "stayza-contribution-tracker",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_commit_details(
    repository: str,
    sha: str,
    token: str | None,
) -> dict[str, Any]:
    if not token:
        return {}
    return request_json(
        "GET",
        f"{GITHUB_API}/repos/{repository}/commits/{sha}",
        headers=github_headers(token),
        endpoint_label="GitHub API",
    )


def actor_login(payload: dict[str, Any]) -> str:
    return str((payload.get("sender") or {}).get("login") or "unknown")


def contribution_base(
    *,
    title: str,
    occurred_at: str,
    actor: str,
    activity_type: str,
    repository: str,
    summary: str,
    evidence_link: str,
    external_event_id: str,
    branch_or_file: str = "",
    additions: int | None = None,
    deletions: int | None = None,
    files_changed: int | None = None,
) -> dict[str, Any]:
    return {
        "title": title,
        "occurred_at": occurred_at,
        "actor": actor,
        "activity_type": activity_type,
        "repository": repository,
        "summary": summary,
        "evidence_link": evidence_link,
        "external_event_id": external_event_id,
        "branch_or_file": branch_or_file,
        "additions": additions,
        "deletions": deletions,
        "files_changed": files_changed,
    }


def build_contributions(
    event_name: str,
    payload: dict[str, Any],
    repository: str,
    github_token: str | None = None,
) -> list[dict[str, Any]]:
    sender = actor_login(payload)

    if event_name == "push":
        branch = str(payload.get("ref", "")).removeprefix("refs/heads/")
        results: list[dict[str, Any]] = []
        for commit in payload.get("commits", []):
            sha = str(commit.get("id") or "")
            if not sha:
                continue
            details = fetch_commit_details(repository, sha, github_token)
            stats = details.get("stats", {})
            files = details.get("files", [])
            author_login = str(
                ((details.get("author") or {}).get("login"))
                or ((commit.get("author") or {}).get("username"))
                or sender
            )
            message = str(commit.get("message") or "Commit").splitlines()[0][:240]
            occurred = str(commit.get("timestamp") or utc_now())
            url = str(details.get("html_url") or commit.get("url") or "")
            results.append(
                contribution_base(
                    title=f"Commit: {message}",
                    occurred_at=occurred,
                    actor=author_login,
                    activity_type="Commit",
                    repository=repository,
                    summary=message,
                    evidence_link=url,
                    external_event_id=f"github:commit:{repository}:{sha}",
                    branch_or_file=branch,
                    additions=stats.get("additions"),
                    deletions=stats.get("deletions"),
                    files_changed=len(files) if files else None,
                )
            )
        return results

    if event_name == "pull_request":
        pr = payload.get("pull_request") or {}
        number = payload.get("number")
        action = str(payload.get("action") or "updated")
        merged = bool(pr.get("merged"))
        activity = (
            "Pull Request Merged"
            if merged
            else "Pull Request Opened"
            if action in {"opened", "reopened", "ready_for_review"}
            else "Pull Request Updated"
        )
        occurred = str(pr.get("merged_at") or pr.get("updated_at") or utc_now())
        title = str(pr.get("title") or f"Pull request #{number}")
        return [
            contribution_base(
                title=f"PR #{number}: {title}"[:240],
                occurred_at=occurred,
                actor=str((pr.get("user") or {}).get("login") or sender),
                activity_type=activity,
                repository=repository,
                summary=f"{action.replace('_', ' ').title()}: {title}",
                evidence_link=str(pr.get("html_url") or ""),
                external_event_id=(
                    f"github:pr:{repository}:{number}:{action}:{pr.get('updated_at', occurred)}"
                ),
                branch_or_file=str((pr.get("head") or {}).get("ref") or ""),
                additions=pr.get("additions"),
                deletions=pr.get("deletions"),
                files_changed=pr.get("changed_files"),
            )
        ]

    if event_name == "pull_request_review":
        pr = payload.get("pull_request") or {}
        review = payload.get("review") or {}
        number = payload.get("number")
        state = str(review.get("state") or "reviewed").lower()
        title = str(pr.get("title") or f"Pull request #{number}")
        review_id = str(review.get("id") or review.get("submitted_at") or utc_now())
        return [
            contribution_base(
                title=f"Review on PR #{number}: {title}"[:240],
                occurred_at=str(review.get("submitted_at") or utc_now()),
                actor=str((review.get("user") or {}).get("login") or sender),
                activity_type="Code Review",
                repository=repository,
                summary=f"Submitted a {state} review on PR #{number}: {title}",
                evidence_link=str(review.get("html_url") or pr.get("html_url") or ""),
                external_event_id=f"github:review:{repository}:{review_id}",
                branch_or_file=str((pr.get("head") or {}).get("ref") or ""),
            )
        ]

    if event_name == "issues":
        issue = payload.get("issue") or {}
        number = issue.get("number") or payload.get("number")
        action = str(payload.get("action") or "updated")
        activity = (
            "Issue Created"
            if action in {"opened", "reopened"}
            else "Issue Closed"
            if action == "closed"
            else "Issue Updated"
        )
        title = str(issue.get("title") or f"Issue #{number}")
        occurred = str(issue.get("updated_at") or utc_now())
        return [
            contribution_base(
                title=f"Issue #{number}: {title}"[:240],
                occurred_at=occurred,
                actor=str((issue.get("user") or {}).get("login") or sender),
                activity_type=activity,
                repository=repository,
                summary=f"{action.replace('_', ' ').title()}: {title}",
                evidence_link=str(issue.get("html_url") or ""),
                external_event_id=(
                    "github:issue:"
                    f"{repository}:{number}:{action}:{issue.get('updated_at', occurred)}"
                ),
            )
        ]

    return []


def member_fields(actor: str, team_map: dict[str, dict[str, Any]]) -> dict[str, Any]:
    member = team_map.get(actor.lower())
    if not member:
        return {
            "Team Member": actor,
            "GitHub Username": actor,
            "Department": "Other",
            "Status": "Needs Mapping",
        }
    department = member.get("Department") or "Other"
    return {
        "Team Member": member.get("Full Name") or actor,
        "Work Email": member.get("Work Email"),
        "GitHub Username": actor,
        "Department": department,
        "Status": "Recorded",
    }


def to_airtable_fields(
    contribution: dict[str, Any],
    team_map: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    fields: dict[str, Any] = {
        "Contribution Title": contribution["title"],
        "Occurred At": contribution["occurred_at"],
        "Source": "GitHub",
        "Activity Type": contribution["activity_type"],
        "Repository / Workspace": contribution["repository"],
        "Branch / File": contribution.get("branch_or_file") or None,
        "Summary": contribution["summary"],
        "Evidence Link": contribution.get("evidence_link") or None,
        "External Event ID": contribution["external_event_id"],
        "Additions": contribution.get("additions"),
        "Deletions": contribution.get("deletions"),
        "Files Changed": contribution.get("files_changed"),
        "Company Resource": True,
        "Imported At": utc_now(),
    }
    fields.update(member_fields(contribution["actor"], team_map))
    return {key: value for key, value in fields.items() if value not in (None, "")}


def update_integration_health(
    token: str,
    base_id: str,
    health_table_id: str | None,
    *,
    success: bool,
    error: str = "",
) -> None:
    if not health_table_id:
        return
    formula = "{Integration}='GitHub Contribution Tracker'"
    records = list_airtable_records(
        token,
        base_id,
        health_table_id,
        params={"filterByFormula": formula, "maxRecords": "1"},
    )
    if not records:
        return
    fields: dict[str, Any]
    if success:
        fields = {
            "Enabled": True,
            "Readiness": "Ready",
            "Last Successful Sync": utc_now(),
            "Last Error": "",
        }
    else:
        fields = {
            "Enabled": False,
            "Readiness": "Error",
            "Last Error": redact_sensitive_text(error, token)[:9000],
        }
    update_airtable_record(
        token,
        base_id,
        health_table_id,
        records[0]["id"],
        fields,
    )


def notify_google_chat(webhook_url: str | None, message: str) -> None:
    if not webhook_url:
        return
    request_json(
        "POST",
        webhook_url,
        body={"text": message[:4000]},
        endpoint_label="Google Chat webhook",
    )


def required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def main() -> int:
    event_name = os.getenv("GITHUB_EVENT_NAME", "").strip()
    event_path = required_env("GITHUB_EVENT_PATH")
    repository = required_env("GITHUB_REPOSITORY")
    allowed_repository = os.getenv("ALLOWED_REPOSITORY", repository).strip()
    if repository.lower() != allowed_repository.lower():
        print(f"Repository {repository} is not approved; skipping.")
        return 0

    token = required_env("AIRTABLE_TOKEN")
    base_id = required_env("AIRTABLE_BASE_ID")
    contributions_table = required_env("AIRTABLE_CONTRIBUTIONS_TABLE_ID")
    team_table = required_env("AIRTABLE_TEAM_TABLE_ID")
    health_table = os.getenv("AIRTABLE_AUTOMATION_HEALTH_TABLE_ID", "").strip() or None
    github_token = os.getenv("GITHUB_TOKEN", "").strip() or None
    chat_webhook = os.getenv("GOOGLE_CHAT_WEBHOOK_URL", "").strip() or None
    dry_run = os.getenv("DRY_RUN", "false").lower() == "true"

    with open(event_path, encoding="utf-8") as file:
        payload = json.load(file)

    try:
        team_map = load_team_map(token, base_id, team_table)
        contributions = build_contributions(
            event_name,
            payload,
            repository,
            github_token=github_token,
        )
        created = 0
        for contribution in contributions:
            event_id = contribution["external_event_id"]
            if record_exists(token, base_id, contributions_table, event_id):
                print(f"Duplicate event skipped: {event_id}")
                continue
            fields = to_airtable_fields(contribution, team_map)
            if dry_run:
                print(json.dumps(fields, indent=2, ensure_ascii=False))
            else:
                create_airtable_record(token, base_id, contributions_table, fields)
            created += 1

        update_integration_health(
            token,
            base_id,
            health_table,
            success=True,
        )
        if created:
            notify_google_chat(
                chat_webhook,
                "StayZa tracker recorded "
                f"{created} GitHub contribution event(s) from {repository}.",
            )
        print(f"Recorded {created} new contribution event(s).")
        return 0
    except Exception as exc:  # noqa: BLE001 - workflow must report integration failures
        error = redact_sensitive_text(
            f"{type(exc).__name__}: {exc}",
            token,
            github_token,
            chat_webhook,
        )
        print(error, file=sys.stderr)
        try:
            update_integration_health(
                token,
                base_id,
                health_table,
                success=False,
                error=error,
            )
            notify_google_chat(chat_webhook, f"StayZa GitHub tracker failed: {error}")
        except Exception as reporting_exc:  # noqa: BLE001
            reporting_error = redact_sensitive_text(
                f"Failed to report integration error: {reporting_exc}",
                token,
                github_token,
                chat_webhook,
            )
            print(reporting_error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
