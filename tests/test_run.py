import contextlib
import datetime
import io
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import run
from scripts.pearl.catalogue import load_catalogue
from scripts.pearl.files import read_page
from scripts.pearl.ledger import put, take
from scripts.pearl.lock import holder
from scripts.pearl.sources import ArxivResults, FetchFailed
from tests.helpers import REPO, clone, commit, git, make_repo

PAGE = "---\nstatus: Not started\n---\n# {}\n"
FAKE_KEY = "AKIA" + "ABCDEFGHIJKLMNOP"


class Run(unittest.TestCase):
    def setUp(self):
        self.remote, self.owner = make_repo()
        for number, name in enumerate("ab"):
            put(self.owner, {"id": name, "reason": 4, "what": f"Topic {name}", "added": f"2026-12-0{number + 1}"})
        commit(self.owner, "topics/rag.md", PAGE.format("RAG"))
        git(self.owner, "push", "-q")
        self.now = datetime.datetime(2026, 12, 27, 20, 0, tzinfo=datetime.timezone.utc)
        self.one, self.two = clone(self.remote), clone(self.remote)

    def later(self, minutes):
        self.now += datetime.timedelta(minutes=minutes)

    def call(self, root, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = run.main(list(args), root, clock=lambda: self.now,
                            sleep=lambda seconds: self.later(seconds / 60))
        self.output = out.getvalue()
        return code

    def start(self, root, *more):
        self.assertEqual(self.call(root, "start", "--task", "learning-loop", "--minutes", "30", *more), 0, self.output)
        return re.search(r"^Run (\S+) (?:has|is already)", self.output, re.MULTILINE).group(1)

    def main(self):
        return git(self.remote, "rev-parse", "main")

    def on_main(self, path):
        return git(self.remote, "show", f"main:{path}")

    def branches(self):
        return git(self.remote, "branch", "--format=%(refname:short)").split()

    def queue(self, root):
        git(root, "pull", "-q", "origin", "main")
        return [entry["id"] for entry in take(root, 99)]

    def queue_here(self, root):
        return [entry["id"] for entry in take(root, 99)]

    def page(self, root, path, text):
        (Path(root) / path).parent.mkdir(parents=True, exist_ok=True)
        (Path(root) / path).write_text(text, "utf-8")

    def test_closing_time(self):
        for total, used, expected in ((30, 24, "research"), (30, 25, "close"), (30, 30, "over"), (90, 80, "research"),
                                      (90, 81, "close"), (90, 90, "over"), (90, 200, "over")):
            with self.subTest(total=total, used=used):
                self.assertEqual(run.phase(total=total, used=used), expected)

    def test_whole_loop_and_resume(self):
        first = self.start(self.one)
        self.assertRegex(self.output, r"a .*Topic a")
        self.assertRegex(self.output, r"b .*Topic b")
        self.page(self.one, "topics/a.md", "about a\n")
        self.assertEqual(self.call(self.one, "done", "a", "--result", "Wrote topics/a.md"), 0)
        self.assertEqual(self.call(self.one, "save", "-m", "Add a"), 0)
        self.later(31)
        second = self.start(self.two)
        self.assertNotIn("Topic a", self.output)
        self.assertIn("Topic b", self.output)
        self.assertIn(f"{first} was interrupted", self.output)
        self.assertEqual(self.on_main("topics/a.md"), "about a")
        self.assertIn("status: interrupted", self.on_main(f"ledger/runs/{first}.md"))
        self.assertEqual(holder(self.two)[0], second)

    def test_cut_off_work_is_offered_first_even_if_another_task_ran_in_between(self):
        first = self.start(self.one, "--items", "1")
        self.later(31)
        git(self.owner, "pull", "-q", "origin", "main")
        put(self.owner, {"id": "z", "reason": 2, "what": "Topic z", "added": "2026-12-01"})
        commit(self.owner, "ledger/note.md", "a test question failed\n")
        git(self.owner, "push", "-q", "origin", "HEAD:main")
        self.assertEqual(self.call(self.two, "start", "--task", "trends", "--minutes", "10", "--items", "1"), 0)
        self.assertIn("Topic z", self.output)
        self.assertEqual(self.call(self.two, "finish"), 0)
        self.start(self.two, "--items", "1")
        self.assertIn("Topic a", self.output)
        self.assertIn(f"The last run of this task, {first}, was cut off", self.output)

    def test_normal_finish(self):
        name = self.start(self.one, "--items", "1")
        self.assertNotIn("Topic b", self.output)
        self.call(self.one, "done", "a", "--result", "done")
        self.call(self.one, "gap", "--reason", "2", "--what", "No independent test of memory")
        self.assertEqual(self.call(self.one, "finish"), 0, self.output)
        self.assertEqual(holder(self.one), (None, None))
        self.assertIn("status: finished", self.on_main(f"ledger/runs/{name}.md"))
        self.assertIn(f"{name}.md) | learning-loop | finished |", self.on_main("ledger/index.md"))
        self.assertFalse((self.one / ".pearl-run").exists())
        queue = self.queue(self.two)
        self.assertEqual(len(queue), 2)
        self.assertTrue(queue[0].startswith("gap:"))
        self.assertEqual(self.call(self.one, "save", "-m", "x"), 2)

    def test_start_again_in_the_same_folder_continues(self):
        first = self.start(self.one)
        before = self.main()
        self.assertEqual(self.start(self.one), first)
        self.assertEqual(self.main(), before)

    def test_busy_run_changes_nothing(self):
        self.start(self.one)
        before = self.main()
        self.assertEqual(self.call(self.two, "start", "--task", "news", "--minutes", "30"), 3)
        self.assertEqual(self.main(), before)
        self.assertEqual(git(self.two, "status", "--porcelain"), "")
        self.assertFalse((self.two / ".pearl-run").exists())

    def rescued(self):
        """Run one loses the lock to a run that has finished since, and its work goes to a rescue branch."""
        first = self.start(self.one)
        self.page(self.one, "topics/late.md", PAGE.format("late work"))
        self.call(self.one, "done", "a", "--result", "Wrote topics/late.md")
        self.call(self.one, "gap", "--reason", "3", "--what", "Missing evidence")
        self.later(31)
        self.start(self.two)
        self.assertEqual(self.call(self.two, "finish"), 0, self.output)
        self.assertEqual(self.call(self.one, "save", "-m", "late"), 5)
        self.assertIn(f"claude/rescue-{first}", self.output)
        return first

    def test_rescue_branch_is_brought_in(self):
        first = self.rescued()
        third = clone(self.remote)
        self.start(third)
        self.assertIn("late work", self.on_main("topics/late.md"))
        self.assertEqual(self.branches(), ["main"])
        self.assertIn("done: [a]", self.on_main(f"ledger/runs/{first}.md"))
        self.assertIn("status: interrupted", self.on_main(f"ledger/runs/{first}.md"))
        queue = self.queue(third)
        self.assertNotIn("a", queue)
        self.assertEqual(sum(name.startswith("gap:") for name in queue), 1)

    def test_rescue_branch_stays_until_its_work_is_on_main(self):
        first = self.rescued()
        third = clone(self.remote)
        hook = self.remote / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        # Only the push that takes the lock gets through.
        hook.write_text("#!/bin/sh\ncat > /dev/null\n[ -e taken ] && exit 1\ntouch taken\n")
        hook.chmod(0o755)
        self.assertEqual(self.call(third, "start", "--task", "news", "--minutes", "30"), 5)
        self.assertIn(f"claude/rescue-{first}", self.branches())

    def test_rescue_into_a_shallow_clone(self):
        self.rescued()
        commit(self.owner, "topics/x.md", "x\n")
        git(self.owner, "pull", "-q", "--rebase")
        git(self.owner, "push", "-q")
        third = clone(self.remote, "--depth", "1")
        self.start(third)
        self.assertIn("late work", self.on_main("topics/late.md"))
        self.assertEqual(self.branches(), ["main"])

    def test_unrelated_rescue_branch_is_kept(self):
        git(self.owner, "checkout", "-q", "--orphan", "claude/rescue-odd")
        commit(self.owner, "topics/odd.md", "odd\n")
        git(self.owner, "push", "-q", "origin", "claude/rescue-odd")
        self.start(self.one)
        self.assertIn("claude/rescue-odd", self.branches())
        self.assertEqual(self.queue(self.one)[0], "rescue:claude/rescue-odd")

    def test_rescued_page_named_like_an_index_is_kept(self):
        self.start(self.one)
        self.page(self.one, "topics/vector-index.md", "about vector indexes\n")
        self.later(31)
        self.start(self.two)
        self.call(self.two, "finish")
        self.assertEqual(self.call(self.one, "save", "-m", "late"), 5)
        self.start(clone(self.remote))
        self.assertEqual(self.on_main("topics/vector-index.md"), "about vector indexes")

    def test_rescue_branch_that_cannot_be_deleted_comes_in_once(self):
        first = self.rescued()
        git(self.remote, "config", "receive.denyDeletes", "true")
        third, fourth = clone(self.remote), clone(self.remote)
        self.start(third)
        self.call(third, "done", "b", "--result", "done")
        gap = next(name for name in self.queue_here(third) if name.startswith("gap:"))
        self.call(third, "done", gap, "--result", "done")
        self.assertEqual(self.call(third, "finish"), 0, self.output)
        self.assertIn(f"claude/rescue-{first}", self.branches())
        before = self.on_main(f"ledger/runs/{first}.md")
        self.start(fourth)
        self.assertNotIn("Brought in", self.output)
        self.assertNotIn("interrupted", self.output)
        self.assertEqual(self.on_main(f"ledger/runs/{first}.md"), before)
        self.assertEqual(self.queue(fourth), [])

    def test_start_that_was_killed_after_taking_the_lock(self):
        with mock.patch.object(run, "close_dead_runs", side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.call(self.one, "start", "--task", "learning-loop", "--minutes", "30")
        self.assertEqual(self.call(self.one, "save", "-m", "x"), 2)
        name = self.start(self.one)
        self.assertEqual(holder(self.one)[0], name)
        self.assertIn("status: running", self.on_main(f"ledger/runs/{name}.md"))

    def test_checks_missed_by_an_interrupted_run(self):
        self.start(self.one)
        self.page(self.one, "topics/bad.md", "---\nstatus: Done\n---\n# X\n")
        self.call(self.one, "save", "-m", "Add a page")
        self.later(31)
        self.start(self.two)
        self.assertEqual(self.call(self.two, "check"), 7)
        self.assertIn("topics/bad.md", self.output)

    def test_fixed_page_leaves_the_queue(self):
        self.start(self.one)
        page = self.one / "topics/bad.md"
        shutil.copy(REPO / "templates/topic.md", page)
        self.assertEqual(self.call(self.one, "finish"), 7)
        self.assertIn("fix:topics/bad.md", self.queue(self.one))
        self.start(self.one)
        page.write_text(PAGE.format("X"), "utf-8")
        self.assertEqual(self.call(self.one, "finish"), 0, self.output)
        self.assertNotIn("fix:topics/bad.md", self.queue(self.one))

    def test_run_file_names_the_pages_it_changed(self):
        name = self.start(self.one)
        self.page(self.one, "topics/new.md", PAGE.format("X"))
        self.call(self.one, "save", "-m", "Add a page")
        self.assertEqual(self.call(self.one, "finish"), 0, self.output)
        text = self.on_main(f"ledger/runs/{name}.md")
        self.assertIn("## Pages changed\n\n- topics/new.md\n", text)
        self.assertIn("All checks passed.", text)

    def test_run_file_leaves_out_what_others_changed_meanwhile(self):
        name = self.start(self.one)
        git(self.owner, "pull", "-q")
        commit(self.owner, "tasks/news.md", "The owner's change\n")
        git(self.owner, "push", "-q")
        self.page(self.one, "topics/first.md", PAGE.format("First"))
        self.call(self.one, "save", "-m", "Add a page")
        self.page(self.one, "topics/last.md", PAGE.format("Last"))
        self.assertEqual(self.call(self.one, "finish"), 0, self.output)
        self.assertIn("## Pages changed\n\n- topics/first.md\n- topics/last.md\n\n", self.on_main(f"ledger/runs/{name}.md"))

    def test_unexpected_error_has_its_own_code(self):
        self.start(self.one)
        with mock.patch.object(run, "load_catalogue", side_effect=KeyError("x")), \
                contextlib.redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(self.call(self.one, "known", "https://example.org"), 8)
        self.assertIn("KeyError", errors.getvalue())

    def test_github_pages(self):
        self.start(self.one)
        with mock.patch.object(run, "github_search", return_value=[]) as search:
            self.assertEqual(self.call(self.one, "fetch", "github", "topic:mcp", "--count", "100", "--start", "200"), 0)
            self.assertEqual(search.call_args.args, ("topic:mcp", 100, 3))
            self.assertEqual(self.call(self.one, "fetch", "github", "topic:mcp", "--count", "100", "--start", "50"), 2)

    def test_tag_several_items(self):
        self.start(self.one)
        for number in (1, 2):
            self.call(self.one, "add", f"https://arxiv.org/abs/2601.0000{number}", "--title", "Paper")
        self.assertEqual(self.call(self.one, "tag", "arxiv:2601.00001", "arxiv:2601.00002", "--status", "skipped"), 0)
        self.call(self.one, "known", "https://arxiv.org/abs/2601.00002")
        self.assertIn("skipped", self.output)

    def test_tag_from_a_file(self):
        self.start(self.one)
        for number in (1, 2):
            self.call(self.one, "add", f"https://arxiv.org/abs/2601.0000{number}", "--title", "Paper")
        lines = Path(tempfile.mkdtemp()) / "tags.txt"
        lines.write_text("arxiv:2601.00001 | memory, evaluation | high\n\narxiv:2601.00002 | | low | skipped\n", "utf-8")
        self.assertEqual(self.call(self.one, "tag", "--file", str(lines)), 0)
        found = load_catalogue(self.one)
        self.assertEqual((found["arxiv:2601.00001"]["topics"], found["arxiv:2601.00001"]["importance"]),
                         (["memory", "evaluation"], "high"))
        self.assertEqual((found["arxiv:2601.00002"]["importance"], found["arxiv:2601.00002"]["status"]), ("low", "skipped"))

    def test_a_wrong_line_in_a_file_changes_nothing(self):
        self.start(self.one)
        self.call(self.one, "add", "https://arxiv.org/abs/2601.00001", "--title", "Paper")
        lines = Path(tempfile.mkdtemp()) / "lines.txt"
        for text, reason in (("arxiv:2601.00001 | memory | high\narxiv:9999.00001 | memory", "arxiv:9999.00001"),
                             ("arxiv:2601.00001 | memory | huge", "huge"), ("arxiv:2601.00001 | | | gone", "gone"),
                             ("arxiv:2601.00001", "line 1")):
            with self.subTest(text):
                lines.write_text(text, "utf-8")
                self.assertEqual(self.call(self.one, "tag", "--file", str(lines)), 2)
                self.assertIn(reason, self.output)
                self.assertEqual(load_catalogue(self.one)["arxiv:2601.00001"]["topics"], [])
        lines.write_text("gap:one | Fixed\ngap:two |", "utf-8")
        self.assertEqual(self.call(self.one, "done", "--file", str(lines)), 2)
        self.assertNotIn("gap:one", read_page(next((self.one / "ledger/runs").glob("*.md")))[0]["done"])

    def test_done_from_a_file(self):
        self.start(self.one)
        for name in ("one", "two"):
            self.call(self.one, "gap", "--reason", "4", "--what", name, "--id", f"gap:{name}")
        lines = Path(tempfile.mkdtemp()) / "done.txt"
        lines.write_text("gap:one | Read | in full\ngap:two | Fixed\n", "utf-8")
        self.assertEqual(self.call(self.one, "done", "--file", str(lines)), 0)
        self.assertNotIn("gap:one", self.queue_here(self.one))
        self.assertNotIn("gap:two", self.queue_here(self.one))
        page = next((self.one / "ledger/runs").glob("*.md"))
        self.assertIn("- **gap:one:** Read | in full", page.read_text("utf-8"))

    def test_items_or_a_file(self):
        self.start(self.one)
        self.assertEqual(self.call(self.one, "tag", "--topics", "memory"), 2)
        self.assertEqual(self.call(self.one, "done", "gap:one"), 2)
        self.assertEqual(self.call(self.one, "done", "--file", "missing.txt"), 2)

    def test_rescue_branch_that_conflicts_is_queued(self):
        first = self.rescued()
        git(self.owner, "pull", "-q")
        commit(self.owner, "topics/late.md", "The owner wrote this page\n")
        git(self.owner, "push", "-q")
        third = clone(self.remote)
        self.start(third)
        self.assertEqual(self.on_main("topics/late.md"), "The owner wrote this page")
        self.assertIn(f"claude/rescue-{first}", self.branches())
        self.assertEqual(self.queue(third)[0], f"rescue:claude/rescue-{first}")
        self.assertEqual(self.call(third, "done", f"rescue:claude/rescue-{first}", "--result", "Merged by hand"), 0)
        self.assertIn(f"claude/rescue-{first}", self.branches())
        self.assertEqual(self.call(third, "save", "-m", "Bring in late work"), 0)
        self.assertEqual(self.branches(), ["main"])

    def test_rescue_branch_with_a_protected_change_is_not_brought_in(self):
        git(self.owner, "checkout", "-q", "-b", "claude/rescue-bad")
        commit(self.owner, "tasks/news.md", "new rules")
        git(self.owner, "push", "-q", "origin", "claude/rescue-bad")
        self.start(self.one)
        self.assertEqual(self.queue(self.one)[0], "rescue:claude/rescue-bad")
        self.assertNotIn("tasks", git(self.remote, "ls-tree", "--name-only", "main"))

    def test_unsafe_save(self):
        self.start(self.one)
        self.page(self.one, "topics/x.md", FAKE_KEY)
        before = self.main()
        self.assertEqual(self.call(self.one, "save", "-m", "x"), 6)
        self.assertIn("topics/x.md", self.output)
        self.assertEqual(self.main(), before)
        self.page(self.one, "topics/x.md", "fine\n")
        self.assertEqual(self.call(self.one, "save", "-m", "x"), 0)

    def test_failed_final_checks_are_queued_first(self):
        self.start(self.one)
        shutil.copy(REPO / "templates/topic.md", self.one / "topics/bad.md")
        self.assertEqual(self.call(self.one, "check"), 7)
        self.assertIn("topics/bad.md", self.output)
        self.assertEqual(self.call(self.one, "finish"), 7)
        self.assertEqual(holder(self.one), (None, None))
        self.assertEqual(self.queue(self.two)[0], "fix:topics/bad.md")

    def test_time_and_reminder_to_save(self):
        self.start(self.one)
        self.later(9)
        self.call(self.one, "time")
        self.assertIn("21 minutes left: research", self.output)
        self.assertNotIn("Save now", self.output)
        self.later(2)
        self.call(self.one, "time")
        self.assertIn("Save now", self.output)
        self.later(15)
        self.call(self.one, "time")
        self.assertIn("4 minutes left: close", self.output)

    def test_catalogue_commands(self):
        self.start(self.one)
        paper = {"id": "arxiv:2612.00001", "title": "Agents", "date": "2026-12-20", "summary": "About agents.",
                 "url": "https://arxiv.org/abs/2612.00001", "topics": [], "importance": "", "status": "catalogued"}
        self.assertEqual(self.call(self.one, "known", paper["url"]), 1)
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([paper], 1)) as search:
            self.assertEqual(self.call(self.one, "fetch", "arxiv", "ti:agent", "--count", "7"), 0)
            self.assertEqual(search.call_args.args, ("ti:agent", 0, 7, "newest"))
        self.assertIn("1 new, 0 already known", self.output)
        self.assertIn("- arxiv:2612.00001 (2026-12-20): Agents\n", self.output)
        self.assertNotIn("About agents.", self.output)
        self.assertEqual(self.call(self.one, "known", paper["url"]), 0)
        self.assertIn("Note: none yet. It would be sources/papers/2612.00001.md", self.output)
        self.page(self.one, "sources/papers/2612.00001.md", "a note\n")
        self.call(self.one, "known", paper["url"])
        self.assertIn("Note: sources/papers/2612.00001.md", self.output)
        (self.one / "sources/papers/2612.00001.md").unlink()
        self.assertEqual(self.call(self.one, "tag", paper["id"], "--topics", "memory, planning", "--importance", "high",
                                   "--status", "noted"), 0)
        self.call(self.one, "known", paper["url"])
        self.assertIn("memory, planning", self.output)
        self.assertEqual(self.call(self.one, "tag", "arxiv:0000.00000", "--status", "noted"), 2)
        self.assertEqual(self.call(self.one, "add", "https://learn.example.org/agents", "--title", "Agents course",
                                   "--date", "2026-12-01", "--kind", "courses"), 0)
        self.assertIn("sources/courses/", self.output)
        self.assertEqual(self.call(self.one, "known", "https://learn.example.org/agents/"), 0)

    def test_arxiv_pagination_reports_matches_not_catalogue_insertions(self):
        self.start(self.one)
        paper = {**self.PAPER}
        other = {**paper, "id": "arxiv:2612.00002", "url": "https://arxiv.org/abs/2612.00002"}
        last = {**paper, "id": "arxiv:2612.00003", "url": "https://arxiv.org/abs/2612.00003"}
        query = "(ti:agent OR ti:agentic) AND submittedDate:[202612240000 TO 202612310000]"
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([paper], 1)):
            self.call(self.one, "fetch", "arxiv", query, "--count", "1")
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([paper, other], 3)) as search:
            self.assertEqual(self.call(self.one, "fetch", "arxiv", query, "--count", "2"), 0)
            self.assertEqual(search.call_args.args, (query, 0, 2, "newest"))
            self.assertIn("1 new, 1 already known", self.output)
            self.assertIn("More results: next --start 2.", self.output)
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([last], 3)):
            self.assertEqual(self.call(self.one, "fetch", "arxiv", query, "--count", "1", "--start", "2"), 0)
            self.assertIn("End of this search window.", self.output)
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([], 0)):
            self.assertEqual(self.call(self.one, "fetch", "arxiv", query), 0)
            self.assertIn("Fetched 0 results", self.output)
            self.assertIn("End of this search window.", self.output)

    def test_arxiv_incomplete_page_is_not_an_exhausted_window(self):
        self.start(self.one)
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([self.PAPER], 3)):
            self.assertEqual(self.call(self.one, "fetch", "arxiv", "ti:agent", "--count", "2"), 4)
            self.assertNotIn("End of this search window", self.output)
            self.assertNotIn(self.PAPER["id"], load_catalogue(self.one))

    def test_fetch_can_show_summaries_and_sort_by_relevance(self):
        self.start(self.one)
        paper = {"id": "arxiv:2612.00001", "title": "Agents", "date": "2026-12-20", "summary": "About agents.",
                 "url": "https://arxiv.org/abs/2612.00001", "topics": [], "importance": "", "status": "catalogued"}
        with mock.patch.object(run, "arxiv_search", return_value=ArxivResults([paper], 1)) as search:
            self.call(self.one, "fetch", "arxiv", "ti:agent", "--count", "7", "--sort", "relevance", "--summaries")
            self.assertEqual(search.call_args.args, ("ti:agent", 0, 7, "relevance"))
        self.assertIn("About agents.", self.output)

    PAPER = {"id": "arxiv:2612.00001", "title": "Agents that remember", "date": "2026-12-20", "summary": "",
             "url": "https://arxiv.org/abs/2612.00001", "topics": [], "importance": "", "status": "catalogued"}

    def test_openalex_sorts_by_citations(self):
        self.start(self.one)
        with mock.patch.object(run, "openalex_search", return_value=[{**self.PAPER, "kind": "papers"}]) as search:
            self.assertEqual(self.call(self.one, "fetch", "openalex", "agent memory", "--sort", "cited",
                                       "--since", "2026-01-01"), 0)
            self.assertEqual(search.call_args.args, ("agent memory", 20, "cited", "2026-01-01"))
        self.assertIn("1 new", self.output)
        for wrong in (["arxiv", "x", "--sort", "cited"], ["github", "x", "--since", "2026-01-01"]):
            self.assertEqual(self.call(self.one, "fetch", *wrong), 2)

    def test_add_finds_title_and_date_and_the_same_paper_under_another_name(self):
        self.start(self.one)
        facts = {"title": "Agents that remember", "date": "2026-12-20", "version": 2, "updated": "2026-12-24",
                 "withdrawn": False, "free": []}
        with mock.patch.object(run, "facts", return_value=facts):
            self.assertEqual(self.call(self.one, "add", self.PAPER["url"]), 0)
            self.assertEqual(load_catalogue(self.one)["arxiv:2612.00001"]["title"], "Agents that remember")
            self.assertEqual(self.call(self.one, "add", "https://doi.org/10.1145/9.9"), 0)
            self.assertIn("has the same title as arxiv:2612.00001", self.output)
            self.assertNotIn("web:doi.org/10.1145/9.9", load_catalogue(self.one))
            self.call(self.one, "add", "https://doi.org/10.1145/9.9", "--another")
            self.assertEqual(load_catalogue(self.one)["web:doi.org/10.1145/9.9"]["kind"], "papers")
        with mock.patch.object(run, "facts", return_value=None):
            self.assertEqual(self.call(self.one, "add", "https://example.org/x"), 2)
        self.assertIn("--title", self.output)

    def test_look_shows_version_withdrawal_and_free_copies(self):
        facts = {"title": "Agents", "date": "2026-12-20", "version": 3, "updated": "2026-12-24", "withdrawn": True,
                 "free": ["https://arxiv.org/pdf/2612.00001"]}
        with mock.patch.object(run, "facts", return_value=facts):
            self.assertEqual(self.call(self.one, "look", self.PAPER["url"]), 0)
        for text in ("version 3", "2026-12-24", "WITHDRAWN", "https://arxiv.org/pdf/2612.00001"):
            self.assertIn(text, self.output)
        with mock.patch.object(run, "facts", side_effect=FetchFailed("answered 503")):
            self.assertEqual(self.call(self.one, "look", self.PAPER["url"]), 4)

    def note(self, number, **more):
        head = {"id": f"arxiv:2612.{number:05d}", "depth": "L2", "read": "2026-12-20", **more}
        text = "".join(f"{name}: {json.dumps(value)}\n" for name, value in head.items())
        self.page(self.one, f"sources/papers/2612.{number:05d}.md", f"---\n{text}---\n# Paper\n")

    def test_versions_queues_withdrawn_papers_first(self):
        self.start(self.one)
        for number in range(1, 5):
            self.note(number)
        self.note(5, id="web:doi.org/10.1145/9.9")
        self.note(6, withdrawn="2026-12-20")
        state = {f"2612.{number:05d}": {"version": 1, "updated": "2026-12-01", "withdrawn": False} for number in range(1, 5)}
        state["2612.00006"] = {**state["2612.00001"], "withdrawn": True}
        state["2612.00002"]["withdrawn"] = True
        state["2612.00003"].update(version=2, updated="2026-12-22")
        with (mock.patch.object(run, "arxiv_state", return_value=state),
              mock.patch.object(run, "openalex_state", return_value={"10.1145/9.9": {"withdrawn": True}})):
            self.assertEqual(self.call(self.one, "versions"), 0)
        queue = {row["id"]: row for row in take(self.one, 99)}
        self.assertEqual(queue["gap:withdrawn"]["reason"], 1)
        self.assertIn("arxiv:2612.00002, web:doi.org/10.1145/9.9", queue["gap:withdrawn"]["what"])
        self.assertIn("arxiv:2612.00003", queue["read:new-versions"]["what"])
        self.assertIn("5 papers checked. 2 withdrawn, 1 changed since they were read", self.output)

    def test_pick_and_audit(self):
        self.start(self.one)
        for number in range(1, 9):
            self.note(number)
        self.assertEqual(self.call(self.one, "pick", "--count", "3"), 0)
        self.assertEqual(self.output.count("- arxiv:"), 3)

    def test_a_timed_audit_shows_one_note_at_a_time(self):
        self.start(self.one)
        for number in range(1, 9):
            self.note(number)
        self.assertEqual(self.call(self.one, "audit", "--result", "right"), 2)
        self.assertEqual(self.call(self.one, "audit", "--minutes", "10", "--level", "L2"), 0)
        self.assertEqual(self.output.count("arxiv:"), 1)
        first = re.search(r"arxiv:\d+\.\d+", self.output).group()
        self.assertEqual(self.call(self.one, "audit", "--result", "misleading"), 2)
        self.assertEqual(self.call(self.one, "audit", "--result", "misleading", "--what", "Table 2: 42 points, not 42%"), 0)
        self.assertNotIn(first, self.output)
        self.assertEqual(self.output.count("arxiv:"), 1)
        self.later(11)
        self.call(self.one, "audit", "--result", "right")
        self.assertIn("Time is up", self.output)
        self.assertNotIn("arxiv:", self.output)
        self.assertEqual(self.call(self.one, "audit", "--after", first, "--result", "corrected", "--what", "Points now"), 0)
        self.assertEqual(self.call(self.one, "audit", "--minutes", "10", "--level", "L2"), 2)

    def test_gaps_can_ask_for_reading(self):
        self.start(self.one)
        self.assertEqual(self.call(self.one, "gap", "--reason", "4", "--id", "read:memory", "--what", "Read four"), 0)
        self.call(self.one, "next", "--only", "read")
        self.assertIn("read:memory", self.output)

    def test_the_date_for_pages_is_the_owners(self):
        self.start(self.one)
        self.assertIn("Today is 2026-12-28 for dates on pages.", self.output)

    def test_failed_source(self):
        self.start(self.one)
        with mock.patch.object(run, "github_search", side_effect=FetchFailed("answered 429")):
            self.assertEqual(self.call(self.one, "fetch", "github", "agents", "--count", "5"), 4)
        self.assertIn("429", self.output)

    def test_next_gives_more_items(self):
        name = self.start(self.one, "--items", "1")
        self.call(self.one, "next", "--items", "1")
        self.assertIn("Topic b", self.output)
        self.assertEqual(read_page(self.one / f"ledger/runs/{name}.md")[0]["planned"], ["a", "b"])

    def test_no_queued_items_does_not_read_like_a_reason_to_stop(self):
        self.start(self.one, "--only", "news")
        self.assertIn("No queued items for this run. Follow the steps in tasks/learning-loop.md.", self.output)
        self.call(self.one, "next", "--only", "news")
        self.assertIn("No more queued items of these kinds: news.", self.output)
        self.call(self.one, "next", "--items", "9")
        self.call(self.one, "next")
        self.assertIn("No more queued items.", self.output)

    def test_only_some_kinds_of_items(self):
        for name in ("topic:rag", "practice:ci"):
            put(self.owner, {"id": name, "reason": 4, "what": f"Look at {name}", "added": "2026-12-01"})
        commit(self.owner, "topics/x.md", "x\n")
        git(self.owner, "push", "-q")
        self.start(self.one, "--only", "topic")
        self.assertIn("topic:rag", self.output)
        self.assertNotIn("practice:ci", self.output)
        self.assertNotIn("Topic a", self.output)
        self.call(self.one, "next", "--only", "practice, topic", "--items", "3")
        self.assertIn("practice:ci", self.output)

    def test_commands_need_a_run(self):
        for args in (["save", "-m", "x"], ["time"], ["finish"], ["done", "a", "--result", "x"]):
            with self.subTest(args):
                self.assertEqual(self.call(self.one, *args), 2)

    def test_unreachable_github_is_explained(self):
        git(self.one, "remote", "set-url", "origin", "/nowhere")
        self.assertEqual(self.call(self.one, "start", "--task", "news", "--minutes", "30"), 5)
        self.assertIn("nowhere", self.output)

    def test_state_file_is_plain_json(self):
        name = self.start(self.one)
        self.assertEqual(json.loads((self.one / ".pearl-run").read_text())["run"], name)


if __name__ == "__main__":
    unittest.main()
