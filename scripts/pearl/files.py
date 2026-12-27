"""Pages with front matter, safe writing, and file names that work on every system."""
import hashlib
import json
import os
import re
import tempfile
import unicodedata
from pathlib import Path

RESERVED = {"con", "prn", "aux", "nul", *(f"com{n}" for n in range(1, 10)), *(f"lpt{n}" for n in range(1, 10))}
MAX_NAME = 100
ROOT_NAMES = {"README.md", "AGENTS.md", "CLAUDE.md", "LICENSE"}
INSTRUCTIONS = {"agents.md", "claude.md"}  # agents obey files with these names, in any folder and in any case
_PLAIN = re.compile(r"[A-Za-z][^\"\\\[\],#\n\r]*[^\"\\\[\],#\n\r:\s]|[A-Za-z]")
_INTEGER = re.compile(r"-?(0|[1-9]\d*)")


def _dump_text(text):
    if _PLAIN.fullmatch(text) and ": " not in text:
        return text
    return json.dumps(text, ensure_ascii=False)


def _dump_value(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, list)):
        raise TypeError(f"front matter holds text, whole numbers and lists of text, not {value!r}")
    if isinstance(value, int):
        return str(value)
    if isinstance(value, list):
        return "[" + ", ".join(_dump_text(str(item)) for item in value) + "]"
    return _dump_text(value)


def _split_list(text):
    decoder, items, rest = json.JSONDecoder(), [], text.strip()
    while rest:
        if rest.startswith('"'):
            item, end = decoder.raw_decode(rest)
            rest = rest[end:].lstrip()
        else:
            item, _, tail = rest.partition(",")
            item, rest = item.strip(), "," + tail if _ else ""
        items.append(item)
        rest = rest[1:].lstrip() if rest.startswith(",") else rest
    return items


def _load_value(text):
    text = text.strip()
    if text.startswith("[") and text.endswith("]"):
        return _split_list(text[1:-1])
    if text.startswith('"'):
        return json.loads(text)
    if _INTEGER.fullmatch(text):
        return int(text)
    return text


def parse_page(text):
    lines = text.replace("\r\n", "\n").split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return {}, "\n".join(lines)
    end = lines.index("---", 1)
    meta = {}
    for line in lines[1:end]:
        if line.strip():
            key, colon, value = line.partition(":")
            if not colon:
                raise ValueError(f"front matter line without a colon: {line!r}")
            meta[key.strip()] = _load_value(value)
    return meta, "\n".join(lines[end + 1:])


def read_page(path):
    return parse_page(Path(path).read_text("utf-8"))


def write_text(path, text):
    """Replace a file in one step, so a cut-off leaves the old file or the new one."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".writing-")
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as out:
            out.write(text)
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    except BaseException:
        os.unlink(temporary)
        raise


def write_page(path, meta, body):
    head = "".join(f"{key}: {_dump_value(value)}\n" for key, value in meta.items())
    if head or body.startswith("---"):
        head = f"---\n{head}---\n"
    write_text(path, head + body)


def safe_name(text):
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    name = re.sub(r"[^a-z0-9._]+", "-", plain)
    name = re.sub(r"-*\.-*", ".", name).strip("-._")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:8]
    if not name:
        return f"item-{digest}"
    if name.split(".")[0] in RESERVED:
        name = f"item-{name}"
    if len(name) > MAX_NAME:
        name = f"{name[:MAX_NAME - 9].rstrip('-._')}-{digest}"
    return name


def name_problem(path):
    """Why a file cannot have this name, or None. Names must work on Windows, where capitals do not count."""
    path = Path(path)
    if str(path) in ROOT_NAMES:
        return None
    if path.name.lower() in INSTRUCTIONS:
        return "agents would treat a file with this name as instructions, choose another"
    for part in path.parts:
        if not re.fullmatch(r"[a-z0-9_-][a-z0-9._-]{0,99}", part) or part.endswith(".") or part.split(".")[0] in RESERVED:
            return "the name must be lower case letters, digits, dots and dashes, and must not start with a dot"
    return None


def load_config(root):
    return read_page(Path(root) / "config.md")[0]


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


def table(columns, rows):
    lines = ["| " + " | ".join(_cell(row.get(column, "")) for column in columns) + " |" for row in rows]
    return "\n".join(["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns), *lines, ""])


def read_cells(text):
    """The cells of every table row in the text, whatever their number, without the lines under headings."""
    rows = [_cells(line) for line in text.splitlines() if line.startswith("|")]
    return [cells for cells in rows if not all(set(cell) == {"-"} for cell in cells)]


def read_table(text, columns):
    """Rows of every table in the text that has exactly these columns."""
    rows, inside = [], False
    for line in text.splitlines():
        if not line.startswith("|"):
            inside = False
            continue
        cells = _cells(line)
        if cells == columns:
            inside = True
        elif inside and len(cells) == len(columns) and not all(set(cell) == {"-"} for cell in cells):
            rows.append(dict(zip(columns, cells)))
    return rows
