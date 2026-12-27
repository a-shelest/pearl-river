"""The instructions and starting files. Pages that runs write are checked by the runs, not here."""
import argparse
import re
import shlex
import subprocess
import unittest
from pathlib import Path

from scripts import run
from scripts.pearl.checks import UPPER_NAMES
from scripts.pearl.files import RESERVED, load_config, read_page
from scripts.pearl.ledger import take
from tests.helpers import REPO

SPEC = REPO / "docs/superpowers/specs/2026-12-27-agentic-ai-knowledge-base-design.md"
TASKS = ["factory-check", "gap-research", "learning-loop", "learning-review", "news", "sample-check", "snapshot-burst",
         "software-practice", "source-check", "trends"]
SECTIONS = ["Purpose", "Minutes", "Steps", "What to write", "When to stop"]
AREAS = ["foundations", "reasoning-and-planning", "memory", "retrieval-and-rag", "knowledge-graphs",
         "tools-and-protocols", "workflows-and-orchestration", "multi-agent-systems", "evaluation",
         "safety-and-security", "operations-and-cost", "human-oversight", "models-for-agents",
         "frameworks-and-platforms", "agentic-software-development"]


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

    def test_every_area_has_a_page_and_is_queued_until_it_is_started(self):
        queued = {item["id"] for item in take(REPO, 10 ** 6)}
        for area in AREAS:
            with self.subTest(area):
                page = REPO / f"topics/{area}/overview.md"
                self.assertTrue(page.exists())
                if read_page(page)[0]["status"] == "Not started":
                    self.assertIn(f"topic:{area}", queued)

    def test_file_names_work_on_windows(self):
        names = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, capture_output=True, text=True).stdout.split("\0")
        seen = set()
        for name in filter(None, names):
            with self.subTest(name):
                self.assertNotIn(name.lower(), seen)
                seen.add(name.lower())
                for part in Path(name).parts:
                    if part not in UPPER_NAMES:
                        self.assertRegex(part, r"^[a-z0-9._-]{1,100}$")
                        self.assertFalse(part.split(".")[0] in RESERVED or part.endswith("."))

    def test_other_agents_are_sent_to_the_same_instructions(self):
        self.assertEqual((REPO / "CLAUDE.md").read_text("utf-8").strip(), "@AGENTS.md")

    def test_starting_questions(self):
        self.assertGreaterEqual(len(re.findall(r"^## F\d+", (REPO / "evaluation/fixed.md").read_text("utf-8"),
                                               re.MULTILINE)), 5)


if __name__ == "__main__":
    unittest.main()
