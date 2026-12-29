---
id: web:anthropic.com/engineering/how-we-contain-claude
url: https://www.anthropic.com/engineering/how-we-contain-claude
published: "2026-05-25"
read: "2026-12-30"
depth: L3
grade: C
topics: [safety-and-security,human-oversight]
---
# How we contain Claude across products

## What the source says

- Describes three protections: the space in which an agent runs, the model itself, and the content it may read. The first sets the hard limit.
- On an outside test of hidden instructions, attacks on one model succeeded in about 0.1% of single tries, and in 5 to 6% after a hundred adapted tries. A second model that checks actions lets about 17% of the overeager ones through.
- People approved about 93% of the requests for permission. With an isolated space there were 84% fewer requests.
- In a test an employee was tricked into pasting a harmful request. The agent sent the secret keys away in 24 of 25 tries, because the order came from its own user.
- An attacker got files out through an address that was allowed, using their own key. The part that failed was one the company had built itself.
- People without technical knowledge cannot judge commands, so for them the limit should be absolute.

## What we conclude

Keep secrets out of the agent's space, block the network by default, and prefer proven isolation over your own. An allowed address allows everything that can be done there, also with somebody else's key.

## Limits

- A maker's report about its own products, though it includes its failures. The numbers come without a method.
- Isolation also hid the agent from the security programs of the customers.

## Claim check

- **Measured:** Attacks that worked, permissions given, and requests for permission, from tests and usage data.
- **Compared with:** Requests before and after the isolated space. The other numbers stand alone.
- **Size of the effect:** 84% fewer requests is a share of the earlier number, which is not given.
- **Typical or best:** The attack rates are for one of the newest models in May 2026.
- **Sample and chance:** Only the 25 tries are counted. No test for chance.
- **Costs:** Named and not measured: start-up time of a virtual machine, and less insight for security teams.
- **End result:** Real failures are described, but not how often they happen.
- **Holds for:** Three products of one company.
- **Cause or link:** Experience, not an experiment.
- **Version:** Article of 25 May 2026, read in full on 30 December 2026.
- **Where:** attack rates and 83% caught: section "Three types of risk, three components of defense"; 93%: introduction, before section "Three types of risk, three components of defense"; 84%: section "Pattern 2: The human-in-the-loop sandbox"; 24 of 25: section "Risk we missed: The user as an injection vector"; allowed address: section "Risk we missed: Exfiltration through an approved domain".
