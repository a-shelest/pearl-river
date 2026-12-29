import contextlib
import datetime
import io
import unittest

from scripts.pearl.files import read_page
from scripts.pearl.lock import LockBusy, acquire, holder
from scripts.pearl.sync import LostLock, Rescued, Unsafe, push_batch
from tests.helpers import clone, commit, git, make_repo

NOW = datetime.datetime(2026, 12, 27, 20, 0, tzinfo=datetime.timezone.utc)
FAKE_KEY = "AKIA" + "ABCDEFGHIJKLMNOP"


def later(minutes):
    return NOW + datetime.timedelta(minutes=minutes)


def nosleep(seconds):
    pass


class TwoRuns(unittest.TestCase):
    def setUp(self):
        self.remote, self.owner = make_repo()
        commit(self.owner, "topics/rag.md", "first line\nsecond line\n")
        git(self.owner, "push", "-q")
        self.a, self.b = clone(self.remote), clone(self.remote)

    def main(self):
        return git(self.remote, "rev-parse", "main")

    def on_main(self, path):
        return git(self.remote, "show", f"main:{path}")

    def branches(self):
        return git(self.remote, "branch", "--format=%(refname:short)").split()

    def write(self, root, path, text):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, "utf-8")

    def break_pushes(self):
        hook = self.remote / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\ncat > /dev/null\nexit 1\n")
        hook.chmod(0o755)
        return hook


