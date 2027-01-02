import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.city_audit import check_markdown_links, validate_branch_names, validate_build_integrity, validate_cross_references, validate_live_branches, validate_pull_request_branch


class CityAuditTests(unittest.TestCase):

    def test_unqualified_registry_rows_default_to_current_repository(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}, {"name": "ai/task"}]}}
        with patch.dict("os.environ", {"GITHUB_REPOSITORY": "owner/repository"}):
            with patch("scripts.city_audit.fetch_live_branches", return_value=["main", "ai/task"]):
                errors, metrics = validate_live_branches(loaded)
        self.assertEqual(errors, [])
        self.assertEqual(metrics["registered_live_branch_count"], 2)
        self.assertEqual(metrics["cross_repository_registry_branch_count"], 0)

    def test_cross_repository_branch_records_are_not_reported_stale(self):
        loaded = {"BRANCHES.yml": {"repository": "alokkumar192008/FitStep-Parent-Project", "branches": [
            {"name": "main"},
            {"name": "ai/chatgpt/FIT-008-android-audit", "repository": "alokkumar192008/FitStep-Android-v4"}
        ]}}
        with patch.dict("os.environ", {"GITHUB_REPOSITORY": "alokkumar192008/FitStep-Parent-Project"}):
            with patch("scripts.city_audit.fetch_live_branches", return_value=["main"]):
                errors, metrics = validate_live_branches(loaded)
        self.assertEqual(errors, [])
        self.assertEqual(metrics["stale_registry_branches"], [])
        self.assertEqual(metrics["registered_live_branch_count"], 1)
        self.assertEqual(metrics["cross_repository_registry_branch_count"], 1)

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


    def test_only_canonical_main_integration_branch_is_exempt(self):
        loaded = {"BRANCHES.yml": {"branches": [
            {"id": "BR-MAIN", "name": "main", "branch_type": "integration", "status": "active"},
            {"id": "BR-OTHER", "name": "release/anything", "branch_type": "integration", "status": "active"},
        ]}}
        errors = validate_branch_names(loaded)
        self.assertEqual(len(errors), 1)
        self.assertIn("task_id must use FIT-### format", errors[0])

    def test_integration_branch_cannot_be_used_as_pr_head(self):
        loaded = {"BRANCHES.yml": {"branches": [
            {"id": "BR-MAIN", "name": "main", "branch_type": "integration", "status": "active"}
        ]}}
        errors = validate_pull_request_branch(loaded, "main")
        self.assertEqual(len(errors), 1)
        self.assertIn("integration branch", errors[0])

    def test_registered_ai_branch_name_must_match_agent_and_task(self):
        loaded = {
            "AGENTS.yml": {"agents": [{"id": "AI-CHATGPT-001", "agent_type": "AI", "branch_short_name": "chatgpt"}]},
            "BRANCHES.yml": {"branches": [{"id": "BR-TEST", "name": "ai/chatgpt/FIT-005-worker-handover",
                "branch_type": "task", "task_id": "FIT-005", "agent_id": "AI-CHATGPT-001", "status": "active"}]}
        }
        self.assertEqual(validate_branch_names(loaded), [])

    def test_wrong_ai_branch_prefix_fails_even_when_registered(self):
        loaded = {
            "AGENTS.yml": {"agents": [{"id": "AI-COPILOT-001", "agent_type": "AI", "branch_short_name": "copilot"}]},
            "BRANCHES.yml": {"branches": [{"id": "BR-TEST", "name": "copilot/fit-005-worker-handover",
                "branch_type": "task", "task_id": "FIT-005", "agent_id": "AI-COPILOT-001", "status": "active"}]}
        }
        errors = validate_branch_names(loaded)
        self.assertEqual(len(errors), 1)
        self.assertIn("ai/copilot/FIT-005-", errors[0])

    def test_abandoned_noncompliant_branch_is_historical_but_not_pr_eligible(self):
        loaded = {"BRANCHES.yml": {"branches": [{"id": "BR-HIST", "name": "copilot/fit-005-worker",
            "task_id": "FIT-005", "agent_id": "AI-COPILOT-001", "branch_type": "task",
            "status": "abandoned", "compliance_status": "non_compliant", "notes": "Rejected."}]}}
        self.assertEqual(validate_branch_names(loaded), [])
        errors = validate_pull_request_branch(loaded, "copilot/fit-005-worker")
        self.assertEqual(len(errors), 1)
        self.assertIn("cannot be accepted", errors[0])

    def test_noncompliant_active_branch_is_rejected(self):
        loaded = {"BRANCHES.yml": {"branches": [{"id": "BR-HIST", "name": "copilot/fit-005-worker",
            "task_id": "FIT-005", "branch_type": "task", "agent_id": "AI-COPILOT-001",
            "status": "active", "compliance_status": "non_compliant", "notes": "Not permitted."}]}}
        errors = validate_branch_names(loaded)
        self.assertEqual(len(errors), 1)
        self.assertIn("must be abandoned", errors[0])

    def test_human_branch_requires_human_namespace(self):
        loaded = {"BRANCHES.yml": {"branches": [{"id": "BR-HUMAN", "name": "human/alok/FIT-005-review",
            "branch_type": "task", "task_id": "FIT-005", "contributor_short_name": "alok", "status": "active"}]}}
        self.assertEqual(validate_branch_names(loaded), [])

    def test_automation_branch_requires_automation_namespace(self):
        loaded = {"BRANCHES.yml": {"branches": [{"id": "BR-AUTO", "name": "automation/ci/FIT-005-audit",
            "branch_type": "task", "task_id": "FIT-005", "automation_system": "ci", "status": "active"}]}}
        self.assertEqual(validate_branch_names(loaded), [])


    def test_human_branch_rejects_ai_namespace(self):
        loaded = {"BRANCHES.yml": {"branches": [{"id": "BR-HUMAN", "name": "ai/alok/FIT-005-review",
            "branch_type": "task", "task_id": "FIT-005", "contributor_short_name": "alok", "status": "active"}]}}
        errors = validate_branch_names(loaded)
        self.assertEqual(len(errors), 1)
        self.assertIn("human/alok/FIT-005-", errors[0])

    def test_automation_branch_rejects_human_namespace(self):
        loaded = {"BRANCHES.yml": {"branches": [{"id": "BR-AUTO", "name": "human/ci/FIT-005-audit",
            "branch_type": "task", "task_id": "FIT-005", "automation_system": "ci", "status": "active"}]}}
        errors = validate_branch_names(loaded)
        self.assertEqual(len(errors), 1)
        self.assertIn("automation/ci/FIT-005-", errors[0])

    def test_unregistered_non_automation_branch_still_fails(self):
        loaded = {"BRANCHES.yml": {"branches": [{"name": "main"}]}}
        with patch("scripts.city_audit.fetch_live_branches", return_value=["main", "human/unregistered"]):
            errors, metrics = validate_live_branches(loaded)
        self.assertEqual(metrics["unregistered_live_branches"], ["human/unregistered"])
        self.assertEqual(len(errors), 1)

if __name__ == "__main__":
    unittest.main()
