---
run: "2027-01-02-0556-news-81dd"
until: "2027-01-01T20:26:44Z"
---
# Writer lock

Only one run writes to `main` at a time. This file names that run and says when its turn ends.
Each push renews the turn. After that time, the next run may take over.
