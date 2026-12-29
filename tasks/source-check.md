# Source check

## Purpose

Once a month, check that the sources are still worth trusting, and look for better ones.

## Minutes

60

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task source-check --minutes 60 --items 1 --only source`
3. `python3 scripts/run.py versions` asks arXiv and OpenAlex about every paper with a note. It queues papers that were withdrawn, and those with a newer version than the one we read. Deal with the withdrawn ones now: note `withdrawn` with its date at the top of the note, and take the claim off every page.
4. Take the rows in [the registry](../sources/registry.md) that say "Not reviewed yet", then those with three or more failures, then the oldest.
5. Open each one. Write why we trust it and for what, its limits, whether it can be read from here, and today's date. Set failures back to 0 if it answered. A site that can be read only in part is not a failure. Write what is missing under its limits.
6. Mark a source as dropped, with the reason, if it is gone, no longer maintained, or was often wrong. Keep the row.
7. Look for sources that are missing, above all independent tests, standards, and fields other than software.
8. For notes that rely on a withdrawn source: `python3 scripts/run.py gap --reason 1 --what "Paper withdrawn, recheck the memory page"`
9. `python3 scripts/run.py save -m "Check ten sources"`
10. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

Updated registry rows, and gaps for pages that lost a source.

## When to stop

When no row is older than a month, or when `time` says `close`.
