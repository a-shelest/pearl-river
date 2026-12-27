import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts.pearl.files import load_config, read_page, safe_name, write_page
from tests.helpers import REPO


class Files(unittest.TestCase):
    def setUp(self):
        self.page = Path(tempfile.mkdtemp()) / "topics" / "page.md"

    def test_page_round_trip(self):
        meta = {"status": "Partial", "tags": ["rag", "memory"], "sources": 3}
        write_page(self.page, meta, "# Hi\n")
        self.assertEqual(read_page(self.page), (meta, "# Hi\n"))

    def test_awkward_values_round_trip(self):
        meta = {"title": 'A: "quoted" [x], # y', "empty": "", "none": [], "number_text": "007",
                "list": ["a, b", "c"], "lines": "one\ntwo"}
        write_page(self.page, meta, "---\nnot front matter\n---\n")
        self.assertEqual(read_page(self.page), (meta, "---\nnot front matter\n---\n"))

    def test_page_without_front_matter(self):
        self.page.parent.mkdir(parents=True)
        self.page.write_text("# Plain\n", "utf-8")
        self.assertEqual(read_page(self.page), ({}, "# Plain\n"))

    def test_plain_unquoted_values_are_read(self):
        self.page.parent.mkdir(parents=True)
        self.page.write_text("---\nstatus: Not started\ncount: 4\n---\nbody\n", "utf-8")
        self.assertEqual(read_page(self.page), ({"status": "Not started", "count": 4}, "body\n"))

    def test_windows_line_endings_are_read(self):
        self.page.parent.mkdir(parents=True)
        self.page.write_bytes(b"---\r\nstatus: Partial\r\n---\r\nbody\r\n")
        self.assertEqual(read_page(self.page), ({"status": "Partial"}, "body\n"))

    def test_interrupted_write_keeps_old_file(self):
        write_page(self.page, {}, "old\n")
        with mock.patch("os.replace", side_effect=OSError), self.assertRaises(OSError):
            write_page(self.page, {}, "new\n")
        self.assertEqual(read_page(self.page)[1], "old\n")
        self.assertEqual([p.name for p in self.page.parent.iterdir()], ["page.md"])

    def test_safe_name(self):
        self.assertEqual(safe_name("OpenHands/OpenHands: v1?"), "openhands-openhands-v1")
        self.assertNotEqual(safe_name("CON"), "con")
        self.assertNotEqual(safe_name("nul.txt").split(".")[0], "nul")
        self.assertLessEqual(len(safe_name("x" * 300)), 100)
        self.assertNotEqual(safe_name("x" * 300), safe_name("x" * 301))
        self.assertFalse(safe_name("ends with dot.").endswith("."))
        self.assertTrue(safe_name("日本語"))

    def test_config_matches_spec(self):
        c = load_config(REPO)
        self.assertEqual((c["writer_lock_minutes"], c["busy_wait_minutes"], c["push_every_minutes"],
                          c["closing_minutes"], c["push_retries"], c["max_open_hypotheses"]),
                         (30, 10, 10, 5, 4, 10))
        self.assertEqual(c["protected"], ["AGENTS.md", "CLAUDE.md", "tasks/", "config.md", "scripts/",
                                          ".github/", "docs/superpowers/"])


if __name__ == "__main__":
    unittest.main()
