---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 6
disagreement: "None found"
---
# Messaging and events

How parts of a system hand work to each other without waiting.

## Short answer

When work must not be lost, use a queue: SQS on AWS, Service Bus on Azure, Pub/Sub on Google Cloud. Use an event service to tell others that something happened, and a stream only for very large flows that several readers read again. Write every receiver so that getting the same message twice does no harm.

A new system often needs none of this. Begin with a direct call, or a table of tasks in the database, and add a queue when waiting becomes a problem. That last advice is our own.

Cost does not decide this for a small system: the first million messages a month cost nothing or a few cents.

Confidence is low, because the comparison rests on the suppliers' own guides and price lists.

## What is known

- SQS keeps a message for up to 14 days until someone takes it. It may arrive more than once. ([AWS messaging](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-sns-or-sqs-or-eventbridge-sns-or-sqs-21f1e5.md))
- SNS sends one message to many receivers. EventBridge sends events by rules, and does not promise order. ([AWS messaging](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-sns-or-sqs-or-eventbridge-sns-or-sqs-21f1e5.md))
- Azure separates Service Bus for messages that matter, Event Grid for news of a change, and Event Hubs for large streams. ([Azure messaging](../../sources/articles/learn.microsoft.com-en-us-azure-service-bus-messaging-compare-messaging-services-392e27.md))
- Google covers these jobs with one service, Pub/Sub, and also runs Kafka for you. ([Google Pub/Sub](../../sources/articles/docs.cloud.google.com-pubsub-docs-overview-91ee3b.md))
- The first million requests to SQS each month are free. ([SQS prices](../../sources/articles/aws.amazon.com-sqs-pricing-bff041.md))
- The first 10 GiB through Pub/Sub each month are free, and then 1 TiB costs $40. ([Pub/Sub prices](../../sources/articles/cloud.google.com-pubsub-pricing-a023cb.md))
- A million operations in the basic plan of Service Bus cost 5 cents. ([Azure's price service](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md))

## Approaches compared

| Job | AWS | Azure | Google Cloud |
|---|---|---|---|
| Work that must be done | SQS | Service Bus | Pub/Sub |
| One message to many receivers | SNS | Service Bus topics, Event Grid | Pub/Sub |
| Tell others that something changed | EventBridge | Event Grid | Pub/Sub |
| Large streams | Not checked yet | Event Hubs, which Kafka clients can use | Pub/Sub, or managed Kafka |

Alibaba Cloud was not checked. For steps that must continue after a failure, see [workflows](../../topics/workflows-and-orchestration/overview.md).

## Best choice for each type of job

Starting point: **no messaging at first, then a queue**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Strict order | A FIFO queue in SQS, or sessions in Service Bus |
| Long processes with many steps | A workflow service that saves its progress, and not a chain of queues |
| Freedom to move | Kafka, if someone can look after it |

## Practical examples

Nothing yet.

## Open questions

- At what size does a table of tasks in the database stop being enough?
- What does Alibaba Cloud offer?
- How do teams connect agents to queues in practice?

## Where to look next

- [Comparison by AWS](https://docs.aws.amazon.com/decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.html) puts the three services side by side.
- [Asynchronous messaging on Azure](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/messaging) explains commands and events well for any cloud.

## Sources

- [Amazon SQS, Amazon SNS, or Amazon EventBridge?](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-sns-or-sqs-or-eventbridge-sns-or-sqs-21f1e5.md), grade C
- [Choose between Azure Event Grid, Event Hubs, and Service Bus](../../sources/articles/learn.microsoft.com-en-us-azure-service-bus-messaging-compare-messaging-services-392e27.md), grade C
- [What is Pub/Sub?](../../sources/articles/docs.cloud.google.com-pubsub-docs-overview-91ee3b.md), grade C
- [Amazon SQS pricing](../../sources/articles/aws.amazon.com-sqs-pricing-bff041.md), grade C
- [Google Pub/Sub pricing](../../sources/articles/cloud.google.com-pubsub-pricing-a023cb.md), grade C
- [Azure Retail Prices REST API](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md), grade C
