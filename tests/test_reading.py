import datetime
import random
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.pearl.catalogue import add_items
from scripts.pearl.files import write_page, write_text
from scripts.pearl.reading import (AUDITS, RESULTS, difference, draw, follow_up, judge, load_audits, overlaps, spread,
                                   to_read, waiting)
from tests.helpers import git, make_repo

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

    def audited(self, run="run-a", today=TODAY, level="L2", **results):
        """Draw, and give the first notes these numbers of outcomes, in this order."""
        draw(self.root, run, today, level)
        for outcome, count in results.items():
            for _ in range(count):
                judge(self.root, run, today, level, outcome, "" if outcome == "right" else "Table 2 says otherwise")

    def test_an_audit_has_a_random_order_that_is_fixed_beforehand(self):
        items = [self.note(number) for number in range(1, 31)]
        draw(self.root, "run-a", TODAY, "L2")
        log = (self.root / AUDITS).read_text("utf-8")
        order = [row["item"] for row in load_audits(self.root)]
        self.assertEqual(sorted(order), items)
        self.assertNotEqual(order, items)
        draw(self.root, "run-a", TODAY, "L2")
        self.assertEqual((self.root / AUDITS).read_text("utf-8"), log, "asking again must not give easier ones")
        for expected in order[:3]:
            self.assertEqual(waiting(self.root, "run-a", "L2"), expected)
            judge(self.root, "run-a", TODAY, "L2", "right", "")

    def test_stopping_early_keeps_what_was_not_reached_in_the_record(self):
        for number in range(1, 11):
            self.note(number)
        self.audited(right=2, misleading=1, closed=1, unfinished=1)
        text = (self.root / RESULTS).read_text("utf-8")
        self.assertIn("| L2 | 10 | 3 | 1 | 33% | 6 to 79% | 0 | 1 | 1 | 5 |", text)

    def test_only_one_level_and_never_todays_own_work(self):
        self.note(1), self.note(2, depth="L3"), self.note(3, depth="L3", read="2026-12-30")
        draw(self.root, "run-a", TODAY, "L3")
        self.assertEqual([row["item"] for row in load_audits(self.root)], ["arxiv:2601.00002"])

    def test_an_audited_note_is_not_drawn_again_soon_but_an_unreached_one_is(self):
        self.note(1), self.note(2)
        self.audited(right=1)
        done = load_audits(self.root)[0]["item"]
        draw(self.root, "run-b", TODAY, "L2")
        again = [row["item"] for row in load_audits(self.root) if row["run"] == "run-b"]
        self.assertEqual(len(again), 1)
        self.assertNotIn(done, again)

    def test_audited_notes_are_offered_first_without_their_outcome(self):
        """The next run upgrades them, so that the same notes can be compared again. The outcome would influence it."""
        for number in range(1, 7):
            self.note(number)
        write_text(self.root / "best-fit.md", "[P](sources/papers/2601.00006.md)\n")
        self.audited(right=1, misleading=1)
        first = {row["item"] for row in load_audits(self.root) if row["event"] in ("right", "misleading")}
        offered = to_read(self.root, 2, TODAY, random.Random(1))
        self.assertEqual({item for item, _, _ in offered}, first)
        self.assertEqual({why for _, _, why in offered}, {"part of the baseline"})
        same_run = to_read(self.root, 6, TODAY, random.Random(1), "run-a")
        self.assertFalse(first & {item for item, _, _ in same_run}, "whoever audited a note knows its outcome")

    def test_the_same_notes_are_compared_again_after_their_review(self):
        for number in range(1, 5):
            self.note(number)
        self.audited(misleading=3, right=1)
        for number in range(1, 5):
            self.note(number, depth="L3", read="2026-12-30")
        for number in range(5, 30):
            self.note(number, depth="L3", read="2026-12-30")
        later = datetime.date(2027, 1, 3)
        draw(self.root, "run-b", later, "L3")
        order = [int(row["item"][-5:]) <= 4 for row in load_audits(self.root) if row["run"] == "run-b"]
        self.assertEqual(order[:8], [True, False] * 4, "every second one was compared before")
        self.assertFalse(any(order[8:]))
        for _ in range(8):
            judge(self.root, "run-b", later, "L3", "right", "")
        text = (self.root / RESULTS).read_text("utf-8")
        self.assertIn("| 4 | 3 | 0 | 0 | 1 |", text)
        self.assertIn("p = 0.25", text)
        draw(self.root, "run-c", later, "L3")
        self.assertFalse([row for row in load_audits(self.root) if row["run"] == "run-c" and int(row["item"][-5:]) <= 4],
                         "a pair is complete after two audits")

    def test_a_note_that_its_auditor_corrected_is_no_pair(self):
        """Otherwise the audit's own correction would count as a success of the review."""
        items = [self.note(number) for number in (1, 2)]
        self.audited(misleading=2)
        follow_up(self.root, "run-a", TODAY, items[0], "corrected", "Points now")
        follow_up(self.root, "run-r", TODAY, items[1], "corrected", "Points now")
        for number in (1, 2):
            self.note(number, depth="L3", read="2026-12-30")
        later = TODAY + datetime.timedelta(days=100)
        self.audited("run-b", later, "L3", right=2)
        self.assertIn("| 1 | 1 | 0 | 0 | 0 |", (self.root / RESULTS).read_text("utf-8"))

    def test_a_correction_never_changes_the_measured_share(self):
        """The note is corrected after the audit, and a later check may even disagree. The first outcome stays."""
        items = [self.note(number) for number in range(1, 5)]
        self.audited(misleading=2, right=2)
        wrong = load_audits(self.root)[0]["item"]
        self.assertIn(wrong, items)
        log, share = (self.root / AUDITS).read_text("utf-8"), "| L2 | 4 | 4 | 2 | 50% | 15 to 85% |"
        self.assertIn(share, (self.root / RESULTS).read_text("utf-8"))
        follow_up(self.root, "run-b", TODAY, wrong, "corrected", "Now says 42 points")
        self.note(int(wrong[-5:]), depth="L3", read="2026-12-30")
        follow_up(self.root, "run-c", TODAY, wrong, "disputed", "The note was right before")
        after = (self.root / AUDITS).read_text("utf-8")
        self.assertTrue(after.startswith(log), "the record only grows")
        self.assertIn(share, (self.root / RESULTS).read_text("utf-8"))
        with self.assertRaises(ValueError):
            judge(self.root, "run-a", TODAY, "L2", "right", "")  # every note has its outcome
        with self.assertRaises(ValueError):
            follow_up(self.root, "run-b", TODAY, "arxiv:2601.99999", "corrected", "Never audited")

    def test_the_record_names_the_version_that_was_audited(self):
        _, repo = make_repo()
        self.root = repo
        self.note(1)
        git(repo, "add", "-A"), git(repo, "commit", "-q", "-m", "note")
        self.audited(misleading=1)
        version = load_audits(repo)[0]["version"]
        before = (repo / "sources/papers/2601.00001.md").read_text("utf-8")
        self.note(1, depth="L3")
        self.assertEqual(git(repo, "show", version), before.strip())

    def test_an_outcome_needs_its_reason(self):
        self.note(1)
        for outcome, what in (("fine", ""), ("misleading", ""), ("corrected", "x")):
            with self.assertRaises(ValueError):
                draw(self.root, "run-a", TODAY, "L2")
                judge(self.root, "run-a", TODAY, "L2", outcome, what)

    def test_history_recent_work_and_the_effect_of_a_lesson_are_kept_apart(self):
        for number in range(1, 11):
            self.note(number)
        self.audited(misleading=5, right=5)
        later = datetime.date(2027, 4, 15)
        for number in range(11, 21):
            self.note(number, depth="L3", read="2027-04-01")
        self.audited("run-b", later, "L3", misleading=1, right=9)
        history, recent, lesson = re.split(r"^## ", (self.root / RESULTS).read_text("utf-8"), flags=re.MULTILINE)[1:]
        self.assertIn("| L2 | 10 | 10 | 5 |", history)
        self.assertIn("| L3 | 10 | 10 | 1 |", history)
        self.assertNotIn("| L2 |", recent)
        self.assertIn("| L3 | 10 | 10 | 1 |", recent)
        self.assertIn("| Before | 10 | 5 | 50% |", lesson)
        self.assertIn("| After | 10 | 1 | 10% |", lesson)
        self.assertIn("-40 points", lesson)

    def test_the_spread_of_a_share(self):
        self.assertEqual(spread(0, 0), (0, 100))
        self.assertEqual(spread(5, 30), (7, 34))
        self.assertEqual(spread(0, 40), (0, 9))

    def test_the_difference_of_two_shares_has_its_own_range(self):
        """Two ranges can overlap although the difference is larger than chance, so they are not compared by eye."""
        low, high = difference(12, 40, 4, 40)
        self.assertLess(spread(12, 40)[0], spread(4, 40)[1])
        self.assertTrue(low < high < 0, (low, high))
        low, high = difference(3, 20, 2, 20)
        self.assertTrue(low < 0 < high)

    def test_pages_that_rest_on_the_same_notes(self):
        self.page("one", "Partial", 1, 2, 3, 4, 5)
        self.page("two", "Partial", 1, 2, 3, 4, 6, 7, 8)
        self.page("three", "Partial", 1, 2)
        for number in range(1, 9):
            self.note(number)
        self.assertEqual(overlaps(self.root), [("topics/one.md", "topics/two.md", 4, 5)])
