"""The commands a research run uses. See AGENTS.md for the rules and tasks/ for each task."""
import argparse
import datetime
import json
import math
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from scripts.pearl.catalogue import KINDS, add_items, item_id, load_catalogue, note_path, update_item  # noqa: E402
from scripts.pearl.checks import build_indexes, final_checks  # noqa: E402
from scripts.pearl.files import load_config, read_page, write_text  # noqa: E402
from scripts.pearl.ledger import (FINAL, close_dead_runs, finish_run, log_item, new_run_id, note_gap,  # noqa: E402
                                  plan_more, put, replay_run, run_file, stamp, start_run, take)
from scripts.pearl.lock import LockBusy, acquire, fetch, holder  # noqa: E402
from scripts.pearl.safety import run_git  # noqa: E402
from scripts.pearl.sources import FetchFailed, arxiv_search, github_search  # noqa: E402
from scripts.pearl.sync import (RESCUE, LostLock, Rescued, Unsafe, bring_in, delete_branch, push_batch,  # noqa: E402
                                rescue_branches)

OK, NEW, USAGE, BUSY, SOURCE_FAILED, STOPPED, UNSAFE, CHECKS_FAILED = range(8)
STATE = ".pearl-run"


class NoRun(Exception):
    pass


def phase(total, used, closing=5):
    """`research` until the closing time, which is a tenth of the run or `closing` minutes if that is longer."""
    left = total - used
    return "over" if left <= 0 else "close" if left <= max(closing, total / 10) else "research"


