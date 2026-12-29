---
status: Partial
confidence: low
applies_to: "New services on AWS, Azure, Google Cloud or Alibaba Cloud. Based on the suppliers' own guides"
tested: no
reviewed: "2026-12-28"
next_review: "2027-03-28"
independent_sources: 7
disagreement: "Two AWS pages give different limits for how long a function may run. See What is known"
---
# Running code

Where to run a web application, an API, a scheduled job or a function.

## Short answer

For a web application or API, run one container on a managed service: ECS on Fargate, Container Apps or Cloud Run. The page on [containers](containers-and-kubernetes.md) compares them. For small pieces of work that start on an event, use functions: Lambda, Azure Functions with the Flex Consumption plan, or Cloud Run. Rent a whole machine only when the software demands it.

Confidence is low, because the comparison rests on the suppliers' own guides. Prices for a small system are on [their own page](prices.md).

## What is known

- Functions suit events, uneven load and work that mostly waits. Containers suit steady services and long tasks. ([Fargate or Lambda](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-fargate-or-lambda-fargate-or-lambda.h-646ed9.md))
- By our sums from list prices, a small container on Fargate is cheaper than a Lambda function of about the same size once the function is busy for more than about 41% of the time. With the free monthly allowance of Lambda, which one small function can use up alone, it is about 56%. Added on 2026-12-30. ([Lambda prices](../../sources/articles/aws.amazon.com-lambda-pricing-975893.md))
- A Lambda function can now run for 30 minutes. Older advice says 15, and one AWS guide still does. ([Lambda limits](../../sources/articles/docs.aws.amazon.com-lambda-latest-dg-gettingstarted-limits.html-c939a6.md), [Fargate or Lambda](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-fargate-or-lambda-fargate-or-lambda.h-646ed9.md))
- Lambda can also run a workflow for up to a year by saving its progress between steps. ([Fargate or Lambda](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-fargate-or-lambda-fargate-or-lambda.h-646ed9.md))
- New Azure Functions belong on the Flex Consumption plan. The old Consumption plan is a legacy, and on Linux it ends on 30 September 2028. Flex Consumption runs on Linux only and has no deployment slots. On every plan an answer to a web request must come within 230 seconds, so let longer agent work run in the background. ([Azure Functions](../../sources/articles/learn.microsoft.com-en-us-azure-azure-functions-functions-scale-e7a3dd.md))
- On Azure, App Service hosts websites, Functions run on events, and Container Apps run containers. ([Azure compute](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-compute-de-47cbeb.md))
- Cloud Run covers services, jobs and workers in one product. Services can drop to zero, and workers can not: at least one must run. A fourth kind for long-running agents is a preview without full support. ([Cloud Run](../../sources/articles/docs.cloud.google.com-run-docs-overview-what-is-cloud-run-5ad0cf.md))
- Function Compute is Alibaba Cloud's service for functions, and also offers GPUs. ([Function Compute](../../sources/articles/alibabacloud.com-help-en-functioncompute-fc-product-overview-what-is-function-co-785975.md))

## Approaches compared

| Job | AWS | Azure | Google Cloud | Alibaba Cloud |
|---|---|---|---|---|
| Web application or API | ECS on Fargate | Container Apps, App Service | Cloud Run | Function Compute |
| Small work on an event | Lambda | Functions, Flex Consumption | Cloud Run | Function Compute |
| Long task that ends | Fargate task | Container Apps job | Cloud Run job | Not checked yet |
| Untrusted code, such as code by an agent | Lambda MicroVMs, not studied yet | Not checked yet | Not checked yet | Not checked yet |

For running agents themselves, see [models and agent hosting](models-and-agent-hosting.md).

## Best choice for each type of job

Starting point: **one container on a managed service**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Running cost with little traffic | Functions, or a container service that drops to zero: Container Apps or Cloud Run. See [prices](prices.md) |
| Steady heavy load | Compare reserved machines, because paying by use costs more when use never stops |
| Freedom to move | A container, because the image runs anywhere |
| Something is needed today | App Service or Cloud Run |

## Practical examples

Nothing yet.

## Open questions

- Which of the services for untrusted code suits code written by agents?

## Where to look next

- [Fargate or Lambda](https://docs.aws.amazon.com/decision-guides/latest/fargate-or-lambda/fargate-or-lambda.html) is a clear comparison, apart from the old limit.
- [Azure compute guide](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/compute-decision-tree) has a chart to choose from.
- [Lambda prices](https://aws.amazon.com/lambda/pricing/) include worked examples.

## Sources

- [AWS Fargate or AWS Lambda?](../../sources/articles/docs.aws.amazon.com-decision-guides-latest-fargate-or-lambda-fargate-or-lambda.h-646ed9.md), grade C
- [AWS Lambda quotas](../../sources/articles/docs.aws.amazon.com-lambda-latest-dg-gettingstarted-limits.html-c939a6.md), grade C
- [Azure Functions hosting options](../../sources/articles/learn.microsoft.com-en-us-azure-azure-functions-functions-scale-e7a3dd.md), grade C
- [Choose an Azure compute service](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-compute-de-47cbeb.md), grade C
- [What is Cloud Run](../../sources/articles/docs.cloud.google.com-run-docs-overview-what-is-cloud-run-5ad0cf.md), grade C
- [What is Function Compute](../../sources/articles/alibabacloud.com-help-en-functioncompute-fc-product-overview-what-is-function-co-785975.md), grade C
- [AWS Lambda Pricing](../../sources/articles/aws.amazon.com-lambda-pricing-975893.md), grade C
