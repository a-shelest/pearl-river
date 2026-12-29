---
id: web:doi.org/10.1093/pnasnexus/pgag371
url: https://doi.org/10.1093/pnasnexus/pgag371
published: "2026-11-25"
read: "2026-12-30"
depth: L3
grade: A
topics: [industry-service,industry-finance]
---
# Generative AI as backup production under labor constraints: System-level gains despite inferior task performance

## What the source says

An online seller of health insurance in China let AI make sales calls at weekends and on holidays, whenever all people on duty were busy. The study compares 46,488 calls by AI with 51,852 by people, at the same hours and dates.

**Call by call, AI did worse**

- 2.3% of its calls ended in a sale, against 3.5% for people. That is about 65% as many.
- 20.6% of its buyers asked for their money back within a month, against 14.0%.
- Calls up to 7.5 minutes went equally well. In longer ones AI fell 24.6 points behind, and about half of all sales come from such calls.
- People got worse as the day went on. They led by 4.6 points in their first three calls and hardly at all after about 20.

**For the whole company, it depends on what would have happened without AI**

- In the holiday week of October 2024 the company handled 338% more calls than it would have without AI. That was counted.
- The change in income is a calculation:

| Without AI, people would have called back | Change in income with AI | Range (95%) |
|---|---|---|
| Never | +185% | +136 to +234% |
| After more than three days | +58% | -42 to +158% |
| After one to three days | +36% | -19 to +91% |
| Within a day | -19% | -38 to -1% |

Only the first gain and the last loss are clear of chance.

## What we conclude

Use an agent that is worse than people for contacts that would otherwise be lost. If people can call back within a day, let them do it. If they would call after some days, a gain is likely but not shown. Count refunds as well as sales.

## Limits

- The calls were not divided by chance. AI got a call only when no person was free. The authors compare calls at the same hours, and customers looked alike in the few features they checked.
- The authors think that most of these customers would never have been called back, and so favour the high figure. They show no measurement of it.
- The calculation of income does not mention the higher refunds, or the cost of the AI and of the staff.
- One company, one kind of product, and customers who had already begun to buy. The model was small and old (ChatGLM-7B, trained on the company's calls).
- Three of the eight authors work for the company, and a fourth is on its board. It gave the data and no money.
- Whether customers were told that they spoke with an AI is not stated in the parts read.

## Claim check

- **Measured:** Sales, payment and refunds for each call, from the company's records.
- **Compared with:** People on duty at the same hours and dates. A simple alternative, such as an automatic message with a time for a call back, is missing.
- **Size of the effect:** Sales 3.5 to 2.3% of calls, 1.23 points less. Refunds 14.0 to 20.6% of sales, 6.6 points more. Expected payment 3.4 to 2.1 yuan a call.
- **Typical or best:** Averages. The 185% is the best of five calculated cases, and the 338% is one holiday week.
- **Sample and chance:** 98,340 calls on 21 days. Differences for each call were tested (below 1 in 1,000 by chance). Three of the five calculated cases differ clearly from zero: the loss if people call at once, the loss within a day, and the gain if nobody calls.
- **Costs:** More refunds. The price of the AI is not stated.
- **End result:** Yes for sales. Income is calculated, before refunds.
- **Holds for:** Quick calls to people who stopped at the payment step, at times with too few staff.
- **Cause or link:** Between the two. The rule for who gets the AI depends on how busy people are, and not on the customer. The authors call it a local effect.
- **Version:** The published article in PNAS Nexus, read on PubMed Central. Not withdrawn.
- **Where:** 2.3, 3.5, 14.0 and 20.6%: Figure 1 and its section. 24.6 points: Figure 3A. 4.6 points and 20 calls: Figure 2 and its section. 338%: Figure 4A. All changes in income: Table 2. Half of the sales: section on call duration (49th percentile). Company ties: "Competing Interest".
