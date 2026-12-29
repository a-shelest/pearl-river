"""Which notes to read critically next, and random audits that measure how many notes are misleading."""
import datetime
import itertools
import math
import random
from pathlib import Path

from scripts.pearl.checks import CRITICAL, DEPTHS, NOTE_FOLDERS, PAGE_FOLDERS, links_to_pages, note_links
from scripts.pearl.files import read_page, read_table, table, write_text
from scripts.pearl.safety import run_git

AUDITS, RESULTS = Path("ledger/audits.md"), Path("ledger/audit-results.md")
COLUMNS = ["date", "run", "item", "event", "level", "read", "version", "what"]
COMPARED = ("right", "wording", "misleading")
OUTCOMES = (*COMPARED, "closed", "unfinished")
FOLLOW_UPS = ("corrected", "verified", "disputed")
RETRY_DAYS = 90  # a blocked paper is offered again, and an audited note can be drawn again, after this many days
RECENT_DAYS = 30
MOST_DRAWN = 60  # more than any audit reaches, so the time decides where it stops
LESSON_START = datetime.date(2026, 12, 30)  # the first day with the claim check, see L-001 in the lessons
HEAD = """# Record of audits

A later run draws notes by chance and compares each with its source. This is the record, and `scripts/run.py audit` writes it. It only grows: a commit that changes an earlier line is refused. What it shows is in [the results](audit-results.md).

- **Drawn:** the notes in their random order, written down before the first one is opened. An audit follows the order until its time is over, so the notes at the end may have no outcome.
- **Right**, **wording** (a reader would decide the same) or **misleading** (a reader could decide something else): the outcome. The first one counts for ever.
- **Closed:** the source could not be opened. **Unfinished:** it was opened, and the time or the text was not enough to judge.
- **Corrected**, **verified** or **disputed:** what a run did or found later. It never changes the outcome.
- **Version:** the note as it was audited. `git show VERSION` prints it.

"""
RESULTS_HEAD = """# Results of the audits

Built by `scripts/run.py audit` on {today} from [the record](audits.md). Do not edit.

How to read the numbers:

- **Share** is the misleading notes among those compared. It is an estimate from a sample.
- **95% interval** is a confidence interval. If many such samples were drawn and an interval worked out from each, about 95% of them would contain the true share. It is not a 95% chance that the true share lies in this one.
- It covers chance only, and only notes that could be drawn. It does not cover faults that the auditor missed (the same kind of model wrote the notes), nor a bias from notes that were closed or unfinished. Look at those two numbers before you trust the share.
- Do not compare two intervals by eye. They can overlap although the difference is larger than chance. The interval of the difference answers that.

## All audits

What the audits found at the time, whatever happened to the notes later. Many of the misleading ones have been corrected since, so this is not the state of the notes today.

{history}
## Recent work

How good new work is: audits of the last {days} days, only of notes that had been read in the {read} days before their audit.

{recent}
## Effect of the claim check (L-001)

Before: notes last read before {start}. After: notes reviewed critically (L3 or L4) from that day on. This compares two groups and is no experiment. Reviewed notes were chosen because they matter, and most had been read once before. Some notes are in both groups. [The lesson](lessons.md) says when it is judged.

{lesson}
**The same notes twice.** Notes that were compared at level L2, then reviewed by another run that was not told the outcome, and then compared again. The audit leaves such a note as it is, and one that its auditor corrected is not counted here. So a change comes from the review and not from the audit, and important notes are not compared with others.

{pairs}"""


def _day(value):
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        return datetime.date.min


def _notes(root):
    """Every note that can be read, as {file: front matter}."""
    found = {}
    for folder in NOTE_FOLDERS:
        for path in sorted((root / folder).glob("*.md")):
            meta = read_page(path)[0] if path.name != "index.md" else {}
            if meta.get("id") and meta.get("depth") in DEPTHS:
                found[path.resolve()] = meta
    return found


