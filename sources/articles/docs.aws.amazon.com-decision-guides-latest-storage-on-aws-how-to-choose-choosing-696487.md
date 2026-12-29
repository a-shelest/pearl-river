---
id: web:docs.aws.amazon.com/decision-guides/latest/storage-on-aws-how-to-choose/choosing-aws-storage-service.html
url: https://docs.aws.amazon.com/decision-guides/latest/storage-on-aws-how-to-choose/choosing-aws-storage-service.html
published: "2026-11-24"
read: "2026-12-30"
depth: L3
grade: C
topics: [practice]
---
# Choosing an AWS storage service

## What the source says

AWS's guide to choosing storage.

| You need | AWS names |
|---|---|
| Files of any kind, media, backups, archives | S3 |
| A fast disk for one machine, for example under a database | EBS |
| Files that many machines read and write together | EFS or FSx |
| Data that lives in S3, opened by path as well | S3 Files |
| Tables for analysis with SQL | S3 Tables |
| Search by similarity at low cost | S3 Vectors. For fast or very frequent search, a database |
| Answers within a few milliseconds from object storage | S3 Express One Zone |

- For agents it names S3 Vectors for memory, and S3 Files or EFS for tools that expect a file system.

## What we conclude

S3 is the base, and the newer forms bring other ways of access to the same data. S3 Files is for data that already lives in S3, and EFS for data whose home is the file system.

## Limits

- Written by the seller, without prices, measurements or suppliers to compare with.
- It says what each service is made for, and not how well it does it.

## Claim check

- **Measured:** Nothing. It is a guide.
- **Compared with:** Only AWS's own services with each other.
- **Size of the effect:** Not stated.
- **Typical or best:** Does not apply, because it gives no results.
- **Sample and chance:** Does not apply, for the same reason.
- **Costs:** Named as a factor, without numbers.
- **End result:** No.
- **Holds for:** AWS, for new and moved systems.
- **Cause or link:** Does not apply.
- **Version:** Last updated on 2026-11-24.
- **Where:** The table: heading "Choose". Agents: heading "AI, agent, and container workloads". S3 Files or EFS: the lines under the table in "Choose".
