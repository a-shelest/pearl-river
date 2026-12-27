"""Polite fetching. A doubtful answer is a failure, never "nothing new"."""
import http.client
import json
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ElementTree
from urllib.parse import urlencode

from scripts.pearl.catalogue import item_id

ARXIV = "https://export.arxiv.org/api/query"
GITHUB = "https://api.github.com/search/repositories"
WAITS = [3, 9, 27, 81]
ATOM = "{http://www.w3.org/2005/Atom}"
ORDERS = {"newest": "submittedDate", "relevance": "relevance"}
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


def _read_arxiv(body):
    if b"<!DOCTYPE" in body.upper():
        raise ValueError("unexpected document type")
    feed = ElementTree.fromstring(body)
    total = int(feed.findtext(TOTAL) or -1) if feed.tag == f"{ATOM}feed" else -1
    entries = feed.findall(f"{ATOM}entry")
    if total < 0 or (total > 0 and not entries):
        raise ValueError("not a complete answer")
    items = []
    for entry in entries:
        address = entry.findtext(f"{ATOM}id") or ""
        if "/abs/" not in address:
            raise ValueError(entry.findtext(f"{ATOM}summary") or "error entry")
        paper = item_id(address).removeprefix("arxiv:")
        items.append(_item(f"https://arxiv.org/abs/{paper}", entry.findtext(f"{ATOM}title") or "",
                           entry.findtext(f"{ATOM}published") or "", entry.findtext(f"{ATOM}summary") or ""))
    return items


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
