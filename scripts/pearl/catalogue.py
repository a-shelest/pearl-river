"""One id for each paper, project or page, so nothing is stored twice."""
import datetime
import hashlib
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit

from scripts.pearl.files import safe_name, write_text

FOLDER = Path("sources/catalogue")
COLUMNS = ["id", "title", "date", "url", "topics", "importance", "status"]
KINDS = {"arxiv": "papers", "github": "repos", "web": "articles"}
_ARXIV = re.compile(r"(?:arxiv\.org/(?:abs|pdf|html)/|doi\.org/10\.48550/arxiv\.)"
                    r"(\d{4}\.\d{4,5}|[a-z.-]+/\d{7})(?:v\d+)?", re.IGNORECASE)
_NOT_OWNERS = {"topics", "search", "trending", "orgs", "features", "about", "marketplace", "collections",
               "resources", "settings", "sponsors", "enterprise", "login", "apps"}
_TRACKING = re.compile(r"utm_.*|ref|ref_src|fbclid|gclid|mc_cid|mc_eid", re.IGNORECASE)


def item_id(url):
    paper = _ARXIV.search(url)
    if paper:
        return f"arxiv:{paper.group(1).lower()}"
    parts = urlsplit(url if "//" in url else f"https://{url}")
    host = (parts.hostname or "").removeprefix("www.")
    path = parts.path.rstrip("/")
    names = [name for name in path.split("/") if name]
    if host == "github.com" and len(names) >= 2 and names[0].lower() not in _NOT_OWNERS:
        return f"github:{names[0]}/{names[1].removesuffix('.git')}".lower()
    query = urlencode([pair for pair in parse_qsl(parts.query) if not _TRACKING.fullmatch(pair[0])])
    return f"web:{host}{path}" + (f"?{query}" if query else "")


def note_path(item, kind=None):
    source, _, rest = item.partition(":")
    folder = Path("sources") / (kind or KINDS[source])
    if source == "arxiv":
        return folder / f"{safe_name(rest)}.md"
    if source == "github":
        owner, _, name = rest.partition("/")
        return folder / f"{safe_name(owner)}--{safe_name(name)}.md"
    digest = hashlib.sha256(rest.encode("utf-8")).hexdigest()[:6]
    return folder / f"{safe_name(rest)[:80].rstrip('-._')}-{digest}.md"


def _file_for(item):
    kind = item.get("kind") or KINDS[item["id"].partition(":")[0]]
    if not item.get("date"):
        return FOLDER / f"{kind}-undated.md"
    year, week, _ = datetime.date.fromisoformat(item["date"][:10]).isocalendar()
    return FOLDER / f"{kind}-{year}-w{week:02d}.md"


def _cell(value):
    text = ", ".join(value) if isinstance(value, list) else str(value)
    return " ".join(text.split()).replace("\\", "\\\\").replace("|", "\\|")


def _cells(line):
    cells, current, escaped = [], "", False
    for letter in line.strip()[1:-1]:
        if escaped:
            current, escaped = current + letter, False
        elif letter == "\\":
            escaped = True
        elif letter == "|":
            cells.append(current.strip())
            current = ""
        else:
            current += letter
    return [*cells, current.strip()]


def _read(path):
    kind = path.name.rsplit("-", 2 if path.stem[-3:-2] == "w" else 1)[0]
    found = {}
    for line in path.read_text("utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = _cells(line)
        if len(cells) != len(COLUMNS) or cells[0] == "id" or set(cells[0]) == {"-"}:
            continue
        item = dict(zip(COLUMNS, cells))
        item["topics"] = [topic for topic in item["topics"].split(", ") if topic]
        found[item["id"]] = {**item, "kind": kind}
    return found


def _write(path, items):
    rows = ["| " + " | ".join(_cell(item.get(column, "")) for column in COLUMNS) + " |"
            for item in sorted(items.values(), key=lambda item: (item.get("date", ""), item["id"]))]
    write_text(path, "\n".join([f"# Catalogue: {path.stem}", "", "| " + " | ".join(COLUMNS) + " |",
                                "|" + "---|" * len(COLUMNS), *rows, ""]))


def load_catalogue(root):
    found = {}
    for path in sorted((Path(root) / FOLDER).glob("*-*.md")):
        found.update(_read(path))
    return found


def add_items(root, items):
    root, seen, new, known, files = Path(root), set(load_catalogue(root)), [], [], {}
    for item in items:
        if item["id"] in seen:
            known.append(item["id"])
            continue
        seen.add(item["id"])
        new.append(item["id"])
        path = root / _file_for(item)
        if path not in files:
            files[path] = _read(path) if path.exists() else {}
        files[path][item["id"]] = item
    for path, contents in files.items():
        _write(path, contents)
    return new, known


def update_item(root, item, **changes):
    for path in sorted((Path(root) / FOLDER).glob("*-*.md")):
        contents = _read(path)
        if item in contents:
            contents[item].update(changes)
            _write(path, contents)
            return
    raise KeyError(item)
