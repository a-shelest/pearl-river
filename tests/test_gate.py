import json
import subprocess
import sys
import unittest

from scripts.pearl.safety import check_outgoing
from tests.helpers import REPO, clone, commit, git, make_repo


class Gate(unittest.TestCase):
    """GitHub runs this from main, on a commit that it never checks out."""

    def setUp(self):
        self.remote, self.owner = make_repo()
        self.run_folder = clone(self.remote)

    def gate(self, commit_id):
        git(self.run_folder, "push", "-q", "origin", f"{commit_id}:refs/heads/claude/save-x")
        folder = clone(self.remote)
        git(folder, "fetch", "-q", "origin", "claude/save-x")
        return subprocess.run([sys.executable, str(REPO / "scripts/gate.py"), commit_id], cwd=folder,
                              capture_output=True, text=True)

    def test_knowledge_passes(self):
        done = self.gate(commit(self.run_folder, "topics/rag.md", "text\n"))
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_protected_and_unknown_places_are_named(self):
        for path in ("AGENTS.md", "tasks/news.md", ".github/workflows/gate.yml", "scripts/run.py", "mission.md", "setup.py"):
            with self.subTest(path=path):
                git(self.run_folder, "checkout", "-q", "-B", "work", "origin/main")
                git(self.run_folder, "push", "-q", "origin", "--delete", "claude/save-x") if self.saved() else None
                done = self.gate(commit(self.run_folder, path, "text\n"))
                self.assertEqual(done.returncode, 1, done.stderr)
                self.assertIn(path, done.stdout)

    def saved(self):
        return git(self.remote, "branch", "--list", "claude/save-x")

    def test_a_change_that_was_taken_back_still_counts(self):
        commit(self.run_folder, "AGENTS.md", "bad\n")
        git(self.run_folder, "rm", "-q", "AGENTS.md")
        git(self.run_folder, "commit", "-q", "-m", "take back")
        done = self.gate(git(self.run_folder, "rev-parse", "HEAD"))
        self.assertEqual(done.returncode, 1, done.stderr)

    def test_the_rules_come_from_main_and_not_from_the_commit(self):
        settings = (self.run_folder / "config.md").read_text("utf-8")
        commit(self.run_folder, "config.md", settings.replace("AGENTS.md, ", ""))
        done = self.gate(commit(self.run_folder, "AGENTS.md", "bad\n"))
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("AGENTS.md", done.stdout)

    def test_attachment_licence_is_read_from_the_commit(self):
        commit(self.run_folder, "sources/attachments/a.pdf", "x\n")
        found = check_outgoing(clone(self.remote), head="HEAD")
        self.assertEqual(found, [])
        done = self.gate(git(self.run_folder, "rev-parse", "HEAD"))
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("licence", done.stdout)


class RuleFile(unittest.TestCase):
    def test_the_rule_asks_for_the_name_that_the_gate_reports(self):
        rule = json.loads((REPO / ".github/rulesets/main.json").read_text("utf-8"))
        kinds = {item["type"]: item.get("parameters") for item in rule["rules"]}
        self.assertEqual(rule["bypass_actors"], [])
        self.assertEqual(set(kinds), {"deletion", "non_fast_forward", "required_status_checks"})
        (check,) = kinds["required_status_checks"]["required_status_checks"]
        self.assertEqual(check, {"context": "gate", "integration_id": 15368})
        self.assertIn("context=gate", (REPO / ".github/workflows/gate.yml").read_text("utf-8"))

    def test_nothing_is_approved_when_nobody_is_asked(self):
        text = (REPO / ".github/workflows/gate.yml").read_text("utf-8")
        self.assertLess(text.index("grep -qx required_reviewers"), text.index("result=owner"))
        self.assertEqual(text.count("result=owner"), 1)

    def test_only_an_event_that_uses_the_workflow_from_main_wakes_the_gate(self):
        text = (REPO / ".github/workflows/gate.yml").read_text("utf-8")
        events = text.partition("\non:\n")[2].partition("\npermissions:")[0]
        self.assertEqual([line.strip() for line in events.splitlines() if line.startswith("  ") and line[2] != " "],
                         ["workflow_run:"])
        for name, file in (("Save", "save.yml"), ("Checks", "checks.yml")):
            self.assertIn(f"\nname: {name}\n", "\n" + (REPO / ".github/workflows" / file).read_text("utf-8"))
            self.assertIn(name, events)


if __name__ == "__main__":
    unittest.main()
