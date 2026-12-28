---
id: web:docs.cloud.google.com/architecture/select-managed-container-runtime-environment
url: https://docs.cloud.google.com/architecture/select-managed-container-runtime-environment
published: "2026-12-28"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Select a managed container runtime environment

## What the source says

- Google advises to look at Cloud Run first and to use Kubernetes only when you want or need it, because Kubernetes adds complexity.
- When a workload does not fit Cloud Run, it advises GKE Autopilot, where Google looks after the machines. Examples are work that runs for a long time or keeps its own state.
- Both use the same kind of container image. Google calls moving between them simple when nothing technical stands in the way.

## What we conclude

- All three large clouds read so far give the same advice in their own guides: start without Kubernetes.

## Limits

- Google writes about its own services. The guide holds no measured working time or cost. The first half was read.
