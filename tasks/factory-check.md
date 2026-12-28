# Factory check

## Purpose

Decide once a week whether a combination of software type, cloud and way of working has enough evidence to be published as factory advice.

## Minutes

20

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task factory-check --minutes 20 --items 1 --only factory`. It normally offers no items. What a combination lacks is in [the queue](../ledger/queue.md) as `gap:factory-`, where gap research works on it.
3. Read [readiness](../factory/readiness.md) and the results of finished samples.
4. Check each result against "Ready to recommend":
   - the options were compared, in samples or by strong independent evidence;
   - at least two independent sources support the choice, one of them strong, and a sample counts as one;
   - remaining disagreements are explained;
   - the result can be repeated from what was recorded;
   - the advice says which kind of application it applies to.
5. Update which combinations are covered. A combination is covered when its topics are "Answered" and it has at least one practical example with results.
6. For the most promising combination, record what is missing: `python3 scripts/run.py gap --reason 3 --id gap:factory-web-api-azure --what "Web API on Azure needs a measured example"`
7. List designs that are still waiting for the owner.
8. `python3 scripts/run.py save -m "Update factory readiness"`
9. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.

## What to write

An honest readiness page. "Not enough information yet" is a correct result.

## When to stop

When every combination was checked. Do not publish a factory snapshot. When the first combination is covered, tell the owner, because the factory needs its own design first.
