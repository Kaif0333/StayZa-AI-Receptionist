#!/usr/bin/env python3
"""Import existing GitHub commit history from every repository branch into Airtable.

The live tracker handles future events. This one-time/idempotent backfill makes older
branch work visible without replacing earlier contribution records.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
from collections.abc import Iterable
from typing import Any

from automation.github_to_airtable import (
    GITHUB_API,
    create_airtable_record,
    escape_formula,
    github_headers,
    list_airtable_records,
    notify_google_chat,
    redact_sensitive_text,
    request_json,
    update_airtable_record,
    utc_now,
)


def required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def github_pages(url: str, token: str) -> Iterable[dict[str, Any]]:
    page = 1
    while True:
        separator = "&" if "?" in url else "?"
        payload = request_json(
            "GET",
            f"{url}{separator}per_page=100&page={page}",
            headers=github_headers(token),
            endpoint_label="GitHub API",
        )
        if not isinstance(payload, list):
            raise RuntimeError(f"Expected a GitHub list response for {url}")
        for item in payload:
            if isinstance(item, dict):
                yield item
        if len(payload) < 100:
            break
        page += 1


def accumulate_commit(
    history: dict[str, dict[str, Any]],
    branch_name: str,
    commit: dict[str, Any],
    max_unique_commits: int,
) -> None:
    sha = str(commit.get("sha") or "").strip()
    if not sha:
        return
    if sha not in history and len(history) >= max_unique_commits:
        return
    entry = history.setdefault(sha, {"commit": commit, "branches": set()})
    entry["branches"].add(branch_name)


def merge_branch_text(existing: str, discovered: Iterable[str]) -> str:
    names = {name.strip() for name in existing.split(",") if name.strip()}
    names.update(name.strip() for name in discovered if name.strip())
    return ", ".join(sorted(names))[:5000]


def collect_history(
    repository: str,
    github_token: str,
    max_unique_commits: int,
) -> dict[str, dict[str, Any]]:
    history: dict[str, dict[str, Any]] = {}
    branches_url = f"{GITHUB_API}/repos/{repository}/branches"
    branches = list(github_pages(branches_url, github_token))
    if not branches:
        raise RuntimeError(f"No branches returned for {repository}")

    for branch in branches:
        branch_name = str(branch.get("name") or "").strip()
        if not branch_name:
            continue
        commits_url = f"{GITHUB_API}/repos/{repository}/commits?" + urllib.parse.urlencode(
            {"sha": branch_name}
        )
        for commit in github_pages(commits_url, github_token):
            accumulate_commit(history, branch_name, commit, max_unique_commits)
    return history


def load_identity_maps(
    token: str,
    base_id: str,
    team_table_id: str,
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    by_username: dict[str, dict[str, Any]] = {}
    by_email: dict[str, dict[str, Any]] = {}
    for record in list_airtable_records(token, base_id, team_table_id):
        fields = record.get("fields", {})
        if not fields.get("Activity Tracking Enabled"):
            continue
        username = str(fields.get("GitHub Username") or "").strip().lower()
        email = str(fields.get("Work Email") or "").strip().lower()
        if username:
            by_username[username] = fields
        if email:
            by_email[email] = fields
    return by_username, by_email


def normalize_department(value: str) -> str:
    mapping = {
        "Leadership / Founder": "Leadership",
        "Marketing": "Marketing & Content",
        "Sales": "Sales & Partnerships",
    }
    return mapping.get(value, value or "Other")


def identity_fields(
    login: str,
    email: str,
    by_username: dict[str, dict[str, Any]],
    by_email: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    member = by_username.get(login.lower()) or by_email.get(email.lower())
    if not member:
        return {
            "Team Member": login or email or "Unknown contributor",
            "GitHub Username": login or None,
            "Work Email": email or None,
            "Department": "Other",
            "Status": "Needs Mapping",
        }
    return {
        "Team Member": member.get("Full Name") or login or email,
        "GitHub Username": login or member.get("GitHub Username"),
        "Work Email": member.get("Work Email") or email,
        "Department": normalize_department(str(member.get("Department") or "Other")),
        "Status": "Recorded",
    }


def find_existing_contribution(
    token: str,
    base_id: str,
    table_id: str,
    event_id: str,
) -> dict[str, Any] | None:
    formula = "{External Event ID}='" + escape_formula(event_id) + "'"
    records = list_airtable_records(
        token,
        base_id,
        table_id,
        params={"filterByFormula": formula, "maxRecords": "1"},
    )
    return records[0] if records else None


def commit_fields(
    repository: str,
    sha: str,
    details: dict[str, Any],
    branches: set[str],
    by_username: dict[str, dict[str, Any]],
    by_email: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    commit_data = details.get("commit") or {}
    author_data = commit_data.get("author") or {}
    committer_data = commit_data.get("committer") or {}
    github_author = details.get("author") or {}
    login = str(github_author.get("login") or "").strip()
    email = str(author_data.get("email") or "").strip().lower()
    message = str(commit_data.get("message") or "Commit").splitlines()[0][:240]
    occurred_at = str(author_data.get("date") or committer_data.get("date") or utc_now())
    branch_text = merge_branch_text("", branches)
    stats = details.get("stats") or {}
    files = details.get("files") or []
    fields: dict[str, Any] = {
        "Contribution Title": f"Commit: {message}"[:240],
        "Occurred At": occurred_at,
        "Source": "GitHub",
        "Activity Type": "Commit",
        "Project / Task": branch_text,
        "Repository / Workspace": repository,
        "Branch / File": branch_text,
        "Summary": (f"Historical commit found on branch(es): {branch_text}. {message}")[:9000],
        "Evidence Link": str(details.get("html_url") or ""),
        "External Event ID": f"github:commit:{repository}:{sha}",
        "Additions": stats.get("additions"),
        "Deletions": stats.get("deletions"),
        "Files Changed": len(files) if isinstance(files, list) else None,
        "Company Resource": True,
        "Imported At": utc_now(),
        "Raw Details": json.dumps(
            {
                "historyBackfill": True,
                "sha": sha,
                "branches": sorted(branches),
                "authorName": author_data.get("name"),
                "authorEmail": email,
            },
            ensure_ascii=False,
        )[:9000],
    }
    fields.update(identity_fields(login, email, by_username, by_email))
    return {key: value for key, value in fields.items() if value not in (None, "")}


def update_named_health(
    token: str,
    base_id: str,
    health_table_id: str | None,
    success: bool,
    error: str = "",
) -> None:
    if not health_table_id:
        return
    formula = "{Integration}='GitHub History Backfill'"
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
            "Notes": "Existing commits from all repository branches were imported append-only.",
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


def main() -> int:
    repository = required_env("GITHUB_REPOSITORY")
    allowed_repository = os.getenv("ALLOWED_REPOSITORY", repository).strip()
    if repository.lower() != allowed_repository.lower():
        print(f"Repository {repository} is not approved; skipping.")
        return 0

    github_token = required_env("GITHUB_TOKEN")
    airtable_token = required_env("AIRTABLE_TOKEN")
    base_id = required_env("AIRTABLE_BASE_ID")
    contributions_table = required_env("AIRTABLE_CONTRIBUTIONS_TABLE_ID")
    team_table = required_env("AIRTABLE_TEAM_TABLE_ID")
    health_table = os.getenv("AIRTABLE_AUTOMATION_HEALTH_TABLE_ID", "").strip() or None
    chat_webhook = os.getenv("GOOGLE_CHAT_WEBHOOK_URL", "").strip() or None
    max_commits = int(os.getenv("HISTORY_MAX_COMMITS", "2000"))

    try:
        by_username, by_email = load_identity_maps(airtable_token, base_id, team_table)
        history = collect_history(repository, github_token, max_commits)
        created = 0
        branch_metadata_updated = 0
        skipped = 0

        for sha, entry in sorted(history.items()):
            details = request_json(
                "GET",
                f"{GITHUB_API}/repos/{repository}/commits/{sha}",
                headers=github_headers(github_token),
                endpoint_label="GitHub API",
            )
            fields = commit_fields(
                repository,
                sha,
                details,
                entry["branches"],
                by_username,
                by_email,
            )
            event_id = str(fields["External Event ID"])
            existing = find_existing_contribution(
                airtable_token, base_id, contributions_table, event_id
            )
            if existing:
                existing_fields = existing.get("fields", {})
                merged_branches = merge_branch_text(
                    str(existing_fields.get("Branch / File") or ""),
                    entry["branches"],
                )
                if merged_branches != str(existing_fields.get("Branch / File") or ""):
                    update_airtable_record(
                        airtable_token,
                        base_id,
                        contributions_table,
                        existing["id"],
                        {
                            "Branch / File": merged_branches,
                            "Project / Task": merged_branches,
                        },
                    )
                    branch_metadata_updated += 1
                else:
                    skipped += 1
                continue

            create_airtable_record(airtable_token, base_id, contributions_table, fields)
            created += 1

        update_named_health(airtable_token, base_id, health_table, success=True)
        message = (
            "StayZa GitHub history backfill complete: "
            f"{created} historical contributions created, "
            f"{branch_metadata_updated} branch records enriched, "
            f"{skipped} duplicates skipped."
        )
        print(message)
        notify_google_chat(chat_webhook, message)
        return 0
    except Exception as exc:  # noqa: BLE001
        error = redact_sensitive_text(
            f"{type(exc).__name__}: {exc}",
            airtable_token,
            github_token,
            chat_webhook,
        )
        print(error, file=sys.stderr)
        try:
            update_named_health(airtable_token, base_id, health_table, success=False, error=error)
            notify_google_chat(chat_webhook, f"StayZa history backfill failed: {error}")
        except Exception as reporting_exc:  # noqa: BLE001
            reporting_error = redact_sensitive_text(
                f"Failed to report integration error: {reporting_exc}",
                airtable_token,
                github_token,
                chat_webhook,
            )
            print(reporting_error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
