import subprocess
import sys
import unittest

from scripts.pearl.safety import changed_files
from scripts.protected_report import report
from tests.helpers import REPO, commit, git, make_repo


class ProtectedReport(unittest.TestCase):
    def test_report(self):
        self.assertEqual(report(changed=["topics/rag.md"], merged_pr=False), [])
        self.assertEqual(report(changed=["tasks/news.md"], merged_pr=True), [])
        self.assertEqual(len(report(changed=["tasks/news.md"], merged_pr=False)), 1)

    def test_changed_files_include_moves_and_deletions(self):
        _, repo = make_repo()
        commit(repo, "tasks/news.md", "x\n")
        git(repo, "mv", "tasks/news.md", "topics.md")
        git(repo, "commit", "-q", "-m", "move")
        self.assertEqual(changed_files(repo, git(repo, "rev-parse", "HEAD")), ["tasks/news.md", "topics.md"])

    def test_command(self):
        _, repo = make_repo()
        bad = commit(repo, "tasks/news.md", "x\n")
        good = commit(repo, "topics/a.md", "x\n")
        for commits, merged, expected in (([bad, good], "", 1), ([good], "", 0), ([bad, good], bad, 0)):
            with self.subTest(commits=commits, merged=merged):
                done = subprocess.run([sys.executable, REPO / "scripts/protected_report.py", "--merged", merged, *commits],
                                      cwd=repo, capture_output=True, text=True)
                self.assertEqual(done.returncode, expected, done.stderr)
                self.assertEqual("tasks/news.md" in done.stdout, bool(expected))


if __name__ == "__main__":
    unittest.main()
