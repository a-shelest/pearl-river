"""Checks at the end of a run, and the index pages that are built from the files."""
import datetime
import re
from pathlib import Path

from scripts.pearl.catalogue import COLUMNS, FOLDER, load_catalogue, note_path
from scripts.pearl.files import load_config, name_problem, read_cells, read_page, read_table, table, write_text
from scripts.pearl.ledger import QUEUE, RUNS

STATUSES = ["Answered", "Partial", "Pointers only", "Not started"]
NOTE_FOLDERS = [f"sources/{kind}" for kind in ("papers", "repos", "articles", "courses")]
PAGE_FOLDERS = ["topics", "practice", "projects", "companies", "industries"]
INDEXED = [*PAGE_FOLDERS, "hypotheses", *NOTE_FOLDERS, str(FOLDER)]
NOTE_FIELDS = ["id", "url", "published", "read", "depth", "grade", "topics"]
DEPTHS = ["L1", "L2", "L3", "L4"]  # what each level means is in AGENTS.md
CRITICAL = ("L3", "L4")
CLAIM_CHECK = ["Measured", "Compared with", "Size of the effect", "Typical or best", "Sample and chance", "Costs", "End result",
               "Holds for", "Cause or link", "Version", "Where"]
CONFIRMED, CONFIRMED_COLUMNS = "Confirmed findings", ["Finding", "Confirmed by", "Where", "Why independent"]
HIGH, HIGH_COLUMNS = "Why confidence is high", ["Recommendation", "Reviewed source", "What it shows", "Holds for"]
BEST_FIT = Path("best-fit.md")
BEST_FIT_COLUMNS = ["Job", "Default choice", "Choose something else when", "Evidence", "Reviewed"]
LESSONS = Path("ledger/lessons.md")
LESSON_FIELDS = ["Observation", "Change", "Expected benefit", "Baseline", "Validation", "Success criterion", "Status"]
LESSON_STATUSES = ["Proposed", "Approved", "Testing", "Validated", "Rejected"]
NOTE_SECTIONS = ["What the source says", "What we conclude", "Limits"]
TOPIC_FIELDS = ["status", "confidence", "applies_to", "tested", "reviewed", "next_review", "independent_sources",
                "disagreement"]
TOPIC_SECTIONS = ["Short answer", "What is known", "Open questions", "Sources"]
HYPOTHESIS_FIELDS = ["status", "job", "opened", "result_expires"]
HYPOTHESIS_SECTIONS = ["Null hypothesis", "What would disprove it", "Evidence it came from", "Evidence for", "Evidence against", "History"]
BEST_CHOICE = "Best choice for each type of job"
_SAYS_HIGH = re.compile(r"\bhigh confidence\b|\bconfidence is high\b", re.IGNORECASE)
_LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
_PLACE = re.compile(r"\b(table|figure|fig|section|sec|page|p|pp|appendix|abstract|chapter|paragraph|heading|line|equation)\b|§"
                    r"|does not apply", re.IGNORECASE)
_CODE = re.compile(r"^```.*?^```[^\n]*$|`[^`\n]*`", re.MULTILINE | re.DOTALL)


# Reading a page

def _sections(body):
    parts = re.split(r"^## +(.+?) *$", body, flags=re.MULTILINE)
    return {name: text.strip() for name, text in zip(parts[1::2], parts[2::2])}


def _title(body, path):
    found = re.search(r"^# +(.+)$", body, re.MULTILINE)
    return found.group(1).strip() if found else path.stem


def _links(path, text):
    """Links to other files here, as (address as written, file, heading)."""
    found = []
    for _, address in _LINK.findall(_CODE.sub("", text)):
        if not re.match(r"[a-z][a-z0-9+.-]*:", address, re.IGNORECASE):
            name, _, heading = address.partition("#")
            found.append((address, (path.parent / name).resolve() if name else path.resolve(), heading))
    return found


