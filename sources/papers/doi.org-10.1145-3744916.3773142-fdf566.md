---
id: web:doi.org/10.1145/3744916.3773142
url: https://doi.org/10.1145/3744916.3773142
published: "2026-04-12"
read: "2026-12-30"
depth: L3
grade: A
topics: [practice-security,practice-languages]
---
# When AI Takes the Wheel: Security Analysis of Framework-Constrained Program Generation

## What the source says

- Nine models wrote browser extensions for 140 requests, 12 times each. 18 to 50% had a weakness, most of all in signing in (up to 83%) and in handling cookies (up to 78%).
- Two of three models that think longer did badly: DeepSeek-R1 had the most weak extensions (49%), and o3-mini the most weaknesses in each request. The share for o3-mini was the lowest of all in the table, about 17%, and the third such model reached 25%.

## What we conclude

- Check rights and cookies by hand in every extension that a model wrote. A model that thinks longer is no protection.

## Limits

- Requests were based on extensions known to be weak, and no extensions by people were compared. So the shares are higher than for usual requests.
- A program looked for risky paths of data. Whether an attacker could use them was not tested.
- Models of 2024 and early 2025.
- Published at ICSE 2026, read in its open version.

## Claim check

- **Measured:** share of extensions with a risky path of data.
- **Compared with:** the nine models with each other.
- **Size of the effect:** 18 to 50%.
- **Typical or best:** averages over all requests, and the worst groups by name.
- **Sample and chance:** 140 requests, 1,680 tries for each model. The group for signing in has only 6 requests. No test for chance found.
- **Costs:** not stated.
- **End result:** no. A possible weakness, not an attack.
- **Holds for:** small extensions for Chrome, of about 200 lines.
- **Cause or link:** does not apply.
- **Version:** open version, arXiv 2510.16823.
- **Where:** shares and groups: Table 1, section 4.1. Models that think longer: section 4.2. Check of 200 results without a false alarm: start of section 4. Attack not tested: section 3.3. Limits: section 5.4.
