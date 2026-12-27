---
status: Partial
confidence: low
applies_to: "Small programs and scripts that run in a terminal"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 3
disagreement: "None found"
---
# Language for command-line tools

What to write a script or a command-line tool in.

## Short answer

Python for scripts that your own team runs. Go for a tool that you give to others, because it is one file with nothing to install first. Use shell only for a few lines. Beware of an agent's own choice here, because it takes Python from habit.

Confidence is low. Only the cost in tokens and the habit were measured.

## What is known

- The same small problems cost GPT-5.5 about 1.3 times the tokens in Java, and 1.36 times in Rust, compared with Python. Go was not measured. ([languages and tokens](../../sources/papers/2607.22807.md))
- Models pick Python mostly from habit. In one test they used it in 35.3% of projects where it fits badly, and recommended it in 10.7%. So name the language yourself. ([language habits](../../sources/papers/2608.06041.md))
- Shell is used by 51.3% of people in a large survey, and Python by 58.0%. ([developer survey](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md))

## Approaches compared

| Language | For | Against |
|---|---|---|
| Python | Fewest tokens, quick to change | The user needs Python and the right packages |
| Go | One file, quick to start, easy to build for each system | A little more code |
| Rust | One file, very fast, strict | More tokens and more attempts to compile |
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

- How many tokens does Go cost compared with Python?
- Do agents write safer shell scripts when a checker gives them feedback?

## Where to look next

- [LangChoiceBench](https://arxiv.org/abs/2608.06041) lists projects where Python fits badly, with better choices for each.

## Sources

- [The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages](../../sources/papers/2607.22807.md), grade B
- [LangChoiceBench: Measuring and Explaining Programming-Language Choice in LLMs](../../sources/papers/2608.06041.md), grade B
- [Stack Overflow Developer Survey 2026: technology](../../sources/articles/survey.stackoverflow.co-2026-technology-179763.md), grade C