def _pages(root):
    return [path for folder in PAGE_FOLDERS for path in sorted((root / folder).rglob("*.md")) if path.name != "index.md"]


def to_read(root, count, today, chance, run_id=None):
    """Notes below L3 as (item, file, why). Those that decide come first, and every fifth one is picked by chance."""
    root = Path(root)
    best = root / "best-fit.md"
    text = best.read_text("utf-8") if best.exists() else ""
    chosen, deciding = note_links(root, best, text), links_to_pages(best, text)
    cited, important = {}, set()
    for page in _pages(root):
        meta, body = read_page(page)
        notes = note_links(root, page, body)
        for note in notes:
            cited[note] = cited.get(note, 0) + 1
        if meta.get("status") == "Answered" or page.resolve() in deciding:
            important |= notes

    record = _audited(load_audits(root))
    baseline = {row["item"] for row in record if row["level"] == "L2" and row["outcome"] in COMPARED}
    mine = {row["item"] for row in record if row["run"] == run_id and row["outcome"]}
    ids = {note: meta["id"] for note, meta in _notes(root).items()}

    def tier(note):
        return 0 if ids[note] in baseline else 1 if note in chosen else 2 if note in important else 3

    waiting = [note for note, meta in _notes(root).items()
               if meta["depth"] in ("L1", "L2") and meta["id"] not in mine and _day(meta.get("read")) < today
               and (today - _day(meta.get("blocked"))).days >= RETRY_DAYS]
    waiting.sort(key=lambda note: (tier(note), -cited.get(note, 0), note.stat().st_size, note.name))
    whys = ("part of the baseline", "behind a default choice", "on a page that readers rely on", "next in line")
    offered = []
    while waiting and len(offered) < count:
        if len(offered) % 5 == 4:
            note, why = chance.choice([note for note in waiting if tier(note) == 3] or waiting), "picked by chance"
        else:
            note, why = waiting[0], whys[tier(waiting[0])]
        waiting.remove(note)
        offered.append((read_page(note)[0]["id"], note.relative_to(root.resolve()).as_posix(), why))
    return offered


# Audits. The record only grows: `check_outgoing` refuses a commit that changes an earlier line.

def load_audits(root):
    path = Path(root) / AUDITS
    return read_table(path.read_text("utf-8"), COLUMNS) if path.exists() else []


def _add(root, rows):
    path = Path(root) / AUDITS
    text = path.read_text("utf-8") if path.exists() else HEAD + table(COLUMNS, [])
    write_text(path, text.rstrip("\n") + "\n" + table(COLUMNS, rows).split("\n", 2)[2])


def _audited(rows):
    """Each drawn note with its first outcome. What happened to the note afterwards does not count."""
    drawn = {(row["run"], row["item"]): {**row, "outcome": ""} for row in rows if row["event"] == "drawn"}
    for row in rows:
        mine = drawn.get((row["run"], row["item"]))
        if mine and row["event"] in OUTCOMES and not mine["outcome"]:
            mine.update(outcome=row["event"], date=row["date"])
    return list(drawn.values())


def _baseline(rows):
    """Notes that were first compared at L2, with all their outcomes. One that its auditor corrected at once is left out."""
    corrected = {(row["run"], row["item"]) for row in rows if row["event"] == "corrected"}
    compared = {}
    for row in _audited(rows):
        if row["outcome"] in COMPARED:
            compared.setdefault(row["item"], []).append(row)
    return {item: found for item, found in compared.items()
            if found[0]["level"] == "L2" and (found[0]["run"], item) not in corrected}


