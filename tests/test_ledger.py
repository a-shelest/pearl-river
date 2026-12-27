import datetime
import tempfile
import unittest
from pathlib import Path

from scripts.pearl.files import read_page, safe_name
from scripts.pearl.ledger import (close_dead_runs, finish_run, log_item, new_run_id, note_gap, put, run_file,
                                  start_run, take)

NOW = datetime.datetime(2026, 12, 27, 19, 55, tzinfo=datetime.timezone.utc)


def item(name, reason, added="2026-12-28"):
    return {"id": name, "reason": reason, "what": f"Look at {name}", "added": added}


class Ledger(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def start(self, run_id, items):
        return start_run(self.root, run_id, "news", 30, items, NOW)

    def status(self, run_id):
        return read_page(run_file(self.root, run_id))[0]["status"]

    def queue(self):
        return [entry["id"] for entry in take(self.root, 99)]

    def test_run_id_uses_brisbane_time(self):
        run_id = new_run_id("news", NOW)
        self.assertTrue(run_id.startswith("2026-12-28-0555-news-"))
        self.assertNotEqual(run_id, new_run_id("news", NOW))
        self.assertEqual(run_id, safe_name(run_id))

    def test_dead_run_returns_only_unfinished_items(self):
        self.start("r1", ["a", "b"])
        log_item(self.root, "r1", "a", "done")
        self.assertEqual(close_dead_runs(self.root, "r2", NOW), ["r1"])
        self.assertEqual(self.queue(), ["b"])
        self.assertEqual(self.status("r1"), "interrupted")

    def test_take_only_some_kinds_but_never_hide_urgent_work(self):
        for name, reason in (("topic:rag", 4), ("practice:ci", 4), ("question:sprints", 3), ("fix:topics/a.md", 1)):
            put(self.root, item(name, reason))
        self.assertEqual([entry["id"] for entry in take(self.root, 9, ["topic", "question"])],
                         ["fix:topics/a.md", "question:sprints", "topic:rag"])

    def test_kinds_come_in_the_order_they_are_named(self):
        for name in ("company:x", "topic:rag"):
            put(self.root, item(name, 4))
        self.assertEqual([entry["id"] for entry in take(self.root, 9, ["topic", "company"])], ["topic:rag", "company:x"])

    def test_closing_twice_changes_nothing(self):
        self.start("r1", ["a"])
        close_dead_runs(self.root, "r2", NOW)
        self.assertEqual(close_dead_runs(self.root, "r2", NOW), [])

    def test_active_and_finished_runs_are_left_alone(self):
        self.start("r1", ["a"])
        self.start("r2", ["b"])
        finish_run(self.root, "r1", "finished", [], NOW)
        self.assertEqual(close_dead_runs(self.root, "r2", NOW), [])
        self.assertEqual((self.status("r1"), self.status("r2")), ("finished", "running"))

    def test_stopped_run_returns_open_items(self):
        self.start("r1", ["a", "b"])
        log_item(self.root, "r1", "a", "done")
        finish_run(self.root, "r1", "stopped", [], NOW)
        self.assertEqual(self.queue(), ["b"])

    def test_queue_order_and_no_duplicates(self):
        for entry in (item("x", 4), item("y", 1), item("x", 4), item("w", 4, "2026-12-01")):
            put(self.root, entry)
        self.assertEqual(self.queue(), ["y", "w", "x"])
        self.assertEqual([entry["id"] for entry in take(self.root, 1)], ["y"])

    def test_more_urgent_reason_wins(self):
        put(self.root, item("x", 4))
        put(self.root, item("x", 1))
        put(self.root, item("x", 5))
        self.assertEqual(take(self.root, 9)[0]["reason"], 1)

    def test_items_stay_queued_until_done(self):
        put(self.root, item("x", 4))
        self.start("r1", ["x"])
        self.assertEqual(self.queue(), ["x"])
        log_item(self.root, "r1", "x", "note written")
        self.assertEqual(self.queue(), [])

    def test_unfinished_item_keeps_its_place_in_the_queue(self):
        put(self.root, item("x", 4))
        self.start("r1", ["x"])
        close_dead_runs(self.root, "r2", NOW)
        self.assertEqual(take(self.root, 9), [item("x", 4)])

    def test_run_file_tells_the_story(self):
        self.start("r1", ["a"])
        log_item(self.root, "r1", "a", "note | written")
        note_gap(self.root, "r1", 3, "No independent test of X", NOW)
        finish_run(self.root, "r1", "finished", ["read b"], NOW)
        text = run_file(self.root, "r1").read_text("utf-8")
        for expected in ("a", "note | written", "No independent test of X", "read b", "2026-12-27T19:55:00Z"):
            self.assertIn(expected, text)
        self.assertEqual(take(self.root, 9)[0]["what"], "No independent test of X")

    def test_unknown_status_or_reason_is_refused(self):
        self.start("r1", [])
        with self.assertRaises(ValueError):
            finish_run(self.root, "r1", "great", [], NOW)
        with self.assertRaises(ValueError):
            put(self.root, item("x", 9))


if __name__ == "__main__":
    unittest.main()
