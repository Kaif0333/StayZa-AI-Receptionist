from __future__ import annotations

import unittest

from automation.github_history_to_airtable import (
    accumulate_commit,
    merge_branch_text,
)


class GithubHistoryBackfillTests(unittest.TestCase):
    def test_same_commit_is_kept_once_with_all_branches(self) -> None:
        history: dict[str, dict] = {}
        commit = {"sha": "abc123", "commit": {"message": "Add auth"}}

        accumulate_commit(history, "feature/auth", commit, 100)
        accumulate_commit(history, "develop", commit, 100)
        accumulate_commit(history, "main", commit, 100)

        self.assertEqual(list(history), ["abc123"])
        self.assertEqual(
            history["abc123"]["branches"],
            {"feature/auth", "develop", "main"},
        )

    def test_existing_branch_text_is_enriched_not_replaced(self) -> None:
        result = merge_branch_text(
            "feature/auth, main",
            {"develop", "main", "release/v1"},
        )
        self.assertEqual(
            result,
            "develop, feature/auth, main, release/v1",
        )

    def test_unique_commit_limit_does_not_drop_known_branch_membership(self) -> None:
        history: dict[str, dict] = {}
        first = {"sha": "one"}
        second = {"sha": "two"}

        accumulate_commit(history, "feature/one", first, 1)
        accumulate_commit(history, "main", first, 1)
        accumulate_commit(history, "feature/two", second, 1)

        self.assertEqual(set(history), {"one"})
        self.assertEqual(history["one"]["branches"], {"feature/one", "main"})


if __name__ == "__main__":
    unittest.main()
