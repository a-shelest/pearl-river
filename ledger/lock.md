---
run: "2027-01-01-2112-sample-check-a4df"
until: "2027-01-01T11:42:57Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
