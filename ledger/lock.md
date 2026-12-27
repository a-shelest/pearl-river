---
run: "2026-12-28-0130-trends-d3f7"
until: "2026-12-27T16:01:41Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
