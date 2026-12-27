"""Shared helpers: small throwaway Git repositories that stand in for GitHub."""
import subprocess
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def git(root, *args):
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    if done.returncode:
        raise AssertionError(f"git {' '.join(args)}: {done.stderr}")
    return done.stdout.strip()


def _identity(root):
    git(root, "config", "user.name", "Test")
    git(root, "config", "user.email", "noreply@example.com")
    git(root, "config", "commit.gpgsign", "false")


def clone(remote, *options):
    path = Path(tempfile.mkdtemp(prefix="pearl-clone-"))
    git(path, "clone", "-q", *options, f"file://{remote}", ".")
    _identity(path)
    return path


def make_repo():
    remote = Path(tempfile.mkdtemp(prefix="pearl-remote-"))
    git(remote, "init", "-q", "--bare", "-b", "main")
    work = Path(tempfile.mkdtemp(prefix="pearl-work-"))
    git(work, "init", "-q", "-b", "main")
    _identity(work)
    git(work, "remote", "add", "origin", str(remote))
    (work / "config.md").write_text((REPO / "config.md").read_text("utf-8"), "utf-8")
    (work / ".gitignore").write_text((REPO / ".gitignore").read_text("utf-8"), "utf-8")
    commit(work, "README.md", "start\n")
    git(work, "push", "-q", "-u", "origin", "main")
    return remote, work


def commit(root, path, text, message="change"):
    target = Path(root) / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, "utf-8")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", message)
    return git(root, "rev-parse", "HEAD")