def draw(root, run_id, today, level):
    """Write down notes in a random order before the first is opened. The audit follows it until its time is over."""
    root, rows = Path(root), load_audits(root)
    if any(row["run"] == run_id and row["level"] == level for row in rows):
        return
    recent = {row["item"] for row in _audited(rows) if row["outcome"] and (today - _day(row["date"])).days < RETRY_DAYS}
    notes = [(note, meta) for note, meta in _notes(root).items()
             if meta["depth"] == level and meta["id"] not in recent and _day(meta.get("read")) < today]
    chance = random.Random(f"{run_id} {level}")
    chance.shuffle(notes)
    if level in CRITICAL:  # every second one was compared before its review, so that the same notes are compared twice
        again = {item: _day(found[0]["date"]) for item, found in _baseline(rows).items() if len(found) == 1}
        pairs = [(note, meta) for note, meta in _notes(root).items()
                 if meta["depth"] == level and meta["id"] in again and again[meta["id"]] <= _day(meta.get("read")) < today]
        chance.shuffle(pairs)
        rest = [entry for entry in notes if entry[1]["id"] not in again]
        notes = [entry for pair in itertools.zip_longest(pairs, rest) for entry in pair if entry]
    picked = notes[:MOST_DRAWN]
    _add(root, [{"date": today.isoformat(), "run": run_id, "item": meta["id"], "event": "drawn", "level": level,
                 "read": meta.get("read", ""), "what": "", "version": run_git(
                     root, "rev-parse", "-q", "--verify", f"HEAD:{note.relative_to(root.resolve()).as_posix()}", check=False).strip()[:12]}
                for note, meta in picked])
    _build_results(root, today)


def waiting(root, run_id, level):
    """The next note of this audit, or None."""
    return next((row["item"] for row in _audited(load_audits(root))
                 if row["run"] == run_id and row["level"] == level and not row["outcome"]), None)


def judge(root, run_id, today, level, outcome, what):
    """Write down the outcome for the note whose turn it is, so that no note can be skipped."""
    item = waiting(root, run_id, level)
    if outcome not in OUTCOMES:
        raise ValueError(f"the outcome must be one of {', '.join(OUTCOMES)}, not {outcome!r}")
    if not item:
        raise ValueError("no note is waiting for an outcome. What was written stays, and --after adds to it")
    if outcome != "right" and not what:
        raise ValueError("say what was found, and where in the source it stands")
    _event(root, run_id, today, item, outcome, what)


def follow_up(root, run_id, today, item, event, what):
    """What happened to an audited note later. This never changes what the audit measured."""
    if event not in FOLLOW_UPS or not what:
        raise ValueError(f"use one of {', '.join(FOLLOW_UPS)}, and say what was done")
    if not any(row["item"] == item and row["outcome"] for row in _audited(load_audits(root))):
        raise ValueError(f"{item} has not been audited")
    _event(root, run_id, today, item, event, what)


def _event(root, run_id, today, item, event, what):
    _add(root, [{"date": today.isoformat(), "run": run_id, "item": item, "event": event, "what": what}])
    _build_results(root, today)


# What the audits show

def _interval(wrong, total):
    """Wilson's 95% confidence interval of a share."""
    if not total:
        return 0.0, 1.0
    z, share = 1.96, wrong / total
    middle, width = share + z * z / (2 * total), z * math.sqrt(share * (1 - share) / total + z * z / (4 * total * total))
    return max(0.0, (middle - width) / (1 + z * z / total)), min(1.0, (middle + width) / (1 + z * z / total))


def spread(wrong, total):
    low, high = _interval(wrong, total)
    return round(100 * low), round(100 * high)


def difference(before, all_before, after, all_after):
    """Newcombe's 95% confidence interval of the second share minus the first, in points."""
    first, second = before / all_before, after / all_after
    (low_1, high_1), (low_2, high_2) = _interval(before, all_before), _interval(after, all_after)
    middle = second - first
    return (round(100 * (middle - math.hypot(second - low_2, high_1 - first)), 1),
            round(100 * (middle + math.hypot(high_2 - second, first - low_1)), 1))


