"""One id for each paper, project or page, so nothing is stored twice."""
import datetime
import hashlib
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit

from scripts.pearl.files import read_table, safe_name, table, write_text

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
    digest = hashlib.sha256(rest.encode("utf-8")).hexdigest()[:6]
    if source == "arxiv":
        return folder / f"{safe_name(rest)}.md"
    if source == "github":
        owner, _, name = rest.partition("/")
        name = f"{safe_name(owner)}--{safe_name(name)}"
        return folder / (f"{name}.md" if len(name) <= 90 else f"{name[:80].rstrip('-._')}-{digest}.md")
    return folder / f"{safe_name(rest)[:80].rstrip('-._')}-{digest}.md"


def _file_for(item):
    kind = item.get("kind") or KINDS[item["id"].partition(":")[0]]
    if not item.get("date"):
        return FOLDER / f"{kind}-undated.md"
    year, week, _ = datetime.date.fromisoformat(item["date"][:10]).isocalendar()
    return FOLDER / f"{kind}-{year}-w{week:02d}.md"


def _read(path):
    kind = path.name.rsplit("-", 2 if path.stem[-3:-2] == "w" else 1)[0]
    found = {}
    for item in read_table(path.read_text("utf-8"), COLUMNS):
        item["topics"] = [topic for topic in item["topics"].split(", ") if topic]
        found[item["id"]] = {**item, "kind": kind}
    return found


def _write(path, items):
    rows = sorted(items.values(), key=lambda item: (item.get("date", ""), item["id"]))
    write_text(path, f"# Catalogue: {path.stem}\n\n{table(COLUMNS, rows)}")


def load_catalogue(root):
    found = {}
    for path in sorted((Path(root) / FOLDER).glob("*-*.md")):
        found.update(_read(path))
    return found


def same_title(root, title):
    """The id of a catalogued item with this title. One paper can have an arXiv number and a DOI."""
    def plain(text):
        return re.sub(r"\W+", "", text.lower())

    if len(plain(title)) < 15:  # titles such as "Pricing" say nothing
        return None
    return next((item for item, found in load_catalogue(root).items() if plain(found["title"]) == plain(title)), None)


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
