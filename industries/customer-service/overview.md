---
status: Answered
confidence: medium
applies_to: "Chat support for consumers, where an agent handles simple cases and people the rest"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 12
disagreement: "none found"
---
# Customer service

Where agents have a measured result in customer service.

## Short answer

Agents make support faster, and customers can like it less. In the best study read so far, chats handled with an agent were 16.8% shorter, repeat contacts hardly changed, and ratings fell. Give the agent only suitable cases, hand over to a person before the customer is upset, and watch ratings as well as speed. Let simulated customers test each new version before real ones do.

## What is known

- In a randomised experiment at Alibaba's Taobao, chats of a suitable kind became 16.8% shorter on average, and all chats together 3.2%. Ratings of the suitable chats fell by 0.41 points of five, and by 0.86 where the agent finished alone. ([Alibaba experiment](../../sources/papers/2605.14830.md))
- People repaired technical failures of the agent well, but not conversations with customers who were already angry. Where workers stepped in by themselves, which was earlier, the loss was smaller, but ratings still fell by 0.52 points. ([Alibaba experiment](../../sources/papers/2605.14830.md))
- Workers gave more attention to the other chats, which became better. ([Alibaba experiment](../../sources/papers/2605.14830.md))
- At a Norwegian insurance company a language model gave more fitting answers than a chatbot with fixed answers, 83 against 62%. It passed on 19% of customers, against 42%. ([fixed or free answers in service](../../sources/papers/doi.org-10.1080-10447318.2026.2774635-958865.md))
- At a large bank, five agents pleased customers more than their older versions did, and still less than expert people: by 1.1 points for cards and 23.6 for debts. ([five support agents at a bank](../../sources/papers/2606.08867.md))
- Testing on simulated customers first found the best and the worst of four versions, but swapped the two in the middle. ([simulated customers before real ones](../../sources/papers/2609.30137.md))
- A tool that suggests answers let 5,172 support workers solve 15% more issues an hour. The least skilled fifth gained 36%, and the best solved no more and got slightly worse ratings. ([help for support workers](../../sources/papers/2304.11771.md))
- Suggestions also worked for chat staff at a company that delivers meals. They helped least with repeated complaints that came from faults in the company itself. ([suggestions for chat staff](../../sources/papers/doi.org-10.1287-mnsc.2022.03920-86f272.md))
- A second trial, at Alibaba, found the same pattern: faster answers and better ratings, most for the weakest staff, and worse results for the best. ([assistant for support staff](../../sources/papers/2603.29888.md))
- Voice agents that interviewed 70,000 applicants for jobs led to 12% more offers and longer stays, while people made each decision. ([interviews by voice agents](../../sources/papers/2607.28222.md))
- At weekends and on holidays AI made sales calls for a Chinese seller of insurance, when no person was free. It closed about 65% as many sales as people, and 20.6% of its buyers wanted their money back, against 14.0%. By the authors' calculation income rose by 185% if nobody would have called back later. It rose by 36 to 58% if people had called back after days, but that is not clear of chance. It fell by 19% if people could have called back within a day. ([sales calls on weekends](../../sources/papers/doi.org-10.1093-pnasnexus-pgag371-1b21b5.md))
- At a Chinese seller of health insurance, a voice agent took the people with little interest, so that staff got better calls. On their first three calls of the day staff then won about 4.5 points fewer customers, probably because they gave up sooner. Late calls gained, so the average did not clearly change, but total sales fell with the number of calls. ([better calls, fewer sales](../../sources/papers/2610.25603.md))
- In two trials AI that called about late payments collected 49 to 94% more than people when its tone fitted, and less when its script was wrong. The borrowers were not told that it was an AI. ([calls about late payments](../../sources/papers/doi.org-10.1287-msom.2024.1459-edc3fc.md))
- In a test made from the logs of an Indonesian company, one design solved 73% and a simple loop 58%, for about half as much cost again. It sorts requests by kind, and also bundles tool calls, keeps a record of key facts and limits searches. Its authors built it after seeing how the others failed on the same cases, so the lead is probably too high. Each run had to end after 8 steps, which stopped most runs of the simple loop. Corrected on 2026-12-30: this line gave sorting as the reason, which the test does not show. ([customer service routes](../../sources/papers/2612.30753.md))
- An agent that has failed once in a conversation is more likely to fail again. That comes from a study of a game companion and not of customer service. ([deployed AI teammate](../../sources/papers/2612.17122.md))