class Runner:
    def __init__(self, root, clock, sleep):
        self.root, self.clock, self.sleep = Path(root), clock, sleep
        self.settings = load_config(root)

    # The current run

    @property
    def state(self):
        path = self.root / STATE
        if not path.exists():
            raise NoRun("No run is open here. Use `start` first.")
        return json.loads(path.read_text("utf-8"))

    def remember(self, **changes):
        write_text(self.root / STATE, json.dumps(changes, indent=1))

    def minutes_since(self, moment):
        return (self.clock() - datetime.datetime.fromisoformat(moment)).total_seconds() / 60

    def push(self, message, release=False):
        state = self.state
        push_batch(self.root, state["run"], f"{message}\n\nRun: {state['run']}", self.clock(), self.sleep, release)
        for branch in state["merged"]:
            delete_branch(self.root, branch)
        self.remember(**{**state, "merged": [], "saved": self.clock().isoformat()})

    def show_items(self, items):
        print("Items:" if items else "The queue has nothing more.")
        for item in items:
            print(f"- {item['id']} (reason {item['reason']}): {item['what']}")

    # Commands

    def start(self, args):
        if (self.root / STATE).exists():
            state = self.state
            fetch(self.root)
            if holder(self.root)[0] == state["run"]:
                print(f"Run {state['run']} is already open here.")
                self.show_items(self.open_items())
                return OK
            (self.root / STATE).unlink()
        now = self.clock()
        run_id = new_run_id(args.task, now)
        acquire(self.root, run_id, now, self.settings["busy_wait_minutes"], self.sleep)
        base = run_git(self.root, "rev-parse", "HEAD").strip()
        merged = self.bring_in_rescued_work()
        now = self.clock()
        for dead in close_dead_runs(self.root, run_id, now):
            print(f"Run {dead} was interrupted. Its open items are back in the queue.")
        items = take(self.root, args.items, args.only)
        start_run(self.root, run_id, args.task, args.minutes, [item["id"] for item in items], now)
        self.remember(run=run_id, minutes=args.minutes, started=now.isoformat(), saved=now.isoformat(), base=base,
                      merged=merged)
        self.push(f"Plan {run_id}")
        print(f"Run {run_id} has {args.minutes} minutes.")
        self.show_items(items)
        return OK

    def bring_in_rescued_work(self):
        merged = []
        for branch in rescue_branches(self.root):
            if bring_in(self.root, branch):
                merged.append(branch)
                print(f"Brought in the work from {branch}.")
            else:
                print(f"{branch} cannot be brought in automatically. It is in the queue.")
        for branch in merged:
            replay_run(self.root, branch.removeprefix(RESCUE))
        for branch in rescue_branches(self.root):
            if branch not in merged:
                put(self.root, {"id": f"rescue:{branch}", "reason": 1, "added": stamp(self.clock())[:10],
                                "what": f"Compare the branch {branch} with main and bring in what is still useful"})
        return merged

    def open_items(self):
        meta = read_page(run_file(self.root, self.state["run"]))[0]
        return [item for item in take(self.root, 10 ** 6)
                if item["id"] in meta["planned"] and item["id"] not in meta["done"]]

    def next(self, args):
        meta = read_page(run_file(self.root, self.state["run"]))[0]
        items = [item for item in take(self.root, 10 ** 6, args.only) if item["id"] not in meta["planned"]][:args.items]
        plan_more(self.root, self.state["run"], [item["id"] for item in items])
        self.show_items(items)
        return OK

    def known(self, args):
        item = item_id(args.url)
        found = load_catalogue(self.root).get(item)
        if not found:
            print(f"{item} is new.")
            return NEW
        print(f"{item} is known: {found['title']}\nTopics: {', '.join(found['topics']) or 'none'}. "
              f"Importance: {found['importance'] or 'not set'}. Status: {found['status']}.\n"
              f"Note: {note_path(item, found['kind']).as_posix()}")
        return OK

    def fetch(self, args):
        try:
            if args.source == "arxiv":
                items = arxiv_search(args.query, args.start, args.count)
            else:
                items = github_search(args.query, args.count)
        except FetchFailed as error:
            print(f"The source failed, so this does not mean there is nothing new. {error}")
            return SOURCE_FAILED
        new, known = add_items(self.root, items)
        print(f"{len(new)} new, {len(known)} already known.")
        for item in items:
            if item["id"] in new:
                print(f"\n- {item['id']} ({item['date']}): {item['title']}\n  {item['summary']}")
        return OK

    def add(self, args):
        item = item_id(args.url)
        kind = args.kind or KINDS[item.partition(":")[0]]
        new, _ = add_items(self.root, [{"id": item, "title": args.title, "date": args.date or "", "url": args.url,
                                        "topics": [], "importance": "", "status": "catalogued", "kind": kind}])
        print(f"{item} is {'added' if new else 'already known'}. Note: {note_path(item, kind).as_posix()}")
        return OK

    def tag(self, args):
        changes = {name: getattr(args, name) for name in ("topics", "importance", "status") if getattr(args, name)}
        if "topics" in changes:
            changes["topics"] = [topic.strip() for topic in args.topics.split(",") if topic.strip()]
        try:
            update_item(self.root, args.item, **changes)
        except KeyError:
            print(f"{args.item} is not in the catalogue. Use `add` first.")
            return USAGE
        return OK

    def done(self, args):
        state = self.state
        log_item(self.root, state["run"], args.item, args.result)
        if args.item.startswith(f"rescue:{RESCUE}"):
            self.remember(**{**state, "merged": [*state["merged"], args.item.removeprefix("rescue:")]})
        return self.time(args)

    def gap(self, args):
        note_gap(self.root, self.state["run"], args.reason, args.what, self.clock())
        return OK

    def save(self, args):
        self.push(args.message)
        print("Saved to main.")
        return self.time(args)

    def time(self, args):
        state = self.state
        used = self.minutes_since(state["started"])
        now = phase(state["minutes"], used, self.settings["closing_minutes"])
        print(f"{max(0, math.floor(state['minutes'] - used))} minutes left: {now}")
        if self.minutes_since(state["saved"]) >= self.settings["push_every_minutes"]:
            print("Save now. The last save was too long ago.")
        return OK

    def problems(self):
        build_indexes(self.root)
        run_git(self.root, "add", "-A")
        changed = run_git(self.root, "diff", "--cached", "--name-only", "-z", self.state["base"]).split("\0")
        return final_checks(self.root, [Path(name) for name in changed if name])

    def check(self, args):
        problems = self.problems()
        print("\n".join(problems) or "All checks passed.")
        return CHECKS_FAILED if problems else OK

    def finish(self, args):
        run_id, now = self.state["run"], self.clock()
        problems = self.problems()
        pages = {}
        for problem in problems:
            page, _, what = problem.partition(": ")
            pages.setdefault(page, []).append(what)
        for page, found in pages.items():
            put(self.root, {"id": f"fix:{page}", "reason": 1, "added": stamp(now)[:10],
                            "what": f"Fix {page}: {'; '.join(found)}"})
        if read_page(run_file(self.root, run_id))[0]["status"] not in FINAL:
            finish_run(self.root, run_id, args.status, [f"Fix {page}" for page in pages], now)
        build_indexes(self.root)
        self.push(f"Finish {run_id}", release=True)
        (self.root / STATE).unlink()
        print(f"Run {run_id} is {args.status} and saved to main.")
        if problems:
            print("These problems are first in the queue:\n" + "\n".join(problems))
        return CHECKS_FAILED if problems else OK


