---
id: web:docs.aws.amazon.com/decision-guides/latest/monitoring-on-aws-how-to-choose/monitoring-on-aws-how-to-choose.html
url: https://docs.aws.amazon.com/decision-guides/latest/monitoring-on-aws-how-to-choose/monitoring-on-aws-how-to-choose.html
published: "2026-11-20"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Choosing an AWS monitoring and observability service

## What the source says

AWS's guide to monitoring, sorted by use.

- CloudWatch holds measures, logs and alarms. It is also the only service that the guide names for watching systems outside AWS.
- Application Signals finds the parts of an application by itself and draws how they connect. X-Ray follows single requests.
- AWS also runs Prometheus, Grafana and OpenSearch for you, and has its own build of OpenTelemetry.
- CloudTrail records who did what, and AWS Config how settings changed.

## What we conclude

CloudWatch is the default. OpenTelemetry keeps the application's own code free of AWS. The second sentence is our reading: the guide says only that AWS supports it, also with Jaeger and Zipkin.

## Limits

Written by the seller, without prices, sizes or comparisons with other suppliers. It names several services for most uses and does not say which one to take first.

## Claim check

- **Measured:** Nothing. It describes products.
- **Compared with:** Only services of AWS with each other, in words.
- **Size of the effect:** Does not apply, because no gain is claimed.
- **Typical or best:** Does not apply.
- **Sample and chance:** Does not apply.
- **Costs:** Not stated. It says only to check them.
- **End result:** Does not apply.
- **Holds for:** Applications on AWS.
- **Cause or link:** Does not apply.
- **Version:** The page as it was on 2026-12-30.
- **Where:** Services by use: section "Choose", in its table. OpenTelemetry, Prometheus and Application Signals: section "Understand". CloudTrail and Config: section "Other services".
