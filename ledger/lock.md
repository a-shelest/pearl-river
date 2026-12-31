---
run: "2027-01-01-0556-news-51ba"
until: "2026-12-31T20:27:03Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
