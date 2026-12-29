---
status: Partial
confidence: medium
applies_to: "Agents that read or write languages other than English"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 4
disagreement: "Spanish, Portuguese and Hindi were close to English in one test with phone calls, and behind in others with written tasks"
---
# Agents in languages other than English

How much worse agents get in other languages, and what to do about it.

## Short answer

Expect an agent to solve about 9 points less in another language than in English, even with the best models, and to be easier to trick. Programming is the exception. So test the agent in every language you offer, with native speakers and with attacks. Translating everything into English first helps only a little.

## What is known

- Seven agents solved 8.8 to 18.4 points less in ten other languages. The loss is in the use of tools, and larger models did not close it. About 55% of it comes from the agent, and the rest from the translation and the marking. ([ten languages](../../sources/papers/2608.08775.md))
- In an earlier test with eleven languages agents scored 12% lower on daily tasks, as a share of their English score, and hardly worse on programming and mathematics. ([performance and security in eleven languages](../../sources/papers/2505.15935.md))
- Attacks on an agent worked 14.6% better in other languages. ([performance and security in eleven languages](../../sources/papers/2505.15935.md))
- Models of 2023 gave more unsafe answers in other languages. An instruction to think in English cut this by 42% in one model. ([safety in ten languages](../../sources/papers/2310.00905.md))
- On the phone Korean fell by 14.7 points and Mandarin by 8.4, while Spanish, Portuguese and Hindi came within 3.2 points of English. ([voice agents in six languages](../../sources/papers/2609.35820.md))

## Approaches compared

| Approach | For | Against |
|---|---|---|
| The model works in the user's language | Simple, and nothing is lost in translation | The full loss described above |
| Translate the request into English first | Won back about 5% of the loss in one test | Names and fine meanings get lost, and it takes one more step |
| Instructions in English, content in the user's language | Often used | Not measured for agents in what we read |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| An agent for customers in several languages | One strong model in the user's language, tested in each language by native speakers | One language stays far behind: hand it to people |
| Programming with requests in another language | Write the request in your own language | The project is in English: write names and comments in English |
| Safety | Repeat the attacks of your tests in every language you offer | Never |

## Practical examples

- [Voice agents](../voice-agents/overview.md) compares languages on the phone.

## Open questions

- Do agents in languages with few speakers fall further behind? Nearly all languages tested here are large.
- Do instructions in English help an agent that answers in another language?

## Where to look next

- [The test in ten languages](https://huggingface.co/datasets/facebook/omnilingual-gaia2) is open for your own trials.

## Sources

- [OmnilingualGAIA2: Evaluating the Multilingual Gap in Frontier AI Agents](../../sources/papers/2608.08775.md), grade B
- [MAPS: A Multilingual Benchmark for Agent Performance and Security](../../sources/papers/2505.15935.md), grade B
- [All Languages Matter: On the Multilingual Safety of Large Language Models](../../sources/papers/2310.00905.md), grade B
- [$τ$-Multilingual: Benchmarking Voice Agents Across Languages](../../sources/papers/2609.35820.md), grade B
