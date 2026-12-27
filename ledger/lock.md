---
run: "2026-12-28-0057-gap-research-1c12"
until: "2026-12-27T15:27:45Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