def read_arguments(argv):
    parser = argparse.ArgumentParser(prog="scripts/run.py", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name, about):
        return commands.add_parser(name, help=about, description=about)

    start = command("start", "Take the lock, bring in unfinished work and plan the run. Exit code 3: another run is busy.")
    start.add_argument("--task", required=True)
    start.add_argument("--minutes", type=int, required=True)
    start.add_argument("--items", type=int, default=5)
    more = command("next", "Take more items from the queue.")
    more.add_argument("--items", type=int, default=1)
    for taking in (start, more):
        taking.add_argument("--only", type=lambda text: [kind.strip() for kind in text.split(",")],
                            help="only these kinds of items, such as topic,question. Reason 1 always comes through")
    command("known", "Is this address in the catalogue? Exit code 0: known. 1: new.").add_argument("url")
    fetch = command("fetch", "Search a source and catalogue what is new. Exit code 4: the source failed.")
    fetch.add_argument("source", choices=["arxiv", "github"])
    fetch.add_argument("query")
    fetch.add_argument("--count", type=int, default=20)
    fetch.add_argument("--start", type=int, default=0)
    add = command("add", "Catalogue one page, paper or project.")
    add.add_argument("url")
    add.add_argument("--title", required=True)
    add.add_argument("--date", type=lambda text: datetime.date.fromisoformat(text).isoformat())
    add.add_argument("--kind", choices=["papers", "repos", "articles", "courses"])
    tag = command("tag", "Set the topics, importance or status of a catalogued item.")
    tag.add_argument("item")
    tag.add_argument("--topics")
    tag.add_argument("--importance", choices=["high", "medium", "low"])
    tag.add_argument("--status", choices=["catalogued", "noted", "read", "skipped"])
    done = command("done", "Record that an item is finished.")
    done.add_argument("item")
    done.add_argument("--result", required=True)
    gap = command("gap", "Put something that is missing into the queue. Reasons 1 to 5 are explained in ledger/queue.md.")
    gap.add_argument("--reason", type=int, choices=range(1, 6), required=True)
    gap.add_argument("--what", required=True)
    command("save", "Save to main. Exit code 5: stop, the lock is lost. 6: unsafe, fix and save again."
            ).add_argument("-m", "--message", required=True)
    command("time", "Minutes left, and whether to research or close.")
    command("check", "Build the index pages and run the final checks. Exit code 7: something needs fixing.")
    command("finish", "Check, record what comes next, free the lock and save. Exit code 7: problems were queued."
            ).add_argument("--status", choices=["finished", "stopped"], default="finished")
    return parser.parse_args(argv)


def main(argv=None, root=REPO, clock=lambda: datetime.datetime.now(datetime.timezone.utc), sleep=time.sleep):
    args = read_arguments(argv)
    try:
        return getattr(Runner(root, clock, sleep), args.command)(args)
    except NoRun as error:
        print(error)
        return USAGE
    except LockBusy as error:
        print(f"Another run is busy, so this one stops without writing. {error}")
        return BUSY
    except (LostLock, Rescued) as error:
        print(f"Stop now and do not write anything else. {error}")
        return STOPPED
    except Unsafe as error:
        print(f"Nothing was pushed. Fix these and save again:\n{error}")
        return UNSAFE
    except RuntimeError as error:  # GitHub cannot be reached, or this folder has unsaved work
        print(f"Stop now. {error}")
        return STOPPED


if __name__ == "__main__":
    sys.exit(main())