def _headings(path):
    lines = re.findall(r"^#+ +(.+?) *$", _CODE.sub("", path.read_text("utf-8")), re.MULTILINE)
    return {re.sub(r"[^\w\- ]", "", _LINK.sub(r"\1", line).lower()).replace(" ", "-") for line in lines}


def note_links(root, path, text):
    folders = [(root / folder).resolve() for folder in NOTE_FOLDERS]
    return {file for _, file, _ in _links(path, text) if file.parent in folders and file.name != "index.md"}


def links_to_pages(path, text):
    return {file for _, file, _ in _links(path, text) if file.suffix == ".md"}


def _answer(text, name):
    """What stands behind a label such as `- **Costs:** none given`."""
    found = re.search(rf"^- \*\*{re.escape(name)}:\*\*(.*(?:\n[ \t]+\S.*)*)", text, re.MULTILINE)
    return " ".join(found.group(1).split()) if found else ""


def _claims(text):
    """Each bullet, table row or paragraph is one claim."""
    claims, rows = [], 0
    for line in text.splitlines():
        line, rows = line.rstrip(), rows + 1 if line.startswith("|") else 0
        if not line or line.startswith("#") or 0 < rows <= 2:
            claims.append("")
        elif rows or re.match(r"\s*(?:[-*]|\d+\.) ", line) or not claims:
            claims.append(line.strip())
        else:
            claims[-1] = f"{claims[-1]} {line.strip()}".strip()
    return [claim for claim in claims if claim and claim != "Nothing yet."]


def _is_date(value):
    try:
        return bool(datetime.date.fromisoformat(str(value)))
    except ValueError:
        return False


# Rules for one page. Each returns a list of problems.

def _basics(meta, sections, fields, needed):
    problems = [f"needs {field} at the top" for field in fields if meta.get(field) in (None, "", [])]
    return problems + [f"needs text under '{name}'" for name in needed if not sections.get(name)]


def _dates(meta, *fields, other=()):
    return [f"{field} must be a date such as 2026-01-31, not {meta[field]!r}" for field in fields
            if meta.get(field) and meta[field] not in other and not _is_date(meta[field])]


def _one_of(meta, field, allowed):
    value = meta.get(field)
    return [f"{field} must be one of {', '.join(allowed)}, not {value!r}"] if value and value not in allowed else []


def _rows(text, columns, name):
    """The rows of the table that a section needs, and what is missing in it."""
    rows = read_table(text, columns)
    missing = [f"'{name}' needs {column} in every row" for column in columns if any(not row[column] for row in rows)]
    return rows, missing if rows else [f"needs the section '{name}' with the columns {', '.join(columns)}"]


def _confirmed(root, path, text):
    """Each finding names a reviewed note that found the same, where it says so, and why the two are independent."""
    rows, problems = _rows(text, CONFIRMED_COLUMNS, CONFIRMED)
    for row in rows:
        others = note_links(root, path, row["Confirmed by"])
        if path.resolve() in others:
            problems.append("a note cannot confirm itself")
        elif not others:
            problems.append(f"'{CONFIRMED}' needs a link to a note under Confirmed by")
        problems += [f"{other.name} is not reviewed critically (L3), so it cannot confirm a finding"
                     for other in sorted(others - {path.resolve()}) if _meta(other).get("depth") not in CRITICAL]
        if row["Where"] and not _PLACE.search(row["Where"]):
            problems.append("Where needs the place in the confirming source, such as Table 2 or p. 5")
    return problems


