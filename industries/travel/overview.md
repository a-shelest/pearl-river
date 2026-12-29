---
status: Partial
confidence: low
applies_to: "Planning and booking trips, and service for travellers, up to the end of 2026"
disagreement: "None found"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 7
---
# Travel

Where agents help travellers and travel companies, and what has been measured.

## Short answer

Start with service after the booking: cancellations, changes and complaints. That is where large companies report savings. For planning a trip, let fixed rules choose where the wish is clear, such as price and dates. Let agents choose where it is vague, such as what to see, and let a program check dates, places and money. The best agent alone still made a plan with mistakes in more than half of the test trips.

## What is known

- The owner of Booking.com says that agents for complaints and cancellations lowered contacts with its service. ([agents at Booking](../../sources/articles/pymnts.com-earnings-2026-booking-holdings-ai-assistants-slash-costs-and-boost-bo-6ede91.md))
- The best of 15 agents planned 46.2% of possible trips without a mistake. The middle one managed 6.6%. The best one also recognised 97% of the impossible trips. ([trips that can really be booked](../../sources/papers/2607.26977.md))
- When this was first tested in early 2024, GPT-4 met all conditions of a trip in 0.6% of cases. ([TravelPlanner](../../sources/papers/2402.01622.md))
- Agents that choose, with a solver that schedules and code that checks, passed 74.40% of one public test and 59.44% of a selection from another. With requests that people wrote it was 37%, no more than an older system built around a solver. Fixed rules in place of the choosing agents did better on the first test (87 against 73%) and worse on the second (22 against 38%). ([experts and a solver for trips](../../sources/papers/2612.39379.md))
- Telling an assistant which tone to use raised sales of a subscription from 5.5 to about 15% on one website. A cheerful and a neutral tone sold about equally. ([tone of a travel assistant](../../sources/papers/2509.14259.md))
- On one tourist website, people sent by AI assistants clicked on "book" about twice as often as people from search. Bookings were not counted. ([visitors sent by assistants](../../sources/papers/doi.org-10.3390-tourhosp7040107-61e24d.md))
- Expedia gives every agent the same path: one small test set for each way to fail, then scores on real use. ([Expedia tests its agents](../../sources/articles/langchain.com-blog-evaluation-of-agentic-products-powered-by-langsmith-at-expedi-5a874d.md))

## Approaches compared

| Way to plan a trip | Strong | Weak |
|---|---|---|
| One agent does everything | Quick, pleasant to talk to | Closed hotels, impossible times, too much money |
| Rules or agents choose, a solver schedules, code checks | Nearly every plan it gives is right | Gives no plan for about a quarter of trips. More to build, needs current offers |
| Normal search and filters | Correct | The traveller does the work |

## Best choice for each type of job

This default is also in [best-fit.md](../../best-fit.md).

| Job | Default | Choose something else when |
|---|---|---|
| Changes and cancellations | One agent with the few tools it needs, limits on money in code, and a person for the rest | The rules are simple: a form |
| Planning a trip | Ask for wishes first. Rules choose from live offers by price and dates, agents choose what to see, and code checks dates, places and price | Only a flight is needed: normal search |

Changed on 2026-12-29: agents chose everything here before. In one of two tests fixed rules did it better.

Confidence is low. The first rests on what companies say, and the second on tests.

## Practical examples

- Booking and its brands describe daily use to investors. ([agents at Booking](../../sources/articles/pymnts.com-earnings-2026-booking-holdings-ai-assistants-slash-costs-and-boost-bo-6ede91.md)) How to test such agents is shown by Expedia. ([Expedia tests its agents](../../sources/articles/langchain.com-blog-evaluation-of-agentic-products-powered-by-langsmith-at-expedi-5a874d.md))

## Open questions

- How many bookings by agents have to be repaired later?
- Who pays when an agent books the wrong day?

## Where to look next

- [Customer service](../customer-service/overview.md) has stronger evidence on answers and handing over to people.
- [Buying agents](../retail/overview.md) in retail meet the same tricks and limits.

## Sources

- [Booking Holdings AI Assistants Slash Costs and Boost Bookings](../../sources/articles/pymnts.com-earnings-2026-booking-holdings-ai-assistants-slash-costs-and-boost-bo-6ede91.md), grade C
- [TREK: A Travel Reasoning and Evaluation Kit for LLM Agents in Complex Trip Planning](../../sources/papers/2607.26977.md), grade B
- [Coordinating Domain-Specialized LLM Agents for Multi-City Travel Planning](../../sources/papers/2612.39379.md), grade B
- [Persuasive or Neutral? A Field Experiment on Generative AI in Online Travel Planning](../../sources/papers/2509.14259.md), grade B
- [Engagement Depth and Booking Intent in AI-Mediated Tourism Discovery: Evidence from a Regional Destination Portal](../../sources/papers/doi.org-10.3390-tourhosp7040107-61e24d.md), grade A
- [Evaluation of Agentic Products Powered by LangSmith at Expedia Group](../../sources/articles/langchain.com-blog-evaluation-of-agentic-products-powered-by-langsmith-at-expedi-5a874d.md), grade C
- [TravelPlanner: A Benchmark for Real-World Planning with Language Agents](../../sources/papers/2402.01622.md), grade A
