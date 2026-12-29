"""One run writes at a time. The lock is a file on main, and Git decides who was first."""
import datetime
import itertools
import time
from pathlib import Path

from scripts.pearl.files import load_config, parse_page, write_page
from scripts.pearl.ledger import stamp
from scripts.pearl.safety import run_git

LOCK = "ledger/lock.md"
WAITS = (2, 4, 8, 16)
GATE_WAITS = (15,) * 24  # six minutes, although the gate normally needs less than one
SAVE = "claude/save-"
_BODY = """# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
"""


class LockBusy(Exception):
    pass


class NotPassed(RuntimeError):
    """The check on GitHub did not pass this commit, or did not answer."""


def _push_main(root):
    """Returns False if GitHub wants to see the gate pass this commit first."""
    try:
        run_git(root, "push", "-q", "origin", "HEAD:refs/heads/main")
        return True
    except RuntimeError as error:
        if "GH013" in str(error) or "GH006" in str(error):
            return False
        raise


def _show_to_gate(root):
    """Push HEAD to a branch that the gate looks at.

    A cloud run may not delete branches, so saves use the same one again. Once a branch holds a commit that never
    reached main, only force could reuse it. Then the next number takes over.
    """
    if run_git(root, "rev-parse", "--is-shallow-repository").strip() == "true":  # too little history to compare
        run_git(root, "fetch", "-q", "--unshallow", "origin", "+refs/heads/main:refs/remotes/origin/main")
    listed = run_git(root, "ls-remote", "--heads", "origin", f"refs/heads/{SAVE}*")
    tips = {name.removeprefix("refs/heads/"): commit for commit, name in map(str.split, listed.splitlines())}
    known = set(run_git(root, "rev-list", "HEAD").split())
    branch = next(name for name in (f"{SAVE}{number}" for number in itertools.count(1))
                  if name not in tips or tips[name] in known)
    run_git(root, "push", "-q", "origin", f"HEAD:refs/heads/{branch}")


def publish(root, sleep=time.sleep):
    """Push HEAD to main. If main has the rule that asks for the gate, show the commit to the gate first."""
    if _push_main(root):
        return
    _show_to_gate(root)
    for wait in GATE_WAITS:
        sleep(wait)
        if _push_main(root):
            return
    raise NotPassed("The check on GitHub did not pass this work.")


def fetch(root):
    run_git(root, "fetch", "-q", "origin", "+refs/heads/main:refs/remotes/origin/main")


def holder(root, ref="origin/main"):
    """The run that holds the lock and the end of its turn, or (None, None)."""
    meta, _ = parse_page(run_git(root, "show", f"{ref}:{LOCK}", check=False))
    run, until = meta.get("run", "none"), meta.get("until", "none")
    if run == "none":
        return None, None
    try:
        return run, datetime.datetime.strptime(until, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except ValueError:  # edited by hand: treat the turn as over
        return run, datetime.datetime.min.replace(tzinfo=datetime.timezone.utc)


def write_lock(root, run_id, now):
    """Name the run for another turn, or free the lock when run_id is None."""
    turn = datetime.timedelta(minutes=load_config(root)["writer_lock_minutes"])
    meta = {"run": run_id, "until": stamp(now + turn)} if run_id else {"run": "none", "until": "none"}
    write_page(Path(root) / LOCK, meta, _BODY)


def _require_saved(root):
    unsaved = run_git(root, "status", "--porcelain") or run_git(root, "rev-list", "HEAD", "--not", "--remotes")
    if unsaved.strip():
        raise RuntimeError("This folder holds work that is not saved to GitHub. Save it before you start a run.")


def acquire(root, run_id, now, wait_minutes, sleep=time.sleep, before_push=None):
    """Move this folder to the newest main and take the lock, or raise LockBusy."""
    fetch(root)
    _require_saved(root)
    failures = 0
    end = now + datetime.timedelta(minutes=wait_minutes)
    while True:
        fetch(root)
        run_git(root, "checkout", "-q", "-B", "main", "origin/main")
        run, until = holder(root)
        if run not in (None, run_id) and now < until:
            if now >= end:
                raise LockBusy(f"{run} is writing until {stamp(until)}")
            print(f"Waiting for {run}, which is writing.", flush=True)
            sleep(60)
            now += datetime.timedelta(minutes=1)
            continue
        write_lock(root, run_id, now)
        run_git(root, "add", "--", LOCK)
        run_git(root, "commit", "-q", "--allow-empty", "-m", f"Start {run_id}")
        if before_push:
            before_push(failures)
        try:
            publish(root, sleep)
            return
        except RuntimeError as error:
            run_git(root, "reset", "-q", "--hard", "origin/main")
            if failures == len(WAITS) or isinstance(error, NotPassed):
                raise
            sleep(WAITS[failures])
            failures += 1
