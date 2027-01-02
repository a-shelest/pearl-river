---
status: Answered
confidence: medium
applies_to: "Choosing between fixed steps and a free agent. Links between several agents have their own page"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 24
disagreement: "Most studies favour fixed steps in code. One found the whole procedure in the prompt better for simulated conversations"
---
# Workflows and orchestration

How to arrange the steps of a job: fixed in code, chosen by a model, or a mix.

## Short answer

Fix the steps in code wherever you know them, and let the model decide only where you do not. One exception: for conversations with a strong model, try the whole procedure in the prompt first. This mix is what most teams in real use run today. Let code handle everything that must be right, such as totals, limits and permissions. Give any open part a limit on steps and cost. When an agent keeps doing the same job, turn its successful runs into a fixed [workflow](../../glossary.md#workflow).

## What is known

- Short and controlled wins in real use. In a study of deployed agents, 68% take at most ten steps before a person steps in, and 16 of 20 teams use structured workflows. ([agents in production](../../sources/papers/2512.04123.md))
- More freedom can finish more work, at a price. In IKEA's voice service the share of calls that ended without a handover, error or quick new call was 2.5 times as high with the agent, but people called back 20% more often and each conversation cost about 1.8 times as much. The two systems also used different models, so this does not show that freedom alone made the difference. ([IKEA](../../sources/papers/2612.30628.md))
- An agent in charge of searching documents cost up to 3.6 times as much as a fixed pipeline, and was not better in every test. ([fixed or agentic RAG](../../sources/papers/2601.07711.md))
- Repeated jobs do not need an agent each time. Workflows made from an agent's own runs solved all 60 test requests at 49 times lower cost than the agent, and paid for themselves after 12 to 34 runs. A plain script made from the same runs cost about the same. Test each new one, because some builds did wrong things without an error. Corrected on 2027-01-02: this line said 98 times and 31 to 50 runs, from an earlier and smaller version of the paper. ([compiled workflows](../../sources/papers/2611.36322.md))
- A plan by a strong model with steps filled in by small ones cost 49 to 74% less than an agent that writes everything and then repairs it. On new cases it was as good, and 64% faster. ([skeleton first](../../sources/papers/2611.40322.md), [knowledge in tools or in code](../../sources/papers/2612.02555.md))
- For moving old programs, fixed steps were as correct as steps chosen by the model, with less variation and up to 3.5 times fewer tokens. ([fixed steps for COBOL](../../sources/papers/2605.09894.md))
- Exact software should act where exact software exists. An agent that stated the facts and let a planning program carry out the plan rose from 58.5 to 74.5 of 100. The same program offered as advice did not help. ([solver in control](../../sources/papers/2612.23805.md))
- A design that sorts requests by kind beat four single designs in a test from customer messages, 73% against 51 to 59%. It also bundled tool calls and kept a record of key facts, under a limit of 8 steps. Its authors built it after seeing how the others failed on the same cases. Corrected on 2026-12-30: this line gave sorting as the reason, which the test does not show. ([customer service routes](../../sources/papers/2612.30753.md))
- Code is the better place for rules. In one travel service, 80% of fixes to the agent's behaviour changed only code, and 2% only the instructions. ([travel agent](../../sources/papers/2612.40356.md))
- One study disagrees for conversations with a fixed procedure. The same strong model failed less with the whole procedure in its prompt than with a program that led it step by step: 11.5, 0.5 and 5% against 24, 9 and 17%, for 1.3 to 1.4 times the cost. In that program the model still chose each branch, the customers were simulated and no tools were used, so it does not count against steps fixed in code. ([the whole procedure in the prompt](../../sources/papers/2604.27891.md))
- A loop that checks and redoes work helps only when the checker repairs more than it spoils. In one test on school mathematics loops added cost and no accuracy. ([checking loops](../../sources/papers/2612.35337.md))
- Writing a plan does not make an agent follow it. With three small open models only 12% to 45% of runs kept the structure of their plan on three tests. Code that enforced the plan raised success by 6 to 13 points on real bug fixes. ([declared plans](../../sources/papers/2609.38108.md))
- Planning once, checking by rules and thinking again only at surprises was as good as thinking at every step in a live assistant, for about 40% less money. ([plan once, think at surprises](../../sources/papers/2612.06883.md))
- A saved conversation does not prove that a step was done. Keep a separate receipt for each request, and let the receiving system refuse a repeat. ([durable agents at Microsoft](../../sources/articles/devblogs.microsoft.com-agent-framework-engineering-durable-ai-agents-for-product-52793d.md))
- Tools that save each step let long work go on after a failure. A new open one comes from the makers of AgentScope. ([agents that outlive their process](../../sources/articles/alibabacloud.com-blog-603928-1131e2.md))
- A search program can design workflows better than people when there is a reliable score. ([agents that design agents](../../sources/papers/2408.08435.md))
- The same works for prompts. A program that tunes prompts and examples against a score beat standard prompts by over 25% with older models, and criticism of failed answers raised a first prompt by up to 31%. ([DSPy](../../sources/papers/2310.03714.md), [improving prompts by criticism](../../sources/papers/2305.03495.md))
- Tuning prompts from written criticism of failed runs beat light training of one small model by 6 points on average, with 3 to 13 times fewer runs. ([GEPA](../../sources/papers/2507.19457.md)) A similar method in Nature works for prompts, code and molecules. ([TextGrad](../../sources/papers/doi.org-10.1038-s41586-025-08661-4-c226e2.md))
- An early study of this gained 5.7% on average, and small models then beat a larger one on some tasks at 4.55% of the cost. ([workflows found by search](../../sources/papers/2410.10762.md))
- A model can direct other models that it picks by their descriptions. ([HuggingGPT](../../sources/papers/2303.17580.md))

## Approaches compared

| Approach | Good for | Weak point | Evidence |
|---|---|---|---|
| One model call with good context | Single questions, sorting, rewriting | No actions, no checking | [Anthropic on agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md) |
| Fixed workflow with model steps | Known processes, high volume | Breaks on cases nobody foresaw | [agents in production](../../sources/papers/2512.04123.md), [compiled workflows](../../sources/papers/2611.36322.md) |
| Agent inside limits | Varied tasks whose steps you cannot list | Costs more and is harder to test | [IKEA](../../sources/papers/2612.30628.md), [fixed or agentic RAG](../../sources/papers/2601.07711.md) |
| Several agents | Independent parts, when waiting time comes first or one tuned agent falls short | See [multi-agent systems](../multi-agent-systems/overview.md) | [agents in production](../../sources/papers/2512.04123.md) |

## Best choice for each type of job

Default for automating a business process: **a fixed workflow in code, with model steps where language or judgement is needed**.

Choose something else when:

- A single call already does the job: stop there.
- The steps differ from case to case and cannot be listed: use one agent with a limit on steps and cost, and a person at the risky points.
- The job is a conversation with a fixed procedure and you have a strong model: compare with the whole procedure in the prompt.
- An agent already does the job well and often: turn its runs into a workflow.
- Work runs for hours or waits for people: use a tool that saves its progress. See [frameworks](../frameworks-and-platforms/overview.md).

## Practical examples

- IKEA tested both designs with real callers in three countries. ([IKEA](../../sources/papers/2612.30628.md))
- A travel company split the work: the model understands and writes, code decides. ([travel agent](../../sources/papers/2612.40356.md))

## Open questions

- Do fixed workflows still win as models get better? The largest study of real use has data from 2025.
- Which measure shows that a customer's problem is really solved, and not only that the call ended?
- How should a workflow hand over to an agent, and back, when it meets a case it does not know?

## Where to look next

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) explains five common workflow patterns with drawings.
- [Survey of agent workflows](https://arxiv.org/abs/2508.01186) compares many systems and their features.

## Sources

- [Measuring Agents in Production](../../sources/papers/2512.04123.md), grade A
- [From Deterministic Routing to Agentic Systems: Operational Trade-offs in a Voicebot](../../sources/papers/2612.30628.md), grade C
- [Is Agentic RAG worth it? An experimental comparison of RAG approaches](../../sources/papers/2601.07711.md), grade B
- [Compiling Agent Traces into Typed Workflows for Cheaper and Faster Execution of Recurring Tasks](../../sources/papers/2611.36322.md), grade B
- [Deterministic by Design: Building and Evaluating a Production Conversational Travel Agent](../../sources/papers/2612.40356.md), grade C
- [Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Them](../../sources/papers/2612.35337.md), grade C
- [Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution](../../sources/papers/2609.38108.md), grade B
- [Building effective agents](../../sources/articles/anthropic.com-engineering-building-effective-agents-090bba.md), grade C
- [Scaffold, Fill, Verify: An Industrial Experience Report on Agentic Generation of Integration Pipelines](../../sources/papers/2611.40322.md), grade B
- [Horizontal Models, Vertical Systems: A Position on Where Domain Knowledge Belongs in Enterprise Agents](../../sources/papers/2612.02555.md), grade B
- [Advise, Execute, Verify: Pairing Industrial Agents with Exact Solvers Under Drift](../../sources/papers/2612.23805.md), grade B
- [Benchmarking and Developing Optimized Agentic AI Workflows for Enterprise Customer Service in Dual-Control Environments](../../sources/papers/2612.30753.md), grade B
- [Automated Design of Agentic Systems](../../sources/papers/2408.08435.md), grade B
- [HuggingGPT: Solving AI Tasks with ChatGPT and its Friends in Hugging Face](../../sources/papers/2303.17580.md), grade B
- [Engineering Durable AI Agents for Production](../../sources/articles/devblogs.microsoft.com-agent-framework-engineering-durable-ai-agents-for-product-52793d.md), grade C
- [Reasoning on Demand for Production Multi-Agent Assistants](../../sources/papers/2612.06883.md), grade C
- [How Does the Recently Open-Sourced Durable Harness Help with Always-On Agents?](../../sources/articles/alibabacloud.com-blog-603928-1131e2.md), grade C
- [AFlow: Automating Agentic Workflow Generation](../../sources/papers/2410.10762.md), grade A
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](../../sources/papers/2310.03714.md), grade A
- [Automatic Prompt Optimization with "Gradient Descent" and Beam Search](../../sources/papers/2305.03495.md), grade A
- [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](../../sources/papers/2507.19457.md), grade A
- [Optimizing generative AI by backpropagating language model feedback](../../sources/papers/doi.org-10.1038-s41586-025-08661-4-c226e2.md), grade A
- [In-Context Prompting Obsoletes Agent Orchestration for Procedural Tasks](../../sources/papers/2604.27891.md), grade B
- [Deterministic vs. LLM-Controlled Orchestration for COBOL-to-Python Modernization](../../sources/papers/2605.09894.md), grade B
