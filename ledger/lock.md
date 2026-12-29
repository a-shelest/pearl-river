---
run: "2026-12-30-0320-snapshot-reading-4e16"
until: "2026-12-29T18:12:20Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
