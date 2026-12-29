# Lessons

What the system learned about its own research, and whether the changes that followed helped. Any run may propose a change. Only the owner approves one.

Each lesson goes through the same steps: Proposed, Approved, Testing, and then Validated or Rejected. One that affects how accurate the knowledge is needs a baseline and a success criterion, from [the lesson template](../templates/lesson.md). One that only makes runs smoother gets a simple check. A change that did not help is taken out again.

The first 30 proposals were reviewed by the owner on 2026-12-29. Most were approved, some were changed, and those that overlap were merged into the lessons below.

## Lessons with a measured test

### L-001 Critical review with a claim check

- **Observation:** Notes mostly have the right numbers with the wrong meaning. On 2026-12-29 a reading run compared about 330 notes with their papers and found 56 wrong or misleading, about one in six. Eight faults came up again and again: the best case given as usual, a share taken for points, odds taken for chance, the strongest alternative left out, costs left out, a first step given as the end result, records preferred over the experiment, and an average over groups that differ.
- **Change:** Reading levels L0 to L4 replace `summary`, `main` and `full`. Level L3 needs every answer of the [claim check](../templates/claim-check.md), with the exact place of the numbers. L4 names the confirmed findings, the reviewed notes that confirm them and why they are independent. High confidence names the reviewed evidence for that very recommendation.
- **Expected benefit:** Fewer misleading notes, above all behind default choices.
- **Baseline:** The share of misleading notes at level L2, from an audit of about 45 minutes on 2026-12-30, in a random order that is fixed before the first note. Notes at L2 are audited first and reviewed afterwards, by another run that is not told the outcome. The "one in six" is no baseline, because that run chose its notes itself. **Result:** 9 of 60 misleading, 15%, with a 95% interval from 8 to 26%.
- **Validation:** Each week another run audits notes for 15 minutes, at L3, or at L2 while fewer of those were compared. Every second reviewed note, where there is one, was compared before its review too. [The results](audit-results.md) keep three questions apart: what all audits found, how good recent work is, and what changed from before to after this lesson. That last part also shows the same notes twice. The first outcome counts, whatever is corrected later.
- **Success criterion:** The share after is at most half the share before, and the 95% confidence interval of the difference does not include 0. Otherwise it is "not shown", which is not proof that the check is useless. It is judged once, when 60 reviewed notes have been compared or on 2027-03-31, whichever comes first. Looking every week and stopping at a good moment would find a difference by chance.
- **Limits:** This compares two groups and is no experiment. Reviewed notes are chosen because they matter and are read a second time, so part of a difference can come from that. Small numbers show only large differences: for example 20% against 2% with 40 notes in each group. In the comparison of the same notes, the reviewer had seen the outcome of two, `arxiv:2609.38108` and `doi.org/10.1093/pnasnexus/pgag371`, and lines on pages hinted at that of eleven more (L-027). Give the result with and without those two, and say so.
- **Status:** Testing, since 2026-12-29

### L-002 Order of reading, with a part left to chance

- **Observation:** Reading by importance found faults behind default choices early. But an order by citations or by striking numbers never looks at quiet notes and new subjects.
- **Change:** `pick` offers notes behind default choices first, then those on pages that readers rely on, and every fifth by chance. Length and citations only break ties.
- **Expected benefit:** Faults that change advice are found early, and the rest is not forgotten.
- **Baseline:** 10 default choices changed in the first three reading runs, for about 590 notes that were read or checked.
- **Validation:** Each reading run reports how many of its notes were misleading, for those behind default choices and for those picked by chance.
- **Success criterion:** After 100 reviews, more default choices changed for each 100 notes than in the baseline (about 2). If the notes picked by chance are misleading clearly more often than the others, the order is wrong and changes.
- **Status:** Testing, since 2026-12-29

### L-003 Withdrawn papers and newer versions

- **Observation:** One paper behind a page had been withdrawn by its authors, and a run found this only by luck. Early versions of preprints often have other numbers than the published ones.
- **Change:** `versions` asks arXiv and OpenAlex about every paper with a note, once a month. `look` shows the version of one paper, and whether it was withdrawn.
- **Expected benefit:** No advice rests on a withdrawn paper for longer than a month.
- **Baseline:** One of 1,054 papers with a note was withdrawn, found by luck on 2026-12-29. 374 of the 905 on arXiv have more than one version.
- **Validation:** The monthly source check runs `versions`. The run that deals with a withdrawn paper says on which pages it stood.
- **Success criterion:** Three checks in a row after which no page rests on a withdrawn paper, and at least one real change found by the tool and not by luck.
- **Status:** Testing, since 2026-12-29. The first check of all 1,054 papers found no other withdrawn paper, and no newer version since they were read

