---
status: Partial
confidence: low
applies_to: "Applications for phones that agents help to write"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 5
disagreement: "None found"
---
# Language for mobile applications

What to write a phone application in.

## Short answer

Use each phone's own language, Swift for iPhone and Kotlin for Android, when the application depends on the phone. Use one shared code base in Flutter or React Native when two small teams would cost too much. Expect less from agents than on the web: the best setup finished 12% of real tasks in a large iPhone application.

The choice of language is our own judgement, because no study compared the languages.

## What is known

- On tasks from a real iPhone application in Swift and Objective-C, the best of 22 setups finished 12%. ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- The same model did up to six times better in one agent than in another. ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- In open projects 71% of agents' changes to Android applications were accepted and 63% for iPhone. Changes to structure and build did worst. ([agents in phone applications](../../sources/papers/2602.12144.md))
- A short request to program defensively raised the share of passed tests by 7.4 points. Long, complex requests made results worse. ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- From a design, the best of 14 coding agents scored 0.378 on Android, against 0.553 on the web. ([from design to working app](../../sources/papers/2605.26144.md))
- On a young platform with few examples, 510 of 521 results compiled, but only 24.2% of the functions worked. ([apps for a new phone system](../../sources/papers/2612.20489.md))
- A tool that gives the agent the screen as short text needed about 1 kilobyte for 12 steps, where others sent 14 to 154. ([reading a phone screen cheaply](../../sources/papers/2612.31436.md))

## Approaches compared

| Option | For | Against |
|---|---|---|
| Swift and Kotlin | Full use of the phone, official tools | Two code bases |
| Flutter | One code base | Dart is less common, so models have seen less of it |
| React Native | One code base, and TypeScript is common | More parts that can break at an upgrade |
| A website that works like an application | The least work, and agents do better on the web | Less access to the phone |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **a website first, and the phone's own language when that is not enough**.

| If this matters most | Change the starting point like this |
|---|---|
| Both phones with a small team | React Native if the team writes TypeScript, otherwise Flutter |
| Close use of camera, sensors or payments | Swift and Kotlin |

## Practical examples

Nothing yet.

## Open questions

- How do agents do in Kotlin, Flutter and React Native?
- Have newer models raised the 12%?

## Where to look next

- [SWE-Bench Mobile](https://swebenchmobile.com) keeps a list of results that may be newer than the paper.

## Sources

- [SWE-Bench Mobile: Can Large Language Model Agents Develop Industry-Level Mobile Applications?](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md), grade A
- [On the Adoption of AI Coding Agents in Open-source Android and iOS Development](../../sources/papers/2602.12144.md), grade A
- [VISTA: An End-to-End Benchmark for Visual Spec-to-Web-App Coding Agents](../../sources/papers/2605.26144.md), grade B
- [SWE-OpenHarmony: Benchmarking AI Coding Agents for Implementing OpenHarmony Apps](../../sources/papers/2612.20489.md), grade B
- [looktap: A Compact Text Interface for LLM Agents to See and Operate Mobile Apps](../../sources/papers/2612.31436.md), grade B
