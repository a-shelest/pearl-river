"""Save work to main. Nothing reaches main unless this run holds the lock at that moment."""
import time
from pathlib import Path

from scripts.pearl.lock import LOCK, WAITS, NotPassed, fetch, holder, publish, write_lock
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
            publish(root, sleep)
            return run_git(root, "rev-parse", "HEAD").strip()
        except NotPassed as error:
            raise Rescued(str(error), _rescue(root, run_id)) from None
        except RuntimeError:
            if attempt < len(WAITS):
                sleep(WAITS[attempt])
    raise Rescued("GitHub refused every push.", _rescue(root, run_id))


def rescue_branches(root):
    """Branches with saved work, and the commit each one points to."""
    listed = run_git(root, "ls-remote", "--heads", "origin", f"refs/heads/{RESCUE}*")
    return {name.removeprefix("refs/heads/"): commit for commit, name in map(str.split, listed.splitlines())}


def bring_in(root, branch):
    """Add a rescued run's work as one local commit. Returns False, with nothing changed, if a person must look."""
    before = run_git(root, "rev-parse", "HEAD").strip()
    try:
        _merge(root, branch)
        if check_outgoing(root):
            raise RuntimeError("the work is not safe to publish")
        return True
    except RuntimeError:
        run_git(root, "reset", "-q", "--hard", before)
        return False


def _merge(root, branch):
    run_id = branch.removeprefix(RESCUE)
    if run_git(root, "rev-parse", "--is-shallow-repository").strip() == "true":
        run_git(root, "fetch", "-q", "--unshallow", "origin", "+refs/heads/main:refs/remotes/origin/main")
    run_git(root, "fetch", "-q", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}")
    run_git(root, "merge-base", "HEAD", f"origin/{branch}")  # fails when the histories are unrelated
    try:
        run_git(root, "merge", "--squash", "-q", f"origin/{branch}")
    except RuntimeError:
        if not run_git(root, "ls-files", "--unmerged").strip():
            raise  # it did not even start, which is not the same as a conflict
    # Main decides on the lock, the queue and the built pages. The branch decides on its own run file.
    for name in filter(None, run_git(root, "diff", "--name-only", "-z", "HEAD").split("\0")):
        if name in (LOCK, "ledger/queue.md", "ledger/rescued.md", "ledger/audit-results.md", "coverage.md") or Path(name).name == "index.md":
            _take(root, "HEAD", name)
        elif name == f"ledger/runs/{run_id}.md":
            _take(root, f"origin/{branch}", name)
    if run_git(root, "ls-files", "--unmerged").strip():
        raise RuntimeError("the same lines changed on main")
    if run_git(root, "diff", "--cached", "--name-only"):
        run_git(root, "commit", "-q", "-m", f"Bring in work from {branch}")


def _take(root, version, name):
    """Use one version of a file, or remove it if that version does not have it."""
    if run_git(root, "ls-tree", "--name-only", version, "--", name).strip():
        run_git(root, "checkout", "-q", version, "--", name)
    else:
        run_git(root, "rm", "-q", "-f", "--", name)


def delete_branch(root, branch):
    """Tidy up. GitHub may refuse, so runs also remember which branches they brought in."""
    run_git(root, "push", "-q", "origin", "--delete", branch, check=False)
