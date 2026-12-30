---
run: "2026-12-31-0556-news-0a20"
until: "2026-12-30T20:26:42Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
