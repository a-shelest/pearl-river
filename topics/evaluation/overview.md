---
status: Partial
confidence: low
applies_to: Agents that write code or change data in a system, judged by automated tests. Other kinds of agent are not covered yet
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 2
disagreement: Sources differ on how often SWE-bench Verified fails a correct solution. See What is known
---
# Evaluation

How to measure whether an agent works, and which tests can be trusted.

## Short answer

Use a public [benchmark](../../glossary.md#benchmark) score to make a shortlist, not to decide. Then run the agents on your own past tasks and let the people who would accept the work judge a sample without knowing who made it. Before you trust any score, test the [grader](../../glossary.md#grader) itself. In the two studies read so far, automated scores were too high by about 24 and 29 percentage points, for different reasons.

## What is known

- Passing the tests is not the same as being good enough. Maintainers would have refused about half of the agent changes that passed [SWE-bench Verified](../../glossary.md#swe-bench-verified), after allowing for how often they refuse human work. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- People are not a perfect measure either. The same maintainers accepted only 68% of human changes that had really been merged, so a human review needs a human baseline. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md))
- A grader can be wrong without any sign of it. In one setup a side effect in the grading code raised success from 65.5% to 94.3% and changed which agent came first. The fault appeared because the author scored runs after they ended, so it does not show that published scores for that benchmark are wrong. ([faulty graders](../../sources/papers/2610.16067.md))
- Simple checks catch many grader faults: an agent that does nothing must fail, the known solution must pass, and scoring twice must change nothing. They missed graders that accept wrong numbers too easily. ([faulty graders](../../sources/papers/2610.16067.md))
- The test setup changes the result. Switching the language of the simulated user made one agent stall more often in one set of tasks and less often in another. ([faulty graders](../../sources/papers/2610.16067.md))
- Sources differ on tests that refuse correct work. METR found this in 1 of 27 tasks in a small check. ([METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md)) OpenAI reports it for about a third of 138 tasks, which it picked because a model often failed them. The samples differ too much to say which is typical. The OpenAI article is linked under Where to look next and has no note yet.

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| Public benchmark score | Making a shortlist | Shows that tests pass, not that people accept the work | [METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md) |
| Your own tasks with automated tests | Repeated comparison at low cost | The grader can be wrong, so test it first | [faulty graders](../../sources/papers/2610.16067.md) |
| Review by the people who accept the work, without knowing the author | The final decision | Slow, and reviewers disagree, so include human work as a baseline | [METR](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md) |

## Best choice for each type of job

The evidence is too thin to name a default in [best-fit.md](../../best-fit.md): two studies, neither peer reviewed, and no test of the advice itself. Until there is more, a careful starting point for choosing a coding agent is the three approaches above in that order. Skip the human review only when a wrong change is cheap to find and undo.

## Practical examples

Nothing yet.

## Open questions

- How large is the gap between tests and acceptance for models released in 2026?
- How should agents that do not write code be judged, such as those for research or customer service?
- When can another model do the judging, and how is that model checked?
- How many tasks and repeated runs are enough for a fair comparison?

## Where to look next

Only the abstracts of the papers below were read, and most of the OpenAI article.

- [MergeReady-Bench](https://arxiv.org/abs/2612.02506) measures how often newer agents produce changes that are ready to merge, and not only correct.
- [How to Create a Benchmark](https://arxiv.org/abs/2612.05127) explains how to design tasks and graders for agents.
- [How Much of Agent-Benchmark Progress Is Certifiable?](https://arxiv.org/abs/2612.36344) covers which benchmark gains hold up on new tasks and new projects.
- [Titrate](https://arxiv.org/abs/2612.40453) covers how many tasks you need to run for a score of a given accuracy.
- [OpenAI on SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) explains why OpenAI stopped using it: faulty tests, and models that had seen the answers.
- [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) is a supplier's guide to building your own tests. Not read yet.

## Sources

- [Many SWE-bench-Passing PRs Would Not Be Merged into Main](../../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md), grade B
- [When Agent Evaluation Becomes Unreliable](../../sources/papers/2610.16067.md), grade B
