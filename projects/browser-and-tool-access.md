---
status: Partial
confidence: medium
applies_to: "Letting an agent use websites and other applications"
tested: no
reviewed: "2027-01-01"
next_review: "2027-04-01"
independent_sources: 11
disagreement: "None found"
---
# Browser and tool access compared

Three projects that let agents act in browsers and other applications.

## Short answer

Use a service's interface for programs whenever it has one. Use a browser only where it does not. If you know the steps, mix fixed steps and model steps with Stagehand. If you do not, Browser Use lets the model find its way. Never give a browsing agent an account that matters: attackers got past every protection tested.

## What is known

- Browser agents can work with old business programs. In copies of six of them, the commercial models tested finished 78.5% of tasks on average, and the open ones 43.9%. ([old business software](../sources/papers/2612.33378.md))
- Tasks that need more screens seem to fail more often. That rests on 27 tasks. ([old business software](../sources/papers/2612.33378.md))
- Giving the model only the visible or usable part of a page halved its size with no loss in a small test. Stagehand does something similar. ([page filtering](../sources/papers/2612.38033.md), [stagehand](../sources/repos/browserbase--stagehand.md))
- Of 11 published protections against harmful pop-ups, most stopped nothing, even when the attacker did not know them. The best let 16 to 24% of the attacks through, and about 80% once the attacker had adapted in up to ten tries. All were tested with agents on small open models. Corrected on 2027-01-01: this line said that protection still helps against attackers who do not know it. Only three of the 11 clearly did. ([attacks on web agents](../sources/papers/2611.29268.md))
- Pages can change between looking and clicking. A quick check just before the action removed all 14 such cases in three frameworks. ([pages that change before the click](../sources/papers/2603.00476.md))
- Researchers argue for fixed functions in place of clicks, because clicking is brittle, dear and hard to check. ([fixed functions in place of clicks](../sources/papers/2602.17245.md))
- Private facts from one website leak through the agent's choices on the next. Use a new session for each. ([browser agents give away secrets](../sources/papers/2609.32915.md))
- Stagehand mixes fixed commands with steps in plain language in one script. ([Stagehand's guide](../sources/articles/docs.stagehand.dev-7bec97.md))
- Without rules, models often do more than the user needs, such as booking twice. With the operator's rules even the best one missed them in a third of such requests, by doing too much or too little. Corrected on 2026-12-30: this line counted all of them as doing too much. ([harm to others](../sources/papers/2612.39754.md))
- Composio handles signing in to more than 1,000 applications, through its own service. ([composio](../sources/repos/composiohq--composio.md))

## Approaches compared

| Project | Best for | Licence | Watch out for |
|---|---|---|---|
| [stagehand](../sources/repos/browserbase--stagehand.md) | Known steps on changing pages | MIT | Its best speed needs the company's cloud |
| [browser-use](../sources/repos/browser-use--browser-use.md) | Tasks where the way is not known | MIT | Releases often break things, so fix the version |
| [composio](../sources/repos/composiohq--composio.md) | Signing in to many applications for many users | MIT for the library | Accounts pass through the company's service |

## Best choice for each type of job

Default for a website without an interface for programs: **Stagehand, with as many fixed steps as possible**. Low confidence: the two were not compared by anyone independent.

Choose something else when:

- The site offers an interface for programs or an MCP server: use that.
- The path is different each time: Browser Use, with a limit on steps.
- The agent needs many applications of many users: Composio, or build the sign-in yourself if data may not pass through others.

## Practical examples

Nothing yet.

## Open questions

- How do browser agents compare with interfaces for programs in cost and success on the same task?
- What do websites' own rules allow agents to do?

## Where to look next

- [WASP](https://arxiv.org/abs/2504.18575) tests how web agents react to hidden instructions.
- [Internal APIs are all you need](https://arxiv.org/abs/2604.00694) argues against using a browser at all.

## Sources

- [W3B: Recreating Legacy Enterprise Software to Benchmark Web Agents](../sources/papers/2612.33378.md), grade B
- [Beyond Markup: Interactivity-Aware DOM Filtering for LLM-Based Web Agents](../sources/papers/2612.38033.md), grade B
- [browserbase/stagehand](../sources/repos/browserbase--stagehand.md), grade C
- [Benchmarking Web Agent Defenses Against Adaptive Visual Prompt Injection](../sources/papers/2611.29268.md), grade B
- [Helpful to the User, Harmless to Others? A Live-Service Benchmark for Helpful and Harmless Web Agents When the Two Conflict](../sources/papers/2612.39754.md), grade B
- [ComposioHQ/composio](../sources/repos/composiohq--composio.md), grade C
- [browser-use/browser-use](../sources/repos/browser-use--browser-use.md), grade C
- [Atomicity for Agents: Exposing, Exploiting, and Mitigating TOCTOU Vulnerabilities in Browser-Use Agents](../sources/papers/2603.00476.md), grade B
- [AgentTell: Behavioural Side-Channel Leakage in Browser-Use Agents](../sources/papers/2609.32915.md), grade B
- [Introducing Stagehand](../sources/articles/docs.stagehand.dev-7bec97.md), grade C
- [Web Agents Should Use Typed Actions Instead of Click-Based Browsing](../sources/papers/2602.17245.md), grade D
