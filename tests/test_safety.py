import unittest

from scripts.pearl.safety import check_outgoing
from tests.helpers import commit, git, make_repo

# Fake secrets are put together here, so this file never contains one.
FAKES = {
    "AWS": "AKIA" + "ABCDEFGHIJKLMNOP",
    "GitHub": "ghp_" + "a1B2" * 9,
    "GitHub fine-grained": "github_pat_" + "a1B2c3D4e5" * 4,
    "Anthropic": "sk-ant-" + "api03-" + "a1B2" * 8,
    "OpenAI": "sk-proj-" + "a1B2" * 8,
    "Google": "AIza" + "a1B2c3D" * 5,
    "Slack": "xoxb-" + "123456789012-abcdefABCDEF",
    "private key": "-----BEGIN RSA " + "PRIVATE KEY-----",
    "bearer": "Authorization: Bearer " + "a1B2c3D4" * 4,
}


class Safety(unittest.TestCase):
    def setUp(self):
        _, self.repo = make_repo()

    def problems(self, path, text, message="change"):
        commit(self.repo, path, text, message)
        return check_outgoing(self.repo)

    def test_normal_note_is_safe(self):
        self.assertEqual(self.problems("sources/papers/2607.22807.md", "The key finding is that sk-learn helps.\n"), [])

    def test_audit_records_only_grow(self):
        log = "ledger/audits.md"
        self.assertEqual(self.problems(log, "head\n| one |\n"), [])
        self.assertEqual(self.problems(log, "head\n| one |\n| two |\n"), [])
        git(self.repo, "push", "-q")
        for number, changed in enumerate(("head\n| ONE |\n| two |\n", "head\n| two |\n", "head\n| new |\n| one |\n| two |\n")):
            with self.subTest(number):
                found = self.problems(log, changed)
                self.assertEqual(len(found), 1, found)
                self.assertIn("audit", found[0])
                commit(self.repo, log, "head\n| one |\n| two |\n")
                self.assertTrue(check_outgoing(self.repo), "putting it back later does not hide it")
                git(self.repo, "reset", "-q", "--hard", "origin/main")
        git(self.repo, "rm", "-q", log), git(self.repo, "commit", "-q", "-m", "remove")
        self.assertEqual(len(check_outgoing(self.repo)), 1)

    def test_nothing_to_push_is_safe(self):
        self.assertEqual(check_outgoing(self.repo), [])

    def test_each_kind_of_secret(self):
        for number, (name, fake) in enumerate(FAKES.items()):
            with self.subTest(name):
                before = len(check_outgoing(self.repo))
                found = self.problems(f"topics/{number}.md", f"text {fake} text")
                self.assertEqual(len(found), before + 1)
                self.assertNotIn(fake, " ".join(found))
                self.assertIn(f"topics/{number}.md", " ".join(found))

    def test_secret_removed_later_is_still_caught(self):
        commit(self.repo, "topics/a.md", "key " + FAKES["AWS"])
        found = self.problems("topics/a.md", "clean")
        self.assertEqual(len(found), 1)
        self.assertNotIn("ABCDEFGHIJKLMNOP", found[0])

    def test_secret_in_message_or_file_name(self):
        self.assertEqual(len(self.problems("topics/a.md", "x", "add " + FAKES["AWS"])), 1)
        found = self.problems(f"topics/{FAKES['AWS']}.md", "x")
        self.assertTrue(any("a file name contains an AWS key" in problem for problem in found), found)
        self.assertNotIn(FAKES["AWS"], " ".join(found))

    def test_secret_inside_a_binary_file(self):
        (self.repo / "topics").mkdir()
        (self.repo / "topics/data.md").write_bytes(b"\x00\xff" + FAKES["AWS"].encode() + b"\x00")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "binary")
        self.assertEqual(len(check_outgoing(self.repo)), 1)

    def test_odd_line_starts_and_breaks_do_not_hide_a_secret(self):
        self.assertEqual(len(self.problems("topics/a.md", "++ " + FAKES["AWS"])), 1)
        self.assertEqual(len(self.problems("topics/b.md", "page\x0cbreak " + FAKES["AWS"])), 2)

    def test_email_is_caught_but_noreply_is_not(self):
        self.assertEqual(self.problems("topics/a.md", "Co-Authored-By: Claude <noreply@anthropic.com>, git@github.com"), [])
        found = self.problems("topics/b.md", "Contact jane.doe" + "@uni.edu")
        self.assertEqual(len(found), 1)
        self.assertNotIn("jane.doe", found[0])

    def test_personal_commit_address_is_caught(self):
        git(self.repo, "config", "user.email", "jane" + "@uni.edu")
        self.assertEqual(len(self.problems("topics/a.md", "x")), 1)

    def test_protected_paths(self):
        commit(self.repo, "tasks/news.md", "x")
        git(self.repo, "push", "-q", "origin", "main")
        self.assertEqual(len(self.problems("tasks/news.md", "y")), 1)
        git(self.repo, "push", "-q", "origin", "main")
        git(self.repo, "rm", "-q", "tasks/news.md")
        git(self.repo, "commit", "-q", "-m", "delete")
        self.assertEqual(len(check_outgoing(self.repo)), 1)
        git(self.repo, "reset", "-q", "--hard", "origin/main")
        git(self.repo, "mv", "tasks/news.md", "glossary.md")
        git(self.repo, "commit", "-q", "-m", "rename")
        self.assertEqual(len(check_outgoing(self.repo)), 1)

    def test_change_to_protected_file_undone_later_is_still_reported(self):
        original = (self.repo / "config.md").read_text("utf-8")
        commit(self.repo, "config.md", "---\nprotected: []\n---\n")
        self.assertGreaterEqual(len(self.problems("config.md", original)), 1)

    def test_weakening_the_list_does_not_help(self):
        commit(self.repo, "config.md", "---\nprotected: []\n---\n")
        found = self.problems("scripts/run.py", "x")
        self.assertEqual(len(found), 2)

    def test_similar_names_are_not_protected(self):
        self.assertEqual(self.problems("topics/tasks/news.md", "x"), [])

    def test_runs_only_write_where_knowledge_belongs(self):
        for path in ("paper.pdf", "sources/papers/x.pdf", ".claude/settings.json", ".vscode/tasks.json", "topics/.x.md",
                     "topics/agents.md", "topics/memory/claude.md", "topics/CLAUDE.md", "tests/test_x.py",
                     "templates/note.md", "tool.py", "topics/con.md", "topics/My Page.md"):
            with self.subTest(path):
                found = self.problems(path, "x\n")
                self.assertEqual(len(found), 1, found)
                git(self.repo, "reset", "-q", "--hard", "origin/main")
        for path in ("README.md", "state-of-play.md", "practice/cloud/storage.md", "ledger/runs/x.md",
                     "factory/samples/one.md", "evaluation/scores.md"):
            with self.subTest(path):
                self.assertEqual(self.problems(path, "y\n"), [])

    def test_a_badly_named_file_can_be_removed(self):
        commit(self.repo, "topics/My Page.md", "x\n")
        git(self.repo, "push", "-q", "origin", "main")
        git(self.repo, "rm", "-q", "topics/My Page.md")
        git(self.repo, "commit", "-q", "-m", "remove")
        self.assertEqual(check_outgoing(self.repo), [])

    def test_attachment_needs_an_open_licence(self):
        self.assertEqual(len(self.problems("sources/attachments/x.pdf", "pdf")), 1)
        self.assertEqual(self.problems("sources/attachments/x.pdf.md",
                                       "---\nlicence: CC BY 4.0\nsource: https://arxiv.org/abs/1\n---\n"), [])
        self.assertEqual(len(self.problems("sources/attachments/x.pdf.md",
                                           "---\nlicence: arXiv default\nsource: https://arxiv.org/abs/1\n---\n")), 1)

    def test_merge_commits_are_read_too(self):
        git(self.repo, "checkout", "-q", "-b", "side")
        commit(self.repo, "topics/side.md", FAKES["AWS"])
        commit(self.repo, "topics/side.md", "clean")
        git(self.repo, "checkout", "-q", "main")
        commit(self.repo, "topics/other.md", "x")
        git(self.repo, "merge", "-q", "--no-edit", "side")
        self.assertGreaterEqual(len(check_outgoing(self.repo)), 1)


if __name__ == "__main__":
    unittest.main()
