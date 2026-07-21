import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "github_to_airtable.py"
SPEC = importlib.util.spec_from_file_location("github_to_airtable", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class GitHubEventParsingTests(unittest.TestCase):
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
        records = MODULE.build_contributions(
            "issues", payload, "Kaif0333/StayZa-AI-Receptionist"
        )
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
