from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "update-portboard.yml"


class UpdateWorkflowTests(unittest.TestCase):
    def test_bot_opens_owner_reviewed_pull_request(self) -> None:
        workflow = WORKFLOW.read_text()

        self.assertIn("pull-requests: write", workflow)
        self.assertIn("gh pr create", workflow)
        self.assertIn("GH_TOKEN: ${{ github.token }}", workflow)
        self.assertNotIn("actions: write", workflow)
        self.assertNotIn("gh workflow run", workflow)


if __name__ == "__main__":
    unittest.main()
