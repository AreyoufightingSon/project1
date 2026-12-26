"""Tests for the repository health checker."""

import subprocess
import tempfile
import unittest
from pathlib import Path

from devpilot.health import inspect_repository


class TestRepositoryHealth(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp_dir.name)

        subprocess.run(
            ["git", "init", "-b", "main", str(self.repo)],
            check=True,
            capture_output=True,
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "config", "user.name", "DevPilot Test"],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "config", "user.email", "test@example.com"],
            check=True,
        )

        (self.repo / "README.md").write_text("# Test repository\n")
        subprocess.run(
            ["git", "-C", str(self.repo), "add", "README.md"],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "commit", "-m", "Initial commit"],
            check=True,
            capture_output=True,
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_detects_repository(self):
        report = inspect_repository(str(self.repo))
        self.assertNotIn("error", report)
        self.assertEqual(report["branch"], "main")

    def test_detects_clean_working_tree(self):
        report = inspect_repository(str(self.repo))
        self.assertEqual(report["working_tree"], "Clean")

    def test_detects_uncommitted_changes(self):
        (self.repo / "README.md").write_text("# Modified\n")
        report = inspect_repository(str(self.repo))
        self.assertEqual(report["working_tree"], "Changes detected")

    def test_detects_missing_remote(self):
        report = inspect_repository(str(self.repo))
        self.assertEqual(report["remote"], "No origin remote configured")

    def test_rejects_non_git_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            report = inspect_repository(directory)
            self.assertIn("error", report)

    def test_rejects_missing_directory(self):
        report = inspect_repository(str(self.repo / "missing"))
        self.assertIn("error", report)


if __name__ == "__main__":
    unittest.main()