def _check_high(root, path, meta, sections):
    """High confidence belongs to one recommendation, and rests on reviewed evidence for that one."""
    claimed, unclear = _claims_high(root, path, meta, sections)
    if not claimed and not unclear and not sections.get(HIGH):
        return []
    rows, problems = _rows(sections.get(HIGH, ""), HIGH_COLUMNS, HIGH)
    problems += [f"high confidence does not say for which job: {text[:80]}" for text in unclear]
    if rows:
        problems += [f"'{HIGH}' has no row for {job}" for job in sorted(claimed - {row["Recommendation"] for row in rows})]
    known = note_links(root, path, sections.get("What is known", ""))
    for row in rows:
        if row["Recommendation"] and row["Recommendation"] not in claimed:
            problems.append(f"'{HIGH}' has a row for {row['Recommendation']}, but nothing claims high confidence for it")
        notes = note_links(root, path, row["Reviewed source"])
        if not notes:
            problems.append(f"'{HIGH}' needs a link to a note in every row")
        for note in sorted(notes):
            source = _meta(note)
            if source.get("depth") not in CRITICAL:
                problems.append(f"{note.name} is not reviewed critically (L3), so it cannot support high confidence")
            elif source.get("grade") not in ("A", "B"):
                problems.append(f"{note.name} is not graded A or B, so it cannot support high confidence")
            elif note not in known:
                problems.append(f"{note.name} supports high confidence, but no line under 'What is known' uses it")
    return problems


def _choices(text):
    """The best choices of a page as (job, what is said, whether a column says high). The job is None if it is not clear."""
    found, header, last = [], [], ""
    for line in re.sub(r"\*Changed on [^*]*\*", "", text).splitlines():
        if line.startswith("|"):
            cells = read_cells(line)
            if cells and not last.startswith("|"):
                header = [cell.lower() for cell in cells[0]]
            elif cells:
                column = dict(zip(header, cells[0])).get("confidence", "")
                found.append((_LINK.sub(r"\1", cells[0][0]), line, column.lower().startswith("high")))
        elif line.strip():
            name = re.match(r"(?:[-*] )?\*\*(.+?)[.:]?\*\*|Default for (.+?):", line)
            found.append(((name.group(1) or name.group(2)) if name else None, line, False))
        last = line
    jobs = {job for job, _, _ in found if job}
    return [(job or (next(iter(jobs)) if len(jobs) == 1 else None), said, high) for job, said, high in found]


def _best_fit_high(root):
    """Rows of the list of best choices that claim high confidence."""
    path = root / BEST_FIT
    rows = read_table(path.read_text("utf-8"), BEST_FIT_COLUMNS) if path.exists() else []
    return [row for row in rows if _SAYS_HIGH.search(row["Default choice"])]


def _claims_high(root, path, meta, sections):
    """Every recommendation of this page that claims high confidence, here or in the list, and claims that name none."""
    choices = [(job, said) for job, said, high in _choices(sections.get(BEST_CHOICE, "")) if high or _SAYS_HIGH.search(said)]
    claimed = {job for job, _ in choices if job}
    if meta.get("confidence") == "high" or _SAYS_HIGH.search(sections.get("Short answer", "")):
        claimed.add("Short answer")
    claimed |= {_LINK.sub(r"\1", row["Job"]) for row in _best_fit_high(root)
                if path.resolve() in links_to_pages(root / BEST_FIT, row["Job"])}
    return claimed, [said for job, said in choices if not job]


def _check_best_fit(root, path, meta, sections, catalogue):
    """A row with high confidence names a source that its page gives as the reason for this very job."""
    problems = []
    for row in _best_fit_high(root):
        job, reasons = _LINK.sub(r"\1", row["Job"]), set()
        for page in links_to_pages(path, row["Job"]):
            if page.exists():
                text = _sections(read_page(page)[1]).get(HIGH, "")
                for reason in read_table(text, HIGH_COLUMNS):
                    if reason["Recommendation"] == job:
                        reasons |= note_links(root, page, reason["Reviewed source"])
        if not reasons & note_links(root, path, row["Evidence"]):
            problems.append(f"{job}: high confidence needs a source that its page names for this job under '{HIGH}'")
    return problems