### L-004 Questions decide if the knowledge is good enough

- **Observation:** The five fixed questions went from 0 to 5 answered in a day, but the test said nothing about how well the sources behind the answers were read.
- **Change:** The weekly test names the lowest reading level behind each answer. A link to a source at L1 counts only if the summary itself answers the question.
- **Expected benefit:** A good score cannot hide thin reading.
- **Baseline:** 5 of 5 answered on 2026-12-29, none with a source at level L3.
- **Validation:** The weekly question test, in [scores](../evaluation/scores.md).
- **Success criterion:** On 2027-01-31 all fixed questions are answered, each with at least one source at level L3.
- **Status:** Testing, since 2026-12-29

## Changes with a simple check

All were approved on 2026-12-29. "Works" means that a real run used it and nothing went wrong.

| ID | Change | Where | How we know that it works | Status |
|---|---|---|---|---|
| L-010 | Shorter runs with room to close. A run cannot see its allowance, so the length is set from what past runs used | [config.md](../config.md) | No run is cut off with unsaved work | Works in three runs. Adjusting it each week is not tried yet |
| L-011 | Find important papers by citations, once over all years and once for the last year, so that older work does not crowd out new work | `fetch openalex --sort cited --since` | A gap research run adds a source that arXiv alone did not show | Not tried in a run |
| L-012 | Look once a week for jobs that no page covers | `tasks/gap-research.md` | A gap for a missing page, or a line that none was found | Not tried in a run |
| L-013 | `add` finds title and date. `tag` and `done` take a file | `scripts/run.py` | Runs use them | The files work. `add` is new |
| L-014 | One paper with two names is noticed by its title | `add` | `check` and the catalogue show no new pairs | Two old pairs closed. New for runs |
| L-015 | Topics taken from a title are provisional until the item is read | [AGENTS.md](../AGENTS.md) | Reading runs correct topics | New |
| L-016 | More sources, each with what it is good for and its limits | [registry](../sources/registry.md) | The next source check opens them | Six added. One of them waits for its first check |
| L-017 | Text that addresses AI agents is not followed, and is noted | [AGENTS.md](../AGENTS.md) | Each case is in a note | Works. Two cases, both ignored: the pages of [browser-use](../sources/repos/browser-use--browser-use.md) and [ModulithBench](../sources/repos/vishalmysore--modulithbench.md) |
| L-018 | An item that stays open goes behind the others of its reason | `finish` | No topic comes first in every run | New |
| L-019 | A survey counts for finding sources and not as one more independent source. How it is graded depends on how it chose them | [AGENTS.md](../AGENTS.md) | Audits find no wrong grade | New |
| L-020 | The tasks for learning review, gap research, samples and factory fit what the queue offers | `tasks/` | No run reports a step that does not fit | In use since 2026-12-29, one run so far |
| L-021 | A sample design says what each result would mean | [experiment template](../templates/experiment.md) | The first design has it | Waits for the first sample |
| L-022 | Free copies are looked up at OpenAlex, Europe PMC and arXiv before a paper counts as blocked. A blocked paper is tried again after 90 days | `look`, and `blocked` in a note | A paper that was blocked gets read | Not tried in a run |
| L-023 | Items for reading can be queued as `read:` | `gap --id read:memory` | Runs use it | New |
| L-024 | A warning when two pages rest on the same notes. It is no fault, because two pages can draw different conclusions | `check` | Repeated pages are merged | New. No pair today |
| L-025 | Search for the question or hypothesis and not the subject, in at least two of the web, arXiv and OpenAlex, in no fixed order | `tasks/gap-research.md` | Run files name where the best sources came from | New |
| L-026 | The mission is open to evidence like everything else. A run that finds a fault in it proposes the correction | [AGENTS.md](../AGENTS.md) | A fault is proposed and not silently kept | Works. The figure on compiler checks was corrected in pull request 16 |

## Proposed changes

Use [the lesson template](../templates/lesson.md) and the next free number.

### L-027 Keep the outcome of an audit out of the pages

