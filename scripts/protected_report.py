"""Report commits on main that changed a protected file without a merged pull request."""
import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from scripts.pearl.files import load_config  # noqa: E402
from scripts.pearl.safety import changed_files, is_protected  # noqa: E402


def report(changed, merged_pr):
    if merged_pr:
        return []
    protected = load_config(REPO)["protected"]
    return [f"{path} changed without a pull request" for path in changed if is_protected(path, protected)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--merged", default="", help="commits that belong to a merged pull request, separated by spaces")
    parser.add_argument("commits", nargs="+")
    args = parser.parse_args()
    merged = args.merged.split()
    found = [f"{commit[:7]}: {line}" for commit in args.commits
             for line in report(changed_files(Path.cwd(), commit), commit in merged)]
    print("\n".join(found) or "No protected file was changed outside a pull request.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