def _check_note(root, path, meta, sections, catalogue):
    problems = _basics(meta, sections, NOTE_FIELDS, NOTE_SECTIONS)
    problems += _one_of(meta, "grade", ["A", "B", "C", "D"]) + _one_of(meta, "depth", DEPTHS)
    problems += _dates(meta, "published", "read", other=("unknown",))
    if meta.get("url") and not re.match(r"https?://\S+$", str(meta["url"])):
        problems.append("url must be a full web address")
    item = meta.get("id")
    if meta.get("depth") in CRITICAL:
        check = sections.get("Claim check", "")
        problems += ([f"{meta['depth']} needs an answer under 'Claim check' for {name}" for name in CLAIM_CHECK
                      if not _answer(check, name)] if check else [f"{meta['depth']} needs the section 'Claim check'"])
        where = _answer(check, "Where")
        if where and not _PLACE.search(where):
            problems.append("Where needs the places in the source, such as Table 2 or p. 5, or 'does not apply'")
    if meta.get("depth") == "L4" or sections.get(CONFIRMED):
        problems += _confirmed(root, path, sections.get(CONFIRMED, ""))
    if item and item not in catalogue:
        problems.append(f"{item} is not in the catalogue")
    if item and re.match(r"(arxiv|github|web):", item) and path.name != note_path(item).name:
        problems.append(f"the note for {item} belongs in {note_path(item).name}")
    return problems


def _check_topic(root, path, meta, sections, catalogue):
    status = meta.get("status")
    if status == "Not started":
        return []
    problems = _basics(meta, sections, TOPIC_FIELDS, TOPIC_SECTIONS if status in ("Answered", "Partial") else [])
    problems += _one_of(meta, "status", STATUSES) + _one_of(meta, "confidence", ["low", "medium", "high"])
    problems += _dates(meta, "reviewed", "next_review")
    known, look = sections.get("What is known", ""), sections.get("Where to look next", "")
    for claim in _claims(known):
        if not note_links(root, path, claim):
            problems.append(f"a claim has no link to a note: {claim[:80]}")
    notes = note_links(root, path, "\n".join(sections.values()))
    independent = meta.get("independent_sources", 0)
    if not isinstance(independent, int) or independent > len(notes):
        problems.append(f"independent_sources is {independent}, but the page links to {len(notes)} notes")
    elif status == "Answered" and independent < 3:
        problems.append("Answered needs at least three independent sources")
    elif status == "Answered":
        read = [meta for meta in map(_meta, notes) if meta.get("depth") in DEPTHS[1:]]
        if len(read) < 3:
            problems.append(f"Answered needs at least three sources read beyond the summary, not {len(read)}")
        elif not any(meta.get("grade") in ("A", "B") for meta in read):
            problems.append("Answered needs at least one strong source, graded A or B and read beyond the summary")
    problems += _check_high(root, path, meta, sections)
    if status == "Pointers only":
        pointers = [claim for claim in _claims(look) if _LINK.search(claim)]
        if not pointers:
            problems.append("needs links under 'Where to look next'")
        for claim in pointers:
            if len(re.findall(r"\w+", _LINK.sub("", claim))) < 3:
                problems.append(f"a link does not say what it answers: {claim[:80]}")
    return problems


def _meta(note):
    try:
        return read_page(note)[0]
    except (OSError, ValueError):
        return {}


def _check_hypothesis(root, path, meta, sections, catalogue):
    problems = _basics(meta, sections, HYPOTHESIS_FIELDS, HYPOTHESIS_SECTIONS)
    problems += _one_of(meta, "status", ["open", "supported", "rejected"])
    problems += _dates(meta, "opened") + _dates(meta, "result_expires", other=("none",))
    origin = note_links(root, path, sections.get("Evidence it came from", ""))
    proof = note_links(root, path, sections.get("Evidence for", ""))
    for note in sorted(origin & proof):
        problems.append(f"{note.name} suggested the hypothesis, so it cannot also be evidence for it")
    if meta.get("status") == "supported":
        if not proof - origin:
            problems.append("supported needs new notes under 'Evidence for'")
        if meta.get("result_expires") == "none":
            problems.append("a supported result needs a date in result_expires")
    return problems


