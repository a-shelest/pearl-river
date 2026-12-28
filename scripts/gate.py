"""The gate for main: may this commit go in without the owner? GitHub runs it from main, never from the commit."""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from scripts.pearl.safety import check_outgoing  # noqa: E402


def main():
    problems = check_outgoing(Path.cwd(), head=sys.argv[1])
    print("\n".join(problems) or "Only knowledge pages, and nothing private in them.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
