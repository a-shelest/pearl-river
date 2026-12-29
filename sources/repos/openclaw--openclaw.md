---
id: github:openclaw/openclaw
url: https://github.com/openclaw/openclaw
published: "unknown"
read: "2026-12-30"
depth: L3
grade: C
topics: [personal-assistants,safety-and-security]
---
# openclaw/openclaw

## What the source says

- A personal assistant on your own computer that you reach through more than 20 chat services.
- Run by a non-profit foundation. Donors include OpenAI, Amazon and Red Hat. The model and the harness can be swapped.
- Its state, memory and passwords stay on your machine. What you write still goes to the maker of the model and through the chat service.
- Tools run directly on your computer in the main conversation unless you switch isolation on. It is off at first, and the documents call it "not a perfect security boundary".
- Strangers who write to it get a code and must be let in. Groups must be on a list.
- Mainly TypeScript. Licence: MIT. 397,024 stars on GitHub on 2026-12-29.

## What we conclude

The most popular project here, and one with a long list of security faults: a study counts [470 reports](../papers/2603.27517.md). Use it only with isolation switched on and few connected accounts.

Corrected on 2026-12-30: this note said that data stays on your machine. That holds for what the program stores, and not for what it sends to the model.

## Limits

The project describes itself. We read its front page and its documents on isolation and security, and ran nothing.

## Claim check

- **Measured:** Nothing. The documents describe what the program does.
- **Compared with:** Nothing.
- **Size of the effect:** Does not apply, because no effect is claimed in numbers.
- **Typical or best:** Does not apply. The settings described are those after installation.
- **Sample and chance:** Does not apply.
- **Costs:** The program is free. The model costs extra, and the amount is not stated.
- **End result:** How well it does a person's tasks is not stated.
- **Holds for:** One trusted person for each installation. The documents say that people who do not trust each other need separate ones.
- **Cause or link:** Does not apply.
- **Version:** The front page and the documents as they were on 2026-12-30.
- **Where:** Chat services, foundation and licence: front page of the repository. Tools on the computer, codes for strangers: front page, section "Security". Off at first, not a perfect border: documents, section "Sandboxing". One trusted person: documents, section "Security".