def _check_lessons(root, path, meta, sections, catalogue):
    problems = []
    for name, text in re.findall(r"^### (L-\d{3})[^\n]*\n(.*?)(?=^##|\Z)", path.read_text("utf-8"), re.MULTILINE | re.DOTALL):
        problems += [f"{name} needs {field}" for field in LESSON_FIELDS if not _answer(text, field)]
        status = re.match(r"\w*", _answer(text, "Status")).group()
        if status and status not in LESSON_STATUSES:
            problems.append(f"{name}: its status must start with one of {', '.join(LESSON_STATUSES)}")
        if status in ("Validated", "Rejected") and not _answer(text, "Result"):
            problems.append(f"{name} needs Result, because it is {status.lower()}")
    return problems


def _rules_for(path):
    folder = path.as_posix()
    if path in (LESSONS, BEST_FIT):
        return _check_lessons if path == LESSONS else _check_best_fit
    if path.suffix != ".md" or path.name == "index.md":
        return None
    if any(folder.startswith(f"{name}/") for name in NOTE_FOLDERS):
        return _check_note
    if any(folder.startswith(f"{name}/") for name in PAGE_FOLDERS):
        return _check_topic
    return _check_hypothesis if folder.startswith("hypotheses/") else None


# Rules for the whole knowledge base

def pages(root):
    """Every page that has rules, wherever it came from. This also finds what an interrupted run never checked."""
    return [path for path in _pages(Path(root)) if _rules_for(path)]


def _pages(root):
    skipped = {"docs", "templates", "tests", "scripts"}
    found = (path.relative_to(root) for path in root.rglob("*.md"))
    return sorted(path for path in found if path.parts[0] not in skipped and not path.parts[0].startswith("."))


def _written_by_scripts(path):
    """These hold titles and results as plain text, where [x](y) may not be a link."""
    return path.is_relative_to(FOLDER) or path.is_relative_to(RUNS) or path == QUEUE


def _broken_links(root):
    problems, headings = [], {}
    for page in _pages(root):
        if _written_by_scripts(page):
            continue
        for address, file, heading in _links(root / page, (root / page).read_text("utf-8")):
            if not file.exists() or not file.is_relative_to(root.resolve()):
                problems.append(f"{page.as_posix()}: broken link {address}")
            elif heading and file.suffix == ".md":
                if file not in headings:
                    headings[file] = _headings(file)
                if heading not in headings[file]:
                    problems.append(f"{page.as_posix()}: broken link {address}")
    return problems


def _catalogued_twice(root):
    seen, problems = {}, []
    for path in sorted((root / FOLDER).glob("*-*.md")):
        for row in read_table(path.read_text("utf-8"), COLUMNS):
            if row["id"] in seen:
                problems.append(f"{FOLDER.as_posix()}/{path.name}: {row['id']} is catalogued twice, "
                                f"also in {seen[row['id']]}")
            seen.setdefault(row["id"], path.name)
    return problems


def _too_many_open(root):
    most = load_config(root)["max_open_hypotheses"]
    is_open = 0
    for path in (root / "hypotheses").glob("*.md"):
        try:
            is_open += read_page(path)[0].get("status") == "open"
        except ValueError:
            continue  # reported with the page itself
    return [f"hypotheses: {is_open} are open, and the most is {most}"] if is_open > most else []


def final_checks(root, paths):
    """Problems in these files, and in the knowledge base as a whole."""
    root, problems = Path(root), []
    catalogue = load_catalogue(root)
    for path in sorted(set(map(Path, paths))):
        if not (root / path).exists():
            continue
        found = [name_problem(path)] if name_problem(path) else []
        rules = _rules_for(path)
        if rules:
            try:
                meta, body = read_page(root / path)
                found += rules(root, root / path, meta, _sections(body), catalogue)
            except ValueError as error:
                found.append(str(error))
        problems += [f"{path.as_posix()}: {problem}" for problem in found]
    return problems + _broken_links(root) + _catalogued_twice(root) + _too_many_open(root)


# Index pages

def _cell_link(title, address):
    return f"[{re.sub(r'[\[\]]', '', title)}]({address})"


def _describe(path):
    """Title and front matter. A page that cannot be read still gets a line."""
    try:
        meta, body = read_page(path)
    except ValueError:
        return path.stem, {}
    return _title(body, path), meta


