import importlib.util
import pathlib
import unittest
import urllib.error
from unittest import mock

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "github_to_airtable.py"
SPEC = importlib.util.spec_from_file_location("github_to_airtable", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load GitHub tracker module for tests")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class GitHubEventParsingTests(unittest.TestCase):
    def test_request_rejects_non_https_and_userinfo_urls(self):
        for unsafe_url in (
            "file:///tmp/provider-response.json",
            "http://api.example.invalid/data",
            "https://user:password@api.example.invalid/data",
        ):
            with self.subTest(url=unsafe_url):
                with mock.patch.object(MODULE.urllib.request, "urlopen") as urlopen:
                    with self.assertRaisesRegex(RuntimeError, "Refusing unsafe URL"):
                        MODULE.request_json(
                            "GET",
                            unsafe_url,
                            endpoint_label="provider API",
                        )
                    urlopen.assert_not_called()

    def test_request_errors_never_disclose_secret_bearing_urls(self):
        secret_url = "https://chat.googleapis.com/v1/spaces/abc/messages?key=secret&token=private"  # noqa: S105 - synthetic leak-regression fixture.

        with mock.patch.object(
            MODULE.urllib.request,
            "urlopen",
            side_effect=urllib.error.URLError(f"connection failed for {secret_url}"),
        ):
            with self.assertRaisesRegex(RuntimeError, "Google Chat webhook") as raised:
                MODULE.request_json(
                    "POST",
                    secret_url,
                    body={"text": "test"},
                    endpoint_label="Google Chat webhook",
                )

        message = str(raised.exception)
        self.assertNotIn(secret_url, message)
        self.assertNotIn("secret", message)
        self.assertNotIn("private", message)
        self.assertIsNone(raised.exception.__cause__)

    def test_http_errors_never_copy_provider_bodies_or_urls(self):
        secret_url = "https://api.example.invalid/path?token=private"  # noqa: S105 - synthetic leak-regression fixture.
        response = urllib.error.HTTPError(
            secret_url,
            401,
            "unauthorized",
            hdrs=None,
            fp=None,
        )
        response.read = mock.Mock(return_value=b'{"token":"leaked-response-value"}')

        with mock.patch.object(MODULE.urllib.request, "urlopen", side_effect=response):
            with self.assertRaisesRegex(RuntimeError, "HTTP 401 from provider API") as raised:
                MODULE.request_json("GET", secret_url, endpoint_label="provider API")

        message = str(raised.exception)
        self.assertNotIn(secret_url, message)
        self.assertNotIn("leaked-response-value", message)
        self.assertIsNone(raised.exception.__cause__)

    def test_invalid_json_errors_never_copy_provider_payloads(self):
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = b'{"token":"synthetic-secret",broken}'

        with mock.patch.object(MODULE.urllib.request, "urlopen", return_value=response):
            with self.assertRaisesRegex(
                RuntimeError, "Invalid JSON received from provider API"
            ) as raised:
                MODULE.request_json(
                    "GET",
                    "https://api.example.invalid/data",
                    endpoint_label="provider API",
                )

        self.assertNotIn("synthetic-secret", str(raised.exception))
        self.assertIsNone(raised.exception.__cause__)

    def test_health_errors_are_redacted_again_at_the_storage_boundary(self):
        environment = {
            "AIRTABLE_TOKEN": "synthetic-airtable-value",
            "GITHUB_TOKEN": "synthetic-github-value",
            "GOOGLE_CHAT_WEBHOOK_URL": (
                "https://chat.googleapis.com/v1/spaces/private/messages"
                "?key=synthetic-key&token=synthetic-chat-value"
            ),
        }
        unsafe_error = " ".join(environment.values())

        with (
            mock.patch.dict(MODULE.os.environ, environment, clear=False),
            mock.patch.object(
                MODULE,
                "list_airtable_records",
                return_value=[{"id": "rec-health"}],
            ),
            mock.patch.object(MODULE, "update_airtable_record") as update,
        ):
            MODULE.update_integration_health(
                environment["AIRTABLE_TOKEN"],
                "app-base",
                "tbl-health",
                success=False,
                error=unsafe_error,
            )

        stored_error = update.call_args.args[4]["Last Error"]
        for sensitive_value in environment.values():
            self.assertNotIn(sensitive_value, stored_error)
        self.assertIn("[REDACTED]", stored_error)

    def test_pull_request_merge_is_classified(self):
        payload = {
            "action": "closed",
            "number": 7,
            "sender": {"login": "reviewer"},
            "pull_request": {
                "title": "Add booking validation",
                "merged": True,
                "merged_at": "2026-07-16T10:00:00Z",
                "updated_at": "2026-07-16T10:00:00Z",
                "html_url": "https://github.com/Kaif0333/StayZa-AI-Receptionist/pull/7",
                "user": {"login": "developer-a"},
                "head": {"ref": "feature/booking-validation"},
                "additions": 120,
                "deletions": 18,
                "changed_files": 6,
            },
        }
        records = MODULE.build_contributions(
            "pull_request", payload, "Kaif0333/StayZa-AI-Receptionist"
        )
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["activity_type"], "Pull Request Merged")
        self.assertEqual(records[0]["actor"], "developer-a")
        self.assertEqual(records[0]["files_changed"], 6)

    def test_issue_open_is_classified(self):
        payload = {
            "action": "opened",
            "number": 11,
            "sender": {"login": "developer-b"},
            "issue": {
                "number": 11,
                "title": "Create hotel onboarding form",
                "updated_at": "2026-07-16T11:00:00Z",
                "html_url": "https://github.com/Kaif0333/StayZa-AI-Receptionist/issues/11",
                "user": {"login": "developer-b"},
            },
        }
        records = MODULE.build_contributions("issues", payload, "Kaif0333/StayZa-AI-Receptionist")
        self.assertEqual(records[0]["activity_type"], "Issue Created")
        self.assertIn("Issue #11", records[0]["title"])

    def test_unmapped_actor_requires_mapping(self):
        fields = MODULE.member_fields("unknown-user", {})
        self.assertEqual(fields["Status"], "Needs Mapping")
        self.assertEqual(fields["GitHub Username"], "unknown-user")

    def test_mapped_actor_uses_team_identity(self):
        fields = MODULE.member_fields(
            "developer-a",
            {
                "developer-a": {
                    "Full Name": "Developer A",
                    "Work Email": "developer@stayza.example",
                    "Department": "Engineering",
                }
            },
        )
        self.assertEqual(fields["Team Member"], "Developer A")
        self.assertEqual(fields["Department"], "Engineering")
        self.assertEqual(fields["Status"], "Recorded")


if __name__ == "__main__":
    unittest.main()
