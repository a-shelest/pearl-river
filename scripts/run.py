"""The commands a research run uses. See AGENTS.md for the rules and tasks/ for each task."""
import argparse
import datetime
import json
import math
import random
import re
import sys
import time
import traceback
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from scripts.pearl.catalogue import (KINDS, add_items, item_id, load_catalogue, note_path, same_title,  # noqa: E402
                                     update_item)
from scripts.pearl.checks import DEPTHS, NOTE_FOLDERS, build_indexes, final_checks, pages  # noqa: E402
from scripts.pearl.files import load_config, read_page, write_text  # noqa: E402
from scripts.pearl.ledger import (FINAL, close_dead_runs, cut_off, drop, finish_run, log_item,  # noqa: E402
                                  local_date, new_run_id, note_gap, plan_more, put, remember_rescue, replay_run,
                                  rescued, run_file, start_run, take)
from scripts.pearl.lock import LockBusy, acquire, fetch, holder  # noqa: E402
from scripts.pearl.reading import (FOLLOW_UPS, OUTCOMES, draw, follow_up, judge, overlaps, to_read,  # noqa: E402
                                   waiting)
from scripts.pearl.safety import run_git  # noqa: E402
from scripts.pearl.sources import (OPENALEX_ORDERS, ORDERS, FetchFailed, arxiv_search, arxiv_state, facts,  # noqa: E402
                                   github_search, openalex_search, openalex_state)
from scripts.pearl.sync import (RESCUE, LostLock, Rescued, Unsafe, bring_in, delete_branch, push_batch,  # noqa: E402
                                rescue_branches)

OK, NEW, USAGE, BUSY, SOURCE_FAILED, STOPPED, UNSAFE, CHECKS_FAILED, BROKEN = range(9)
STATE = ".pearl-run"


STATUSES = ("catalogued", "noted", "read", "skipped")
IMPORTANCE = ("high", "medium", "low")


class NoRun(Exception):
    pass


class BadLines(Exception):
    """Something in the arguments or the file is wrong, so nothing was changed."""


