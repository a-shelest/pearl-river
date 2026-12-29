---
id: web:docs.aws.amazon.com/decision-guides/latest/fargate-or-lambda/fargate-or-lambda.html
url: https://docs.aws.amazon.com/decision-guides/latest/fargate-or-lambda/fargate-or-lambda.html
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# AWS Fargate or AWS Lambda?

## What the source says

AWS compares functions with containers.

- Lambda suits events, uneven load and work that mostly waits. Fargate suits long tasks and steady services.
- A function has up to 10 GiB of memory, and a container up to 244 GiB. A function keeps nothing between calls. A container does while it runs.
- Durable functions can run a workflow for up to a year by saving their progress. Waiting costs nothing for computing.
- A start from rest takes a function from under a tenth of a second to more than one. For a container it depends on the size of the image.
- For a steady load there are now also functions on machines you choose (Lambda Managed Instances).

## What we conclude

The shape of the work decides, not the size of the team. The guide says a function may run for 15 minutes, while the page with the limits now says 30.

## Limits

Written by the seller. It leaves out the comparison of cost at a steady load. At least one of its limits is out of date.

## Claim check

- **Measured:** does not apply. A guide to products.
- **Compared with:** the two services with each other. Not with other clouds or with a rented machine.
- **Size of the effect:** does not apply.
- **Typical or best:** limits are the highest possible values.
- **Sample and chance:** does not apply.
- **Costs:** how each is charged, without a price.
- **End result:** does not apply.
- **Holds for:** AWS.
- **Cause or link:** does not apply. The advice is the seller's experience.
- **Version:** page as read on 30 December 2026.
- **Where:** fit, memory and time: table "side-by-side comparison". Waiting: "Runtime/use cases". Start from rest: "Cold start and cold-start mitigation".
