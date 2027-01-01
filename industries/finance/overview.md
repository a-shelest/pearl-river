---
status: Partial
confidence: low
applies_to: "Payments, research on companies, and support of bank customers"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 25
disagreement: "none found"
---
# Finance

Where agents have a measured result in finance.

## Short answer

Do not leave numbers to an agent alone. In a test with 537 questions by finance experts, the best agent of early 2025 was right in fewer than half. In simulated banks agents decided correctly and still charged fees twice or paid before approval. So put payments, sums and the need for approval in code, and let the agent collect, explain and propose. Talking to customers works better: one large bank measured agents that please customers nearly as much as expert people do in simple matters. It reported on itself, and nobody independent has.

## What is known

- The best agent of early 2025 got 46.8% of realistic analyst questions right, at 3.79 dollars each. ([Finance Agent Benchmark](../../sources/papers/2508.00828.md))
- In 2023 GPT-4 with a plain search over company reports failed on 81% of 150 questions. ([FinanceBench](../../sources/papers/2311.11944.md))
- Great profits of trading agents on past prices vanish once the time after the model's training begins. ([profits from memory](../../sources/papers/2510.07920.md))
- In a few weeks of live trading three of six models beat the index in the United States and none in China. None did well on all three markets. ([live trading test](../../sources/papers/2512.10971.md))
- At the end of 2026 no model reached 40 of 100 on 28 long tasks by senior people once serious mistakes counted as a stop. A detailed description of the work added 12.2 to 23.8 points. ([finance work seen by seniors](../../sources/papers/2612.10511.md))
- Shorter work goes better: the best model passed 72.9% of 100 accounting tasks, and 59.8% of support cases in a bank with 700 linked documents. ([professional work in December 2026](../../sources/articles/mercor.com-apex-dbfcb7.md))
- With real, untidy spreadsheets from companies the better of two systems finished 38.4% of the work, and only 23.5% of work with more than two steps. Many of the files are from the early 2000s, and the systems from late 2025. ([real spreadsheets](../../sources/papers/doi.org-10.18653-v1-2026.findings-acl.523-b86ac3.md))
- A bank with over 100 million users tested five support agents on customers divided by chance. Satisfaction rose by 4.5 to 40 points against its older agents, and stayed 1.1 to 23.6 points below expert people, lowest with debts. ([five support agents at a bank](../../sources/papers/2606.08867.md))
- A large British bank uses one agent to gather the facts of a complaint. Experts found it better than earlier work by people in 25% of 187 cases, as good in 66% and worse in the rest. The usual time fell from 30 minutes to 23 seconds, before the check by a person. ([complaints at a British bank](../../sources/papers/doi.org-10.18653-2026.emnlp-industry.227-3c02de.md))
- Marks from simulated customers found the best and the worst of four versions at the same bank, but swapped the two in the middle. ([simulated customers before real ones](../../sources/papers/2609.30137.md))
- Messages timed by an agent in a tax app led to 21% fewer people unsubscribing. People filed earlier, and not more often. ([messages timed by an agent](../../sources/papers/2512.17462.md))
- AI that called about late payments collected 49 to 94% more than people with a fitting tone, and less with a wrong one. ([calls about late payments](../../sources/papers/doi.org-10.1287-msom.2024.1459-edc3fc.md)) AI calls for a Chinese seller of insurance sold less for each call than people did. By the authors' calculation they clearly pay off only for customers whom nobody would call back at all. ([sales calls on weekends](../../sources/papers/doi.org-10.1093-pnasnexus-pgag371-1b21b5.md))
- Teams of agents helped most in financial analysis that splits into separate parts: up to 80.8% better than one agent. This was a test and not real work. ([scaling agent systems](../../sources/papers/2512.08296.md))
- In 558 made-up banking cases the best model knew in only 46.6% of groups of similar cases when a person must approve, and in about 80% of single cases. ([approval in banking](../../sources/papers/2612.04538.md))
- Correct decisions often became wrong payments: fees charged twice, totals split wrongly, or money sent before approval. In simulated banks three of four strong models paid without approval or the wrong amount in 41 of 188 attempts with payments, and the fourth never did in 67. ([bank work to the end](../../sources/papers/2610.39733.md))
- A team of finance agents was not safer than one agent. With one model, attacks through hidden instructions rose from 36 to 73%, because agents trusted messages from colleagues. ([teams obey each other](../../sources/papers/2612.35728.md))
- On financial reports, a tool for calculation raised right answers from 2 to 11 of 32 for a small model. ([second page of evidence](../../sources/papers/2612.33978.md))
- Payments need a check in code: agents took a missing limit as permission in nearly every case. A field marked "unknown" with a written rule stopped 99.4%. ([missing fields in a payment](../../sources/papers/2612.33455.md))
- Banks tell mostly of help for staff. At BBVA in Peru a question takes about 1 minute in place of 7.5, and BNY cut the legal review of a supplier agreement from four hours to one. The seller tells both stories, without a count of mistakes. ([assistants at BBVA](../../sources/articles/openai.com-index-bbva-65f23a.md), [assistants at BNY](../../sources/articles/openai.com-index-bny-11a454.md))
- Bradesco reports 5 minutes in place of an hour for reading a document, also through the seller. ([Google's customers in 2026](../../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md))
- One seller of support agents for banks starts with simulated customers, then a small share of the real ones. ([support agents for banks](../../sources/articles/openai.com-index-gradient-labs-57e861.md))
- For insurance claims a design where a model reads, fixed rules decide and a person signs was right in 90.0% of 150 invented claims in one run and 96.0% in the next. Nine claims came out differently, and four of these had got stuck between agents. Let code move each case forward, and repeat every test. Corrected on 2026-12-30: this line put the whole difference down to the stuck claims, which can explain at most 2.7 of the six points. ([insurance claims for animals](../../sources/papers/doi.org-10.3390-fi18090465-c67706.md))
- In 24 published descriptions of agents that pay, shop or book travel, the customer approves first in 13, and only 4 name a check of the action itself. What is not named may still exist. ([who approves an agent's payment](../../sources/papers/2612.30153.md))

## Approaches compared

| Who decides that a person must approve | Result |
|---|---|
| The model | Misses up to a quarter of the cases, or asks too often |
| Rules in code | Exact for the rules you wrote down, blind to the rest |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Questions about reports and figures | An agent that collects figures with a link to each source and calculates with a tool, and a person who checks | The same question returns often: a fixed flow |
| Gathering the facts of a complaint or case | One agent with tools that only read, a source for each fact, and a person who signs | The papers never vary: fixed rules |
| Moving money | Code that carries out approved requests once, with the agent only preparing them | No test supports more freedom so far |

The second rests on daily use at one bank. The others are our judgement from tests with simulated or public data.

## Practical examples

Nothing yet.

## Open questions

- Has anybody outside the banks and their suppliers measured the results that they report?
- How accurate are the models of late 2026 on the same questions?

## Where to look next

- [LLM agents in finance: a survey of research and practice](https://doi.org/10.18653/v1/2025.findings-emnlp.972) covers five areas of finance. Abstract read only.
- [Observability for trading agents](https://arxiv.org/abs/2611.40358) surveys how to follow what trading agents do. Title read only.

## Sources

- [Finance Agent Benchmark: Benchmarking LLMs on Real-world Financial Research Tasks](../../sources/papers/2508.00828.md), grade B
- [Towards a Science of Scaling Agent Systems](../../sources/papers/2512.08296.md), grade A
- [BankGateBench: A Regulation-Grounded Benchmark for Human Escalation in Banking Agents](../../sources/papers/2612.04538.md), grade B
- [Bank-World: A Benchmark for Evaluating Agents on Banking Workflows](../../sources/papers/2610.39733.md), grade B
- [FinMAS: Evaluating Indirect Prompt Injection in Financial Multi-Agent Systems](../../sources/papers/2612.35728.md), grade B
- [Building Reliable Enterprise AI Systems: Retrieval, Tool Use and Agentic Decisions in Financial Reports](../../sources/papers/2612.33978.md), grade B
- [Absence Is Not Permission: Completeness Failures in Financial AI Agents](../../sources/papers/2612.33455.md), grade B
- [Who Holds the Wallet? A Multivocal Review of Authorization and Recovery Disclosures in Transactional AI Agents](../../sources/papers/2612.30153.md), grade B
- [Building Customer Support AI Agents at 100M-User Scale: An Evaluation-Driven Framework](../../sources/papers/2606.08867.md), grade B
- [Screen Before You Serve: Simulation for Production Customer Experience AI Agents at 140M Scale](../../sources/papers/2609.30137.md), grade C
- [Behavioural Effects of Agentic Messaging: A Case Study on a Financial Service Application](../../sources/papers/2512.17462.md), grade C
- [Finance Last Exam: Can Frontier Agents Survive Senior Review on Practitioner-Built Financial Work?](../../sources/papers/2612.10511.md), grade B
- [ClaimPilot: An Open Multi-Agent Pipeline for Veterinary Insurance Claims Adjudication](../../sources/papers/doi.org-10.3390-fi18090465-c67706.md), grade A
- [Deploying LLM Agents for Auditable Complaint Investigation in Banking](../../sources/papers/doi.org-10.18653-2026.emnlp-industry.227-3c02de.md), grade A
- [Profit Mirage: Revisiting Information Leakage in LLM-based Financial Agents](../../sources/papers/2510.07920.md), grade B
- [Finch: Benchmarking Finance & Accounting across Spreadsheet-Centric Enterprise Workflows](../../sources/papers/doi.org-10.18653-v1-2026.findings-acl.523-b86ac3.md), grade A
- [AI-Trader: Benchmarking Autonomous Agents in Real-Time Financial Markets](../../sources/papers/2512.10971.md), grade B
- [APEX Benchmarks: AI Productivity Index Leaderboards](../../sources/articles/mercor.com-apex-dbfcb7.md), grade B
- [FinanceBench: A New Benchmark for Financial Question Answering](../../sources/papers/2311.11944.md), grade B
- [Artificial Intelligence, Emotional Labor, and Service Operations](../../sources/papers/doi.org-10.1287-msom.2024.1459-edc3fc.md), grade A
- [Generative AI as backup production under labor constraints: System-level gains despite inferior task performance](../../sources/papers/doi.org-10.1093-pnasnexus-pgag371-1b21b5.md), grade A
- [BBVA puts AI at the core of banking with OpenAI](../../sources/articles/openai.com-index-bbva-65f23a.md), grade C
- [BNY builds AI for everyone, everywhere with OpenAI](../../sources/articles/openai.com-index-bny-11a454.md), grade C
- [Gemini at Work 2026: Introducing Gemini agent](../../sources/articles/cloud.google.com-blog-products-ai-machine-learning-welcome-to-gemini-at-work-202-f695b4.md), grade C
- [Gradient Labs gives every bank customer an AI account manager](../../sources/articles/openai.com-index-gradient-labs-57e861.md), grade C
