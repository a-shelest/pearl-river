"""The instructions and starting files. Pages that runs write are checked by the runs, not here."""
import argparse
import re
import shlex
import subprocess
import unittest

from scripts import run
from scripts.pearl.files import load_config, name_problem
from tests.helpers import REPO

SPEC = REPO / "docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md"
TASKS = ["factory-check", "gap-research", "learning-loop", "learning-review", "news", "sample-check", "snapshot-burst", "snapshot-reading",
         "software-practice", "source-check", "trends"]
SECTIONS = ["Purpose", "Minutes", "Steps", "What to write", "When to stop"]


class Content(unittest.TestCase):
    def instructions(self):
        return [REPO / "AGENTS.md", *sorted((REPO / "tasks").glob("*.md"))]

    def test_every_task_has_the_same_sections(self):
        self.assertEqual([path.stem for path in sorted((REPO / "tasks").glob("*.md"))], TASKS)
        for name in TASKS:
            text = (REPO / f"tasks/{name}.md").read_text("utf-8")
            with self.subTest(name):
                self.assertEqual(re.findall(r"^## (.+)$", text, re.MULTILINE), SECTIONS)
                self.assertIn(f"scripts/run.py start --task {name} --minutes", text)
                self.assertIn("scripts/run.py finish", text)

    def test_every_command_in_the_instructions_works(self):
        for path in self.instructions():
            for line in re.findall(r"python3 scripts/run\.py ([^`\n]+)", path.read_text("utf-8")):
                with self.subTest(file=path.name, command=line):
                    try:
                        run.read_arguments(self.words(line))
                    except (SystemExit, argparse.ArgumentError):
                        self.fail("the command is not valid")

    @staticmethod
    def words(line):
        # Capital words such as N and URL stand for a value.
        return [{"N": "1", "ITEM": "topic:memory"}.get(word, word) for word in shlex.split(line)]

    def test_instructions_name_no_vendor(self):
        for path in self.instructions():
            text = re.sub(r"\]\([^)]*\)", "]", path.read_text("utf-8"))
            text = text.replace("`CLAUDE.md`", "")
            with self.subTest(path.name):
                self.assertEqual(re.findall(r"(?i)\b(?:claude|codex|chatgpt|gpt|gemini|copilot|anthropic|openai)\b", text), [])

    def test_safety_rules_are_the_ones_in_the_design(self):
        section = SPEC.read_text("utf-8").split("\n## Safety\n")[1].split("**How the protected")[0]
        rules = [line for line in section.splitlines() if line.startswith("- ")]
        self.assertEqual(len(rules), 3)
        agents = (REPO / "AGENTS.md").read_text("utf-8")
        for rule in rules[:2]:
            self.assertIn(rule, agents)
        for name in load_config(REPO)["protected"]:
            self.assertIn(f"`{name}`", agents)

    def test_file_names_work_on_windows(self):
        names = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, capture_output=True, text=True).stdout.split("\0")
        seen = set()
        for name in filter(None, names):
            with self.subTest(name):
                self.assertNotIn(name.lower(), seen)
                seen.add(name.lower())
                if not name.startswith("."):
                    self.assertIsNone(name_problem(name))

    def test_owner_is_named_only_in_the_licence(self):
        owner = re.search(r"Copyright \(c\) \d+ (\w+)", (REPO / "LICENSE").read_text("utf-8")).group(1)
        names = subprocess.run(["git", "ls-files", "-z", "*.md", "*.py", "*.yml", "*.svg"], cwd=REPO, capture_output=True,
                               text=True).stdout.split("\0")
        for name in filter(None, names):
            if name.startswith("sources/"):  # a source may have an author with the same name
                continue
            with self.subTest(name):
                self.assertNotRegex((REPO / name).read_text("utf-8"), rf"(?i)\b{owner}")

    def test_other_agents_are_sent_to_the_same_instructions(self):
        self.assertEqual((REPO / "CLAUDE.md").read_text("utf-8").strip(), "@AGENTS.md")

    def test_starting_questions(self):
        self.assertGreaterEqual(len(re.findall(r"^## F\d+", (REPO / "evaluation/fixed.md").read_text("utf-8"),
                                               re.MULTILINE)), 5)


if __name__ == "__main__":
    unittest.main()
