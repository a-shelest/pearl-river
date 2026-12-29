---
id: web:doi.org/10.3390/electronics13081452
url: https://doi.org/10.3390/electronics13081452
published: "2024-04-11"
read: "2026-12-30"
depth: L3
grade: B
topics: [practice]
---
# From Microservice to Monolith: A Multivocal Literature Review

## What the source says

A review of teams that went back from many small services to one program. It found four well described cases: a monitoring service at Amazon Prime Video, the control part of Istio, Segment and InVision. The main reasons were cost, complexity, scaling, speed and organization. All four named cost, and Amazon reported over 90% lower infrastructure costs for its service. The search found 32 texts: one scientific paper and 31 articles and posts, ten of them about Amazon.

Most practitioners in these texts say that the choice depends on the size and skills of the team. None of the four companies says that it went to a program with strict modules. That is advice by others.

## What we conclude

Splitting has a real price, and some known teams took it back. The review does not show that one program is better for most teams.

## Limits

- Four cases from 2018 to 2023, told mostly by the companies themselves in blog posts. The texts name gains after the move and no drawbacks, as the authors point out.
- There is no comparison with teams that stayed with services, so it cannot show how often going back is right.
- It is older than most use of agents. Grade B, although it was peer reviewed, because its evidence is what companies wrote about themselves.

## Claim check

- **Measured:** Which reasons and steps 32 texts name. Two authors sorted them.
- **Compared with:** Nothing. Teams that kept their services were not looked for.
- **Size of the effect:** Over 90% lower infrastructure costs, claimed by Amazon for one service that had passed single video frames between parts.
- **Typical or best:** The best known and most extreme of four cases.
- **Sample and chance:** Four cases out of 295 papers, 198 search results and eight forum threads. No test for chance is possible.
- **Costs:** The authors expect more work and costs for a short time after the move, without numbers.
- **End result:** No. The companies' own reports, without a measurement by others.
- **Holds for:** Teams that already have many services and trouble with them. Nothing is said about new applications.
- **Cause or link:** Neither. It collects stated reasons.
- **Version:** The published article of 2024-04-11. Not withdrawn.
- **Where:** 295 papers and 198 results: sections 2.2.1 and 2.2.2. Four cases and ten texts on Amazon: section 3. Reasons and 90%: section 3.1 and Table 3. No case with modules: section 4.1. No drawbacks: section 4.3.
