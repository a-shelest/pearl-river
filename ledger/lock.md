---
run: "2026-12-29-0636-trends-89d5"
until: "2026-12-28T21:06:33Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
