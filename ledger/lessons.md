# Lessons

What the system learned about its own research. The weekly learning review writes here. Any run may propose an improvement to the instructions, scripts or settings, but only the owner approves one.

## Proposed changes

Each one says what should change, why, and what should improve. None of these is approved yet. Approved ones move to the next section.

- **2026-12-28, topics that stay open:** Give an item that a run leaves open a later place in the queue. Agentic software development was picked first in both runs so far, because it stayed open and its name comes first in the alphabet. Other topics would get their turn. This run closed it and queued what is missing as a gap instead.
- **2026-12-28, weak surveys:** Say in `AGENTS.md` which grade a survey gets when it does not say how it chose its sources. The table fits studies and company claims. This run used C, for a weak method. Runs would then grade the same way.
- **2026-12-28, learning review items:** Drop `--items 2 --only hypothesis,question` from `tasks/learning-review.md`, or add a step that uses the items. Hypotheses are never in the queue, so the run always gets two questions that no step mentions, and lists them as not finished.
- **2026-12-28, gap research outside the queue:** The weekly 20 minutes outside the queue would fill a short run completely. Tie it to a share of the time, such as a quarter.
- **2026-12-28, sample and factory checks:** Say in both task files that their `start` command normally offers nothing, and that gap research works on their gaps. They look for `sample` and `factory`, but save gaps as `gap:sample-` and `gap:factory-`.
- **2026-12-28, what a sample result means:** Say in the sample list what we would advise after each possible result. The check asks for it, so no sample can pass today.
- **2026-12-28, question test:** Say in `tasks/trends.md` that "honestly unknown" also goes to the queue, and whether a link counts as "sent to a checked source" when only the abstract was read. This run queued the unknown ones and counted the abstract.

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
