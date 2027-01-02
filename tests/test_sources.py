import json
import unittest
from http.client import IncompleteRead
from pathlib import Path

from scripts.pearl.sources import (FetchFailed, arxiv_search, arxiv_state, github_search, openalex_search,
                                   openalex_state)

DATA = Path(__file__).parent / "data"
OK = (DATA / "arxiv-ok.xml").read_bytes()
ERROR_FEED = (DATA / "arxiv-error.xml").read_bytes()
GITHUB = (DATA / "github-search.json").read_bytes()
EMPTY = (b'<feed xmlns="http://www.w3.org/2005/Atom" xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/">'
         b"<opensearch:totalResults>%d</opensearch:totalResults></feed>")


class Replies:
    def __init__(self, *replies):
        self.replies, self.urls = list(replies), []

    def __call__(self, url):
        self.urls.append(url)
        reply = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        if isinstance(reply, Exception):
            raise reply
        return reply


class Sources(unittest.TestCase):
    def setUp(self):
        self.waits = []

    def search(self, get):
        return arxiv_search("ti:agent", 0, 2, get=get, sleep=self.waits.append)

    def test_arxiv_items(self):
        got = self.search(Replies((200, OK)))
        self.assertEqual(got[0], {"id": "arxiv:2612.11111", "title": "First paper about agents", "date": "2026-12-20",
                                  "url": "https://arxiv.org/abs/2612.11111", "summary": "We study agents.",
                                  "topics": [], "importance": "", "status": "catalogued"})
        self.assertEqual(len(got), 2)
        self.assertEqual(got.total, 2336)

    def test_order_of_results(self):
        for order, expected in (("newest", "sortBy=submittedDate"), ("relevance", "sortBy=relevance")):
            replies = Replies((200, OK))
            arxiv_search("ti:agent", 0, 2, order, get=replies, sleep=self.waits.append)
            self.assertIn(expected, replies.urls[0])

    def test_always_waits_three_seconds(self):
        self.search(Replies((200, OK)))
        self.assertEqual(self.waits, [3])

    def test_waits_and_retries(self):
        self.assertEqual(len(self.search(Replies((429, b""), (503, b""), (200, OK)))), 2)
        self.assertTrue(all(wait >= 3 for wait in self.waits))
        self.assertGreater(self.waits[1], self.waits[0])

    def test_dropped_connection_is_retried(self):
        self.assertEqual(len(self.search(Replies(OSError("reset"), TimeoutError(), IncompleteRead(b""), (200, OK)))), 2)

    def test_success_with_error_body_is_a_failure(self):
        for body in (ERROR_FEED, b"", b"<html>busy</html>", EMPTY % 40):
            with self.subTest(body=body[:30]), self.assertRaises(FetchFailed):
                self.search(Replies((200, body)))

    def test_truly_empty_answer_is_accepted(self):
        self.assertEqual(self.search(Replies((200, EMPTY % 0))), [])

    def test_gives_up_after_five_tries(self):
        busy = Replies((429, b""))
        with self.assertRaises(FetchFailed):
            self.search(busy)
        self.assertEqual(len(busy.urls), 5)

    def test_refuses_document_types(self):
        with self.assertRaises(FetchFailed):
            self.search(Replies((200, b'<!DOCTYPE x [<!ENTITY a "b">]>' + OK)))

    def test_github_items(self):
        got = github_search("topic:ai-agents stars:>1000", 2, get=Replies((200, GITHUB)), sleep=self.waits.append)
        self.assertEqual(got[0]["id"], "github:openclaw/openclaw")
        self.assertEqual(got[0]["date"], "2025-11-24")
        self.assertIn("396,892 stars", got[0]["summary"])
        self.assertIn("last change 2025-05-27", got[1]["summary"])
        self.assertIn("archived", got[1]["summary"])

    def test_github_page(self):
        replies = Replies((200, GITHUB))
        github_search("agents", 5, 3, get=replies, sleep=self.waits.append)
        self.assertIn("page=3", replies.urls[0])

    def test_github_refusal_is_a_failure(self):
        for reply in ((403, b"{}"), (200, b"{}"), (200, b"busy")):
            with self.subTest(reply=reply), self.assertRaises(FetchFailed):
                github_search("x", 2, get=Replies(reply), sleep=self.waits.append)


if __name__ == "__main__":
    unittest.main()


