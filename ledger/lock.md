---
run: "2026-12-31-1145-news-9819"
until: "2026-12-31T02:15:59Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
