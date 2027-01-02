# News

## Purpose

Find what was published since the last news run and keep only what changes what we know. This is not a news feed.

## Minutes

15

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task news --minutes 15 --items 1 --only news`
3. Open the news runs in [the run list](../ledger/index.md) and the [queue](../ledger/queue.md). Continue an unfinished arXiv search first, using its recorded fixed bounds and next offset. For a fresh search, end at this run's start in UTC and start three days before the most recent explicitly completed arXiv window's end, or seven days before this run if none is recorded. The overlap catches some delayed records; submission time is not publication time. Do not treat the end of a run as proof of coverage.
4. Use the actual UTC bounds in the [arXiv date query](https://info.arxiv.org/help/api/user-manual.html#query), in YYYYMMDDHHMM form, for example `python3 scripts/run.py fetch arxiv "(ti:agent OR ti:agentic) AND submittedDate:[202612240000 TO 202612310000]" --count 100`. Keep the same bounds for all pages. Before fetching a fresh window, record the bounds and offset in a named gap (for example `gap:news-arxiv-202612240000-202612310000-0`) using the gap command with reason 4, and save. For a continuation use the existing gap. Check the remaining time before each fetch and leave time for saving. Follow the reported next offset even if every fetched paper was already known; catalogue insertions are not a measure of search coverage. After each successful page, tag the new items, record its count and offset with the done command, and record a gap with the next offset if more results remain. Save these together in one batch. Only close the window when the command reports its end and all its pages have been saved; include the UTC bounds, total matches, and completion in the final page's done result. This is coverage of the returned search, not proof that the service indexed every paper. On a failed fetch, leave the same gap open. When time allows, start the next overlapping window. If the earlier bounds cannot be verified, explicitly record the uncertainty rather than claiming completeness.
5. In [the registry](../sources/registry.md), open the sources of the kind `news`, starting with the ones checked longest ago. Catalogue what is about agents, and write today's date under "last checked".
6. Tag every new item with topics and importance. Skip what is not about agents.
7. For the few items that contradict or clearly extend a page, write a note and update the page. A page people may rely on changes its advice only after a critical review of the new source (L3). A contradiction of a page people may rely on goes to the queue first: `python3 scripts/run.py gap --reason 1 --what "New study contradicts the memory page on summaries"`.
8. Save after every batch: `python3 scripts/run.py save -m "Catalogue new papers"`
9. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Catalogue lines for everything relevant, at most three notes, and changes to pages only where knowledge changed.

## When to stop

When the intended searches are exhausted, or when `time` says `close`. Leave unfinished dates, offsets and failed sources as gaps; a finished run can still have incomplete coverage.