## Approaches compared

| Approach | Measured effect | Who gains |
|---|---|---|
| The agent suggests, a person answers | 15% more issues solved an hour | New workers most, the best ones little |
| The agent answers simple chats | 16.8% shorter chats, lower ratings | Cost, and customers in the other chats |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Consumer chat support | An agent for simple cases, with an early handover to a person | Customer satisfaction comes first: let the agent suggest and a person answer. Running cost comes first: accept lower ratings knowingly |
| Calls and chats when no people are available | An agent, also when it is worse than people, if the contact would otherwise be lost | People can call back within a day: let them do it |

- 2026-12-29: the last row now has a condition. Reading the whole study showed that the gain in income was calculated, and that it turns into a loss when people can call back within a day.
- 2026-12-30: that row no longer names contacts that would "wait for days". For those the calculated gain is not clear of chance (range from a loss of 19% to a gain of 91% after one to three days).

## Practical examples

- The Alibaba study is a real deployment with real customers. Fewer than 10% of chats were suitable for the agent at that time. ([Alibaba experiment](../../sources/papers/2605.14830.md))

## Open questions

- Do ratings recover as customers and agents improve?
- Which signs show best that it is time to hand over?
- How do voice agents compare with chat? On sales calls AI closed 65% as many sales as people, but no study compared it with chat.

## Where to look next

- [Voice agents](../../topics/voice-agents/overview.md) covers how agents do on the phone and how to test them.

- [tau-bench and its faults](../../topics/evaluation/overview.md) are covered on the evaluation page. It is a common test for service agents.

## Sources

- [Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations](../../sources/papers/2605.14830.md), grade B
- [When Agent Responses Shape What Follows: Safety in a Deployed AI Teammate](../../sources/papers/2612.17122.md), grade B
- [Generative AI at Work](../../sources/papers/2304.11771.md), grade A
- [Benchmarking and Developing Optimized Agentic AI Workflows for Enterprise Customer Service in Dual-Control Environments](../../sources/papers/2612.30753.md), grade B
- [Generative AI in Action: Field Experimental Evidence from Alibaba's Customer Service Operations](../../sources/papers/2603.29888.md), grade B
- [Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews](../../sources/papers/2607.28222.md), grade B
- [Building Customer Support AI Agents at 100M-User Scale: An Evaluation-Driven Framework](../../sources/papers/2606.08867.md), grade B
- [Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale](../../sources/papers/2609.30137.md), grade C
- [Predefined vs. LLM-Based Responses in Conversational AI: A Study of Customer Service Dialogues in the Wild](../../sources/papers/doi.org-10.1080-10447318.2026.2774635-958865.md), grade A
- [Engaging Customers with AI in Online Chats: Evidence from a Randomized Field Experiment](../../sources/papers/doi.org-10.1287-mnsc.2022.03920-86f272.md), grade A
- [Generative AI as backup production under labor constraints: System-level gains despite inferior task performance](../../sources/papers/doi.org-10.1093-pnasnexus-pgag371-1b21b5.md), grade A
- [Artificial Intelligence, Emotional Labor, and Service Operations](../../sources/papers/doi.org-10.1287-msom.2024.1459-edc3fc.md), grade A
- [When Better Opportunities Backfire: Service Worker Responses to Parallel AI Deployment in Customer Acquisition](../../sources/papers/2610.25603.md), grade B
