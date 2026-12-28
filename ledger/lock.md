---
run: "2026-12-29-0100-snapshot-reading-841a"
until: "2026-12-28T15:39:25Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
