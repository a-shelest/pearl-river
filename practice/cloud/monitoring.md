---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 5
disagreement: "None found"
---
# Monitoring

How to see whether software in the cloud works, and why it fails.

## Short answer

Record measures, logs and traces with [OpenTelemetry](../../glossary.md#opentelemetry) in your code, and send them to the cloud's own service: CloudWatch on AWS or Azure Monitor on Azure. That is the least to set up, and you can change the destination later without changing the code. Add a special product only when you miss something.

Confidence is low, because the comparison rests on the suppliers' own guides. A small system pays between nothing and about 35 dollars a month, and logs make up most of it.

## What is known

- CloudWatch is the main service on AWS, with X-Ray and Application Signals to follow requests. AWS also runs Prometheus and Grafana for you. ([AWS monitoring](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-monitoring-on-aws-how-to-choose-monit-10c76d.md))
- Both clouds accept OpenTelemetry. AWS has its own build of it. ([AWS monitoring](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-monitoring-on-aws-how-to-choose-monit-10c76d.md), [Azure Monitor](../../sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md))
- Logs cost 0.50 dollars for each gigabyte on AWS and Google Cloud after a free part. AWS also has a class for 0.25 that can be searched less freely. Full logs on Azure cost 2.30 and basic ones 0.50. ([CloudWatch prices](../../sources/articles/aws.amazon.com-cloudwatch-pricing-6be871.md))
- Azure Monitor has views for agents, with tokens, delay, errors and quality. ([Azure Monitor](../../sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md))
- An agent at WhatsApp looks into each alarm as it fires. Among alarms whose cause was clear, it named the exact cause for 41%, pointed in the right direction for another 24% and misled for 4%. ([WhatsApp's operations agent](../../sources/papers/2612.21445.md))
- Records can count tokens almost three times, when several layers report the same call. Compare them with the bill. ([auditing test platforms](../../sources/papers/2612.29465.md))
- In a supplier's survey, only 12% were very confident that they would quickly notice an agent getting worse. ([LangChain survey](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))

## Approaches compared

| Job | AWS | Azure | Open source |
|---|---|---|---|
| Measures, logs and alarms | CloudWatch | Azure Monitor | Prometheus, Grafana |
| Following one request | X-Ray, Application Signals | Application Insights | Jaeger, Zipkin |
| Who changed what | CloudTrail | Activity log, not studied yet | None checked |
| Agents | AgentCore, see [agent hosting](models-and-agent-hosting.md) | Application Insights | [Projects for agents](../../topics/operations-and-cost/overview.md) |

Google Cloud has Cloud Logging, Cloud Monitoring and Cloud Trace. Only their prices were checked. Alibaba Cloud was not checked.

What a small system pays in a month in US East, by our own sums from list prices, for 20 gigabytes of logs, 30 own measures and 10 alarms:

| Cloud | Logs | Measures and alarms | Together |
|---|---|---|---|
| Google Cloud | Free up to 50 gigabytes | Free. Alarms will cost about 3.50 dollars from September 2027 at the earliest | 0 dollars ([prices](../../sources/articles/cloud.google.com-products-observability-pricing-290200.md)) |
| AWS | 7.50 dollars | 6 dollars | 13.50 dollars ([prices](../../sources/articles/aws.amazon.com-cloudwatch-pricing-6be871.md)) |
| Azure, full logs | 34.50 dollars | Under 1 dollar | About 35 dollars ([prices](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md)) |
| Azure, basic logs | 10 dollars | Under 1 dollar | About 10 dollars ([prices](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md)) |

Basic logs on Azure can be searched less freely. Storage beyond the first month is not in these sums.

## Best choice for each type of job

Starting point: **OpenTelemetry in the code, and the cloud's own service behind it**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Several clouds at once | Prometheus and Grafana, run for you by one of them |
| Running cost | Keep fewer logs for less time, because their volume drives the bill, as the sums above show. On Azure use basic logs, and on AWS the class "Infrequent Access", for what you seldom read |
| Agents in real use | Record each step and check samples for quality. See [operations and cost](../../topics/operations-and-cost/overview.md) |

## Practical examples

Nothing yet.

## Open questions

- What does each service cost for a large system?
- Which alarms should every new service start with?

## Where to look next

- [AWS monitoring guide](https://docs.aws.amazon.com/decision-guides/latest/monitoring-on-aws-how-to-choose/monitoring-on-aws-how-to-choose.html) lists services by use.
- [OpenTelemetry documentation](https://opentelemetry.io/docs/) explains the common format.
- [Google's books on reliability](https://sre.google/books/) are free, and explain alarms and goals for service.

## Sources

- [Choosing an AWS monitoring and observability service](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-monitoring-on-aws-how-to-choose-monit-10c76d.md), grade C
- [Azure Monitor overview](../../sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md), grade C
- [2027 State of Agent Engineering](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md), grade C
- [Beyond Coding Agents: Deploying LLM Agents for Production Operations at WhatsApp](../../sources/papers/2612.21445.md), grade C
- [VeriOps: Evidence-First Evaluation of Cloud Operations Agents via Immutable Contracts and Fenced Distributed Control](../../sources/papers/2612.29465.md), grade C
- [Google Cloud Observability pricing](../../sources/articles/cloud.google.com-products-observability-pricing-290200.md), grade C
- [Azure Retail Prices REST API](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md), grade C
- [Amazon CloudWatch Pricing](../../sources/articles/aws.amazon.com-cloudwatch-pricing-6be871.md), grade C
