# Sample check

## Purpose

Decide each day whether there is enough evidence to design a small sample project. The samples are in [readiness](../factory/readiness.md).

## Minutes

30. About five if nothing relevant changed.

## Steps

1. Read the rules for research runs in [AGENTS.md](../AGENTS.md).
2. `python3 scripts/run.py start --task sample-check --minutes 30 --items 1 --only sample`. It normally offers no items. The gaps of the samples are in [the queue](../ledger/queue.md) as `gap:sample-`, where gap research works on them.
3. See which pages changed since the last sample check. Each run file in [the run list](../ledger/index.md) names them. If none of them matters to a sample, go to step 8.
4. Check each candidate that does not wait for another sample against "Ready to experiment" and record a verdict with links for each point:
   - at least two credible options are known, each backed by a source that is not its vendor;
   - the question, the null hypothesis, the one factor that changes, the control and the main measure are stated, with what each result would mean;
   - everything that is not compared is fixed to a sensible default;
   - every tool has trusted documentation and a licence that allows its use;
   - it is safe, measurable and can run on free infrastructure.
5. For each missing point: `python3 scripts/run.py gap --reason 3 --id gap:sample-2-go --what "Sample 2 needs an independent source on Go"`
6. If a candidate passes, write its design in `factory/samples/`, from [the experiment template](../templates/experiment.md): what it sets up, the options and their evidence, how success is measured, and the usage it expects. Mark it `waiting`.
7. `python3 scripts/run.py save -m "Check the samples"`
8. `python3 scripts/run.py check`, fix, then `python3 scripts/run.py finish`.
9. If a new design is waiting, end with a request to the owner: what will be built, why, and what to look at.

## What to write

Verdicts in the readiness page, gaps, and at most one new design.

## When to stop

When every candidate has a verdict, even if it is "waits for sample 1". Never build anything in this task, and never mark a design as validated. Only a person does that. Ask once for each design, not every day.
