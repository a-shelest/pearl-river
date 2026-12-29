---
id: web:learn.microsoft.com/en-us/azure/service-bus-messaging/compare-messaging-services
url: https://learn.microsoft.com/en-us/azure/service-bus-messaging/compare-messaging-services
published: "2026-06-12"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Choose between Azure Event Grid, Event Hubs, and Service Bus

## What the source says

- Microsoft compares three services. Service Bus is for messages that matter, such as orders and payments. It alone has transactions and finds duplicates, and it keeps the order within a session.
- Event Grid tells others that something changed. It does not promise any order.
- Event Hubs takes in large streams, keeps the order within a part of the stream, can replay it, and can be read by Kafka clients. It has no place for messages that failed.
- All three deliver at least once, so the same message can arrive twice.

## What we conclude

Our own reading: Service Bus does the work that SQS and SNS share on AWS. The page itself does not compare with AWS. Write the receiver so that a message that arrives twice does no harm.

## Limits

Written by the seller, without prices or measured speed.

## Claim check

- **Measured:** does not apply. The page describes features.
- **Compared with:** the three services of Microsoft with each other.
- **Size of the effect:** does not apply.
- **Typical or best:** does not apply.
- **Sample and chance:** does not apply.
- **Costs:** not stated.
- **End result:** does not apply.
- **Holds for:** Azure, on the date of the page. Some features need a higher edition, which the page does not say for each one.
- **Cause or link:** does not apply.
- **Version:** page of 12 June 2026, opened again on 30 December 2026.
- **Where:** table under the heading "Choose a candidate service", "Scalability and throughput" and "Messaging features".
