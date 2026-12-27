---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 3
disagreement: "None found"
---
# Monitoring

How to see whether software in the cloud works, and why it fails.

## Short answer

Record measures, logs and traces with [OpenTelemetry](../../glossary.md#opentelemetry) in your code, and send them to the cloud's own service: CloudWatch on AWS or Azure Monitor on Azure. That is the least to set up, and you can change the destination later without changing the code. Add a special product only when you miss something.

Confidence is low, because the comparison rests on the suppliers' own guides, and prices were not compared.

## What is known

- CloudWatch is the main service on AWS, with X-Ray and Application Signals to follow requests. AWS also runs Prometheus and Grafana for you. ([AWS monitoring](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-monitoring-on-aws-how-to-choose-monit-10c76d.md))
- Both clouds accept OpenTelemetry. AWS has its own build of it. ([AWS monitoring](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-monitoring-on-aws-how-to-choose-monit-10c76d.md), [Azure Monitor](../../sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md))
- Azure Monitor has views for agents, with tokens, delay, errors and quality. ([Azure Monitor](../../sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md))
- In a supplier's survey, only 12% were very confident that they would quickly notice an agent getting worse. ([LangChain survey](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md))

## Approaches compared

| Job | AWS | Azure | Open source |
|---|---|---|---|
| Measures, logs and alarms | CloudWatch | Azure Monitor | Prometheus, Grafana |
| Following one request | X-Ray, Application Signals | Application Insights | Jaeger, Zipkin |
| Who changed what | CloudTrail | Activity log, not studied yet | None checked |
| Agents | AgentCore, see [agent hosting](models-and-agent-hosting.md) | Application Insights | [Projects for agents](../../topics/operations-and-cost/overview.md) |

Google Cloud and Alibaba Cloud were not checked.

## Best choice for each type of job

Starting point: **OpenTelemetry in the code, and the cloud's own service behind it**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Several clouds at once | Prometheus and Grafana, run for you by one of them |
| Running cost | Keep fewer logs for less time, because their volume drives the bill. This is our own advice |
| Agents in real use | Record each step and check samples for quality. See [operations and cost](../../topics/operations-and-cost/overview.md) |

## Practical examples

Nothing yet.

## Open questions

- What does each service cost for a small system?
- Which alarms should every new service start with?

## Where to look next

- [AWS monitoring guide](https://docs.aws.amazon.com/decision-guides/latest/monitoring-on-aws-how-to-choose/monitoring-on-aws-how-to-choose.html) lists services by use.
- [OpenTelemetry documentation](https://opentelemetry.io/docs/) explains the common format.
- [Google's books on reliability](https://sre.google/books/) are free, and explain alarms and goals for service.

## Sources

- [Choosing an AWS monitoring and observability service](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-monitoring-on-aws-how-to-choose-monit-10c76d.md), grade C
- [Azure Monitor overview](../../sources/articles/learn.microsoft.com-en-us-azure-azure-monitor-fundamentals-overview-34d650.md), grade C
- [2027 State of Agent Engineering](../../sources/articles/langchain.com-state-of-agent-engineering-7c5d29.md), grade C
