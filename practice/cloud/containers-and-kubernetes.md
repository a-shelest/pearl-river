---
status: Partial
confidence: low
applies_to: New services in containers on AWS or Azure. Alibaba Cloud, Google Cloud and running your own cluster are not covered yet
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 8
disagreement: none found
---
# Containers and Kubernetes

Which cloud service to use to run containers, and when Kubernetes is worth it.

## Short answer

Start without [Kubernetes](../../glossary.md#kubernetes). On AWS use ECS on Fargate, on Azure use Container Apps, and on Google Cloud use Cloud Run. Move to managed Kubernetes when you can name what you need from it, such as its own interface and tools, or the same setup in more than one cloud.

Confidence is low. AWS, Microsoft and Google all give this advice about their own services, although Kubernetes is also theirs to sell. No independent comparison of working time was found. [Prices](prices.md) has our own sums for a small application.

## What is known

- AWS presents ECS as less work to operate and EKS, its managed Kubernetes, as the choice for Kubernetes tools, skills and moving between clouds. ([AWS guide](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md))
- AWS App Runner is closed to new customers. ECS Express Mode takes its place, so older advice to start with App Runner is out of date. ([AWS guide](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md))
- Azure Container Apps is built on Kubernetes but does not give access to the Kubernetes interface. AKS does. ([Azure guide](../../sources/articles/learn.microsoft.com-en-us-azure-container-apps-compare-options-95aea3.md))
- Both clouds now sell a version of Kubernetes that looks after the machines for you: EKS Auto Mode and AKS Automatic. ([AWS guide](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md), [Azure guide](../../sources/articles/learn.microsoft.com-en-us-azure-container-apps-compare-options-95aea3.md))
- Kubernetes brings regular upgrades, with about three minor releases a year. ([AWS guide](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md))
- Putting off upgrades costs money at AWS. The fee for a cluster is 0.10 dollars an hour for 14 months after a version comes out, then 0.60. ([EKS prices](../../sources/articles/aws.amazon.com-eks-pricing-6e3ed1.md))
- Google also advises to look at Cloud Run first, and to use Kubernetes only when you want or need it. ([Google container guide](../../sources/articles/docs.cloud.google.com-architecture-select-managed-container-runtime-environment-3821a5.md))
- One small cluster has no fixed fee at Google, because a monthly credit covers it. AWS charges about 73 dollars a month for it. ([GKE prices](../../sources/articles/cloud.google.com-kubernetes-engine-pricing-54cbdf.md), [EKS prices](../../sources/articles/aws.amazon.com-eks-pricing-6e3ed1.md))
- Alibaba Cloud's nearest match is ACK Serverless, which runs Kubernetes work without machines to look after. ([Alibaba Kubernetes guide](../../sources/articles/alibabacloud.com-help-en-ack-product-overview-product-introduction-7a4840.md))
- Kubernetes is common: 82% of organizations that use containers ran it in production in 2025. A third named complexity as a challenge with containers. The survey comes from the foundation that looks after Kubernetes. ([CNCF survey](../../sources/articles/cncf.io-reports-the-cncf-annual-cloud-native-survey-9a047b.md))
- When agents edit Kubernetes settings as patches, about 1 of 7 changes lands in the wrong place without an error. Let the model name the field and value, and let a program edit the file. ([don't let the model write the file](../../sources/papers/2609.00227.md))

## Approaches compared

| Option | Good for | Avoid when | How you pay | Leaving it |
|---|---|---|---|---|
| ECS on Fargate, or ECS Express Mode (AWS) | Web applications, APIs and background work with little to operate | A task needs a GPU, or more than 32 vCPU or 244 GiB | For the processor and memory you request, plus the load balancer | The container image moves. The service settings are AWS's own |
| EKS (AWS) | Teams that need Kubernetes, and GPU work with Auto Mode | Nobody has time for upgrades | A fee for each cluster, plus the machines. Auto Mode adds a fee | Easier, because the Kubernetes interface is the same elsewhere. Links to AWS services are not |
| Container Apps (Azure) | Small services, jobs and work from queues, with scaling to zero | You need the Kubernetes interface | For use by the second and for requests, with a free monthly amount, or for reserved machines ([billing](https://learn.microsoft.com/en-us/azure/container-apps/billing)) | The container image moves. The service settings are Azure's own |
| AKS (Azure) | Any Kubernetes work | Nobody has time to run the cluster. AKS Automatic lowers that work | No fee for the free tier, 0.10 dollars an hour for each cluster with a guarantee, 0.16 for AKS Automatic, plus the machines ([price service](https://prices.azure.com/api/retail/prices)) | Easier, as with EKS |
| Cloud Run (Google) | Web applications, and jobs that end by themselves | The work keeps its own state or needs its own network rules | For use, with a free monthly amount | The container image moves, also to GKE |
| GKE Autopilot (Google) | Kubernetes work without looking after machines | You do not need Kubernetes | 0.10 dollars an hour for each cluster, free for the first one, plus what the application asks for | Easier, as with EKS |
| ACK Serverless (Alibaba) | Kubernetes work without looking after machines | You do not need Kubernetes | For the processor and memory asked for. Amounts not checked | Easier, as with EKS |

The facts come from the [AWS guide](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md) and the [Azure guide](../../sources/articles/learn.microsoft.com-en-us-azure-container-apps-compare-options-95aea3.md). The last column is our own reading and was not tested. Prices change, so see [AWS Fargate pricing](https://aws.amazon.com/fargate/pricing/) and [Azure Container Apps pricing](https://azure.microsoft.com/en-us/pricing/details/container-apps/).

## Best choice for each type of job

**Running a new web application, API or background service.** Starting point: the managed service without Kubernetes, which is ECS on Fargate on AWS, Container Apps on Azure or Cloud Run on Google Cloud. It is not in [best-fit.md](../../best-fit.md) yet, because only the suppliers support it so far.

| If this matters most | Change the starting point like this |
|---|---|
| Delivery speed | ECS Express Mode on AWS. App Service on Azure if it is a plain website |
| Running cost | Compare a steady load with reserved machines. Use scaling to zero for work that is often idle |
| Freedom to move | Managed Kubernetes, because the same interface exists on other clouds |
| Work on GPUs | EKS Auto Mode or ECS Managed Instances on AWS. Azure was not checked |

## Practical examples

Nothing yet.

## Open questions

- How much time does managed Kubernetes cost a small team compared with ECS or Container Apps? The one search made found only blog posts and suppliers.
- How well do agents write and repair settings for each option?
- What do open source options without a cloud supplier offer for the same job?
- Which real team moved in either direction, and what did it measure?

## Where to look next

These were not read, apart from search results.

- [SWE-InfraBench](https://arxiv.org/abs/2606.05249) tests how well models write cloud setup code with the AWS CDK.
- [Verifier-First Evaluation of Agentic LLMs for Infrastructure-as-Code Generation](https://arxiv.org/abs/2607.20478) is about checking setup code written by agents.

## Sources

- [Choosing an AWS container service](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-decision-guides-choosing-aws-containe-2d42db.md), grade C
- [Comparing Container Apps with other Azure container options](../../sources/articles/learn.microsoft.com-en-us-azure-container-apps-compare-options-95aea3.md), grade C
- [The CNCF Annual Cloud Native Survey 2025](../../sources/articles/cncf.io-reports-the-cncf-annual-cloud-native-survey-9a047b.md), grade C
- [Don't Let the Model Write the YAML: Deterministic, Minimal-Diff GitOps Remediation from LLM-Proposed Field Changes](../../sources/papers/2609.00227.md), grade B
- [Amazon EKS pricing](../../sources/articles/aws.amazon.com-eks-pricing-6e3ed1.md), grade C
- [Select a managed container runtime environment](../../sources/articles/docs.cloud.google.com-architecture-select-managed-container-runtime-environment-3821a5.md), grade C
- [Google Kubernetes Engine pricing](../../sources/articles/cloud.google.com-kubernetes-engine-pricing-54cbdf.md), grade C
- [Container Service for Kubernetes product introduction](../../sources/articles/alibabacloud.com-help-en-ack-product-overview-product-introduction-7a4840.md), grade C
