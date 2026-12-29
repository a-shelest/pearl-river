"""Which notes to read critically next, and random audits that measure how many notes are misleading."""
import datetime
import math
import random
from pathlib import Path

from scripts.pearl.checks import DEPTHS, NOTE_FOLDERS, PAGE_FOLDERS, links_to_pages, note_links
from scripts.pearl.files import read_page, read_table, table, write_text

AUDITS = Path("ledger/audits.md")
COLUMNS = ["date", "run", "item", "level", "read", "result", "what"]
RESULTS = ("right", "wording", "misleading", "closed")
RETRY_DAYS = 90  # a blocked paper is offered again, and an audited note can be drawn again, after this many days
HEAD = """# Audits

Notes drawn by chance and compared with their source by a later run. This measures how far the notes can be trusted. Written by `scripts/run.py audit`.

- **Right:** nothing to correct. **Wording:** a detail to correct, and a reader would decide the same.
- **Misleading:** a number or conclusion would lead a reader to another decision. **Closed:** the source could not be opened, so it does not count in the share.
- **Range:** the share in all notes lies in it with 95% certainty. Two levels differ only if their ranges say so.
- The auditor is the same kind of model as the reader, so both can miss the same fault.

"""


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


def to_read(root, count, today, chance):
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

    def tier(note):
        return 0 if note in chosen else 1 if note in important else 2

    waiting = [note for note, meta in _notes(root).items()
               if meta["depth"] in ("L1", "L2") and _day(meta.get("read")) < today
               and (today - _day(meta.get("blocked"))).days >= RETRY_DAYS]
    waiting.sort(key=lambda note: (tier(note), -cited.get(note, 0), note.stat().st_size, note.name))
    whys = ("behind a default choice", "on a page that readers rely on", "next in line")
    offered = []
    while waiting and len(offered) < count:
        if len(offered) % 5 == 4:
            note, why = chance.choice([note for note in waiting if tier(note) == 2] or waiting), "picked by chance"
        else:
            note, why = waiting[0], whys[tier(waiting[0])]
        waiting.remove(note)
        offered.append((read_page(note)[0]["id"], note.relative_to(root.resolve()).as_posix(), why))
    return offered


# Audits

def load_audits(root):
    path = Path(root) / AUDITS
    return read_table(path.read_text("utf-8"), COLUMNS) if path.exists() else []


def spread(wrong, total):
    """The 95% range of a share in per cent (Wilson)."""
    if not total:
        return 0, 100
    z, share = 1.96, wrong / total
    middle, width = share + z * z / (2 * total), z * math.sqrt(share * (1 - share) / total + z * z / (4 * total * total))
    low, high = (middle - width) / (1 + z * z / total), (middle + width) / (1 + z * z / total)
    return round(100 * max(0, low)), round(100 * min(1, high))


def _write(root, rows):
    levels = []
    for level in DEPTHS:
        mine = [row["result"] for row in rows if row["level"] == level]
        counted = [result for result in mine if result in RESULTS and result != "closed"]
        wrong = counted.count("misleading")
        if mine:
            low, high = spread(wrong, len(counted))
            levels.append({"level": level, "compared": len(counted), "misleading": wrong,
                           "share": f"{round(100 * wrong / len(counted))}%" if counted else "",
                           "range": f"{low} to {high}%" if counted else "", "closed": mine.count("closed"),
                           "open": mine.count("open")})
    summary = table(["level", "compared", "misleading", "share", "range", "closed", "open"], levels)
    write_text(Path(root) / AUDITS, f"{HEAD}## Result\n\n{summary}\n## Every note\n\n{table(COLUMNS, rows)}")


def draw(root, count, run_id, today, levels=None):
    """Pick notes by chance and write them down at once, so that a run cannot swap a hard one for an easy one."""
    root, rows = Path(root), load_audits(root)
    mine = [row["item"] for row in rows if row["run"] == run_id and row["level"] in (levels or DEPTHS)]
    if mine:
        return mine
    recent = {row["item"] for row in rows if (today - _day(row["date"])).days < RETRY_DAYS}
    notes = [meta for meta in _notes(root).values() if meta["depth"] in (levels or DEPTHS[1:])
             and meta["id"] not in recent and _day(meta.get("read")) < today]
    picked = random.Random(run_id).sample(notes, min(count, len(notes)))
    _write(root, rows + [{"date": today.isoformat(), "run": run_id, "item": meta["id"], "level": meta["depth"],
                          "read": meta.get("read", ""), "result": "open", "what": ""} for meta in picked])
    return [meta["id"] for meta in picked]


def record(root, run_id, results):
    """Fill in results as (item, result, what). Nothing changes if one line is wrong."""
    rows = load_audits(root)
    mine = {row["item"]: row for row in rows if row["run"] == run_id}
    for item, result, what in results:
        if item not in mine:
            raise ValueError(f"{item} was not drawn for an audit in this run")
        if result not in RESULTS:
            raise ValueError(f"{item}: {result!r} must be one of {', '.join(RESULTS)}")
        if result != "right" and not what:
            raise ValueError(f"{item}: say what was wrong or closed")
        mine[item].update(result=result, what=what)
    _write(root, rows)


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
