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
# Networking

How users reach a service, and how its parts reach each other.

## Short answer

Let the managed container service give you a public address with encryption, and keep databases off the public internet. Add a content network, such as CloudFront or Front Door, when users are far away or files are large. Add your own load balancer, private links or several gateways only for a need you can name.

Watch out for NAT gateways. One costs about $33 a month before any traffic, on AWS and on Azure, which can be more than the program itself.

Confidence is low, because the comparison rests on the suppliers' own guides and price lists.

## What is known

- Azure separates services for the world and for one region, and for web traffic and other traffic. Front Door is for the web across the world, Application Gateway for the web in one region. ([Azure load balancing](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-load-balan-53b3a1.md))
- Azure Container Apps and AKS bring their own load balancing. ([Azure load balancing](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-load-balan-53b3a1.md))
- A NAT gateway lets private machines reach the internet. AWS advises one in each zone, so a safe setup has several to pay for. ([NAT gateways](../../sources/articles/docs.aws.amazon.com-vpc-latest-userguide-nat-gateway-basics.html-a683df.md))
- One NAT gateway on AWS costs $0.045 an hour plus $0.045 for each GB, and one in each of three zones costs three times the hourly price. ([NAT gateway prices](../../sources/articles/aws.amazon.com-vpc-pricing-938800.md))
- Azure asks the same price for its NAT gateway. ([Azure's price service](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md))
- Azure Functions on the Flex Consumption plan can reach a private network, so functions no longer force a public database. ([Azure Functions](../../sources/articles/learn.microsoft.com-en-us-azure-azure-functions-functions-scale-e7a3dd.md))

## Approaches compared

| Job | AWS | Azure |
|---|---|---|
| Fast delivery to users everywhere | CloudFront | Front Door |
| Web traffic in one region | Elastic Load Balancing | Application Gateway |
| A gate in front of APIs | API Gateway | API Management |
| Protection from common attacks | AWS WAF, Shield | Web firewall in Front Door or Application Gateway |

The AWS column comes from the list in the [AWS networking guide](https://docs.aws.amazon.com/decision-guides/latest/networking-on-aws-how-to-choose/choosing-networking-and-content-delivery-service.html). Google Cloud and Alibaba Cloud were not checked.

## Best choice for each type of job

Starting point: **the address that the container service gives you, with a private database**. It is not in [best-fit.md](../../best-fit.md) yet, because mostly the suppliers support it.

| If this matters most | Change the starting point like this |
|---|---|
| Users on several continents | CloudFront or Front Door in front |
| Security rules that forbid public addresses | Private links and a web firewall |
| Running cost | Leave out NAT gateways where a program does not need to call the internet from a private network |

## Practical examples

Nothing yet.

## Open questions

- What do private links cost a small system each month?
- How do agents get safe access to private networks?

## Where to look next

- [AWS networking guide](https://docs.aws.amazon.com/decision-guides/latest/networking-on-aws-how-to-choose/choosing-networking-and-content-delivery-service.html) lists all services by purpose.
- [Azure load balancing options](https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/load-balancing-overview) has a chart to choose from.

## Sources

- [Load balancing options on Azure](../../sources/articles/learn.microsoft.com-en-us-azure-architecture-guide-technology-choices-load-balan-53b3a1.md), grade C
- [NAT gateway basics](../../sources/articles/docs.aws.amazon.com-vpc-latest-userguide-nat-gateway-basics.html-a683df.md), grade C
- [Azure Functions hosting options](../../sources/articles/learn.microsoft.com-en-us-azure-azure-functions-functions-scale-e7a3dd.md), grade C
- [Amazon VPC pricing](../../sources/articles/aws.amazon.com-vpc-pricing-938800.md), grade C
- [Azure Retail Prices REST API](../../sources/articles/learn.microsoft.com-en-us-rest-api-cost-management-retail-prices-azure-retail-pr-a4ad7b.md), grade C
