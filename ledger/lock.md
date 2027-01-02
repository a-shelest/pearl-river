---
run: "2027-01-02-1312-source-check-94ac"
until: "2027-01-02T03:48:51Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
