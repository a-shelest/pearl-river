"""What each run did, and what comes next."""
import datetime
import hashlib
import re
import secrets
import zoneinfo
from pathlib import Path

from scripts.pearl.files import read_cells, read_page, read_table, safe_name, table, write_page, write_text

RUNS = Path("ledger/runs")
QUEUE = Path("ledger/queue.md")
RESCUED = Path("ledger/rescued.md")
RESCUED_COLUMNS = ["branch", "commit", "brought in"]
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


def _local(now):
    return now.astimezone(zoneinfo.ZoneInfo("Australia/Brisbane"))


def local_date(now):
    """The date for pages. The machines that do the research are usually still on the day before."""
    return _local(now).date().isoformat()


def new_run_id(task, now):
    local = _local(now)
    return f"{local:%Y-%m-%d-%H%M}-{task}-{secrets.token_hex(2)}"


def run_file(root, run_id):
    return Path(root) / RUNS / f"{run_id}.md"


def _read_queue(root):
    """People edit this file too, so an odd row is repaired and kept. It never stops a run."""
    path = Path(root) / QUEUE
    text = path.read_text("utf-8") if path.exists() else ""
    rows = [cells for cells in read_cells(text.partition("| " + " | ".join(COLUMNS) + " |")[2]) if any(cells)]
    queue = {}
    for cells in rows:
        row = dict(zip(COLUMNS, cells)) if len(cells) == len(COLUMNS) else {"what": " ".join(cells)}
        what = row.get("what") or row.get("id", "")
        row = {"id": row.get("id") or f"note:{safe_name(what)[:60]}", "what": what, "added": row.get("added", ""),
               "reason": int(row["reason"]) if row.get("reason") in ("1", "2", "3", "4", "5") else 4}
        queue[row["id"]] = row
    return queue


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


def drop(root, names):
    _write_queue(root, {name: row for name, row in _read_queue(root).items() if name not in names})


def take(root, count, kinds=None, first=()):
    """The next items. `kinds` keeps only ids that start with them, in that order, but reason 1 always comes through.

    Items in `first` come before everything except reason 1.
    """
    def rank(row):
        kind = row["id"].partition(":")[0]
        place = kinds.index(kind) if kinds and kind in kinds else -1
        return row["reason"] != 1, row["id"] not in first, row["reason"], place, row["added"], row["id"]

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


def note_gap(root, run_id, reason, what, now, name=None):
    """Without a name, the id comes from the text, so the same gap found by many runs stays one item."""
    what = " ".join(what.split())
    name = name or f"gap:{hashlib.sha256(what.lower().encode('utf-8')).hexdigest()[:8]}"
    put(root, {"id": name, "reason": reason, "what": what, "added": local_date(now)})
    _append(root, run_id, f"- **Gap found (reason {reason}, {name}):** {what}")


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
    drop(root, meta["done"])
    found = local_date(datetime.datetime.fromisoformat(meta["started"]))
    for reason, name, what in re.findall(r"^- \*\*Gap found \(reason (\d), (\S+)\):\*\* (.+)$", body, re.MULTILINE):
        if name not in meta["done"]:
            put(root, {"id": name, "reason": int(reason), "what": what, "added": found})


def rescued(root):
    """Rescue branches that are already on main, as (branch, commit)."""
    path = Path(root) / RESCUED
    rows = read_table(path.read_text("utf-8"), RESCUED_COLUMNS) if path.exists() else []
    return {(row["branch"], row["commit"]) for row in rows}


def remember_rescue(root, branch, commit, now):
    path = Path(root) / RESCUED
    rows = read_table(path.read_text("utf-8"), RESCUED_COLUMNS) if path.exists() else []
    rows.append({"branch": branch, "commit": commit, "brought in": local_date(now)})
    write_text(path, "# Rescued work\n\nBranches whose work is already on `main`. Runs skip them if GitHub did not delete "
               "them.\n\n" + table(RESCUED_COLUMNS, rows))


def finish_run(root, run_id, status, next_items, now, changed=None, problems=None):
    """Items this run did not reach are still in the queue, unless another run finished them."""
    if status not in FINAL:
        raise ValueError(f"status must be one of {FINAL}, not {status!r}")
    meta, _ = read_page(run_file(root, run_id))
    queued = _read_queue(root)
    left = [item for item in meta["planned"] if item not in meta["done"] and item in queued]
    if status != "interrupted":  # it had its turn, so items of the same reason that waited longer go first
        for item in left:
            if queued[item]["reason"] != 1:
                queued[item]["added"] = max(queued[item]["added"], local_date(now))
        _write_queue(root, queued)
    parts = []
    if changed is not None:
        parts.append(_section("Pages changed", changed, "None."))
    if problems is not None:
        parts.append(_section("Checks", problems, "All checks passed."))
    parts.append(_section("What comes next", [*(f"{item} (not finished)" for item in left), *next_items],
                          "Nothing beyond the queue."))
    _append(root, run_id, "\n" + "\n".join(parts).rstrip("\n"), status=status, finished=stamp(now))


def _section(title, lines, otherwise):
    return f"## {title}\n\n" + ("".join(f"- {line}\n" for line in lines) or f"{otherwise}\n")


def close_dead_runs(root, active, now):
    closed = []
    for path in sorted((Path(root) / RUNS).glob("*.md")):
        meta = read_page(path)[0]
        if meta.get("status") == "running" and meta["run"] != active:
            finish_run(root, meta["run"], "interrupted", [], now)
            closed.append(meta["run"])
    return closed


def cut_off(root, task):
    """The last run of this task and its unfinished items, if that run was interrupted."""
    runs = [read_page(path)[0] for path in (Path(root) / RUNS).glob("*.md")]
    last = max((meta for meta in runs if meta.get("task") == task), key=lambda meta: meta["started"], default={})
    if last.get("status") != "interrupted":
        return None, []
    return last["run"], [item for item in last["planned"] if item not in last["done"]]
