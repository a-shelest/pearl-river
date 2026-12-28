---
id: web:docs.github.com/en/actions/concepts/security/openid-connect
url: https://docs.github.com/en/actions/concepts/security/openid-connect
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# OpenID Connect in GitHub Actions

## What the source says

A GitHub workflow can ask for a token that is made for one job, and swap it for short access to AWS, Azure or Google Cloud. The cloud decides which repository and branch may do so.

## What we conclude

This replaces cloud keys stored in GitHub. The rule about which repository and branch is allowed is the part to get right.

## Limits

Written by the seller.
