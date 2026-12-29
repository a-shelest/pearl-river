# News

## Purpose

Find what was published since the last news run and keep only what changes what we know. This is not a news feed.

## Minutes

15

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task news --minutes 15 --items 1 --only news`
3. Open the last finished news run in [the run list](../ledger/index.md) and note its date. If there is none, go back seven days.
4. Fetch papers since then: `python3 scripts/run.py fetch arxiv "ti:agent OR ti:agentic" --count 100`. If all 100 are new, fetch the next page with `--start 100`.
5. In [the registry](../sources/registry.md), open the sources of the kind `news`, starting with the ones checked longest ago. Catalogue what is about agents, and write today's date under "last checked".
6. Tag every new item with topics and importance. Skip what is not about agents.
7. For the few items that contradict or clearly extend a page, write a note and update the page. A page people may rely on changes its advice only after a critical review of the new source (L3). A contradiction of a page people may rely on goes to the queue first: `python3 scripts/run.py gap --reason 1 --what "New study contradicts the memory page on summaries"`.
8. Save after every batch: `python3 scripts/run.py save -m "Catalogue new papers"`
9. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Catalogue lines for everything relevant, at most three notes, and changes to pages only where knowledge changed.

## When to stop

When everything since the last run is catalogued, or when `time` says `close`. Add a gap that names the date you reached if there is more.
