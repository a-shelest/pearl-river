---
id: web:docs.aws.amazon.com/decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.html
url: https://docs.aws.amazon.com/decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.html
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Amazon SQS, Amazon SNS, or Amazon EventBridge?

## What the source says

AWS compares three services. SQS is a queue: messages wait for up to 14 days until someone takes them, and may arrive twice. SNS pushes one message to many receivers. EventBridge sends events to targets by rules and does not promise order.

## What we conclude

Start with a queue when work must not be lost. Receivers must cope with the same message arriving twice.

## Limits

Written by the seller, in November 2025. Streams such as Kinesis and Kafka are not compared.
