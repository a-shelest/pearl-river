# Lessons

What the system learned about its own research. The weekly learning review writes here. Any run may propose an improvement to the instructions, scripts or settings, but only the owner approves one.

## Proposed changes

Each one says what should change, why, and what should improve. None of these is approved yet. Approved ones move to the next section.

- **2026-12-28, one five-hour allowance:** The first burst used up its allowance after 3 hours and 16 minutes of the planned 270 minutes. Set later bursts to about 190 minutes, so that the closing work fits in too.
- **2026-12-28, look for important papers by citations:** Add a step that sorts OpenAlex results by citations for each topic. Searching arXiv by date and keyword missed well over 200 widely cited works, some of them the basis of their field.
- **2026-12-28, look for jobs without a page:** Once a week compare the pages with a list of jobs that readers ask about. Late in the burst this showed that context, web research, voice, office work, training and moving old code had no page.
- **2026-12-28, quicker commands:** Let `add` read title and date from arXiv or OpenAlex, and let `tag` and `done` take a file with many lines. Single calls cost much of the time.
- **2026-12-28, one paper with two names:** Let `known` and `add` notice the same paper under its arXiv number and its DOI. Three pairs were found by hand.
- **2026-12-28, tags by rule:** Allow tags that come from words in the title, and mark them as such. All tags of the burst were made that way.
- **2026-12-28, more sources:** Add to the registry the pages with results that worked well: SWE-rebench, the Kotlin benchmark, the Next.js tests, Epoch AI's reviews of tests, the evaluations on gov.uk and customer stories on openai.com (grade C).
- **2026-12-28, text addressed to agents:** One README in the study (browser-use) asks AI agents to send a report. It was not followed. Tell runs to expect this. A safety check stopped one command soon after, perhaps because of it.
- **2026-12-28, topics that stay open:** Give an item that a run leaves open a later place in the queue. Agentic software development was picked first in both runs so far, because it stayed open and its name comes first in the alphabet. Other topics would get their turn. This run closed it and queued what is missing as a gap instead.
- **2026-12-28, weak surveys:** Say in `AGENTS.md` which grade a survey gets when it does not say how it chose its sources. The table fits studies and company claims. This run used C, for a weak method. Runs would then grade the same way.
- **2026-12-28, learning review items:** Drop `--items 2 --only hypothesis,question` from `tasks/learning-review.md`, or add a step that uses the items. Hypotheses are never in the queue, so the run always gets two questions that no step mentions, and lists them as not finished.
- **2026-12-28, gap research outside the queue:** The weekly 20 minutes outside the queue would fill a short run completely. Tie it to a share of the time, such as a quarter.
- **2026-12-28, sample and factory checks:** Say in both task files that their `start` command normally offers nothing, and that gap research works on their gaps. They look for `sample` and `factory`, but save gaps as `gap:sample-` and `gap:factory-`.
- **2026-12-28, what a sample result means:** Say in the sample list what we would advise after each possible result. The check asks for it, so no sample can pass today.
- **2026-12-28, question test:** Say in `tasks/trends.md` that "honestly unknown" also goes to the queue, and whether a link counts as "sent to a checked source" when only the abstract was read. This run queued the unknown ones and counted the abstract.
- **2026-12-29, publishers that refuse programs:** ACM, INFORMS, SAGE, Taylor and Francis and parts of ScienceDirect ask for a check that the reader is a person. Look for an open copy first, through the lists of OpenAlex, arXiv and Europe PMC. Eleven papers stayed closed and wait as `gap:blocked-papers` items. A person could open them in a browser.
- **2026-12-29, what summaries leave out:** Reading further changed a number or conclusion in about one of six notes. Mostly the summary hid what the comparison was, that a gain was a share of a low start, or that a difference could be chance. Say in the note template that these three must be named.
- **2026-12-29, versions:** Earlier versions of preprints often have other numbers than the published ones, and one paper had been withdrawn by its authors. Let `known` show the latest version and whether a paper was withdrawn.
- **2026-12-29, a queue for reading:** The `read:` items ran out after half of the first run. `gap` accepts only names that start with `gap:`, so 24 more were added as `gap:read-4-...`, with four papers each. Let `gap` accept `read:` names too, so that `--only read` finds them. About 780 notes on papers still rest on a summary.
- **2026-12-29, look at `coverage.md` before a new page:** This run first wrote a page that repeated half of the page on questions to databases, and then cut it back. Let `done` or `check` warn when two pages cite mostly the same notes.
- **2026-12-29, search for the hypothesis and not the topic:** General searches on the web found two of the best sources of this run, a study of 655 firms and a test of four guided processes. Neither is on arXiv. Let gap research search the web first and arXiv second.
- **2026-12-29, a line in `mission.md` to correct:** It says that checking with the compiler while the agent writes gave up to 11% more passed tests. The paper shows 3 to 11%, most for the weakest model, and no clear rise in solved tasks. Runs may not write to this file, so the owner has to approve the change.
- **2026-12-29, choosing notes to read:** The second reading run used up the `read-4` items in its first minutes and then chose notes itself: those marked `summary`, sorted by how many pages and how many lines of `best-fit.md` cite them. This worked well. Let `next` do it, so that no list has to be kept in the queue.
- **2026-12-29, free copies:** For more than 30 papers whose publisher is closed or was not tried, a search for the title on arXiv found a free copy by the same authors. For 21 more, mostly on health, PubMed Central had the full text, and its interface for programs answers at once. Nature's own site refused programs that day (error 503). OpenAlex also lists free copies at universities and preprint servers (`locations` of a work), and led to nine more. Two law libraries and one university refused programs. Let `known` look in these three places before a paper is recorded as blocked.
- **2026-12-29, how far `main` goes:** The second run raised about 630 notes from `summary` to `main` in one hour. For most papers it read the summary, the stated limits and the passages around the deciding numbers, found by a program, and not the whole method and results. That finds wrong numbers and missing controls. It can miss a weak method. Let the owner decide if `main` needs a stricter meaning, or a level between the two.
- **2026-12-29, checking numbers by program:** A small program that lists the numbers of a note that the paper does not contain found few faults. Most wrong notes had right numbers with a wrong meaning: a share of a start value taken as points, odds taken as chance, ties counted as losses, the best case given as the usual one, or no word about a simpler control that did as well. Look for these five first. At the end of the second run the same program went over 572 notes: 18 had a number that the paper writes in another way, and one had a number from an older version.
- **2026-12-29, text addressed to agents:** The start page of ModulithBench tells AI agents to stop reading, run its tasks and hand in results. It was not followed.
- **2026-12-29, what a percentage hides:** The third reading run read the method, the main results and the limits of papers behind notes that the second run had marked `main`. About one note in six had a wrong or misleading statement, though most of its numbers were right. Four kinds came up again and again: the highest value given as if it were typical, a comparison without its strongest control, a cost left out (tasks lost, false alarms, tokens), and an average over groups that differ a lot. Say in the note template that a note names what a percentage is a share of, the best simple alternative and the price of the method.
- **2026-12-29, which result counts:** Late in the third reading run two more patterns showed. Papers on a defence often name the first step in their summary (how often the bad text is found), while the table shows that the harmful end result still happens. And a summary can stress what was seen in records while the paper's own experiment did not show it. Tell runs to look for the end result and for the experiment first.
- **2026-12-29, order of reading:** Papers with an odd or striking number were wrong most often, and so were papers in health journals. Long notes with their own limits were nearly always right. Let `next` offer short notes on pages marked "Answered" first.

## Approved changes, and whether they worked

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
