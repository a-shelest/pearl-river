---
run: "2027-01-01-1942-snapshot-reading-8f7a"
until: "2027-01-01T10:12:52Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
