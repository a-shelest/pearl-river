import datetime
import random
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.pearl.catalogue import add_items
from scripts.pearl.files import write_page, write_text
from scripts.pearl.reading import draw, load_audits, overlaps, record, spread, to_read

TODAY = datetime.date(2026, 12, 30)


class Reading(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="pearl-reading-"))
        self.addCleanup(shutil.rmtree, self.root)
        write_text(self.root / "best-fit.md", "# Best\n")

    def note(self, number, depth="L2", read="2026-12-29", **more):
        item = f"arxiv:2601.{number:05d}"
        add_items(self.root, [{"id": item, "title": f"Paper {number}", "date": "2026-01-01", "url": "https://x.org"}])
        write_page(self.root / f"sources/papers/2601.{number:05d}.md",
                   {"id": item, "depth": depth, "read": read, **more}, f"# Paper {number}\n")
        return item

    def page(self, name, status, *numbers):
        links = "\n".join(f"- [P](../sources/papers/2601.{number:05d}.md)" for number in numbers)
        write_page(self.root / f"topics/{name}.md", {"status": status}, f"# {name}\n\n{links}\n")

    def offered(self, count):
        return [item for item, _, _ in to_read(self.root, count, TODAY, random.Random(1))]

    def test_sources_of_default_choices_come_first(self):
        for number in range(1, 5):
            self.note(number)
        write_text(self.root / "best-fit.md", "[P](sources/papers/2601.00003.md) [page](topics/partly.md#choice)\n")
        self.page("partly", "Partial", 4)
        self.page("rest", "Partial", 1, 2)
        self.assertEqual(self.offered(2), ["arxiv:2601.00003", "arxiv:2601.00004"])

    def test_every_fifth_one_is_picked_by_chance(self):
        for number in range(1, 41):
            self.note(number)
        self.page("main", "Answered", *range(1, 21))
        offered = [int(item[-2:]) for item in self.offered(10)]
        self.assertEqual(len(set(offered)), 10)
        self.assertEqual([number > 20 for number in offered], [False] * 4 + [True] + [False] * 4 + [True])

    def test_leaves_out_what_was_reviewed_today_or_cannot_be_opened(self):
        self.note(1, depth="L3")
        self.note(2, read="2026-12-30")
        self.note(3, blocked="2026-12-29")
        self.assertEqual(self.offered(5), [])
        self.note(4, blocked="2026-08-01")
        self.assertEqual(self.offered(5), ["arxiv:2601.00004"])

    def test_an_audit_is_drawn_by_chance_and_kept(self):
        for number in range(1, 31):
            self.note(number)
        first = draw(self.root, 5, "run-a", TODAY)
        self.assertEqual(len(set(first)), 5)
        self.assertEqual(draw(self.root, 5, "run-a", TODAY), first, "asking again must not give easier ones")
        self.assertEqual({row["result"] for row in load_audits(self.root)}, {"open"})
        self.assertFalse(set(draw(self.root, 5, "run-b", TODAY)) & set(first))

    def test_an_audit_can_take_one_level_and_never_todays_own_work(self):
        self.note(1), self.note(2, depth="L3"), self.note(3, depth="L3", read="2026-12-30")
        self.assertEqual(draw(self.root, 5, "run-a", TODAY, ["L3"]), ["arxiv:2601.00002"])

    def test_results_and_the_share_of_misleading_notes(self):
        items = [self.note(number) for number in range(1, 5)]
        draw(self.root, 4, "run-a", TODAY)
        record(self.root, "run-a", [(items[0], "right", ""), (items[1], "misleading", "Best case given as usual"),
                                    (items[2], "closed", "Publisher refuses")])
        text = (self.root / "ledger/audits.md").read_text("utf-8")
        self.assertIn("| L2 | 2 | 1 | 50% | 9 to 91% | 1 | 1 |", text)
        for wrong in ([(items[0], "fine", "")], [(items[1], "misleading", "")], [("arxiv:2601.99999", "right", "")]):
            with self.assertRaises(ValueError):
                record(self.root, "run-a", wrong)
        self.assertEqual((self.root / "ledger/audits.md").read_text("utf-8"), text)

    def test_the_spread_of_a_share(self):
        self.assertEqual(spread(0, 0), (0, 100))
        self.assertEqual(spread(5, 30), (7, 34))
        self.assertEqual(spread(0, 40), (0, 9))

    def test_pages_that_rest_on_the_same_notes(self):
        self.page("one", "Partial", 1, 2, 3, 4, 5)
        self.page("two", "Partial", 1, 2, 3, 4, 6, 7, 8)
        self.page("three", "Partial", 1, 2)
        for number in range(1, 9):
            self.note(number)
        self.assertEqual(overlaps(self.root), [("topics/one.md", "topics/two.md", 4, 5)])