class LockAndSync(TwoRuns):
    def test_only_one_of_two_gets_the_lock(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        with self.assertRaises(LockBusy):
            acquire(self.b, "run-b", NOW, 0, nosleep)
        self.assertEqual(holder(self.b), ("run-a", later(30)))

    def test_simultaneous_takers(self):
        def a_is_faster(event):
            acquire(self.a, "run-a", NOW, 0, nosleep)

        with self.assertRaises(LockBusy):
            acquire(self.b, "run-b", NOW, 0, nosleep, before_push=a_is_faster)
        self.assertEqual(holder(self.a)[0], "run-a")
        self.assertEqual(git(self.b, "status", "--porcelain"), "")

    def test_busy_run_waits_for_the_lock(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        waited = []

        def sleep(seconds):
            waited.append(seconds)
            if len(waited) == 3:
                push_batch(self.a, "run-a", "done", NOW, nosleep, release=True)

        acquire(self.b, "run-b", NOW, 10, sleep)
        self.assertEqual(waited, [60, 60, 60])
        self.assertEqual(holder(self.b), ("run-b", later(33)))

    def test_expired_lock_can_be_taken(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        with self.assertRaises(LockBusy):
            acquire(self.b, "run-b", later(29), 0, nosleep)
        acquire(self.b, "run-b", later(31), 0, nosleep)
        self.assertEqual(holder(self.b)[0], "run-b")

    def test_local_work_is_never_thrown_away(self):
        self.write(self.a, "topics/new.md", "not saved\n")
        with self.assertRaisesRegex(RuntimeError, "not saved"):
            acquire(self.a, "run-a", NOW, 0, nosleep)
        commit(self.a, "topics/new.md", "saved, not pushed\n")
        with self.assertRaisesRegex(RuntimeError, "not saved"):
            acquire(self.a, "run-a", NOW, 0, nosleep)

    def test_push_saves_work_and_renews_the_lock(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        self.write(self.a, "topics/mcp.md", "x\n")
        pushed = push_batch(self.a, "run-a", "Add MCP", later(9), nosleep)
        self.assertEqual(pushed, self.main())
        self.assertEqual(self.on_main("topics/mcp.md"), "x")
        self.assertEqual(holder(self.a), ("run-a", later(39)))

    def test_last_push_frees_the_lock(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        push_batch(self.a, "run-a", "done", later(9), nosleep, release=True)
        self.assertEqual(holder(self.b), (None, None))
        acquire(self.b, "run-b", later(10), 0, nosleep)

    def test_woken_run_cannot_write_to_main(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        self.write(self.a, "topics/rag.md", "late work\n")
        acquire(self.b, "run-b", later(31), 0, nosleep)
        before = self.main()
        with self.assertRaises(LostLock) as lost:
            push_batch(self.a, "run-a", "late", later(40), nosleep)
        self.assertEqual(self.main(), before)
        self.assertEqual(lost.exception.branch, "claude/rescue-run-a")
        self.assertEqual(git(self.remote, "show", "claude/rescue-run-a:topics/rag.md"), "late work")

    def test_lock_lost_between_retries(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        self.write(self.a, "topics/rag.md", "late work\n")
        hook, waits = self.break_pushes(), []

        def sleep(seconds):
            waits.append(seconds)
            hook.unlink()
            acquire(self.b, "run-b", later(31), 0, nosleep)

        with self.assertRaises(LostLock):
            push_batch(self.a, "run-a", "late", later(29), sleep)
        self.assertEqual(waits, [2])
        self.assertEqual(holder(self.b)[0], "run-b")
        self.assertIn("first line", self.on_main("topics/rag.md"))

    def test_lock_lost_just_before_the_push(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        self.write(self.a, "topics/rag.md", "late work\n")

        def b_takes_over(attempt):
            if attempt == 0:
                acquire(self.b, "run-b", later(31), 0, nosleep)

        with self.assertRaises(LostLock):
            push_batch(self.a, "run-a", "late", later(29), nosleep, before_push=b_takes_over)
        self.assertIn("first line", self.on_main("topics/rag.md"))

    def test_push_that_keeps_failing(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        self.write(self.a, "topics/rag.md", "work\n")
        self.break_pushes()
        waits = []
        with self.assertRaises(Rescued) as rescued:
            push_batch(self.a, "run-a", "x", later(5), waits.append)
        self.assertEqual(waits, [2, 4, 8, 16])
        self.assertIsNone(rescued.exception.branch)
        self.assertIn("could not be saved", str(rescued.exception))

    def test_keeps_the_owners_changes(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        git(self.owner, "pull", "-q")
        commit(self.owner, "topics/owner.md", "from the owner\n")
        git(self.owner, "push", "-q")
        self.write(self.a, "topics/run.md", "from the run\n")
        push_batch(self.a, "run-a", "work", later(5), nosleep)
        self.assertEqual(self.on_main("topics/owner.md"), "from the owner")
        self.assertEqual(self.on_main("topics/run.md"), "from the run")

    def test_same_line_conflict_is_rescued(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        git(self.owner, "pull", "-q")
        commit(self.owner, "topics/rag.md", "The owner's line\nsecond line\n")
        git(self.owner, "push", "-q")
        self.write(self.a, "topics/rag.md", "the run's line\nsecond line\n")
        with self.assertRaises(Rescued) as rescued:
            push_batch(self.a, "run-a", "work", later(5), nosleep)
        self.assertEqual(self.on_main("topics/rag.md"), "The owner's line\nsecond line")
        self.assertIn("the run's line", git(self.remote, "show", f"{rescued.exception.branch}:topics/rag.md"))
        self.assertEqual(git(self.a, "status", "--porcelain"), "")

    def test_secret_is_never_pushed_and_can_be_fixed(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        before = self.main()
        self.write(self.a, "topics/rag.md", f"key {FAKE_KEY}\n")
        with self.assertRaises(Unsafe) as unsafe:
            push_batch(self.a, "run-a", "work", later(5), nosleep)
        self.assertNotIn(FAKE_KEY, str(unsafe.exception))
        self.assertEqual((self.main(), self.branches()), (before, ["main"]))
        self.write(self.a, "topics/rag.md", "clean\n")
        push_batch(self.a, "run-a", "work", later(6), nosleep)
        self.assertEqual(self.on_main("topics/rag.md"), "clean")
        self.assertEqual(git(self.remote, "log", "--all", "--format=%h", f"-S{FAKE_KEY}"), "")

    def test_secret_is_not_pushed_to_a_rescue_branch(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        self.write(self.a, "topics/rag.md", f"key {FAKE_KEY}\n")
        acquire(self.b, "run-b", later(31), 0, nosleep)
        with self.assertRaises(Unsafe):
            push_batch(self.a, "run-a", "late", later(40), nosleep)
        self.assertEqual(self.branches(), ["main"])

    def test_folder_that_is_behind_main_can_start(self):
        single = clone(self.remote, "--depth", "1")
        git(self.a, "checkout", "-q", "main")
        commit(self.a, "topics/new.md", "x\n")
        git(self.a, "push", "-q", str(self.remote), "main")  # this folder does not learn that main moved
        git(self.a, "update-ref", "refs/remotes/origin/main", "main~1")
        acquire(self.a, "run-a", NOW, 0, nosleep)
        push_batch(self.a, "run-a", "done", NOW, nosleep, release=True)
        acquire(single, "run-b", NOW, 0, nosleep)

    def test_waiting_is_visible(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(LockBusy):
            acquire(self.b, "run-b", NOW, 2, nosleep)
        self.assertEqual(out.getvalue().count("Waiting for run-a"), 2)

    def test_lock_file_can_be_read_by_people(self):
        acquire(self.a, "run-a", NOW, 0, nosleep)
        meta, body = read_page(self.a / "ledger/lock.md")
        self.assertEqual(meta["run"], "run-a")
        self.assertIn("one run", body)


class RuleOnMain(TwoRuns):
    """GitHub accepts a commit on main only after the gate has passed it."""

    def setUp(self):
        super().setUp()
        self.passed = self.remote / "passed"
        self.passed.write_text("")
        hook = self.remote / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nwhile read old new ref; do\n"
                        "  if [ $ref = refs/heads/main ] && ! grep -q $new passed; then\n"
                        "    echo 'error: GH013: Repository rule violations found for refs/heads/main.' >&2; exit 1\n"
                        "  fi\ndone\n")
        hook.chmod(0o755)

    def gate(self, seconds):
        """Stands in for the check on GitHub, which looks at every branch with work to save."""
        for branch in self.branches():
            if branch.startswith("claude/save-"):
                with self.passed.open("a") as file:
                    file.write(git(self.remote, "rev-parse", branch) + "\n")

    def test_saves_after_the_gate_has_passed_the_commit(self):
        acquire(self.a, "run-a", NOW, 0, self.gate)
        self.write(self.a, "topics/mcp.md", "x\n")
        pushed = push_batch(self.a, "run-a", "Add MCP", later(9), self.gate)
        self.assertEqual(pushed, self.main())
        self.assertEqual(self.on_main("topics/mcp.md"), "x")
        self.assertEqual(self.branches(), ["claude/save-1", "main"])

    def test_many_saves_and_runs_share_one_branch(self):
        """A cloud run may not delete branches on GitHub, so every save would leave one behind."""
        for run, root in (("run-a", self.a), ("run-b", self.b)):
            acquire(root, run, NOW, 0, self.gate)
            for page in ("one", "two"):
                self.write(root, f"topics/{run}-{page}.md", "x\n")
                push_batch(root, run, page, later(9), self.gate, release=page == "two")
        self.assertEqual(self.on_main("topics/run-b-two.md"), "x")
        self.assertEqual(self.branches(), ["claude/save-1", "main"])

    def test_a_shallow_folder_finds_the_shared_branch_too(self):
        acquire(self.a, "run-a", NOW, 0, self.gate)
        push_batch(self.a, "run-a", "done", later(1), self.gate, release=True)
        for page in ("one", "two"):
            moved = commit(self.owner_now(), f"tasks/{page}.md", "x\n")
            self.passed.write_text(self.passed.read_text() + moved + "\n")
            git(self.owner, "push", "-q")
        shallow = clone(self.remote, "--depth", "1")
        acquire(shallow, "run-b", later(2), 0, self.gate)
        self.assertEqual(self.branches(), ["claude/save-1", "main"])

    def owner_now(self):
        git(self.owner, "pull", "-q")
        return self.owner

    def test_main_moves_while_the_gate_looks(self):
        acquire(self.a, "run-a", NOW, 0, self.gate)
        self.write(self.a, "topics/mcp.md", "x\n")
        moved = []

        def sleep(seconds):
            if not moved:
                git(self.owner, "pull", "-q")
                moved.append(commit(self.owner, "AGENTS.md", "new rule\n"))
                self.passed.write_text(self.passed.read_text() + moved[0] + "\n")
                git(self.owner, "push", "-q")
            self.gate(seconds)

        push_batch(self.a, "run-a", "Add MCP", later(9), sleep)
        self.assertEqual(self.on_main("topics/mcp.md"), "x")
        self.assertEqual(self.on_main("AGENTS.md"), "new rule")
        # The first branch holds a commit that never reached main. Nothing is forced, so the second one takes over.
        self.write(self.a, "topics/more.md", "x\n")
        push_batch(self.a, "run-a", "Add more", later(10), self.gate)
        self.assertEqual(self.branches(), ["claude/save-1", "claude/save-2", "main"])

    def test_work_is_kept_when_the_gate_never_passes_it(self):
        acquire(self.a, "run-a", NOW, 0, self.gate)
        self.write(self.a, "topics/mcp.md", "x\n")
        before, waits = self.main(), []
        with self.assertRaisesRegex(Rescued, "did not pass"):
            push_batch(self.a, "run-a", "Add MCP", later(9), waits.append)
        self.assertEqual(self.main(), before)
        self.assertEqual(sorted(self.branches()), ["claude/rescue-run-a", "claude/save-1", "main"])
        self.assertLess(sum(waits), 8 * 60)

    def test_start_leaves_a_clean_folder_when_the_gate_never_passes_it(self):
        before = self.main()
        with self.assertRaises(RuntimeError):
            acquire(self.a, "run-a", NOW, 0, nosleep)
        self.assertEqual(self.main(), before)
        self.assertEqual(git(self.a, "rev-parse", "HEAD"), before)


if __name__ == "__main__":
    unittest.main()