def lines_of(path, most):
    """The lines of a file as (number, fields). Only the first `most` bars split, so a result may contain one."""
    try:
        text = Path(path).read_text("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise BadLines(f"{path} cannot be read: {error}") from None
    return [(number, [field.strip() for field in line.split("|", most)])
            for number, line in enumerate(text.splitlines(), 1) if line.strip()]


def tags_from(path):
    tags = []
    for number, fields in lines_of(path, 9):
        item, topics, importance, status = (fields + ["", "", ""])[:4]
        if len(fields) > 4 or not any((topics, importance, status)):
            raise BadLines(f"line {number}: use item | topics | importance | status, and leave out what stays the same")
        for value, allowed in ((importance, IMPORTANCE), (status, STATUSES)):
            if value and value not in allowed:
                raise BadLines(f"line {number}: {value!r} must be one of {', '.join(allowed)}")
        tags.append((item, {"topics": topics, "importance": importance, "status": status}))
    return tags


def results_from(path):
    results = lines_of(path, 1)
    for number, fields in results:
        if len(fields) < 2 or not all(fields):
            raise BadLines(f"line {number}: use item | result")
    return [tuple(fields) for _, fields in results]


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
        state = self.saved_state()
        if not state.get("planned"):
            raise NoRun("No run is open here. Use `start` first.")
        return state

    def saved_state(self):
        path = self.root / STATE
        return json.loads(path.read_text("utf-8")) if path.exists() else {}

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

    def show_items(self, items, otherwise):
        print("Items:" if items else otherwise)
        for item in items:
            print(f"- {item['id']} (reason {item['reason']}): {item['what']}")

    # Commands

    def start(self, args):
        state = self.saved_state()
        if state:
            fetch(self.root)
            if holder(self.root)[0] != state["run"]:
                state = {}
        if state.get("planned"):
            print(f"Run {state['run']} is already open here.")
            self.show_items(self.open_items(), "Its queued items are done.")
            return OK
        now = self.clock()
        if state:  # cut off after taking the lock, so whatever is here was written by that start
            run_git(self.root, "reset", "-q", "--hard", "origin/main")
            run_file(self.root, state["run"]).unlink(missing_ok=True)
        run_id = state.get("run") or new_run_id(args.task, now)
        self.remember(run=run_id, planned=False)
        try:
            acquire(self.root, run_id, now, self.settings["busy_wait_minutes"], self.sleep)
        except LockBusy:
            (self.root / STATE).unlink()
            raise
        base = run_git(self.root, "rev-parse", "HEAD").strip()
        merged = self.bring_in_rescued_work()
        now = self.clock()
        for dead in close_dead_runs(self.root, run_id, now):
            print(f"Run {dead} was interrupted. What it did not finish is still in the queue.")
        last, unfinished = cut_off(self.root, args.task)
        items = take(self.root, args.items, args.only, unfinished)
        if last:
            print(f"The last run of this task, {last}, was cut off. Its unfinished items come first. "
                  f"Look at ledger/runs/{last}.md and use the notes it saved.")
        start_run(self.root, run_id, args.task, args.minutes, [item["id"] for item in items], now)
        self.remember(run=run_id, planned=True, minutes=args.minutes, started=now.isoformat(), saved=now.isoformat(),
                      base=base, merged=merged)
        self.push(f"Plan {run_id}")
        print(f"Run {run_id} has {args.minutes} minutes. Today is {local_date(now)} for dates on pages.")
        self.show_items(items, f"No queued items for this run. Follow the steps in tasks/{args.task}.md.")
        return OK

    def bring_in_rescued_work(self):
        """Merge first, because merging needs a clean folder. Then bring the ledger up to date."""
        known = rescued(self.root)
        waiting = {branch: commit for branch, commit in rescue_branches(self.root).items() if (branch, commit) not in known}
        merged = [branch for branch in waiting if bring_in(self.root, branch)]
        for branch, commit in waiting.items():
            if branch in merged:
                print(f"Brought in the work from {branch}.")
                replay_run(self.root, branch.removeprefix(RESCUE))
                remember_rescue(self.root, branch, commit, self.clock())
                drop(self.root, [f"rescue:{branch}"])
            else:
                print(f"{branch} cannot be brought in automatically. It is in the queue.")
                put(self.root, {"id": f"rescue:{branch}", "reason": 1, "added": local_date(self.clock()),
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
        kinds = f" of these kinds: {', '.join(args.only)}" if args.only else ""
        self.show_items(items, f"No more queued items{kinds}.")
        return OK

    def known(self, args):
        item = item_id(args.url)
        found = load_catalogue(self.root).get(item)
        if not found:
            print(f"{item} is new.")
            return NEW
        note = note_path(item, found["kind"])
        missing = "" if (self.root / note).exists() else "none yet. It would be "
        print(f"{item} is known: {found['title']}\nTopics: {', '.join(found['topics']) or 'none'}. "
              f"Importance: {found['importance'] or 'not set'}. Status: {found['status']}.\n"
              f"Note: {missing}{note.as_posix()}")
        return OK

    def fetch(self, args):
        page, rest = divmod(args.start, args.count)
        if args.source == "github" and rest:
            print("For GitHub, --start must be a multiple of --count.")
            return USAGE
        orders = {"arxiv": ORDERS, "openalex": OPENALEX_ORDERS, "github": {"newest"}}[args.source]
        if args.sort not in orders or (args.since and args.source != "openalex") or (args.start and args.source == "openalex"):
            print("--sort cited and --since work for openalex only, and --start does not. GitHub is always sorted by stars.")
            return USAGE
        try:
            if args.source == "arxiv":
                items = arxiv_search(args.query, args.start, args.count, args.sort)
            elif args.source == "openalex":
                items = openalex_search(args.query, args.count, args.sort, args.since)
            else:
                items = github_search(args.query, args.count, page + 1)
        except FetchFailed as error:
            print(f"The source failed, so this does not mean there is nothing new. {error}")
            return SOURCE_FAILED
        if args.source == "arxiv":
            total = items.total
            expected = min(args.count, max(0, total - args.start))
            if len(items) != expected:
                print(f"The source returned {len(items)} of {expected} expected results. "
                      "This does not establish coverage; retry the page or narrow the search.")
                return SOURCE_FAILED
            print(f"Fetched {len(items)} results at offset {args.start}; {total} matches reported by arXiv.")
            if args.start + len(items) < total:
                print(f"More results: next --start {args.start + len(items)}.")
            else:
                print("End of this search window.")
        new, known = add_items(self.root, items)
        print(f"{len(new)} new, {len(known)} already known.")
        for item in items:
            if item["id"] in new:
                print(f"- {item['id']} ({item['date']}): {item['title']}")
                if args.summaries:
                    print(f"  {item['summary']}\n")
        return OK

    def look(self, args):
        try:
            found = facts(args.url)
        except FetchFailed as error:
            print(f"The source failed, so this says nothing about the paper. {error}")
            return SOURCE_FAILED
        if not found:
            print("The databases do not know this address. They cover papers with an arXiv number or a DOI.")
            return NEW
        version = f", version {found['version']} of {found['updated']}" if "version" in found else ""
        print(f"{found['title']} ({found['date']}{version})\n"
              + ("WITHDRAWN or retracted. Open its page, and do not rest a claim on it.\n" if found["withdrawn"] else "")
              + ("Free copies:\n" + "\n".join(f"- {copy}" for copy in found["free"])
                 if found["free"] else "No free copy found. Set `blocked` in the note to today's date."))
        return OK

    def add(self, args):
        item = item_id(args.url)
        paper = item.startswith("web:doi.org/")
        if not args.title:
            try:
                found = facts(args.url) or {}
            except FetchFailed as error:
                print(f"The source failed. Give the title with --title. {error}")
                return SOURCE_FAILED
            if not found.get("title"):
                raise BadLines("The databases do not know this address. Give the title with --title, and the date with --date.")
            args.title, args.date = found["title"], args.date or found["date"]
        kind = args.kind or ("papers" if paper else KINDS[item.partition(":")[0]])
        twin = same_title(self.root, args.title)
        if twin and twin != item and not args.another:
            print(f"Not added: {item} has the same title as {twin}. Use that one, or add this with --another.")
            return OK
        new, _ = add_items(self.root, [{"id": item, "title": args.title, "date": args.date or "", "url": args.url,
                                        "topics": [], "importance": "", "status": "catalogued", "kind": kind}])
        print(f"{item} is {'added' if new else 'already known'}. Note: {note_path(item, kind).as_posix()}")
        return OK

    def tag(self, args):
        if bool(args.file) == bool(args.items):
            raise BadLines("Name the items, or give a file with --file.")
        same = {name: getattr(args, name) for name in ("topics", "importance", "status")}
        tags = tags_from(args.file) if args.file else [(item, same) for item in args.items]
        catalogue = load_catalogue(self.root)
        missing = [item for item, _ in tags if item not in catalogue]
        for item in missing:
            print(f"{item} is not in the catalogue. Use `add` first.")
        if missing and args.file:
            raise BadLines("Nothing was changed.")
        for item, values in tags:
            changes = {name: value for name, value in values.items() if value}
            if "topics" in changes:
                changes["topics"] = [topic.strip() for topic in changes["topics"].split(",") if topic.strip()]
            if item not in missing:
                update_item(self.root, item, **changes)
        print(f"{len(tags) - len(missing)} tagged.")
        return USAGE if missing else OK

    def done(self, args):
        if bool(args.file) == bool(args.item) or bool(args.item) != bool(args.result):
            raise BadLines("Name one item with --result, or give a file with --file.")
        for item, result in results_from(args.file) if args.file else [(args.item, args.result)]:
            self.record(item, result)
        return self.time(args)

    def record(self, item, result):
        state = self.state
        log_item(self.root, state["run"], item, result)
        if item.startswith(f"rescue:{RESCUE}"):
            branch = item.removeprefix("rescue:")
            remember_rescue(self.root, branch, rescue_branches(self.root).get(branch, "gone"), self.clock())
            self.remember(**{**state, "merged": [*state["merged"], branch]})

    def pick(self, args):
        today = datetime.date.fromisoformat(local_date(self.clock()))
        offered = to_read(self.root, args.count, today, random.Random(), self.state["run"])
        print("\n".join(f"- {item} ({why}): {path}" for item, path, why in offered) or "No note waits for a critical review.")
        return OK

    def audit(self, args):
        state, today = self.state, datetime.date.fromisoformat(local_date(self.clock()))
        try:
            if args.after:
                follow_up(self.root, state["run"], today, args.after, args.result, args.what)
                print("Added to the record. The outcome of the audit stays as it was.")
                return OK
            if args.result:
                if not state.get("audit"):
                    raise ValueError("no audit is open. Begin one with --minutes and --level")
                judge(self.root, state["run"], today, state["audit"]["level"], args.result, args.what)
            elif not args.minutes or not args.level:
                raise ValueError("begin with --minutes and --level, or give a --result")
            elif args.level in state.get("audited", []):
                raise ValueError(f"this run has already audited {args.level}")
            else:
                draw(self.root, state["run"], today, args.level)
                until = (self.clock() + datetime.timedelta(minutes=args.minutes)).isoformat()
                state = {**state, "audit": {"level": args.level, "until": until},
                         "audited": [*state.get("audited", []), args.level]}
                self.remember(**state)
        except ValueError as error:
            raise BadLines(f"Nothing was changed: {error}.") from None
        item, left = waiting(self.root, state["run"], state["audit"]["level"]), -self.minutes_since(state["audit"]["until"])
        if left <= 0 or not item:
            print("Time is up. The notes that were not reached stay in the record." if item else "No note is left to audit.")
        else:
            print(f"{math.ceil(left)} minutes left. Read the source first, then compare the note with it: {item}")
        return OK

    def versions(self, args):
        """Ask the databases about every paper with a note, and queue what changed."""
        state, read = self.state, {}
        for folder in NOTE_FOLDERS:
            for path in (self.root / folder).glob("*.md"):
                meta = read_page(path)[0]
                if re.match(r"arxiv:|web:doi\.org/", str(meta.get("id", ""))) and not meta.get("withdrawn"):
                    read[meta["id"]] = str(meta.get("read", ""))
        papers = [item.removeprefix("arxiv:") for item in read if item.startswith("arxiv:")]
        dois = [item.removeprefix("web:doi.org/").lower() for item in read if item.startswith("web:")]
        try:
            found = {f"arxiv:{number}": about for number, about in arxiv_state(sorted(papers)).items()}
            found |= {f"web:doi.org/{doi}": about for doi, about in openalex_state(sorted(dois)).items()}
        except FetchFailed as error:
            print(f"The source failed, so this does not mean that nothing changed. {error}")
            return SOURCE_FAILED
        names = {item.lower(): item for item in read}
        known = {names[item]: about for item, about in found.items() if item in names}
        withdrawn = sorted(item for item, about in known.items() if about["withdrawn"])
        changed = sorted(item for item, about in known.items()
                         if about.get("updated", "") > read[item] and item not in withdrawn)
        if withdrawn:
            note_gap(self.root, state["run"], 1, "Withdrawn or retracted, check each and take it off the pages that rest on it: "
                     + ", ".join(withdrawn), self.clock(), "gap:withdrawn")
        if changed:
            note_gap(self.root, state["run"], 3, "A newer version appeared after these were read. Compare the numbers: "
                     + ", ".join(changed), self.clock(), "read:new-versions")
        print(f"{len(known)} papers checked. {len(withdrawn)} withdrawn, {len(changed)} changed since they were read, "
              f"{len(read) - len(known)} not in the databases.")
        return OK

    def gap(self, args):
        note_gap(self.root, self.state["run"], args.reason, args.what, self.clock(), args.id)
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

    def review(self):
        """Rebuild the indexes. Returns the pages this run changed, and every problem in the knowledge base."""
        build_indexes(self.root)
        run_git(self.root, "add", "-A")
        # Only this run's own commits count, because other people may change main meanwhile.
        state = self.state
        saved = run_git(self.root, "log", "--format=", "--name-only", "-z", "--no-renames", "--fixed-strings",
                        f"--grep=Run: {state['run']}", f"{state['base']}..HEAD")
        unsaved = run_git(self.root, "diff", "--cached", "--name-only", "--no-renames", "-z", "HEAD")
        changed = sorted({name.strip() for name in f"{saved}\0{unsaved}".split("\0") if name.strip()})
        problems = final_checks(self.root, {*map(Path, changed), *pages(self.root)})
        built = ("index.md", "coverage.md")
        return [name for name in changed if Path(name).name not in built and not name.startswith("ledger/")], problems

    def check(self, args):
        _, problems = self.review()
        print("\n".join(problems) or "All checks passed.")
        for page, other, shared, notes in overlaps(self.root):
            print(f"Only a warning: {page} and {other} share {shared} of {notes} notes. Do they repeat each other?")
        return CHECKS_FAILED if problems else OK

    def finish(self, args):
        run_id, now = self.state["run"], self.clock()
        changed, problems = self.review()
        broken = {}
        for problem in problems:
            page, _, what = problem.partition(": ")
            broken.setdefault(page, []).append(what)
        queued = [item["id"] for item in take(self.root, 10 ** 6) if item["id"].startswith("fix:")]
        drop(self.root, [name for name in queued if name.removeprefix("fix:") not in broken])
        for page, found in broken.items():
            put(self.root, {"id": f"fix:{page}", "reason": 1, "added": local_date(now),
                            "what": f"Fix {page}: {'; '.join(found)}"})
        if read_page(run_file(self.root, run_id))[0]["status"] not in FINAL:
            finish_run(self.root, run_id, args.status, [f"Fix {page}" for page in broken], now, changed, problems)
        build_indexes(self.root)
        self.push(f"Finish {run_id}", release=True)
        (self.root / STATE).unlink()
        print(f"Run {run_id} is {args.status} and saved to main.")
        if problems:
            print("These problems are first in the queue:\n" + "\n".join(problems))
        return CHECKS_FAILED if problems else OK


def gap_name(text):
    if not re.fullmatch(r"(gap|read):[a-z0-9-]{3,60}", text):
        raise argparse.ArgumentTypeError("use gap: or read: and then lower case letters, digits and dashes")
    return text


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
    fetch.add_argument("source", choices=["arxiv", "openalex", "github"])
    fetch.add_argument("query")
    fetch.add_argument("--count", type=int, default=20)
    fetch.add_argument("--start", type=int, default=0)
    fetch.add_argument("--sort", choices=["newest", "relevance", "cited"], default="newest",
                       help="cited is for openalex only. It favours older work, so search once more with --since")
    fetch.add_argument("--since", type=lambda text: datetime.date.fromisoformat(text).isoformat(), help="openalex only")
    fetch.add_argument("--summaries", action="store_true", help="also print the summary of each new item")
    add = command("add", "Catalogue one page, paper or project.")
    add.add_argument("url")
    add.add_argument("--title", help="not needed for a paper with an arXiv number or a DOI")
    add.add_argument("--another", action="store_true", help="add it although another item has the same title")
    add.add_argument("--date", type=lambda text: datetime.date.fromisoformat(text).isoformat())
    add.add_argument("--kind", choices=["papers", "repos", "articles", "courses"])
    command("look", "What the databases say about a paper: title, latest version, withdrawal and free copies."
            ).add_argument("url")
    command("versions", "Look for withdrawn papers and newer versions of every paper with a note, and queue them.")
    pick = command("pick", "Notes to review critically next. Those behind default choices come first, every fifth by chance.")
    pick.add_argument("--count", type=int, default=5)
    audit = command("audit", "Compare notes with their sources, in a random order and for a fixed time. It shows one at a time.")
    audit.add_argument("--minutes", type=int, help="begin an audit of this length")
    audit.add_argument("--level", choices=DEPTHS, help="the level to audit")
    audit.add_argument("--result", choices=[*OUTCOMES, *FOLLOW_UPS], help="the outcome for the note that was shown")
    audit.add_argument("--what", default="", help="what was found, with its place in the source, such as: Table 2: 42 points, not 42%%")
    audit.add_argument("--after", metavar="ITEM", help="add what happened to an audited note later: corrected, verified or disputed")
    tag = command("tag", "Set the topics, importance or status of catalogued items.")
    tag.add_argument("items", nargs="*", metavar="item")
    tag.add_argument("--file", help="a file outside this folder with lines such as: item | topics | importance | status")
    tag.add_argument("--topics")
    tag.add_argument("--importance", choices=IMPORTANCE)
    tag.add_argument("--status", choices=STATUSES)
    done = command("done", "Record that an item is finished.")
    done.add_argument("item", nargs="?")
    done.add_argument("--result")
    done.add_argument("--file", help="a file outside this folder with lines such as: item | result")
    gap = command("gap", "Put something that is missing into the queue. Reasons 1 to 5 are explained in ledger/queue.md.")
    gap.add_argument("--reason", type=int, choices=range(1, 6), required=True)
    gap.add_argument("--what", required=True)
    gap.add_argument("--id", type=gap_name, help="a fixed name for a gap that may be found again in other words, "
                                                 "such as gap:review-memory")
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
    except (NoRun, BadLines) as error:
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
    except Exception:
        traceback.print_exc()
        print("Stop now. Something in the engine or its files is broken. Say so in your last message.")
        return BROKEN


if __name__ == "__main__":
    sys.exit(main())
