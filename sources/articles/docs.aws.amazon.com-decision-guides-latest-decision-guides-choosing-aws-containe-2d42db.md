---
id: web:docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-container-service.html
url: https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-container-service.html
published: "2026-11-11"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Choosing an AWS container service

## What the source says

AWS's own guide to its container services. It starts with one choice: ECS, which is AWS's own way to run containers, or EKS, which is Kubernetes run by AWS.

- ECS is for less operating work. EKS is for teams that need the Kubernetes interface and tools, want to move between clouds, or already have the skills.
- ECS Express Mode is the simplest path for a web application or API. You give it a container image, and it sets up the service, the load balancer, HTTPS and scaling.
- App Runner is closed to new customers. AWS sends them to ECS Express Mode.
- Fargate runs containers without servers to manage, up to 32 vCPU and 244 GiB for a Linux task, and without GPUs on ECS. For GPUs it names ECS Managed Instances or EKS Auto Mode.
- Fargate charges for the processor and memory you request. EKS adds a fee for each cluster. EKS Auto Mode and ECS Managed Instances add a management fee.
- Kubernetes has about three minor releases a year and drops old versions, so its teams handle frequent upgrades.

## What we conclude

On AWS, start with ECS on Fargate, through Express Mode for a plain web application, unless you can name the reason you need Kubernetes. Do not start anything new on App Runner, although older guides still recommend it.

## Limits

- A supplier comparing its own products. Reliable for what each does, grade C for how well.
- It gives no measured cost or working time, and no comparison with other clouds.
- "Published" is the date the page says it was last updated.
