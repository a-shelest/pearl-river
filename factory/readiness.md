# Factory readiness

**There is not enough information yet.** No combination of software type, cloud and way of working is covered.

A combination is covered when its topics are "Answered" and it has at least one practical example with results.

## Combinations

Checked 2026-12-28, and the rows below are from that day. No sample has been built, so there is no result to recommend. Since then testing, security, planning and code quality became "Answered" in [coverage](../coverage.md), but the pages on cloud services, languages and release are still "Partial".

| Combination | What exists | What is missing | Covered |
|---|---|---|---|
| Web API on Azure, built with agents | [Containers](../practice/cloud/containers-and-kubernetes.md) and [reviewing agent changes](../topics/agentic-software-development/overview.md), both "Partial" with low confidence | A measured example. Choices for language, database, testing, release and security | No |
| Web API on AWS, built with agents | The same two pages | The same | No |

No sample design is waiting for the owner. The pilot of [path to release](samples/path-to-release.md) was validated on 2027-01-02, and its builds have not started.

## Samples

The nine samples are defined in [first practical samples](../docs/superpowers/specs/2026-12-27-first-samples.md). A design is written when there is enough evidence to experiment, and nothing is built until a person validates the design.

| # | Sample | Ready to experiment | Design |
|---|---|---|---|
| 1 | Path to release | **Yes**, 2027-01-01. [Why](#sample-1-path-to-release) | [Validated for the pilot](samples/path-to-release.md), 2027-01-02 |
| 2 | Language | Waits for sample 1, 2027-01-01. [What else is missing](#sample-2-language) | None |
| 3 | Dividing the work | Waits for sample 1, 2027-01-01 | None |
| 4 | Quality gates | Waits for sample 1, 2027-01-01. [What else is missing](#sample-4-quality-gates) | None |
| 5 | Architecture | Waits for sample 1, 2027-01-01 | None |
| 6 | Data and search | Waits for sample 1, 2027-01-01 | None |
| 7 | Running and healing | Waits for sample 1, 2027-01-01 | None |
| 8 | Cloud setup | Waits for sample 1, 2027-01-01 | None |
| 9 | Platform | Waits for sample 1, 2027-01-01 | None |

Samples 2 to 9 reuse the application, the pipeline and the release that sample 1 builds.

## Verdicts

A sample is ready to experiment when all five points are met. A link that was found but not read does not count.

### Sample 1: path to release

Checked 2027-01-01. **Ready to experiment.** On 2026-12-28 it was not, because no comparison had been read and no defaults were chosen.

| Point | Met | Why |
|---|---|---|
| Two options, each with a source that is not its vendor | Yes | [One company's test](../sources/articles/uvik.net-blog-spec-driven-development-benchmark-e6acdc.md) of four processes and a direct request on 50 tasks, by a company that sells none of them. [Specifications in practice](../sources/papers/2608.25202.md) covers the guided process, although 8 of its 21 interviews were with makers of such tools |
| The question, and what each result would mean | Yes | Both are in [the design](samples/path-to-release.md), with the null hypothesis, the control and the main measure |
| Everything else has a fixed default | Yes | [Language](../practice/languages/web-apis.md), [database](../practice/cloud/databases.md), [structure](../practice/process/architecture.md), [release](../practice/process/ci-cd-and-release.md) and [containers](../practice/cloud/containers-and-kubernetes.md). Three of the five have low confidence, which is enough to keep them equal for both options |
| Tools with trusted documentation and a licence | Yes | Listed in the design. Licences checked on 2027-01-01 |
| Safe, measurable and free to run | Yes | Hidden tests are counted, and standard machines are free for public repositories. The usage of the plan is the tight spot: up to about 85% of one week for the pilot |

One thing is still thin: no study of teams of people was read that shows a guided process is best for them. The sample can run without it, but then it says nothing about people. It is in [the queue](../ledger/queue.md) as `gap:sample-1-people`.

### Sample 2: language

Checked 2027-01-01. **Waits for sample 1**, which builds the reference application.

| Point | Met | Why |
|---|---|---|
| Two options, each with a source that is not its vendor | Yes | [Tests in eight languages](../sources/papers/2609.34752.md) and [languages and tokens](../sources/papers/2607.22807.md), compared on [the page about web APIs](../practice/languages/web-apis.md) |
| The question, and what each result would mean | Yes | In the [sample list](../docs/superpowers/specs/2026-12-27-first-samples.md). The first step compares strict with loose types in one language |
| Everything else has a fixed default | No | It needs the application from sample 1 |
| Tools with trusted documentation and a licence | Partly | Chosen for Python only |
| Safe, measurable and free to run | Partly | Free to run, but the usage is known only after the pilot of sample 1 |

### Sample 4: quality gates

Checked 2027-01-01. **Waits for sample 1**, which builds the application that gets the planted defects.

| Point | Met | Why |
|---|---|---|
| Two options, each with a source that is not its vendor | Yes | Tests only: [METR](../sources/articles/metr.org-notes-2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-ma-8d8218.md). Static analysis: [debt behind the AI boom](../sources/papers/2603.28592.md). Agent review: [a benchmark](../sources/papers/2610.13668.md), tested mostly in Microsoft's own tool |
| The question, and what each result would mean | Yes | In the [sample list](../docs/superpowers/specs/2026-12-27-first-samples.md) |
| Everything else has a fixed default | No | It needs the application from sample 1 |
| Tools with trusted documentation and a licence | Partly | ruff and mypy for static analysis. No review agent chosen |
| Safe, measurable and free to run | Yes | Planted defects can be counted, and it needs no cloud |
