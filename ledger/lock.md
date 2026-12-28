---
run: "2026-12-29-0320-snapshot-reading-9e1e"
until: "2026-12-28T18:30:31Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
