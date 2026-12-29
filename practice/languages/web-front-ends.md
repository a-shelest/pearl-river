---
status: Partial
confidence: low
applies_to: "Websites and web applications in the browser that agents mostly write"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 12
disagreement: "None found"
---
# Language for web front ends

What to write the part of an application that runs in the browser in.

## Short answer

TypeScript with strict types. The choice of framework matters more, and there the evidence is thin: take the one your team knows, and React if it knows none. For a simple page take plain HTML. Make the agent look at the page in a real browser, because code that compiles can still look or work wrong.

Confidence is low. One comparison of frameworks was found, with models of early 2026. It speaks for React over Vue, and for plain HTML when the page is simple.

## What is known

- JavaScript is the most used language in a survey of 30,903 people, with 62.0%. TypeScript has 43.8%. ([developer survey](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md))
- Code by models can pass type checks and tests and still break, for example with a setting that was never declared. Corrected on 2026-12-30: this line named a route without its check for sign-in, which the study did not find. ([patchwork faults](../../sources/papers/2607.08981.md))
- Turning a picture of a page into code is harder for React, Vue and Angular than for plain HTML, because the project must also compile. ([page from a picture](../../sources/papers/2611.01383.md))
- Applications met 87.69% of the task scores on average, but only 51.52% passed all their main tasks. ([front ends that must work as a whole](../../sources/papers/2611.14952.md))
- From a design to a working web application the best of 14 agents scored 0.553. Dead buttons were found in 90.1% of results, and 44.5% of runs never opened the pictures. ([from design to working app](../../sources/papers/2605.26144.md))
- From user stories and designs, agents built React applications with 54% of the functions complete. A fixed order of steps gave nearly the same quality for 21 to 65% fewer tokens. ([from design to web page](../../sources/papers/doi.org-10.1145-3793302.3793371-a72d15.md))
- Rebuilding a whole finished application within eight hours, the best setup passed 69.1% of the scenarios, for 580 dollars an application. Another passed 64.6% for 38 dollars. The agents' own tests passed at 97% while the same programs scored 46, so do not take them as proof. ([rebuilding whole programs](../../sources/papers/2612.33947.md))
- Four models did the same 180 tasks in three ways. Plain HTML was best for making and changing a page with every model. React did better than Vue in 10 of 12 comparisons. The look of the page stayed the weakest point. Corrected on 2026-12-30: this line said that React was best for repairing a page, but that holds for one of the four models only. ([web work in seven kinds of task](../../sources/papers/2604.18224.md))
- None of 90 websites made by agents was fully usable for people with disabilities. Skills for this helped but did not remove all faults. ([websites not for everyone](../../sources/papers/2611.29822.md))
- With Next.js, the best model finished 44% of whole tasks at the first try in December 2026, at 6.60 dollars each. Another came close with 42% for 2.84. Checks ran in a real browser. ([tests by Next.js](../../sources/articles/nextjs.org-evals-a350c7.md))
- From unclear wishes, with feedback after each round, the best of eight models finished 52% of 50 web projects after three rounds. ([building a website over three rounds](../../sources/papers/2606.05920.md))
- Browser extensions by nine models had a weakness in 18 to 50% of cases, mostly in signing in and in cookies. The requests came from extensions known to be weak. ([extensions for Chrome by models](../../sources/papers/doi.org-10.1145-3744916.3773142-fdf566.md))

## Approaches compared

| Option | For | Against |
|---|---|---|
| TypeScript | Types catch wrong data before the page runs | More settings to begin with |
| JavaScript | Nothing to compile | Mistakes show only when the page runs |
| Mostly HTML from the server | Little code for an agent to break | Less suited to pages that work like an application |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **TypeScript with strict types, and React if you need a framework**. The choice of React rests on one test.

| If this matters most | Change the starting point like this |
|---|---|
| A site that is mostly text | HTML from the server, or a generator for static sites |
| Few people to maintain it | The framework with the fewest parts that the team can read |
| Accessibility for all users | Tests in a real browser, whatever the language |

## Practical examples

Nothing yet.

## Open questions

- Do agents make fewer mistakes in React, Vue, Svelte or plain HTML? One test puts Vue last, and Svelte was not covered.
- How well do agents judge the look of a page?

## Where to look next

- [DesignBench](https://arxiv.org/abs/2506.06251) tests models on several front-end frameworks, not read yet.
- [MCP-Web](https://arxiv.org/abs/2612.19621) is about letting agents use a web page through tools, not read yet.

## Sources

- [Stack Overflow Developer Survey 2026: technology](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md), grade C
- [The Patchwork Problem in LLM-Generated Code](../../sources/papers/2607.08981.md), grade B
- [Toward Executable Multi-framework Front-end Code Generation with Self-Correction](../../sources/papers/2611.01383.md), grade A
- [Can Vibe Coding Produce Accessible Websites: An Empirical Study on LLM Coding Agents and Skills](../../sources/papers/2611.29822.md), grade B
- [JoyFrontBench: Evaluating Front-End Coding Agents through Goal-Oriented Acceptance Contracts](../../sources/papers/2611.14952.md), grade B
- [WebCompass: Towards Multimodal Web Coding Evaluation for Code Language Models](../../sources/papers/2604.18224.md), grade B
- [VISTA: An End-to-End Benchmark for Visual Spec-to-Web-App Coding Agents](../../sources/papers/2605.26144.md), grade B
- [ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications?](../../sources/papers/2612.33947.md), grade B
- [Bridging Design and Implementation: A Study of Multi-Agent LLM Architectures for Automated Front-End Generation](../../sources/papers/doi.org-10.1145-3793302.3793371-a72d15.md), grade A
- [Next.js evals](../../sources/articles/nextjs.org-evals-a350c7.md), grade C
- [Asuka-Bench: Benchmarking Code Agents on Underspecified User Intent and Multi-Round Refinement](../../sources/papers/2606.05920.md), grade B
- [When AI Takes the Wheel: Security Analysis of Framework-Constrained Program Generation](../../sources/papers/doi.org-10.1145-3744916.3773142-fdf566.md), grade A
