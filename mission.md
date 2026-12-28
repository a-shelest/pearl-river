# Our mission

> We are not researching how to make AI agents behave like software engineers. We are researching how software engineering itself should evolve when AI agents become primary participants in the engineering lifecycle.

We find out what works best, test it with experiments, and turn it into a way of working that anybody can use.

This page explains [the README](README.md) in more detail. The expectations here come from the user requirements. **They are ideas to test, and not findings.** Where our notes already speak for or against one, the page says so.

## What we want to know

**The overarching hypothesis:**

> Software engineering practices optimised for human-led development are not necessarily optimal for agent-led development. By systematically investigating the changed constraints, capabilities and economics of AI agents, alternative engineering practices can be discovered that improve software correctness, delivery efficiency, maintainability, security and operational reliability.

**The null hypothesis:** existing practices may stay equally effective, or better, when agents lead the development.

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

**So far, mixed:** checking with the compiler while the agent writes gave 3 to 11% more passed tests, most with the weakest model, and no clear rise in solved tasks. ([compiler inside the agent](sources/papers/2605.15238.md)) But Python leads several tests of agents ([languages for web services](practice/languages/web-apis.md)), and longer code is not free: one model used 1.36 times the tokens in Rust. ([languages and tokens](sources/papers/2607.22807.md)) Types help people as well: they would have caught 15% of the public bugs in one study. ([to type or not to type](sources/papers/doi.org-10.1109-icse.2017.75-714af0.md))

### Tools

| Shaped by people | Expected with agents |
|---|---|
| Visual editors, dashboards and step-by-step debugging, made for eyes and spatial memory | Typed commands, output that programs can read, and a safe place to run code at once. Language servers, generated tests and exact replays tell the agent right away whether a change works |

**So far:** giving agents the structure of the code cut cost by 10 to 30%, with about the same share of tasks solved. ([symbols in search results](sources/papers/2612.29124.md)) Tests made from the specification and tests made from the code find different bugs, so both are needed. ([tests from specifications](sources/papers/2611.15920.md))

## What we test

[The research agenda](research-agenda.md) turns these ideas into 22 hypotheses over the whole life of software, each with a measure and with what our notes say so far. At most ten are active at once.

## Principles

- No programming language is presumed better.
- No architecture is presumed better.
- No development method is presumed better.
- No AI model, framework or vendor is presumed better.
- No established practice is automatically out of date.
- No new technology is automatically an improvement.
- Every recommendation has evidence, context, limits and results that can be measured.

## What counts as better

Not how fast an agent writes code. An application made in ten minutes is no bargain if it then takes hours of debugging, security repairs and human help.

**The aim is the lowest total cost over the whole life of the software, among the options that meet the required standards for correctness, security, reliability and upkeep.** The cost has eight parts:

1. Requirements and discovery
2. Architecture and design
3. Writing the code
4. Checking and testing
5. Integration and release
6. Human oversight
7. Maintenance and further development
8. Operation and recovery from failures

This is a way of thinking, and not measured data. A single experiment sees only some of these parts, so it says which ones it measured and which it did not. Later changes to the same software are part of the test wherever possible, because that is where cheap code can become expensive.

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
