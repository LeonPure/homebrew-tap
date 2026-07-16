from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "update-portboard.yml"


class UpdateWorkflowTests(unittest.TestCase):
    def test_bot_opens_pull_request_and_dispatches_ci(self) -> None:
        workflow = WORKFLOW.read_text()

        self.assertIn("actions: write", workflow)
        self.assertIn("pull-requests: write", workflow)
        self.assertIn("gh pr create", workflow)
        self.assertIn('gh workflow run ci.yml --ref "${BRANCH}"', workflow)
        self.assertIn("GH_TOKEN: ${{ github.token }}", workflow)


if __name__ == "__main__":
    unittest.main()
