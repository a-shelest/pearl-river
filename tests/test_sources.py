import unittest
from http.client import IncompleteRead
from pathlib import Path

from scripts.pearl.sources import FetchFailed, arxiv_search, github_search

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
