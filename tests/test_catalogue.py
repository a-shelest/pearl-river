import tempfile
import unittest
from pathlib import Path

from scripts.pearl.catalogue import add_items, item_id, load_catalogue, note_path, update_item

ITEM = {"id": "arxiv:2607.22807", "title": "A study", "date": "2026-07-24", "url": "https://arxiv.org/abs/2607.22807",
        "topics": ["languages", "cost"], "importance": "high", "status": "catalogued"}


class Catalogue(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def test_same_item_has_one_id(self):
        self.assertEqual({item_id(u) for u in (
            "https://arxiv.org/abs/2607.22807v2", "http://arxiv.org/pdf/2607.22807",
            "https://arxiv.org/html/2607.22807v1", "https://arxiv.org/pdf/2607.22807v3.pdf",
            "https://doi.org/10.48550/arXiv.2607.22807")}, {"arxiv:2607.22807"})
        self.assertEqual(item_id("https://arxiv.org/abs/cs/0112017v1"), "arxiv:cs/0112017")
        self.assertEqual(item_id("https://github.com/OpenClaw/openclaw/tree/main"), "github:openclaw/openclaw")
        self.assertEqual(item_id("https://github.com/OpenClaw/openclaw.git"), "github:openclaw/openclaw")
        self.assertEqual(item_id("https://Example.com/a/?utm_source=x#top"), item_id("https://example.com/a"))
        self.assertEqual(item_id("http://www.example.com/a"), item_id("https://example.com/a"))

    def test_different_pages_have_different_ids(self):
        self.assertNotEqual(item_id("https://example.com/a?id=1"), item_id("https://example.com/a?id=2"))
        self.assertNotEqual(item_id("https://example.com/A"), item_id("https://example.com/a"))
        self.assertEqual(item_id("https://github.com/topics/agents"), "web:github.com/topics/agents")

    def test_second_add_is_known(self):
        self.assertEqual(add_items(self.root, [ITEM]), (["arxiv:2607.22807"], []))
        self.assertEqual(add_items(self.root, [ITEM]), ([], ["arxiv:2607.22807"]))
        self.assertEqual(add_items(self.root, [{**ITEM, "id": "arxiv:1", "date": "2026-07-25"}] * 2),
                         (["arxiv:1"], ["arxiv:1"]))
        self.assertEqual(len(load_catalogue(self.root)), 2)

    def test_reads_back_what_was_written(self):
        add_items(self.root, [ITEM])
        self.assertEqual(load_catalogue(self.root)[ITEM["id"]], {**ITEM, "kind": "papers"})

    def test_awkward_title_reads_back(self):
        add_items(self.root, [{**ITEM, "title": "A | B\n[C](http://d) \\| E \\"}])
        self.assertEqual(load_catalogue(self.root)[ITEM["id"]]["title"], "A | B [C](http://d) \\| E \\")

    def test_split_by_kind_and_week(self):
        add_items(self.root, [ITEM, {**ITEM, "id": "github:a/b"}, {**ITEM, "id": "web:x.com/y", "kind": "courses"}])
        self.assertEqual(sorted(p.name for p in (self.root / "sources/catalogue").iterdir()),
                         ["courses-2026-w30.md", "papers-2026-w30.md", "repos-2026-w30.md"])

    def test_item_without_a_date(self):
        add_items(self.root, [{**ITEM, "date": ""}])
        self.assertTrue((self.root / "sources/catalogue/papers-undated.md").exists())

    def test_update_keeps_other_items(self):
        add_items(self.root, [ITEM, {**ITEM, "id": "arxiv:2"}])
        update_item(self.root, "arxiv:2", status="noted", importance="low")
        found = load_catalogue(self.root)
        self.assertEqual((found["arxiv:2"]["status"], found["arxiv:2"]["importance"]), ("noted", "low"))
        self.assertEqual(found[ITEM["id"]]["status"], "catalogued")
        with self.assertRaises(KeyError):
            update_item(self.root, "arxiv:3", status="noted")

    def test_note_path(self):
        self.assertEqual(note_path("arxiv:2607.22807"), Path("sources/papers/2607.22807.md"))
        self.assertEqual(note_path("github:openclaw/openclaw"), Path("sources/repos/openclaw--openclaw.md"))
        self.assertEqual(note_path("web:example.com/a/b").parent, Path("sources/articles"))
        self.assertNotEqual(note_path("github:a-b/c"), note_path("github:a/b-c"))
        self.assertNotEqual(note_path("web:example.com/A"), note_path("web:example.com/a"))

    def test_very_long_repository_names_still_fit(self):
        first, second = (note_path(f"github:{'o' * 39}/{'n' * 99}{last}") for last in "ab")
        self.assertLessEqual(len(first.name), 100)
        self.assertNotEqual(first, second)


if __name__ == "__main__":
    unittest.main()
