"""One run writes at a time. The lock is a file on main, and Git decides who was first."""
import datetime
import time
from pathlib import Path

from scripts.pearl.files import load_config, parse_page, write_page
from scripts.pearl.ledger import stamp
from scripts.pearl.safety import run_git

LOCK = "ledger/lock.md"
WAITS = (2, 4, 8, 16)
_BODY = """# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
"""


class LockBusy(Exception):
    pass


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
            run_git(root, "push", "-q", "origin", "HEAD:refs/heads/main")
            return
        except RuntimeError:
            run_git(root, "reset", "-q", "--hard", "origin/main")
            if failures == len(WAITS):
                raise
            sleep(WAITS[failures])
            failures += 1
