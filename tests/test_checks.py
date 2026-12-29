import re
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.pearl.catalogue import add_items
from scripts.pearl.checks import build_indexes, final_checks, pages
from scripts.pearl.files import read_page, write_page
from tests.helpers import REPO

NOTES = [f"sources/papers/2601.0000{number}.md" for number in range(1, 5)]
TOPIC = "topics/memory/agent-memory.md"
HYPOTHESIS = "hypotheses/build-speed.md"


class Checks(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="pearl-checks-"))
        self.addCleanup(shutil.rmtree, self.root)
        shutil.copy(REPO / "config.md", self.root)
        items = []
        for number, path in enumerate(NOTES, 1):
            item = f"arxiv:2601.0000{number}"
            items.append({"id": item, "title": f"Paper {number}", "date": "2026-01-01",
                          "url": f"https://arxiv.org/abs/2601.0000{number}"})
            self.copy("note.md", path)
            self.meta(path, id=item, url=items[-1]["url"])
        add_items(self.root, items)
        self.copy("topic.md", TOPIC)
        self.copy("hypothesis.md", HYPOTHESIS)

    def copy(self, template, path):
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / "templates" / template, self.root / path)

    def meta(self, path, **changes):
        meta, body = read_page(self.root / path)
        meta.update(changes)
        write_page(self.root / path, {key: value for key, value in meta.items() if value is not None}, body)

    def swap(self, path, old, new):
        text = (self.root / path).read_text("utf-8")
        self.assertIn(old, text)
        (self.root / path).write_text(text.replace(old, new), "utf-8")

    def problems(self, *paths):
        return final_checks(self.root, [Path(path) for path in paths or (*NOTES, TOPIC, HYPOTHESIS)])

    def one_problem(self, path, about, *paths):
        found = self.problems(*paths)
        self.assertEqual(len(found), 1, found)
        self.assertTrue(found[0].startswith(f"{path}: "), found)
        self.assertIn(about, found[0])

    def answered(self, grades):
        links = "\n".join(f"- [Paper](../../{path}), grade {grade}" for path, grade in zip(NOTES, grades))
        self.swap(TOPIC, "- [Title of the source](../../sources/papers/2601.00001.md), grade B", links)
        for path, grade in zip(NOTES, grades):
            self.meta(path, grade=grade, depth="L2")
        self.meta(TOPIC, status="Answered", independent_sources=len(grades))

    def test_the_templates_are_valid(self):
        self.assertEqual(self.problems(), [])

    def test_note_needs_a_grade(self):
        self.meta(NOTES[0], grade=None)
        self.one_problem(NOTES[0], "grade")
        self.meta(NOTES[0], grade="E")
        self.one_problem(NOTES[0], "grade")

    def test_note_says_how_far_the_source_was_read(self):
        self.meta(NOTES[0], depth=None)
        self.one_problem(NOTES[0], "depth")
        self.meta(NOTES[0], depth="main")
        self.one_problem(NOTES[0], "depth")

    def reviewed(self, path, **meta):
        self.meta(path, depth="L3", **meta)
        (self.root / path).write_text((self.root / path).read_text("utf-8")
                                      + "\n" + (REPO / "templates/claim-check.md").read_text("utf-8").partition("---\n")[2], "utf-8")

    def test_a_critical_review_needs_every_answer_of_the_claim_check(self):
        self.meta(NOTES[0], depth="L3")
        self.one_problem(NOTES[0], "Claim check")
        self.reviewed(NOTES[0])
        self.assertEqual(self.problems(), [])
        self.swap(NOTES[0], "- **Costs:**", "- **Price:**")
        self.one_problem(NOTES[0], "Costs")

    def test_an_answer_of_the_claim_check_cannot_be_empty(self):
        self.reviewed(NOTES[0])
        text = (self.root / NOTES[0]).read_text("utf-8")
        (self.root / NOTES[0]).write_text(re.sub(r"(\*\*Costs:\*\*).*", r"\1", text), "utf-8")
        self.one_problem(NOTES[0], "Costs")

    def test_a_confirmed_note_names_other_notes(self):
        self.reviewed(NOTES[0])
        self.meta(NOTES[0], depth="L4")
        self.one_problem(NOTES[0], "confirmed_by")
        self.meta(NOTES[0], confirmed_by=["arxiv:2601.00001"])
        self.one_problem(NOTES[0], "confirmed_by")
        self.meta(NOTES[0], confirmed_by=["arxiv:2601.99999"])
        self.one_problem(NOTES[0], "confirmed_by")
        self.meta(NOTES[0], confirmed_by=["arxiv:2601.00002"])
        self.assertEqual(self.problems(), [])

    def test_high_confidence_needs_a_critical_review(self):
        self.answered("BCC")
        self.meta(TOPIC, confidence="high")
        self.one_problem(TOPIC, "high confidence")
        self.reviewed(NOTES[1])
        self.one_problem(TOPIC, "high confidence")
        self.reviewed(NOTES[0])
        self.assertEqual(self.problems(), [])

    def test_a_lesson_needs_its_record(self):
        lessons = Path("ledger/lessons.md")
        self.copy("lesson.md", lessons)
        self.assertEqual(self.problems(lessons), [])
        self.swap(lessons, "- **Baseline:**", "- **Before:**")
        self.one_problem(lessons.as_posix(), "L-001 needs Baseline", lessons)
        self.swap(lessons, "- **Before:**", "- **Baseline:**")
        self.swap(lessons, "- **Status:** Proposed", "- **Status:** Great")
        self.one_problem(lessons.as_posix(), "L-001", lessons)

    def test_note_needs_its_sections(self):
        self.swap(NOTES[0], "## Limits", "## Other")
        self.one_problem(NOTES[0], "Limits")

    def test_note_needs_real_dates_and_a_link(self):
        self.meta(NOTES[0], published="last week")
        self.one_problem(NOTES[0], "published")
        self.meta(NOTES[0], published="unknown", url="see the paper")
        self.one_problem(NOTES[0], "url")

    def test_note_must_be_catalogued_under_its_own_name(self):
        self.meta(NOTES[0], id="arxiv:2601.99999")
        found = self.problems()
        self.assertTrue(any("catalogue" in problem for problem in found), found)
        self.assertTrue(any("2601.99999.md" in problem for problem in found), found)

    def test_answered_with_enough_strong_evidence(self):
        self.answered("BCC")
        self.assertEqual(self.problems(), [])

    def test_answered_with_sources_read_only_as_a_summary(self):
        self.answered("ABBC")
        self.meta(NOTES[0], depth="L1")
        self.assertEqual(self.problems(), [])
        self.meta(NOTES[1], depth="L1")
        self.one_problem(TOPIC, "read beyond the summary, not 2")

    def test_answered_needs_a_strong_source_that_was_read(self):
        self.answered("ACCC")
        self.meta(NOTES[0], depth="L1")
        self.one_problem(TOPIC, "strong")

    def test_answered_with_two_sources(self):
        self.answered("AB")
        self.one_problem(TOPIC, "three")

    def test_answered_with_three_sources_that_are_not_independent(self):
        self.answered("ABB")
        self.meta(TOPIC, independent_sources=2)
        self.one_problem(TOPIC, "three")

    def test_answered_without_a_strong_source(self):
        self.answered("CDC")
        self.one_problem(TOPIC, "strong")

    def test_cannot_claim_more_sources_than_it_links(self):
        self.meta(TOPIC, independent_sources=5)
        self.one_problem(TOPIC, "independent_sources")

    def test_claim_without_a_note(self):
        self.swap(TOPIC, "## Approaches compared", "- Memory always helps.\n\n## Approaches compared")
        self.one_problem(TOPIC, "Memory always helps")

    def test_claim_with_only_an_outside_link(self):
        self.swap(TOPIC, "## Approaches compared", "It is [fast](https://example.org).\n\n## Approaches compared")
        self.one_problem(TOPIC, "It is")

    def test_claim_over_two_lines_is_one_claim(self):
        self.swap(TOPIC, "with a link to its note. (", "with a link\n  to its note. (")
        self.assertEqual(self.problems(), [])

    def test_topic_status_must_be_known(self):
        self.meta(TOPIC, status="Done")
        self.one_problem(TOPIC, "status")

    def test_topic_page_rules_apply_to_other_page_folders(self):
        self.copy("topic.md", "companies/openai.md")
        self.meta("companies/openai.md", reviewed=None)
        self.swap("companies/openai.md", "../../sources", "../sources")
        self.one_problem("companies/openai.md", "reviewed", "companies/openai.md")

    def test_broken_link(self):
        self.swap(TOPIC, "- What we do not know yet.", "- See [planning](../planning/plans.md).")
        self.one_problem(TOPIC, "../planning/plans.md")

    def test_link_broken_by_deleting_another_page(self):
        (self.root / NOTES[3]).unlink()
        self.swap(HYPOTHESIS, "Nothing yet.\n\n## Evidence against",
                  "- [Paper 4](../sources/papers/2601.00004.md)\n\n## Evidence against")
        self.one_problem(HYPOTHESIS, "2601.00004", TOPIC)

    def test_link_to_a_missing_heading(self):
        (self.root / "glossary.md").write_text("# Glossary\n\n### Agent (AI)\n\nx\n", "utf-8")
        self.swap(TOPIC, "- What we do not know yet.", "- An [agent](../../glossary.md#agent-ai).")
        self.assertEqual(self.problems(), [])
        self.swap(TOPIC, "#agent-ai", "#robot")
        self.one_problem(TOPIC, "#robot")

    def test_titles_in_tables_that_scripts_write_are_not_links(self):
        for path in ("sources/catalogue/papers-undated.md", "ledger/queue.md", "ledger/runs/r1.md"):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text("# X\n\nLearning f[x](t) and [a](b.md)\n", "utf-8")
        self.assertEqual(self.problems(), [])

    def test_links_in_code_do_not_count(self):
        self.swap(TOPIC, "- What we do not know yet.", "```\n[x](nowhere.md)\n```\n\n- `[y](nowhere.md)` is an example.")
        self.assertEqual(self.problems(), [])

    def test_eleventh_open_hypothesis(self):
        for number in range(9):
            self.copy("hypothesis.md", f"hypotheses/idea-{number}.md")
        self.assertEqual(self.problems(), [])
        self.copy("hypothesis.md", "hypotheses/one-too-many.md")
        self.one_problem("hypotheses", "11 are open")

    def test_evidence_counted_twice(self):
        self.swap(HYPOTHESIS, "Nothing yet.\n\n## Evidence against",
                  "- [Paper](../sources/papers/2601.00001.md)\n\n## Evidence against")
        self.one_problem(HYPOTHESIS, "2601.00001")

    def test_supported_needs_new_evidence_and_an_expiry_date(self):
        self.meta(HYPOTHESIS, status="supported", result_expires="2026-04-01")
        self.one_problem(HYPOTHESIS, "Evidence for")
        self.swap(HYPOTHESIS, "Nothing yet.\n\n## Evidence against",
                  "- [Paper](../sources/papers/2601.00002.md)\n\n## Evidence against")
        self.assertEqual(self.problems(), [])
        self.meta(HYPOTHESIS, result_expires="none")
        self.one_problem(HYPOTHESIS, "result_expires")

    def test_hypothesis_must_say_what_would_disprove_it(self):
        self.swap(HYPOTHESIS, "Written before any testing. Say what result would make it wrong.", "")
        self.one_problem(HYPOTHESIS, "What would disprove it")

    def test_hypothesis_needs_a_null_hypothesis(self):
        self.swap(HYPOTHESIS, "What we assume until the evidence says otherwise: there is no difference.", "")
        self.one_problem(HYPOTHESIS, "Null hypothesis")

    def pointers_page(self, links):
        self.copy("topic.md", "topics/planning/planning.md")
        write_page(self.root / "topics/planning/planning.md",
                   {**read_page(self.root / TOPIC)[0], "status": "Pointers only", "independent_sources": 0},
                   f"# Planning\n\n## Where to look next\n\n{links}\n")

    def test_pointer_without_a_description(self):
        self.pointers_page("- [Survey](https://example.org) compares the main ways agents plan.")
        self.assertEqual(self.problems("topics/planning/planning.md"), [])
        self.pointers_page("- [A very long and helpful title](https://example.org)")
        self.one_problem("topics/planning/planning.md", "A very long", "topics/planning/planning.md")
        self.pointers_page("")
        self.one_problem("topics/planning/planning.md", "Where to look next", "topics/planning/planning.md")

    def test_a_page_that_is_not_started_only_needs_its_status(self):
        write_page(self.root / TOPIC, {"status": "Not started"}, "# Agent memory\n\nNothing yet.\n")
        self.assertEqual(self.problems(), [])

    def test_unreadable_page(self):
        (self.root / TOPIC).write_text("---\nstatus\n---\n# X\n", "utf-8")
        self.one_problem(TOPIC, "colon")

    def test_item_catalogued_twice(self):
        page = next((self.root / "sources/catalogue").glob("papers-*.md"))
        shutil.copy(page, page.with_name("papers-undated.md"))
        found = self.problems()
        self.assertEqual(len(found), 4, found)
        self.assertIn("catalogued twice", found[0])

    def test_deleted_pages_are_skipped(self):
        (self.root / HYPOTHESIS).unlink()
        self.assertEqual(self.problems(), [])

    def test_pages_left_by_an_interrupted_run_are_found(self):
        self.assertIn(Path(TOPIC), pages(self.root))
        self.assertIn(Path(NOTES[0]), pages(self.root))

    def test_indexes_are_repeatable_and_count_each_status(self):
        self.pointers_page("- [Survey](https://example.org) compares the main ways agents plan.")
        build_indexes(self.root)
        first = {path: path.read_bytes() for path in self.root.rglob("*.md")}
        build_indexes(self.root)
        self.assertEqual({path: path.read_bytes() for path in self.root.rglob("*.md")}, first)
        coverage = (self.root / "coverage.md").read_text("utf-8")
        for line in ("| Answered | 0 |", "| Partial | 1 |", "| Pointers only | 1 |", "| Not started | 0 |",
                     "[Topic name](topics/memory/agent-memory.md)"):
            self.assertIn(line, coverage)
        for folder in ("topics", "topics/memory", "hypotheses", "sources/papers", "sources/catalogue", "ledger"):
            self.assertTrue((self.root / folder / "index.md").exists(), folder)
        self.assertEqual(self.problems("coverage.md", TOPIC, "topics/memory/index.md"), [])


if __name__ == "__main__":
    unittest.main()