WORKS = {"meta": {"count": 3}, "results": [
    {"doi": "https://doi.org/10.1145/1.2", "title": "Agents at work", "publication_date": "2026-03-01",
     "cited_by_count": 12, "is_retracted": True, "locations": [
         {"is_oa": True, "landing_page_url": "http://arxiv.org/abs/2601.00001", "pdf_url": "https://arxiv.org/pdf/2601.00001"},
         {"is_oa": False, "landing_page_url": "https://doi.org/10.1145/1.2", "pdf_url": None}]},
    {"doi": "https://doi.org/10.1000/x", "title": "Only in a journal", "publication_date": "2026-02-01",
     "cited_by_count": 3, "is_retracted": False, "locations": []},
    {"doi": None, "title": "No address", "publication_date": "2025-01-01", "cited_by_count": 1, "is_retracted": False,
     "locations": []}]}


class Databases(unittest.TestCase):
    def test_openalex_gives_a_paper_its_arxiv_name(self):
        replies = Replies((200, json.dumps(WORKS).encode()))
        found = openalex_search("agent, memory", 5, "cited", "2026-01-01", get=replies, sleep=lambda wait: None)
        self.assertEqual([(item["id"], item["kind"]) for item in found],
                         [("arxiv:2601.00001", "papers"), ("web:doi.org/10.1000/x", "papers")])
        self.assertIn("12 citations", found[0]["summary"])
        self.assertIn("cited_by_count%3Adesc", replies.urls[0])
        self.assertIn("from_publication_date%3A2026-01-01", replies.urls[0])
        self.assertIn("agent++memory", replies.urls[0], "a comma would end the filter")

    def test_openalex_failure_is_not_nothing_new(self):
        for body in (b"{}", b"", b'{"error": "limit"}'):
            with self.assertRaises(FetchFailed):
                openalex_search("agent", 5, get=Replies((200, body)), sleep=lambda wait: None)

    def test_retracted_papers_and_free_copies(self):
        state = openalex_state(["10.1145/1.2", "10.1000/X"], get=Replies((200, json.dumps(WORKS).encode())),
                               sleep=lambda wait: None)
        self.assertTrue(state["10.1145/1.2"]["withdrawn"])
        self.assertEqual(state["10.1145/1.2"]["free"], ["https://arxiv.org/pdf/2601.00001"])
        self.assertFalse(state["10.1000/x"]["withdrawn"])

    def test_versions_and_withdrawn_papers_on_arxiv(self):
        feed = b"""<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom"
          xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/"><opensearch:totalResults>3</opensearch:totalResults>
          <entry><id>http://arxiv.org/abs/2601.00001v3</id><title>One</title><published>2026-01-01T00:00:00Z</published>
            <updated>2026-06-01T00:00:00Z</updated><summary>Text.</summary></entry>
          <entry><id>http://arxiv.org/abs/2601.00002v2</id><title>Two</title><published>2026-01-01T00:00:00Z</published>
            <updated>2026-02-01T00:00:00Z</updated><summary>This paper has been withdrawn by its authors.</summary></entry>
          <entry><id>http://arxiv.org/abs/2601.00003v1</id><title>Three</title><published>2026-01-01T00:00:00Z</published>
            <updated>2026-01-01T00:00:00Z</updated><summary>Text.</summary>
            <arxiv:comment>Withdrawn: error in table 2</arxiv:comment></entry>
          <entry><id>http://arxiv.org/abs/2601.00004v1</id><title>Four</title><published>2026-01-01T00:00:00Z</published>
            <updated>2026-01-01T00:00:00Z</updated><summary>Text.</summary>
            <arxiv:comment>An earlier copy was posted by mistake (arXiv:2601.99999, now withdrawn)</arxiv:comment></entry></feed>"""
        waits, replies = [], Replies((200, feed))
        state = arxiv_state([f"2601.{number:05d}" for number in range(1, 104)], get=replies, sleep=waits.append)
        self.assertEqual((len(replies.urls), waits), (2, [3, 3]))
        self.assertEqual(state["2601.00001"], {"title": "One", "date": "2026-01-01", "version": 3,
                                               "updated": "2026-06-01", "withdrawn": False})
        self.assertTrue(state["2601.00002"]["withdrawn"] and state["2601.00003"]["withdrawn"])
        self.assertFalse(state["2601.00004"]["withdrawn"], "another submission was withdrawn, not this one")

    def test_openalex_dates_an_arxiv_paper_by_its_number(self):
        """OpenAlex gives the date of the journal version, so old papers look new."""
        work = {**WORKS["results"][0], "publication_date": "2026-11-04",
                "locations": [{"is_oa": True, "landing_page_url": "https://arxiv.org/abs/2405.04760", "pdf_url": None}]}
        get = Replies((200, json.dumps({"results": [work]}).encode()))
        self.assertEqual(openalex_search("agents", 5, get=get, sleep=lambda wait: None)[0]["date"], "2024-05-01")
        self.assertEqual(openalex_search("agents", 5, "cited", "2026-01-01", get=get, sleep=lambda wait: None), [])
