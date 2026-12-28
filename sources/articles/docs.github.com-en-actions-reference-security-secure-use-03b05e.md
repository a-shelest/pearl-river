---
id: web:docs.github.com/en/actions/reference/security/secure-use
url: https://docs.github.com/en/actions/reference/security/secure-use
published: "unknown"
read: "2026-12-28"
depth: main
grade: C
topics: [practice]
---
# Secure use reference for GitHub Actions

## What the source says

GitHub's own rules for safe workflows. Anyone who can write to a repository can read its secrets. Give each workflow the least access. Fix every outside action to an exact commit, best with a lockfile that also covers what the actions use themselves.

## What we conclude

The rules matter more when agents write code, because an agent with write access can reach every secret too. That last step is our reading.

## Limits

Written by the seller. It gives no figures on attacks.
