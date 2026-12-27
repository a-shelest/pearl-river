"""Save work to main. Nothing reaches main unless this run holds the lock at that moment."""
import time

from scripts.pearl.lock import LOCK, WAITS, fetch, holder, write_lock
from scripts.pearl.safety import check_outgoing, run_git

RESCUE = "claude/rescue-"


class Unsafe(Exception):
    """The checks found a problem, so nothing was pushed."""


class _Stopped(Exception):
    def __init__(self, reason, branch):
        saved = f"The work is on the branch {branch}." if branch else "The work could not be saved to GitHub."
        super().__init__(f"{reason} {saved}")
        self.branch = branch


class LostLock(_Stopped):
    """Another run took over."""


class Rescued(_Stopped):
    """The work could not go to main."""


def _check(root):
    problems = check_outgoing(root)
    if problems:
        # Take the commits apart but keep the files, so that a fixed file leaves no trace in the history.
        run_git(root, "reset", "-q", run_git(root, "merge-base", "HEAD", "origin/main").strip())
        raise Unsafe("\n".join(problems))


def _rescue(root, run_id):
    _check(root)
    branch = f"{RESCUE}{run_id}"
    try:
        run_git(root, "push", "-q", "origin", f"HEAD:refs/heads/{branch}")
    except RuntimeError:
        return None
    return branch


def push_batch(root, run_id, message, now, sleep=time.sleep, release=False, before_push=None):
    """Commit everything and push it to main. The same commit renews the lock, or frees it."""
    write_lock(root, None if release else run_id, now)
    run_git(root, "add", "-A")
    if run_git(root, "status", "--porcelain"):
        run_git(root, "commit", "-q", "-m", message)
    for attempt in range(len(WAITS) + 1):
        try:
            fetch(root)
            owner = holder(root)[0]
            if owner != run_id:
                raise LostLock(f"The lock now belongs to {owner or 'nobody'}.", _rescue(root, run_id))
            try:
                run_git(root, "rebase", "-q", "origin/main")
            except RuntimeError:
                run_git(root, "rebase", "--abort", check=False)
                raise Rescued("Someone changed the same lines on main.", _rescue(root, run_id)) from None
            _check(root)
            if before_push:
                before_push(attempt)
            run_git(root, "push", "-q", "origin", "HEAD:refs/heads/main")
            return run_git(root, "rev-parse", "HEAD").strip()
        except RuntimeError:
            if attempt < len(WAITS):
                sleep(WAITS[attempt])
    raise Rescued("GitHub refused every push.", _rescue(root, run_id))


def rescue_branches(root):
    listed = run_git(root, "ls-remote", "--heads", "origin", f"refs/heads/{RESCUE}*")
    return [line.split("refs/heads/", 1)[1] for line in listed.splitlines()]


def bring_in(root, branch):
    """Add a rescued run's work as one local commit. Returns False, with nothing changed, if a person must look."""
    run_id = branch.removeprefix(RESCUE)
    run_git(root, "fetch", "-q", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}")
    before = run_git(root, "rev-parse", "HEAD").strip()
    run_git(root, "merge", "--squash", "-q", f"origin/{branch}", check=False)
    # Main decides on the lock, the queue and the built pages. The branch decides on its own run file.
    names = run_git(root, "diff", "--name-only", "-z", "HEAD").split("\0")
    for name in filter(None, names):
        if name in (LOCK, "ledger/queue.md", "coverage.md") or name.endswith("index.md"):
            _take(root, "HEAD", name)
        elif name == f"ledger/runs/{run_id}.md":
            _take(root, f"origin/{branch}", name)
    clash = run_git(root, "ls-files", "--unmerged").strip()
    if not clash and run_git(root, "diff", "--cached", "--name-only"):
        run_git(root, "commit", "-q", "-m", f"Bring in work from {branch}")
    if clash or check_outgoing(root):
        run_git(root, "reset", "-q", "--hard", before)
        return False
    return True


def _take(root, version, name):
    """Use one version of a file, or remove it if that version does not have it."""
    if run_git(root, "ls-tree", "--name-only", version, "--", name).strip():
        run_git(root, "checkout", "-q", version, "--", name)
    else:
        run_git(root, "rm", "-q", "-f", "--", name)


def delete_branch(root, branch):
    """Tidy up. If GitHub refuses, the next run finds nothing new on the branch and tries again."""
    run_git(root, "push", "-q", "origin", "--delete", branch, check=False)