def _index_columns(folder):
    if folder.startswith("sources/"):
        return ["published", "grade", "topics"]
    if folder.startswith("hypotheses"):
        return ["status", "job", "opened"]
    return ["status", "confidence", "reviewed"]


def _folder_index(root, folder):
    relative = folder.relative_to(root).as_posix()
    pages = sorted(path for path in folder.glob("*.md") if path.name != "index.md")
    folders = sorted(path for path in folder.iterdir() if path.is_dir())
    parts = [f"# {relative.replace('/', ': ').replace('-', ' ').capitalize()}\n\nBuilt by `scripts/run.py`. Do not edit.\n"]
    if folders:
        rows = [{"folder": _cell_link(path.name, f"{path.name}/index.md"),
                 "pages": sum(1 for page in path.rglob("*.md") if page.name != "index.md")} for path in folders]
        parts.append(table(["folder", "pages"], rows))
    if relative == FOLDER.as_posix():
        rows = [{"list": _cell_link(path.stem, path.name),
                 "items": len(read_table(path.read_text("utf-8"), COLUMNS))} for path in pages]
        parts.append(table(["list", "items"], rows))
    elif pages:
        columns, rows = _index_columns(relative), []
        for path in pages:
            title, meta = _describe(path)
            rows.append({"page": _cell_link(title, path.name), **{name: meta.get(name, "") for name in columns}})
        parts.append(table(["page", *columns], rows))
    if len(parts) == 1:
        parts.append("Nothing here yet.\n")
    write_text(folder / "index.md", "\n".join(parts))


def _critical(root, path):
    return sum(_meta(note).get("depth") in CRITICAL for note in note_links(root, path, path.read_text("utf-8")))


def _coverage(root):
    rows, counts = [], dict.fromkeys(STATUSES, 0)
    for name in PAGE_FOLDERS:
        for path in sorted((root / name).rglob("*.md")):
            if path.name == "index.md":
                continue
            title, meta = _describe(path)
            status = meta.get("status", "")
            counts[status] = counts.get(status, 0) + 1
            rows.append({"page": _cell_link(title, path.relative_to(root).as_posix()), "status": status,
                         "confidence": meta.get("confidence", ""), "sources": meta.get("independent_sources", ""),
                         "reviewed critically": _critical(root, path),
                         "reviewed": meta.get("reviewed", ""), "next review": meta.get("next_review", "")})
    totals = table(["Status", "Pages"], [{"Status": name, "Pages": count} for name, count in counts.items() if name])
    listing = table(["page", "status", "confidence", "sources", "reviewed critically", "reviewed", "next review"],
                    rows)
    write_text(root / "coverage.md", "# Coverage\n\nEvery page and how complete it is. \"Reviewed critically\" counts "
               "its sources at level L3 or L4. Built by `scripts/run.py`. Do not edit."
               f"\n\n{totals}\n{listing}")


def _ledger_index(root):
    rows = []
    for path in sorted((root / RUNS).glob("*.md"), reverse=True):
        if path.name != "index.md":
            _, meta = _describe(path)
            rows.append({"run": _cell_link(path.stem, f"runs/{path.name}"), "task": meta.get("task", ""),
                         "status": meta.get("status", ""), "started (UTC)": meta.get("started", ""),
                         "finished (UTC)": meta.get("finished", ""), "items done": len(meta.get("done", []))})
    write_text(root / "ledger/index.md", "# Runs\n\nNewest first. Built by `scripts/run.py`. Do not edit.\n\n"
               + table(["run", "task", "status", "started (UTC)", "finished (UTC)", "items done"], rows))


def build_indexes(root):
    root = Path(root)
    for name in INDEXED:
        folder = root / name
        folder.mkdir(parents=True, exist_ok=True)
        for path in [folder, *sorted(path for path in folder.rglob("*") if path.is_dir())]:
            _folder_index(root, path)
    _ledger_index(root)
    _coverage(root)