def _count(rows):
    compared = [row for row in rows if row["outcome"] in COMPARED]
    wrong, low_high = sum(row["outcome"] == "misleading" for row in compared), "{} to {}%"
    return {"compared": len(compared), "misleading": wrong, "share": f"{round(100 * wrong / len(compared))}%" if compared else "",
            "95% interval": low_high.format(*spread(wrong, len(compared))) if compared else "", "drawn": len(rows),
            **{name: sum(row["outcome"] == name for row in rows) for name in ("wording", "closed", "unfinished")},
            "not reached": sum(not row["outcome"] for row in rows)}


def _by_level(rows):
    columns = ["level", "drawn", "compared", "misleading", "share", "95% interval", "wording", "closed", "unfinished", "not reached"]
    levels = [(level, [row for row in rows if row["level"] == level]) for level in DEPTHS]
    return table(columns, [{"level": level, **_count(mine)} for level, mine in levels if mine])


def _lesson(rows):
    before = [row for row in rows if _day(row["read"]) < LESSON_START]
    after = [row for row in rows if _day(row["read"]) >= LESSON_START and row["level"] in CRITICAL]
    counts = [{"notes": "Before", **_count(before)}, {"notes": "After", **_count(after)}]
    text = table(["notes", "compared", "misleading", "share", "95% interval"], counts)
    (first, all_first), (second, all_second) = ((count["misleading"], count["compared"]) for count in counts)
    if not all_first or not all_second:
        return text + "\nNothing to compare yet.\n"
    low, high = difference(first, all_first, second, all_second)
    change = round(100 * (second / all_second - first / all_first))
    return text + (f"\nChange: {change:+d} points, with a 95% confidence interval from {low:+.1f} to {high:+.1f} points. "
                   + ("It includes 0, so a difference is not shown.\n" if low <= 0 <= high else "It does not include 0.\n"))


def _pairs(rows):
    """The same notes before and after their review. McNemar's exact test asks if the changes go one way by chance."""
    pairs = [(found[0]["outcome"] == "misleading", found[1]["outcome"] == "misleading")
             for found in _baseline(rows).values() if len(found) > 1 and found[1]["level"] in CRITICAL]
    better, worse = pairs.count((True, False)), pairs.count((False, True))
    text = table(["notes compared twice", "misleading only before", "misleading only after", "both times", "never"],
                 [{"notes compared twice": len(pairs), "misleading only before": better, "misleading only after": worse,
                   "both times": pairs.count((True, True)), "never": pairs.count((False, False))}])
    if better + worse:
        tail = sum(math.comb(better + worse, wrong) for wrong in range(min(better, worse) + 1)) / 2 ** (better + worse)
        text += f"\nMcNemar's exact test: p = {min(1, 2 * tail):.2g}. Below 0.05 the change is larger than chance usually gives.\n"
    return text


def _build_results(root, today):
    record = load_audits(root)
    rows = _audited(record)
    recent = [row for row in rows if row["outcome"] and (today - _day(row["date"])).days < RETRY_DAYS
              and (_day(row["date"]) - _day(row["read"])).days <= RECENT_DAYS]
    write_text(Path(root) / RESULTS, RESULTS_HEAD.format(
        today=today.isoformat(), history=_by_level(rows), days=RETRY_DAYS, read=RECENT_DAYS, recent=_by_level(recent),
        start=LESSON_START.isoformat(), lesson=_lesson(rows), pairs=_pairs(record)))


def overlaps(root, share=0.7, least=5):
    """Pairs of pages that rest mostly on the same notes, as (page, page, shared notes, notes of the smaller page)."""
    root, found = Path(root), []
    notes = [(page.relative_to(root).as_posix(), note_links(root, page, read_page(page)[1])) for page in _pages(root)]
    for number, (page, mine) in enumerate(sorted(notes)):
        for other, theirs in sorted(notes)[number + 1:]:
            smaller = min(len(mine), len(theirs))
            if smaller >= least and len(mine & theirs) >= share * smaller:
                found.append((page, other, len(mine & theirs), smaller))
    return found
