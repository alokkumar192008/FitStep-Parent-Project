import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.city_audit import check_markdown_links, validate_build_integrity, validate_cross_references, validate_live_branches, validate_pull_request_branch


class CityAuditTests(unittest.TestCase):
    def test_local_markdown_link_is_checked(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("[Map](map.md)\n", encoding="utf-8")
            (root / "map.md").write_text("# Map\n", encoding="utf-8")
            errors, checked, passed = check_markdown_links(root)
            self.assertEqual(errors, [])
            self.assertEqual(checked, 1)
            self.assertEqual(passed, 1)

    def test_missing_local_markdown_link_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("[Missing](missing.md)\n", encoding="utf-8")
            errors, checked, passed = check_markdown_links(root)
            self.assertEqual(checked, 1)
            self.assertEqual(passed, 0)
            self.assertEqual(len(errors), 1)

    def test_cross_reference_rejects_unknown_agent(self):
        loaded = {
            "AGENTS.yml": {"agents": []},
            "TASKS.yml": {"tasks": []},
            "BRANCHES.yml": {"branches": [
                {"id": "BR-X", "task_id": None, "agent_id": "AI-MISSING", "parent_branch_id": None}
            ]},
        }
        errors = validate_cross_references(loaded)
        self.assertTrue(any("missing agent" in item for item in errors))


    def test_build_hashes_accept_valid_sha256_and_source_commit(self):
        loaded = {"BUILDS.yml": {"builds": [{"id": "BUILD-TEST", "source_commit": "a" * 40, "artifact": {"archive_sha256": "b" * 64}, "apk": {"sha256": "c" * 64}}]}}
        self.assertEqual(validate_build_integrity(loaded), [])

    def test_build_hashes_reject_truncated_apk_sha256(self):
        loaded = {"BUILDS.yml": {"builds": [{"id": "BUILD-TEST", "source_commit": "a" * 40, "artifact": {"archive_sha256": "b" * 64}, "apk": {"sha256": "c" * 62}}]}}
        self.assertTrue(any("apk.sha256" in error for error in validate_build_integrity(loaded)))

    def test_build_hashes_reject_malformed_archive_digest_and_commit(self):
        loaded = {"BUILDS.yml": {"builds": [{"id": "BUILD-TEST", "source_commit": "z" * 40, "artifact": {"archive_sha256": "not-a-digest"}, "apk": {"sha256": "c" * 64}}]}}
        errors = validate_build_integrity(loaded)
        self.assertTrue(any("source_commit" in error for error in errors))
        self.assertTrue(any("artifact.archive_sha256" in error for error in errors))

    def test_dependabot_branches_are_reported_but_not_required_in_manual_registry(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}, {"name": "ai/task"}]}}
        with patch("scripts.city_audit.fetch_live_branches", return_value=[
            "main", "ai/task", "dependabot/pip/example-1.2.3"
        ]):
            errors, metrics = validate_live_branches(loaded)
        self.assertEqual(errors, [])
        self.assertEqual(metrics["registered_branch_coverage_percent"], 100.0)
        self.assertEqual(metrics["automated_branch_count"], 1)
        self.assertEqual(metrics["automated_live_branches"], ["dependabot/pip/example-1.2.3"])


    def test_dependabot_pull_request_head_is_exempt_from_manual_registry(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}]}}
        self.assertEqual(
            validate_pull_request_branch(loaded, "dependabot/pip/example-1.2.3", "dependabot[bot]"),
            [],
        )


    def test_dependabot_prefix_from_human_actor_does_not_bypass_registry(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}]}}
        errors = validate_pull_request_branch(
            loaded, "dependabot/pip/example-1.2.3", "human-user"
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("not registered", errors[0])

    def test_unregistered_human_pull_request_head_still_fails(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}]}}
        errors = validate_pull_request_branch(loaded, "human/unregistered")
        self.assertEqual(len(errors), 1)
        self.assertIn("not registered", errors[0])

    def test_registered_ai_pull_request_head_passes(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}, {"name": "ai/worker/FIT-007"}]}}
        self.assertEqual(validate_pull_request_branch(loaded, "ai/worker/FIT-007"), [])

    def test_unregistered_non_automation_branch_still_fails(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}]}}
        with patch("scripts.city_audit.fetch_live_branches", return_value=["main", "human/unregistered"]):
            errors, metrics = validate_live_branches(loaded)
        self.assertEqual(metrics["unregistered_live_branches"], ["human/unregistered"])
        self.assertEqual(len(errors), 1)

if __name__ == "__main__":
    unittest.main()
