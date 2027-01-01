import tempfile
import unittest
from pathlib import Path

from scripts.city_audit import check_markdown_links, validate_cross_references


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


if __name__ == "__main__":
    unittest.main()
