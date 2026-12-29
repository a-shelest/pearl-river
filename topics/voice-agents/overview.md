---
status: Partial
confidence: medium
applies_to: "Agents that talk with people on the phone or by a microphone, up to the end of 2026"
disagreement: "Field trials report gains in simple calls, while tests with harder calls find many failures. The jobs differ"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 15
---
# Voice agents

How well agents work when people talk to them, and how to build and test them.

## Short answer

Use voice for short calls with one clear goal, such as an interview with fixed questions, a reminder or a simple order. For harder jobs a voice agent does far worse than the best text agent: in one test at most 51%, against 85% for a text model that thinks first. A text model that answers at once reached 54%, so part of the gap is the missing time to think.

Build it from three parts that you can test one by one: speech to text, a language model, and text to speech. Let the caller confirm names, numbers and dates. Check after each call that the agent really did what it said.

## What is known

### Where it worked with real people

- 70,000 applicants were interviewed by a person or by a voice agent. After the agent 12% more got offers, and people still decided. ([job interviews by voice agents](../../sources/papers/2607.28222.md))
- At weekends AI closed about 65% as many insurance sales as people. That pays off for calls that nobody else would ever make, by the authors' calculation. If people can call back within a day it loses income, and in between the result is not clear. In calls over 7.5 minutes it fell far behind. ([sales calls on weekends](../../sources/papers/doi.org-10.1093-pnasnexus-pgag371-1b21b5.md))
- Calls about late payments worked better or worse than those by people, depending on the script. ([calls about late payments](../../sources/papers/doi.org-10.1287-msom.2024.1459-edc3fc.md))
- At IKEA an agent ended far more calls without help than a fixed flow. People also called again 20% more often, and a call cost 1.8 times as much. The two ran on different models. ([voicebot at IKEA](../../sources/papers/2612.30628.md))

### How far the tests go

- With clear sound three single models that hear and speak finished 31 to 51% of service tasks, and 26 to 38% with noise and accents. Systems of three parts were not in this test. In text a model that thinks first reached 85%, and one that answers at once 54%. Accents cost one system 18 points and another 1. ([voice against text](../../sources/papers/2603.13686.md))
- None of five leading speaking models finished more than 25% of longer working tasks at the first try. Text agents finished 54 to 62% of the same tasks. ([whole jobs by voice](../../sources/papers/2609.34973.md))
- Each of eleven systems failed at least a quarter of 160 sales and service cases, and each broke rules. ([voice in sales and service software](../../sources/papers/2612.23753.md))
- Names that sound alike and long calls hurt most. Accuracy fell by 40.5 points in the second half of a long order, where one mistake made the next three times as likely. ([mistakes that grow in a call](../../sources/papers/2612.04598.md))
- Korean and Mandarin were 14.7 and 8.4 points behind English, where 56% of the tasks were done. Spanish, Portuguese and Hindi were close to it. Finding the customer by name failed most often. ([phone agents in six languages](../../sources/papers/2609.35820.md))

### How to build and test them

- Systems of three parts used tools better than most single models that hear and speak. One such model came close. In Indian languages the weak part was hearing: perfect transcripts added at least 24 points. ([three parts or one speech model](../../sources/papers/2510.07978.md))
- Models that choose the right tool equally often still differ widely over whole calls. ([the language model inside a phone agent](../../sources/papers/2609.20152.md))
- Some agents say that a card is blocked and have not done it. Compare the words with the database. ([a call that must end right](../../sources/papers/2607.27453.md))
- Test with sound, because a written record hides pauses and interruptions. ([one number for a phone agent](../../sources/papers/2609.30514.md))
- Models can judge some qualities of a call, such as directness, and not others, such as safety and repairs after a hearing error. Compare them with people first. ([models that judge calls](../../sources/papers/2608.24314.md))

### People on the line

- A voice agent nudged children to wish for something for others in 45.7% of calls, against 11.6% without. ([voice agents that persuade children](../../sources/papers/2609.38782.md))

## Approaches compared

| Approach | Strong | Weak |
|---|---|---|
| Three parts in a row | Each part can be tested and changed. Better with tools in the one comparison read here | More waiting time, and mistakes of the first part travel on |
| One model that hears and speaks | Natural timing and tone | Weaker at actions, and hard to see why it failed |
| A fixed menu by phone | Cheap and always the same | People must fit the menu, and it finishes fewer calls |

## Best choice for each type of job

**Answering or making many simple calls.** Default: a system of three parts, one goal for each call, a spoken check of important details, and a quick way to a person. Medium confidence, from field trials with simple calls and from tests with harder ones.

| If this matters most | Change the default like this |
|---|---|
| Money or changes to an account | The software behind the agent checks the rules, and a message in writing confirms the change |
| A lively talk without actions | One model that hears and speaks |
| Several languages | Test each language by itself, and start with those that pass |
| Long or complex cases | A person, or chat with a text model |

## Practical examples

- [Customer service](../../industries/customer-service/overview.md) and [human resources](../../industries/human-resources/overview.md) describe the field trials.

## Open questions

- How much of the gap between voice and text is left with the models of December 2026?
- How does waiting time change what callers do? No good study was read.

## Where to look next

- [τ-Voice](../../sources/papers/2603.13686.md) is an open test that compares voice and text on the same tasks.
- For signs that a caller tries to trick the agent, see [safety and security](../safety-and-security/overview.md).

## Sources

- [Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews](../../sources/papers/2607.28222.md), grade B
- [Generative AI as backup production under labor constraints: System-level gains despite inferior task performance](../../sources/papers/doi.org-10.1093-pnasnexus-pgag371-1b21b5.md), grade A
- [Artificial Intelligence, Emotional Labor, and Service Operations](../../sources/papers/doi.org-10.1287-msom.2024.1459-edc3fc.md), grade A
- [From Deterministic Routing to Agentic Systems: Operational Trade-offs in a Voicebot](../../sources/papers/2612.30628.md), grade C
- [$τ$-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains](../../sources/papers/2603.13686.md), grade B
- [APEX-Voice: Can Voice Agents Complete Professional Workflows Through Full-Duplex Interaction](../../sources/papers/2609.34973.md), grade B
- [CRMVoiceBench: Evaluating Dynamic Voice Agents for Stateful CRM Workflows](../../sources/papers/2612.23753.md), grade B
- [AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks](../../sources/papers/2612.04598.md), grade B
- [$τ$-Multilingual: Benchmarking Voice Agents Across Languages](../../sources/papers/2609.35820.md), grade B
- [VoiceAgentBench: Are Voice Assistants ready for agentic tasks?](../../sources/papers/2510.07978.md), grade B
- [MTVA-Bench: Evaluating the Language Model Inside Cascaded Voice Agents](../../sources/papers/2609.20152.md), grade B
- [VAmoS Bench: Voice Agent Simulation Bench](../../sources/papers/2607.27453.md), grade B
- [Inquesto Score: A reliability Protocol For Voice Agents](../../sources/papers/2609.30514.md), grade B
- [Benchmarking LLM Judges for Voice-Agent Evaluation: Reliability, Calibration, and Human Oversight](../../sources/papers/2608.24314.md), grade C
- [Persona and Persuasive Framing in AI Voice Agents: A $2\times2$ Field Experiment with Children](../../sources/papers/2609.38782.md), grade B