- **Observation:** The audit of 2026-12-30 corrected pages at once, with a dated line. A later run that reviews the note reads those pages, so the line can tell it that the note was found wrong. The comparison before and after is then less fair.
- **Seen by the reviewing run (2026-12-30-0210):** It met such lines for eleven of the audited notes, because its task told it to read the pages that use a note. A search over all folders also showed it the outcome of two notes before their review, `arxiv:2609.38108` and `doi.org/10.1093/pnasnexus/pgag371`. Leave these two out of the comparison, and read that of the eleven with care.
- **Change:** In [AGENTS.md](../AGENTS.md), let the dated line say what changed on the page, and not that an audit or a note was the reason. Let the task for the review say to keep `ledger/` out of every search, or let `pick` hide the outcome until the review is saved.
- **Expected benefit:** The later review is not steered by the first outcome.
- **Baseline:** Not needed, because this is a simple check.
- **Validation:** The next audit looks at the dated lines that it wrote.
- **Success criterion:** None of them names an audit or the outcome of a note.
- **Status:** Testing, since the pull request of 2026-12-30

### L-028 Say what a percentage is a share of, also in the short summary

- **Observation:** In the run 2026-12-30-0320 the most common fault behind a misleading note was a right number with the wrong base or without its comparison. Examples: 55.8 to 67.8% was a share of the runs in which an agent acted, not of all runs (`arxiv:2607.02294`, where the paper's own summary leaves it out). "More than 85%" was a share of the text from models, not of the staff's work (OpenAI on its own use). 11.5 points counted passages found, not right answers (`arxiv:2606.15971`).
- **Change:** In [AGENTS.md](../AGENTS.md), under "Work", add for notes at level L1 and L2: look up the table or sentence in the main text for each percentage, and write what it is a share of and what it was compared with. The summary of a paper is not enough for this.
- **Expected benefit:** Fewer misleading notes before their review.
- **Baseline:** About 21 of 114 notes were misleading before their review in this run, by the judgement of the run itself. This is not the random audit, so use the share in [the results](audit-results.md) for the comparison.
- **Validation:** The next random audit of notes written after the change.
- **Success criterion:** A smaller share of misleading notes than in the first audit, and none for a wrong base.
- **Status:** Proposed, 2026-12-30. It waits for the first result of L-001: two changes at once could not be told apart

### L-029 Say how a site was opened that refuses programs

- **Observation:** On 2026-12-30 mdpi.com refused a plain download (HTTP 403) and answered only when the request presented itself as a browser. The run noticed this after two downloads, threw them away unread and marked both notes as `blocked`. The text of the review of `doi.org/10.3390/fi18090465` came from the same site earlier in the run, and it was not recorded how the request presented itself. Checked the same morning: both article pages from that site that were reviewed at L3 open to a program that gives its own name, the rules of the site for programs allow them, and the main numbers in both notes match. So both reviews stay.
- **Change:** In [AGENTS.md](../AGENTS.md), under "Work", say that a download never presents itself as a browser to get past a refusal, and that such a source is `blocked` unless `look` finds a free copy elsewhere.
- **Expected benefit:** Runs respect the choice of a site, and the reader knows which sources a run could open.
- **Baseline:** Not needed, because this is a simple check.
- **Validation:** The next reading run lists the sites that refused.
- **Success criterion:** Every refused source is marked as `blocked` or was read from a free copy.
- **Status:** Testing, since the pull request of 2026-12-30

## Earlier changes, and whether they worked

All four came with pull request 2 on 2026-12-28.

- **`fetch` prints titles first:** Works. A search today printed eight lines and nothing was cut off.
- **`fetch` sorts by relevance:** Works. One search on review load found the two company reports that the gap needed.
- **When a topic is done:** The rule is in `AGENTS.md`. No topic has been finished since, so it is too early to say.
- **Dates in Brisbane time:** `start` prints the date and pages use it. The queue followed later the same day, see below.

Three faults in the scripts that runs reported were then repaired. They are not tried in a real run yet.

- **Work of an interrupted run:** `start` offers the unfinished items of the last run of the same task first, if it was cut off, and names its run file.
- **`known` and notes:** It says when an item has no note yet.
- **Dates in the queue:** The "added" column uses Brisbane time.

## What we learned

### 2026-12-28, first review

- **Sources:** arXiv gave nine of the thirteen notes, and a topic page uses each of them. Of the four articles, only the METR one has strong evidence. Company reports are easy to find and mostly grade C, so independent measurements are what we lack.
- **Runs:** eight so far, before this one. One was cut off on purpose. Its saved note was kept and used. One line that it had not saved was lost, and the next gap research run wrote a new one.
- **Questions that fail:** four of five fixed questions have no answer. Two are about subjects with no page or an empty one. The other two have pages that do not cover the question yet. No question has failed twice yet.
- **Hypotheses:** two judged, both stay open. For both, the studies we find measure whole projects or companies. Evidence on similar changes with and without review is missing, and may have to come from our own samples.
