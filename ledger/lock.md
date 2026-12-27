---
run: "2026-12-28-0036-learning-loop-85f4"
until: "2026-12-27T15:09:11Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
