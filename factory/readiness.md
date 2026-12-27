# Factory readiness

**There is not enough information yet.** No combination of software type, cloud and way of working is covered.

A combination is covered when its topics are "Answered" and it has at least one practical example with results.

## Combinations

Checked 2026-12-28. No sample has been built, so there is no result to recommend. No topic is "Answered" yet, so nothing can be covered. The two below are the most promising, because their hosting has a first comparison.

| Combination | What exists | What is missing | Covered |
|---|---|---|---|
| Web API on Azure, built with agents | [Containers](../practice/cloud/containers-and-kubernetes.md) and [reviewing agent changes](../topics/agentic-software-development/overview.md), both "Partial" with low confidence | A measured example. Choices for language, database, testing, release and security | No |
| Web API on AWS, built with agents | The same two pages | The same | No |

No sample design is waiting for the owner.

## Samples

The nine samples are defined in [first practical samples](../docs/superpowers/specs/2026-12-27-first-samples.md). A design is written when there is enough evidence to experiment, and nothing is built until a person validates the design.

| # | Sample | Ready to experiment | Design |
|---|---|---|---|
| 1 | Path to release | No, 2026-12-28. [Why](#sample-1-path-to-release) | None |
| 2 | Language | No, 2026-12-28. [Why](#sample-2-language) | None |
| 3 | Dividing the work | Not checked | None |
| 4 | Quality gates | No, 2026-12-28. [Why](#sample-4-quality-gates) | None |
| 5 | Architecture | Not checked | None |
| 6 | Data and search | Not checked | None |
| 7 | Running and healing | Not checked | None |
| 8 | Cloud setup | Not checked | None |
| 9 | Platform | Not checked | None |

## Verdicts

A sample is ready to experiment when all five points are met. A link that was found but not read does not count.

### Sample 1: path to release

Checked 2026-12-28. **Not ready.** It matters most, because the other samples reuse what it builds.

| Point | Met | Why |
|---|---|---|
| Two options, each with a source that is not its vendor | No | Nothing read here compares a guided process with one direct request. [Spec Kit](../sources/registry.md) comes from the vendor and gives no measured results. A study of [specifications in practice](https://arxiv.org/abs/2608.25202) is known but not read |
| The question, and what each result would mean | Partly | The [sample list](../docs/superpowers/specs/2026-12-27-first-samples.md) states the question, but not what we would advise after each result |
| Everything else has a fixed default | No | No default yet for language, database or architecture. [Plain containers](../practice/cloud/containers-and-kubernetes.md) are the default for running it |
| Tools with trusted documentation and a licence | No | No tools chosen yet |
| Safe, measurable and free to run | Partly | The list sets the measures and free infrastructure. The usage of the plan is not estimated |

### Sample 2: language

Checked 2026-12-28. **Not ready.**

| Point | Met | Why |
|---|---|---|
| Two options, each with a source that is not its vendor | No | Two studies are linked from [agentic software development](../topics/agentic-software-development/overview.md) but not read. By their abstracts, one covers Python and Rust from our list, and the other compares chess programs. TypeScript, Go and C# have no source read here |
| The question, and what each result would mean | Partly | The question is stated, but not what we would advise after each result |
| Everything else has a fixed default | No | The reference application does not exist yet. Sample 1 builds it |
| Tools with trusted documentation and a licence | No | No frameworks or test tools chosen for any of the five languages |
| Safe, measurable and free to run | Partly | Free to run, but fifteen builds with five changes each is a lot of usage. Two or three languages first would cost less |

### Sample 4: quality gates

Checked 2026-12-28. **Not ready, but the closest of the three.**

| Point | Met | Why |
|---|---|---|
| Two options, each with a source that is not its vendor | Partly | Tests only: [METR](../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md) shows what they let through. Agent review: [a benchmark](../sources/papers/2610.13668.md) from Microsoft and Carnegie Mellon, tested mostly in Microsoft's own tool. Static analysis: nothing read |
| The question, and what each result would mean | Partly | The question is stated, but not what we would advise after each result |
| Everything else has a fixed default | No | It needs the application from sample 1 |
| Tools with trusted documentation and a licence | No | No static analysis tool or review agent chosen |
| Safe, measurable and free to run | Yes | Planted defects can be counted, and it needs no cloud. The cost of an agent review was about $3 with the best agent in the [benchmark](../sources/papers/2610.13668.md) |
