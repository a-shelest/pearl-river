---
status: Partial
confidence: low
applies_to: "Small programs and scripts that run in a terminal"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 5
disagreement: "Agents wrote Go without failures in one test, and clearly worse than Python in another"
---
# Language for command-line tools

What to write a script or a command-line tool in.

## Short answer

Python for scripts that your own team runs. Go for a tool that you give to others, because it is one file with nothing to install first. Let the agent build and run it after each step, because Go programs by agents often fail to build. Use shell only for a few lines. Beware of an agent's own choice here, because it takes Python from habit.

Confidence is low. The cost of writing and the habit were measured, but only with small programs.

## What is known

- The same small problems cost GPT-5.5 about 1.3 times the tokens in Java, and 1.36 times in Rust, compared with Python. Go was not measured. ([languages and tokens](../../sources/papers/2607.22807.md))
- In another test Go was measured. One agent wrote a small copy of Git, itself a command-line tool, 20 times in each language: 0.38 dollars in Python, 0.50 in Go and 0.54 in Rust. All runs passed in Python and Go, and 38 of 40 in Rust. ([one program in 15 set-ups](../../sources/repos/mame--ai-coding-lang-bench.md))
- Seven models built 94 real command-line tools from an empty folder. The best solved 43.8%, and most put everything into one large file. Nearly all did worse in Go than in Python, and often the Go program did not build. The projects differed for each language, so this is a hint and not proof. ([tools built from nothing](../../sources/papers/2604.06742.md))
- Models pick Python partly from habit. In projects where it fits badly, strong models of 2026 mostly used it in 10 to 25% of answers and small open ones in up to 67%, far more often than they recommend it. Name the language yourself, or ask for a recommendation first: that cut Python to 1.2% in nine models. Corrected on 2026-12-30: the line gave only the average of 35.3%. ([language habits](../../sources/papers/2608.06041.md))
- Shell is used by 51.3% of people in a large survey, and Python by 58.0%. ([developer survey](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md))

## Approaches compared

| Language | For | Against |
|---|---|---|
| Python | Fewest tokens, quick to change | The user needs Python and the right packages |
| Go | One file, quick to start, easy to build for each system. Every run passed in one test | Often did not build in another test. About a third dearer to write than Python |
| Rust | One file, very fast, strict | About 40% dearer to write, and a few runs failed |
| Shell | Already there | Mistakes with spaces and errors are easy, and hard to test |

The rows without a link are general knowledge of the languages, and nothing in them was measured for agents.

## Best choice for each type of job

Starting point: **Python inside the team, Go for others**.

| If this matters most | Change the starting point like this |
|---|---|
| Speed over large files | Rust or Go |
| The tool belongs to a TypeScript project | TypeScript, so that there is one set of tools |
| Fewer than about 20 lines | Shell |

## Practical examples

Nothing yet.

## Open questions

- Does the picture change for tools with thousands of lines?
- Do agents write safer shell scripts when a checker gives them feedback?

## Where to look next

- [LangChoiceBench](https://arxiv.org/abs/2608.06041) lists projects where Python fits badly, with better choices for each.

## Sources

- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [LangChoiceBench: Measuring and Explaining Programming-Language Choice in LLMs](../../sources/papers/2608.06041.md), grade A
- [Stack Overflow Developer Survey 2026: technology](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md), grade C
- [Which Programming Language Is Best for AI Coding Agents?](../../sources/repos/mame--ai-coding-lang-bench.md), grade B
- [Evaluating LLM-Based 0-to-1 Software Generation in End-to-End CLI Tool Scenarios](../../sources/papers/2604.06742.md), grade B
