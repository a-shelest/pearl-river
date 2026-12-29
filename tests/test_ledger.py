import datetime
import tempfile
import unittest
from pathlib import Path

from scripts.pearl.files import read_page, safe_name
from scripts.pearl.ledger import (close_dead_runs, cut_off, drop, finish_run, log_item, new_run_id, note_gap, put,
                                  remember_rescue, replay_run, rescued, run_file, start_run, take)

NOW = datetime.datetime(2026, 12, 27, 19, 55, tzinfo=datetime.timezone.utc)


def item(name, reason, added="2026-12-28"):
    return {"id": name, "reason": reason, "what": f"Look at {name}", "added": added}


class Ledger(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def start(self, run_id, items):
        for name in items:
            if name not in self.queue():
                put(self.root, item(name, 4))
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

    def test_unfinished_work_comes_before_everything_but_urgent_work(self):
        for name, reason in (("a", 2), ("b", 4), ("c", 1)):
            put(self.root, item(name, reason))
        self.assertEqual([entry["id"] for entry in take(self.root, 9, first=["b"])], ["c", "b", "a"])

    def test_cut_off_work_belongs_to_the_last_run_of_the_same_task(self):
        self.start("r1", ["a", "b"])
        log_item(self.root, "r1", "a", "done")
        self.assertEqual(cut_off(self.root, "news"), (None, []))
        close_dead_runs(self.root, "r2", NOW)
        self.assertEqual(cut_off(self.root, "news"), ("r1", ["b"]))
        self.assertEqual(cut_off(self.root, "trends"), (None, []))
        start_run(self.root, "r0", "news", 30, ["b"], NOW + datetime.timedelta(hours=1))
        finish_run(self.root, "r0", "finished", [], NOW + datetime.timedelta(hours=2))
        self.assertEqual(cut_off(self.root, "news"), (None, []))

    def test_queue_uses_the_date_in_brisbane(self):
        self.start("r1", [])
        note_gap(self.root, "r1", 3, "No test of memory", NOW)
        self.assertEqual(take(self.root, 1)[0]["added"], "2026-12-28")
        drop(self.root, self.queue())
        replay_run(self.root, "r1")
        self.assertEqual(take(self.root, 1)[0]["added"], "2026-12-28")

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

    def test_item_finished_by_another_run_does_not_come_back(self):
        self.start("r1", ["a", "b"])
        self.start("r2", ["b"])
        log_item(self.root, "r2", "b", "done")
        close_dead_runs(self.root, "r2", NOW)
        self.assertEqual(self.queue(), ["a"])
        self.assertNotIn("b (not finished)", run_file(self.root, "r1").read_text("utf-8"))

    def test_same_gap_found_on_three_days_is_one_item(self):
        for run_id in ("r1", "r2", "r3"):
            self.start(run_id, [])
            note_gap(self.root, run_id, 3, "No independent  test of X", NOW)
        self.assertEqual(len(self.queue()), 1)
        note_gap(self.root, "r3", 5, "Memory page is old", NOW, "gap:review-memory")
        note_gap(self.root, "r3", 5, "Memory page is three weeks old", NOW, "gap:review-memory")
        self.assertEqual(self.queue()[1:], ["gap:review-memory"])

    def test_replay_brings_back_gaps_and_drops_finished_items(self):
        self.start("r1", ["a", "b"])
        log_item(self.root, "r1", "a", "done")
        note_gap(self.root, "r1", 2, "Failed F2", NOW, "gap:test-f2")
        for name in ("a", "b"):
            put(self.root, item(name, 4))
        drop(self.root, ["gap:test-f2"])
        self.assertEqual(self.queue(), ["a", "b"])
        replay_run(self.root, "r1")
        self.assertEqual([(entry["id"], entry["reason"]) for entry in take(self.root, 9)], [("gap:test-f2", 2), ("b", 4)])

    def test_queue_edited_by_hand_never_stops_a_run_or_loses_a_line(self):
        put(self.root, item("x", 4))
        path = self.root / "ledger/queue.md"
        path.write_text(path.read_text("utf-8") + "| topic:swarms | high | Look at swarms | |\n| please study robots |\n"
                        "|  | 2 | No name | 2026-12-01 |\n", "utf-8")
        put(self.root, item("y", 5))
        rows = take(self.root, 9)
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0]["what"], "No name")
        self.assertTrue(all(row["id"] for row in rows))
        text = " ".join(row["what"] for row in rows)
        for expected in ("Look at swarms", "please study robots"):
            self.assertIn(expected, text)

    def test_rescued_branches_are_remembered(self):
        self.assertEqual(rescued(self.root), set())
        remember_rescue(self.root, "claude/rescue-r1", "abc", NOW)
        remember_rescue(self.root, "claude/rescue-r2", "def", NOW)
        self.assertEqual(rescued(self.root), {("claude/rescue-r1", "abc"), ("claude/rescue-r2", "def")})

    def test_run_file_lists_pages_and_checks(self):
        self.start("r1", [])
        finish_run(self.root, "r1", "finished", [], NOW, ["topics/a.md"], ["topics/a.md: needs status"])
        text = run_file(self.root, "r1").read_text("utf-8")
        self.assertIn("## Pages changed\n\n- topics/a.md\n", text)
        self.assertIn("## Checks\n\n- topics/a.md: needs status\n", text)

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

    def test_an_item_that_stays_open_lets_others_go_first(self):
        put(self.root, item("a", 4))
        put(self.root, item("b", 4))
        put(self.root, item("urgent", 1))
        self.start("r1", ["a", "urgent"])
        finish_run(self.root, "r1", "finished", [], NOW + datetime.timedelta(days=1))
        self.assertEqual(self.queue(), ["urgent", "b", "a"])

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
