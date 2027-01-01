"""Polite fetching. A doubtful answer is a failure, never "nothing new"."""
import http.client
import json
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ElementTree
from urllib.parse import urlencode

from scripts.pearl.catalogue import item_id

ARXIV = "https://export.arxiv.org/api/query"
OPENALEX = "https://api.openalex.org/works"
EUROPE_PMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
GITHUB = "https://api.github.com/search/repositories"
WAITS = [3, 9, 27, 81]
ATOM = "{http://www.w3.org/2005/Atom}"
ORDERS = {"newest": "submittedDate", "relevance": "relevance"}
OPENALEX_ORDERS = {"cited": "cited_by_count:desc", "newest": "publication_date:desc", "relevance": "relevance_score:desc"}
OPENALEX_FIELDS = "doi,title,publication_date,cited_by_count,is_retracted,locations"
WITHDRAWN = re.compile(r"\b(paper|article|submission|manuscript|preprint) (has been|is being|is|was) withdrawn", re.IGNORECASE)
TOTAL = "{http://a9.com/-/spec/opensearch/1.1/}totalResults"


class FetchFailed(Exception):
    pass


def http_get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "pearl-river-research/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=60) as reply:
            return reply.status, reply.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()


def _fetch(url, read, get, sleep):
    """Try five times. `read` turns a body into items, or raises ValueError."""
    problem = ""
    for wait in [*WAITS, None]:
        try:
            status, body = get(url)
            if status == 200:
                return read(body)
            problem = f"answered {status}"
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError, ElementTree.ParseError) as error:
            problem = f"{type(error).__name__}: {error}"
        if wait is not None:
            sleep(wait)
    raise FetchFailed(f"{url} {problem}")


def _item(url, title, date, summary):
    return {"id": item_id(url), "title": " ".join(title.split()), "date": date[:10], "url": url,
            "summary": " ".join(summary.split()), "topics": [], "importance": "", "status": "catalogued"}


def _arxiv_entries(body):
    if b"<!DOCTYPE" in body.upper():
        raise ValueError("unexpected document type")
    feed = ElementTree.fromstring(body)
    total = int(feed.findtext(TOTAL) or -1) if feed.tag == f"{ATOM}feed" else -1
    entries = feed.findall(f"{ATOM}entry")
    if total < 0 or (total > 0 and not entries):
        raise ValueError("not a complete answer")
    for entry in entries:
        address = entry.findtext(f"{ATOM}id") or ""
        if "/abs/" not in address:
            raise ValueError(entry.findtext(f"{ATOM}summary") or "error entry")
        yield address, entry


class ArxivResults(list):
    """The page entries and the source-reported size of the matching set."""

    def __init__(self, items, total):
        super().__init__(items)
        self.total = total


def _read_arxiv(body):
    items = []
    for address, entry in _arxiv_entries(body):
        paper = item_id(address).removeprefix("arxiv:")
        items.append(_item(f"https://arxiv.org/abs/{paper}", entry.findtext(f"{ATOM}title") or "",
                           entry.findtext(f"{ATOM}published") or "", entry.findtext(f"{ATOM}summary") or ""))
    return ArxivResults(items, int(ElementTree.fromstring(body).findtext(TOTAL)))


def arxiv_search(query, start, count, order="newest", get=http_get, sleep=time.sleep):
    url = f"{ARXIV}?" + urlencode({"search_query": query, "start": start, "max_results": count,
                                   "sortBy": ORDERS[order], "sortOrder": "descending"})
    items = _fetch(url, _read_arxiv, get, sleep)
    sleep(WAITS[0])
    return items


def _read_github(body):
    items = []
    for repo in json.loads(body)["items"]:
        facts = [repo["description"] or "No description", f"{repo['stargazers_count']:,} stars",
                 f"last change {repo['pushed_at'][:10]}",
                 f"licence {(repo['license'] or {}).get('spdx_id') or 'not stated'}"]
        if repo["archived"]:
            facts.append("archived")
        items.append(_item(repo["html_url"], repo["full_name"], repo["created_at"], "; ".join(facts)))
    return items


def github_search(query, count, page=1, get=http_get, sleep=time.sleep):
    url = f"{GITHUB}?" + urlencode({"q": query, "sort": "stars", "order": "desc", "per_page": count, "page": page})
    items = _fetch(url, _read_github, get, sleep)
    sleep(2)
    return items


# What the databases say about papers that are already known

def _read_arxiv_state(body):
    found = {}
    for address, entry in _arxiv_entries(body):
        said = " ".join((entry.findtext(f"{ATOM}summary") or "").split())
        comment = entry.findtext("{http://arxiv.org/schemas/atom}comment") or ""
        found[item_id(address).removeprefix("arxiv:")] = {
            "title": " ".join((entry.findtext(f"{ATOM}title") or "").split()),
            "date": (entry.findtext(f"{ATOM}published") or "")[:10],
            "version": int((re.search(r"v(\d+)$", address) or [0, 1])[1]),
            "updated": (entry.findtext(f"{ATOM}updated") or "")[:10],
            "withdrawn": bool(WITHDRAWN.search(said) or WITHDRAWN.search(comment)
                              or re.match(r"\W*withdrawn\b", comment, re.IGNORECASE))}
    return found


