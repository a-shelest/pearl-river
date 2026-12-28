# Our mission

Find out what works best for building software when AI agents do much of the work, prove it with experiments, and turn it into a way of working that anybody can use.

This page explains [the README](README.md) in more detail. The expectations here come from the user requirements. **They are ideas to test, and not findings.** Where our notes already speak for or against one, the page says so.

## What we want to know

> Software engineering methods, architectures, programming languages and tools that were best for development led by people may no longer be best when AI agents do a large share of the work.

Traditional software design fits the limits of people: short-term memory, typing speed, and the need for ideas that hide detail. Agents have other limits: how much they can keep in context and still use well, the risk of confident mistakes, how surely their work can be checked, and the time and cost of every token.

If the limits are different, the best choices may be different too. Or they may not. Traditional choices stay candidates everywhere, and finding that one is still the best is a useful result. [The central hypothesis](hypotheses/central-hypothesis.md) says what would disprove this.

## Where the best choice may change

### Methods

| Shaped by people | Expected with agents |
|---|---|
| Agile, Scrum and tickets handle communication, daily meetings and two-week cycles | Work flows without fixed cycles, and is checked all the time. People write requirements and tests that a machine can check. The slow part moves from writing code to saying what is wanted and reviewing the result |

**So far:** review is slow in the records we have. Changes by agents waited 17.6 hours for a reviewer, against 3.4 for others. ([LinearB](sources/articles/linearb.io-library-software-delivery-c81e2f.md)) One team dropped sprints and finished early by its own count ([insurance platform](sources/papers/2612.15607.md)), while one person with eight agents did well with weekly sprints ([one person and eight agents](sources/articles/scrum.org-node-110627-8a9bca.md)). Neither had a control.

### Architecture

| Shaped by people | Expected with agents |
|---|---|
| Single applications, or services divided like the teams that own them, so that teams do not get in each other's way | Small parts with exact contracts, such as OpenAPI, so that an agent can change one part without reading the rest, and a mistake stays inside it |

**So far:** exact contracts helped weaker models a lot, and the strongest models hardly at all. ([five forms of the same design](sources/papers/2608.21747.md)) We found no study that compares modules, services and one connected whole for agents. ([architecture](practice/process/architecture.md))

### Programming languages

| Shaped by people | Expected with agents |
|---|---|
| Short, flexible languages such as Python and JavaScript save typing, and give up some safety for it | Longer code costs an agent little, so strict types, memory safety and formal proofs win: Rust, strict TypeScript or Lean. The compiler finds mistakes before a person looks |

**So far, mixed:** checking with the compiler while the agent writes gave up to 11% more passed tests. ([compiler inside the agent](sources/papers/2605.15238.md)) But Python leads several tests of agents ([languages for web services](practice/languages/web-apis.md)), and longer code is not free: one model used 1.36 times the tokens in Rust. ([languages and tokens](sources/papers/2607.22807.md)) Types help people as well: they would have caught 15% of the public bugs in one study. ([to type or not to type](sources/papers/doi.org-10.1109-icse.2017.75-714af0.md))

### Tools

| Shaped by people | Expected with agents |
|---|---|
| Visual editors, dashboards and step-by-step debugging, made for eyes and spatial memory | Typed commands, output that programs can read, and a safe place to run code at once. Language servers, generated tests and exact replays tell the agent right away whether a change works |

**So far:** giving agents the structure of the code cut cost by 10 to 30%, with about the same share of tasks solved. ([symbols in search results](sources/papers/2612.29124.md)) Tests made from the specification and tests made from the code find different bugs, so both are needed. ([tests from specifications](sources/papers/2611.15920.md))

## Candidate hypotheses

These are waiting to be opened. A candidate becomes a [hypothesis](hypotheses/index.md) when it says **why the best choice is different for agents than for people**. "Strict types reduce mistakes by agents" is not enough, because they reduce the mistakes of people too.

**From the user requirements.** They also show the form that a smaller hypothesis takes: a dimension, a statement that can be tested, and what is measured.

| Dimension | Testable smaller hypothesis | Measured by |
|---|---|---|
| Languages | AI agents get more right at the first try in strictly typed languages (such as Rust and TypeScript) than in dynamically typed ones (such as Python and JavaScript) on complex tasks across many files | Pass@1, the share of tasks right at the first try, on tests with many files. Rounds needed to recover from compiler and runtime errors |
| Architecture | Code divided into modules with strict interfaces has fewer regressions caused by agents than one connected structure of equal complexity | Tokens for each task. Rate of unintended side effects and failed tests |
| Tooling | Giving agents differences at the level of the [syntax tree](glossary.md#syntax-tree) and the messages of a [language server](glossary.md#language-server) shortens the time to finish a task, compared with working on plain text files | Time until the build passes. Total cost of model and computing for each pull request |

**Sharper wording (proposed).** The same three, worded so that each says what differs from people and changes one thing:

| Dimension | Proposed wording | The one change | Control | Main measure |
|---|---|---|---|---|
| Languages | Strict types gain more with agents than with people, enough to make them the default even where people prefer flexible code | Type checks on or off in the same language. Rust against Python would change the libraries and the model's experience as well | The flexible setting | Share of tasks right at the first try |
| Architecture | With agents, the best size of a module depends on what fits in context, and no longer on how teams are divided | How strictly the parts are separated, in the same application | The structure a team of people would choose | Faults outside the part that was changed |
| Tooling | Agents gain from exact structure in places where people do well with plain text | Language server on or off. Differences in code structure are a second, separate test | Plain text and search | Time until the build passes |

**Found in our notes (proposed)**

| Dimension | Testable smaller hypothesis | Measured by |
|---|---|---|
| Tooling | Agents repair more mistakes with long and complete error messages, although short ones suit people better | Share of mistakes repaired. Rounds needed |

It is about agents because people skim long messages, and agents may not. In one test a small model repaired 53% of planted mistakes with full messages, and 42% with minimal ones. The authors call it very preliminary, and research on people is mixed. ([detail in error messages](sources/papers/2606.01522.md))

## How we test

1. **Ask.** A focused question, a prediction that can turn out wrong, and the null hypothesis: there is no difference.
2. **Design.** Change one thing. Choose one main measure. Compare with a control, which is what teams of people would normally choose. Keep everything else the same.
3. **Measure.** Repeat often enough to rule out luck, and test whether the difference could be chance.
4. **Decide.** Support the hypothesis, or reject it and design a new one. One experiment never proves it for good.
5. **Share.** Explain the result, its limits and the next test, and update the advice.

All of it is written down before the first run, in [the experiment template](templates/experiment.md).

**An honest limit:** we have no group of human developers. What is best for people comes from published research, and our experiments show whether it is still the best with agents. [The first samples](docs/superpowers/specs/2026-12-27-first-samples.md) explain this, and how many runs are needed.

## What comes out of it

- **The knowledge base:** one recommended choice for each type of job, with its evidence and its limits. It covers agentic AI in every field, not only software.
- **The software development factory:** these choices put to work, one step at a time, with a person deciding. It is planned, and starts when the evidence is good enough.
- **Better questions:** results from real projects go back into the research.
