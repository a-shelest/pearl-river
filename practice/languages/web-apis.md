---
status: Partial
confidence: low
applies_to: "Web services that agents mostly write. The evidence comes from small exercises and one kind of program, not from maintained web services"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 3
disagreement: "none found"
---
# Language for a web API written by agents

## Short answer

Choose TypeScript or Python, whichever your team can already read, and prefer TypeScript with strict types if you have no preference. This is a careful judgement and not a measured result: no study was found that compares languages for web services written by agents. The evidence says only that agents can write any common language, and that Python costs the fewest tokens in small exercises.

## What is known

- The same small problems cost GPT-5.5 about 1.3 times the tokens in Java, and 1.36 times in Rust, compared with Python. ([languages and tokens](../../sources/papers/2607.22807.md))
- Agents built a working chess engine in each of 17 languages. The language still shaped the result, but the authors say that no ranking is possible. ([chess engines](../../sources/papers/2606.13763.md))
- In a language that a model has seen little of, most failed attempts did not even compile. ([languages and tokens](../../sources/papers/2607.22807.md))
- A team that relied on types, schemas and tests as its main check reports good results. It did not compare languages. ([insurance platform](../../sources/papers/2612.15607.md))

## Approaches compared

| Language | For | Against |
|---|---|---|
| Python | Fewest tokens, seen most by models | Types are optional, so more mistakes show up only when it runs |
| TypeScript | Types catch mismatched data before it runs, and one language for server and browser | Not measured in the studies read |
| Go, C#, Java | Types, mature tools for services | Java costs about a third more tokens. Go and C# were not measured |
| Rust | Strictest checks, fast | About 7 to 57% more tokens, and fewer people who can review it |

Only the token figures are measured. The rest is general knowledge of the languages.

## Best choice for each type of job

| If this matters most | Choose |
|---|---|
| No special need | TypeScript with strict types, or Python if the team knows it better |
| People who can review the code | The language they read best. Review is the tight spot, see [agentic software development](../../topics/agentic-software-development/overview.md) |
| Low running cost and speed under load | Go, C# or Rust. Measure your own service first |
| Data and machine learning beside the API | Python |

Confidence is low. This choice should be tested in a sample, with the same service in two or three languages.

## Practical examples

Nothing yet.

## Open questions

- Does strict typing reduce faults in services written by agents?
- How do languages compare on maintenance after months of changes by agents?
- What is the evidence for Go, C# and TypeScript?

## Where to look next

- [FeatureLoop](https://arxiv.org/abs/2610.35488) tests agents on changing requirements in five languages. Its abstract does not say how the languages compare.

## Sources

- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [Do programming languages still matter to your AI coding agent teammate? Evidence at scale from chess engines](../../sources/papers/2606.13763.md), grade C
- [Rebuilding an Enterprise Software Development Lifecycle Around Coding Agents: An Industrial Experience Report from the London Specialty Insurance Market](../../sources/papers/2612.15607.md), grade C