def arxiv_state(numbers, get=http_get, sleep=time.sleep):
    """Latest version of each paper, and whether its authors withdrew it. A hundred papers for each request."""
    found = {}
    for start in range(0, len(numbers), 100):
        part = numbers[start:start + 100]
        found |= _fetch(f"{ARXIV}?" + urlencode({"id_list": ",".join(part), "max_results": len(part)}), _read_arxiv_state, get, sleep)
        sleep(WAITS[0])
    return found


def _doi(address):
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", address or "", flags=re.IGNORECASE).lower()


def _read_openalex(body):
    return json.loads(body)["results"]


def _on_arxiv(work):
    """The arXiv number, if the paper is there too, so that it does not get two names."""
    places = [work["doi"] or "", *(place.get("landing_page_url") or "" for place in work["locations"] or [])]
    return next((item for item in map(item_id, filter(None, places)) if item.startswith("arxiv:")), None)


def openalex_search(query, count, order="relevance", since=None, get=http_get, sleep=time.sleep):
    """Papers of all publishers. Sorting by citations finds the basis of a field, but it favours older work."""
    wanted = [f"title_and_abstract.search:{re.sub(r'[,|:]', ' ', query)}", *([f"from_publication_date:{since}"] if since else [])]
    works = _fetch(f"{OPENALEX}?" + urlencode({"filter": ",".join(wanted), "sort": OPENALEX_ORDERS[order], "per-page": count,
                                               "select": OPENALEX_FIELDS}), _read_openalex, get, sleep)
    sleep(1)
    items = []
    for work in works:
        paper = _on_arxiv(work)
        address, date = work["doi"], work["publication_date"] or ""
        if paper:  # the date is the one of the journal, and the number says when the paper came out
            number = paper.removeprefix("arxiv:")
            address = f"https://arxiv.org/abs/{number}"
            date = f"20{number[:2]}-{number[2:4]}-01" if re.match(r"\d{4}\.", number) else date
        if address and date[:7] >= (since or "")[:7]:
            items.append({**_item(address, work["title"] or "", date, f"{work['cited_by_count']:,} citations"), "kind": "papers"})
    return items


def openalex_state(dois, get=http_get, sleep=time.sleep):
    """Whether each paper was retracted, and where free copies are."""
    found = {}
    for start in range(0, len(dois), 40):
        part = "|".join(re.sub(r"[,|]", " ", doi) for doi in dois[start:start + 40])
        works = _fetch(f"{OPENALEX}?" + urlencode({"filter": f"doi:{part}", "per-page": 40, "select": OPENALEX_FIELDS}),
                       _read_openalex, get, sleep)
        sleep(1)
        for work in works:
            free = [place.get("pdf_url") or place.get("landing_page_url") for place in work["locations"] or [] if place["is_oa"]]
            found[_doi(work["doi"])] = {"title": " ".join((work["title"] or "").split()),
                                        "date": (work["publication_date"] or "")[:10], "withdrawn": bool(work["is_retracted"]),
                                        "free": list(dict.fromkeys(filter(None, free)))}
    return found


def _free_elsewhere(title, doi, get, sleep):
    """Copies that OpenAlex does not know: PubMed Central by number, arXiv by title."""
    body = _fetch(f"{EUROPE_PMC}?" + urlencode({"query": f'DOI:"{doi}"', "format": "json", "resultType": "lite"}),
                  lambda text: json.loads(text)["resultList"]["result"], get, sleep)
    free = [f"https://europepmc.org/article/PMC/{found['pmcid']}" for found in body if found.get("pmcid")]
    words = re.findall(r"\w+", title)
    if len(words) > 3:
        same = arxiv_search('ti:"' + " ".join(words) + '"', 0, 3, "relevance", get, sleep)
        free += [item["url"] for item in same if re.findall(r"\w+", item["title"].lower()) == [word.lower() for word in words]]
    return free


def facts(url, get=http_get, sleep=time.sleep):
    """What the databases say about one paper, or None if it has neither an arXiv number nor a DOI."""
    item = item_id(url)
    if item.startswith("arxiv:"):
        number = item.removeprefix("arxiv:")
        found = arxiv_state([number], get, sleep).get(number)
        return found and {**found, "free": [f"https://arxiv.org/pdf/{number}"]}
    if not item.startswith("web:doi.org/"):
        return None
    doi = item.removeprefix("web:doi.org/").lower()
    found = openalex_state([doi], get, sleep).get(doi)
    if found and not found["free"]:
        found["free"] = _free_elsewhere(found["title"], doi, get, sleep)
    return found
