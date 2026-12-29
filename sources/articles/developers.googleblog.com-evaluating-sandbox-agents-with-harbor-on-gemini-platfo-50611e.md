---
id: web:developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform
url: https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/
published: "2026-12-16"
read: "2026-12-30"
depth: L3
grade: C
topics: [evaluation]
---
# Evaluating sandbox agents with Harbor on Gemini platform

## What the source says

- When an agent changes files or data, neither its answer nor the record of its steps proves that the result is right. A script must check the end state. A judge can grade the way there.
- Harbor is an open format for such tests: a folder with the task, the starting environment and the check. It comes from the makers of Terminal-Bench. Google now runs it as a service in public preview.
- An example tests whether a skill with a company's expense rules is worth keeping. Two of Google's models did six tasks three times each. Without the skill they passed none, and with it all. Without it most runs searched for the rules until time ran out, and read at least 30 times as much text.
- Advice: first check the check. An agent that does nothing must fail, and the model answer must pass.

## What we conclude

- Keep agent tests in an open format, so that you can change supplier.
- Test a skill by running the same tasks with it and without it. Take it out if the agent passes without it.

## Limits

- Google describes its own service, and gives no comparison with other ways to test.
- The example is built so that the rules can be found only in the skill. None against all shows that the method works, and not how much skills help in general.
- The whole article was read. The service was not tried.

## Claim check

- **Measured:** Tasks passed, by a script that compares the saved report with the right one.
- **Compared with:** The same tasks without the skill. Rules written straight into the prompt are missing, the simplest alternative.
- **Size of the effect:** 0 of 6 to 6 of 6 tasks in every run, for both models.
- **Typical or best:** An example chosen to show the method.
- **Sample and chance:** Six tasks, two models, three runs each, so 36 tries on each side. No test of chance, and none needed for all against none.
- **Costs:** At least 30 times as much text read without the skill. The price of the service is not stated.
- **End result:** Yes for the example: the right sum to pay back.
- **Holds for:** Tasks whose end state a script can check.
- **Cause or link:** An experiment with one change, the skill.
- **Version:** The article of 2026-12-16. The service is a preview and can change.
- **Where:** End state: opening section and Figure 1. Format: heading "Harbor and ATIF". 0 and 6 of 6: "Step 5". 30 times: text under Figure 6. Check the check: "Step 1".
