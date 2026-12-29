---
status: Partial
confidence: low
applies_to: "Applications for phones that agents help to write"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 10
disagreement: "None found"
---
# Language for mobile applications

What to write a phone application in.

## Short answer

Use each phone's own language, Swift for iPhone and Kotlin for Android, when the application depends on the phone. Use one shared code base in Flutter or React Native when two small teams would cost too much. Agents write single repairs in Kotlin, Swift and Dart well by now, and the best solve about 70 to 80%. Changes to a whole large application are another matter: there the best setup passed the checks in 12% of the tasks, with older models, and those checks never started the application. So keep tasks small and run each result on a device.

Changed on 2026-12-28: this page first said to expect little from agents on phones. Tests from the end of 2026 show that this holds for whole applications and no longer for single repairs.

The choice of language is our own judgement, because no study compared the languages.

## What is known

- On 50 tasks from a real iPhone application in Swift and Objective-C, the best of 22 setups passed all checks in 12%. The checks read the text of the change and never started the application. Corrected on 2026-12-30: this line said "finished". ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- The same model did up to six times better in one agent than in another, which is six of 50 tasks against one. ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- Agents do well in Kotlin. Late in 2026 the best of 13 setups solved 75.3% of 100 Kotlin tasks for 0.84 dollars each, and a cheap one 67.7% for 0.08. Only 30 of the tasks were for Android and 10 for several platforms, and no other language was compared. Corrected on 2026-12-30: this line said that Kotlin is no obstacle any more. ([the Kotlin Benchmark](../../sources/articles/kotlinlang.org-benchmark-7fd3be.md))
- In another test the best models solved 69.2% in Swift, 81.0% in Dart, the language of Flutter, and 77.8% in Kotlin, with 12 to 14 problems for each. ([repairs in 13 less common languages](../../sources/papers/2611.10304.md))
- Whole applications are harder. Four models of 2025 solved at most 5.69% of 407 problems in Android, React Native and Flutter, because a repair touches 12.9 files on average. ([problems in 19 phone applications](../../sources/papers/2603.24946.md))
- When the repaired Android application had to run and pass, five models of 2026 solved between 22.0 and 90.5% of 200 tasks. These were small mistakes, most of them planted, with two changed lines in the usual repair. ([repairs that run on the phone](../../sources/papers/2608.18588.md))
- Models move code from Java to Kotlin in over 80% of tasks. Some leave files behind while all tests pass. ([from Java to Kotlin](../../sources/papers/2612.00798.md))
- In open projects 71% of agents' changes to Android applications were accepted and 63% for iPhone. Changes to structure and build did worst. ([agents in phone applications](../../sources/papers/2602.12144.md))
- Tasks that touch one or two files succeeded in 18% of cases, and those with seven or more in 2%. ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- A short request to program defensively raised the share of passed tests by 7.4 points, but no more tasks were finished. Long, complex requests made results worse. ([iPhone tasks](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md))
- From a design, the best of 14 coding agents scored 0.378 on Android, against 0.553 on the web. ([from design to working app](../../sources/papers/2605.26144.md))
- On a young platform with few examples, 510 of 521 results compiled, but only 24.2% of the functions worked. ([apps for a new phone system](../../sources/papers/2612.20489.md))
- A tool that gives the agent the screen as short text needed about 1 kilobyte for 12 steps, where others sent 14 to 154. ([reading a phone screen cheaply](../../sources/papers/2612.31436.md))

## Approaches compared

| Option | For | Against |
|---|---|---|
| Swift and Kotlin | Full use of the phone, official tools | Two code bases |
| Flutter | One code base | Dart is less common, but the best models solved 81.0% of 14 Dart problems |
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

- Have newer models raised the 12% on whole iPhone applications?
- How do agents do in React Native with models of late 2026?

## Where to look next

- [SWE-Bench Mobile](https://swebenchmobile.com) keeps a list of results that may be newer than the paper.

## Sources

- [SWE-Bench Mobile: Can Large Language Model Agents Develop Industry-Level Mobile Applications?](../../sources/papers/doi.org-10.1145-3770855.3818488-5edaa9.md), grade A
- [On the Adoption of AI Coding Agents in Open-source Android and iOS Development](../../sources/papers/2602.12144.md), grade A
- [VISTA: An End-to-End Benchmark for Visual Spec-to-Web-App Coding Agents](../../sources/papers/2605.26144.md), grade B
- [SWE-OpenHarmony: Benchmarking AI Coding Agents for Implementing OpenHarmony Apps](../../sources/papers/2612.20489.md), grade B
- [looktap: A Compact Text Interface for LLM Agents to See and Operate Mobile Apps](../../sources/papers/2612.31436.md), grade B
- [The Kotlin Benchmark](../../sources/articles/kotlinlang.org-benchmark-7fd3be.md), grade C
- [Longtail-SWE: High-Quality SWE Tasks for Underrepresented Languages](../../sources/papers/2611.10304.md), grade B
- [MobileDev-Bench: A Benchmark for Issue Resolution in Mobile Application Development](../../sources/papers/2603.24946.md), grade B
- [AppEval: A Unified Benchmark for LLM-Based Mobile Application Repair in ArkTS, Swift, and Kotlin](../../sources/papers/2608.18588.md), grade C
- [J2KMigBench: Evaluating LLMs on Java-to-Kotlin Migration in Real-World Repositories](../../sources/papers/2612.00798.md), grade B
