"""What each run did, and what comes next."""
import datetime
import hashlib
import re
import secrets
import zoneinfo
from pathlib import Path

from scripts.pearl.files import read_page, read_table, table, write_page, write_text

RUNS = Path("ledger/runs")
QUEUE = Path("ledger/queue.md")
COLUMNS = ["id", "reason", "what", "added"]
FINAL = ("finished", "stopped", "interrupted")
QUEUE_HEAD = """# Queue

What to work on next. Runs take the lowest reason number first, then the oldest.

| Reason | Meaning |
|---|---|
| 1 | Something new contradicts a conclusion people may rely on, or saved work needs attention |
| 2 | A test question failed |
| 3 | Evidence is missing for a sample or an open hypothesis |
| 4 | An important topic is weak or not started |
| 5 | A page is past its review date |

"""


def stamp(now):
    return now.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def new_run_id(task, now):
    local = now.astimezone(zoneinfo.ZoneInfo("Australia/Brisbane"))
    return f"{local:%Y-%m-%d-%H%M}-{task}-{secrets.token_hex(2)}"


def run_file(root, run_id):
    return Path(root) / RUNS / f"{run_id}.md"


def _read_queue(root):
    path = Path(root) / QUEUE
    if not path.exists():
        return {}
    return {row["id"]: {**row, "reason": int(row["reason"])} for row in read_table(path.read_text("utf-8"), COLUMNS)}


def _write_queue(root, queue):
    rows = sorted(queue.values(), key=lambda row: (row["reason"], row["added"], row["id"]))
    write_text(Path(root) / QUEUE, QUEUE_HEAD + table(COLUMNS, rows))


def put(root, item):
    if item["reason"] not in range(1, 6):
        raise ValueError(f"reason must be 1 to 5, not {item['reason']}")
    queue = _read_queue(root)
    if item["id"] in queue and queue[item["id"]]["reason"] <= item["reason"]:
        return
    queue[item["id"]] = {column: item[column] for column in COLUMNS}
    _write_queue(root, queue)


def take(root, count, kinds=None):
    """The next items. `kinds` keeps only ids that start with them, in that order, but reason 1 always comes through."""
    def rank(row):
        kind = row["id"].partition(":")[0]
        place = kinds.index(kind) if kinds and kind in kinds else -1
        return row["reason"], place, row["added"], row["id"]

    rows = [row for row in _read_queue(root).values()
            if not kinds or row["reason"] == 1 or row["id"].partition(":")[0] in kinds]
    return sorted(rows, key=rank)[:count]


def start_run(root, run_id, task, minutes, items, now):
    path = run_file(root, run_id)
    write_page(path, {"run": run_id, "task": task, "status": "running", "started": stamp(now), "minutes": minutes,
                      "planned": list(items), "done": []}, f"# Run {run_id}\n\n## What happened\n\n")
    return path


def _append(root, run_id, line, **changes):
    path = run_file(root, run_id)
    meta, body = read_page(path)
    meta.update(changes)
    write_page(path, meta, body + line + "\n")


def log_item(root, run_id, item, result):
    done = read_page(run_file(root, run_id))[0]["done"]
    _append(root, run_id, f"- **{item}:** {' '.join(result.split())}", done=[*done, item])
    queue = _read_queue(root)
    if queue.pop(item, None):
        _write_queue(root, queue)


def _queue_gap(root, run_id, reason, what, day):
    # The id comes from the text, so recording the same gap twice makes one entry.
    digest = hashlib.sha256(what.encode("utf-8")).hexdigest()[:6]
    put(root, {"id": f"gap:{run_id}-{digest}", "reason": reason, "what": what, "added": day})


def note_gap(root, run_id, reason, what, now):
    what = " ".join(what.split())
    _queue_gap(root, run_id, reason, what, stamp(now)[:10])
    _append(root, run_id, f"- **Gap found (reason {reason}):** {what}")


def plan_more(root, run_id, items):
    path = run_file(root, run_id)
    meta, body = read_page(path)
    meta["planned"] = [*meta["planned"], *(item for item in items if item not in meta["planned"])]
    write_page(path, meta, body)


def replay_run(root, run_id):
    """Bring the queue up to date with a run file that was rescued: drop what it did, add the gaps it found."""
    path = run_file(root, run_id)
    if not path.exists():
        return
    meta, body = read_page(path)
    _write_queue(root, {name: row for name, row in _read_queue(root).items() if name not in meta["done"]})
    for reason, what in re.findall(r"^- \*\*Gap found \(reason (\d)\):\*\* (.+)$", body, re.MULTILINE):
        _queue_gap(root, run_id, int(reason), what, meta["started"][:10])


def finish_run(root, run_id, status, next_items, now):
    if status not in FINAL:
        raise ValueError(f"status must be one of {FINAL}, not {status!r}")
    meta, _ = read_page(run_file(root, run_id))
    left = [item for item in meta["planned"] if item not in meta["done"]]
    queued = _read_queue(root)
    for item in left:
        if item in queued:
            continue
        put(root, {"id": item, "reason": 3, "what": f"Not finished in run {run_id}", "added": stamp(now)[:10]})
    following = [*(f"- {item} (not finished)" for item in left), *(f"- {item}" for item in next_items)]
    _append(root, run_id, "\n## What comes next\n\n" + ("\n".join(following) or "Nothing beyond the queue."),
            status=status, finished=stamp(now))


def close_dead_runs(root, active, now):
    closed = []
    for path in sorted((Path(root) / RUNS).glob("*.md")):
        meta = read_page(path)[0]
        if meta.get("status") == "running" and meta["run"] != active:
            finish_run(root, meta["run"], "interrupted", [], now)
            closed.append(meta["run"])
    return closed
