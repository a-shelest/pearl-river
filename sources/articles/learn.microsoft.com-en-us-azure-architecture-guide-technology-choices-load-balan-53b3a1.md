---
id: web:learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/load-balancing-overview
url: https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/load-balancing-overview
published: "2025-11-12"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Load balancing options on Azure

## What the source says

Microsoft splits its services in two ways: across the world or in one region, and for web traffic or any traffic. Front Door is for web traffic across the world, Application Gateway for web traffic in one region, and Load Balancer for other traffic. Container Apps and AKS bring their own.

## What we conclude

A small service on Container Apps needs none of these at first.

## Limits

Written by the seller.
