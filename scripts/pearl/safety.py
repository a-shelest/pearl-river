"""Checks before every push. They read every outgoing commit, not only the final files."""
import re
import subprocess
from pathlib import Path

from scripts.pearl.files import name_problem, parse_page

ATTACHMENTS = "sources/attachments/"
AUDITS = "ledger/audits.md"  # what an audit found stays as it was written, also when the note is corrected later
OPEN_LICENCES = ("cc0", "cc by", "cc-by", "public domain", "mit", "apache", "bsd")
SECRETS = {
    "an AWS key": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "a GitHub token": r"\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}",
    "an AI service key": r"\bsk-(?:ant|proj|svcacct|admin)-[A-Za-z0-9_-]{20,}|\bsk-[A-Za-z0-9]{40,}",
    "a Google key": r"\bAIza[0-9A-Za-z_-]{35}",
    "a Slack token": r"\bxox[abeoprs]-[0-9A-Za-z-]{20,}",
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "a bearer token": r"(?i)\bbearer\s+(?=[a-z._~+/-]*\d)[a-z0-9._~+/-]{24,}",
}
_SECRETS = {name: re.compile(pattern) for name, pattern in SECRETS.items()}
_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}")
_FINE_EMAIL = re.compile(r"(?i)(?:noreply|no-reply|git)@.*|.*@(?:example\.(?:com|org|net)|users\.noreply\.github\.com)")


def run_git(root, *args, check=True):
    done = subprocess.run(["git", *args], cwd=root, capture_output=True)
    if check and done.returncode:
        raise RuntimeError(f"git {args[0]}: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8", "replace")


def matches(path, rules):
    return any(path == rule or (rule.endswith("/") and path.startswith(rule)) for rule in rules)


def _place_problem(path, writable):
    """Runs publish knowledge pages, and shared files as attachments. Everything else stays out."""
    if not matches(path, writable):
        return "runs do not write here. Keep downloads and drafts outside the repository"
    if not path.endswith(".md") and not path.startswith(ATTACHMENTS):
        return f"only .md pages belong here. Link to the file, or use {ATTACHMENTS} if its licence allows sharing"
    return name_problem(path)


def _findings(text):
    found = [name for name, pattern in _SECRETS.items() if pattern.search(text)]
    if any(not _FINE_EMAIL.fullmatch(address) for address in _EMAIL.findall(text)):
        found.append("an email address")
    return found


def changed_files(root, commit, *options):
    fields = run_git(root, "diff-tree", "-r", "-m", "--root", "--no-renames", "--no-commit-id", "--name-only", "-z",
                     *options, commit)
    return sorted({name for name in fields.split("\0") if name})


def _added(root, commit, path=None):
    """The added lines of a commit, for all files or for one."""
    only = ["--", f":(literal){path}"] if path else []
    patch = run_git(root, "show", "-m", "--format=", "--no-renames", "--no-ext-diff", "--no-textconv", "--text",
                    "--unified=0", commit, *only)
    added, inside = [], False
    for line in patch.split("\n"):  # not splitlines(), which also breaks at odd characters
        if line.startswith(("diff --", "@@")):
            inside = line.startswith("@@")
        elif inside and line.startswith("+"):
            added.append(line[1:])
    return "\n".join(added)


def _licence_problem(root, path, head):
    meta, _ = parse_page(run_git(root, "show", f"{head}:{path}.md", check=False))
    if not str(meta.get("licence", "")).lower().startswith(OPEN_LICENCES) or not meta.get("source"):
        return f"{path}: needs {path}.md with its source and a licence that allows sharing"
    return None


def _history_problem(root, commit):
    """The record of audits only grows. Every commit is checked, so putting a line back later does not hide a change."""
    before = run_git(root, "show", f"{commit}^:{AUDITS}", check=False)
    if before and not run_git(root, "show", f"{commit}:{AUDITS}", check=False).startswith(before):
        return f"{AUDITS} (commit {commit[:7]}): changes an earlier audit. Only add lines at the end"
    return None


def check_outgoing(root, base="origin/main", head="HEAD"):
    root = Path(root)
    settings = parse_page(run_git(root, "show", f"{base}:config.md"))[0]
    problems, attachments = [], set()
    for commit in run_git(root, "rev-list", "--reverse", f"{base}..{head}").split():
        where = f"commit {commit[:7]}"
        details = run_git(root, "show", "-s", "--format=%an <%ae>%n%cn <%ce>%n%B", commit)
        problems += [f"{where} message or author: contains {what}" for what in _findings(details)]
        written = changed_files(root, commit, "--diff-filter=d")
        suspicious = bool(_findings(_added(root, commit)))
        for path in changed_files(root, commit):
            shown = "a file name" if _findings(path) else path
            if _findings(path):
                problems.append(f"{where}: a file name contains {_findings(path)[0]}")
            if matches(path, settings["protected"]):
                problems.append(f"{path} ({where}): protected, change it through a pull request")
            elif path in written and _place_problem(path, settings["writable"]):
                problems.append(f"{shown} ({where}): {_place_problem(path, settings['writable'])}")
            if suspicious:
                found = _findings(_added(root, commit, path))
                problems += [f"{shown} ({where}): contains {what}" for what in found]
            if path == AUDITS:
                problems.append(_history_problem(root, commit))
            if path.startswith(ATTACHMENTS):
                attachments.add(path.removesuffix(".md"))
    for path in sorted(attachments):
        exists = run_git(root, "ls-tree", "--name-only", head, "--", path).strip()
        if exists and path != f"{ATTACHMENTS}index":
            problems.append(_licence_problem(root, path, head))
    return [problem for problem in problems if problem]
