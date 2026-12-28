---
run: "2026-12-29-0100-snapshot-reading-841a"
task: snapshot-reading
status: running
started: "2026-12-28T15:00:38Z"
minutes: 60
planned: [read:1-01-topics-agentic-software-development, read:1-02-topics-multi-agent-systems, read:1-03-projects-guided-development, read:1-04-industries-customer-service, read:1-05-practice-process-architecture, read:1-06-topics-retrieval-and-rag-questions-to-databases, read:1-07-industries-health-and-life-sciences, read:1-08-practice-process-moving-old-code, read:1-09-practice-process-ci-cd-and-release, read:1-10-practice-process-security, read:1-11-practice-languages-infrastructure, read:1-12-industries-legal, read:1-13-industries-public-sector, read:1-14-practice-process-monitoring-and-gardening, read:1-15-industries-scientific-research, read:1-16-industries-finance, read:1-17-industries-travel, read:1-18-industries-media-and-marketing, read:1-19-industries-retail, read:1-20-industries-logistics, read:1-21-industries-agriculture, read:1-22-industries-construction, read:1-23-industries-cybersecurity, read:1-24-industries-human-resources, read:1-25-topics-retrieval-and-rag-web-research, read:1-26-topics-simulating-people, read:1-27-topics-voice-agents, read:1-28-industries-office-work, read:1-29-topics-training-agents, read:1-30-topics-context]
done: [read:1-01-topics-agentic-software-development, read:1-02-topics-multi-agent-systems, read:1-03-projects-guided-development, read:1-04-industries-customer-service, read:1-05-practice-process-architecture, read:1-06-topics-retrieval-and-rag-questions-to-databases, read:1-07-industries-health-and-life-sciences, read:1-08-practice-process-moving-old-code, read:1-09-practice-process-ci-cd-and-release, read:1-10-practice-process-security, read:1-11-practice-languages-infrastructure, read:1-12-industries-legal, read:1-13-industries-public-sector, read:1-14-practice-process-monitoring-and-gardening, read:1-15-industries-scientific-research, read:1-16-industries-finance, read:1-17-industries-travel, read:1-18-industries-media-and-marketing, read:1-19-industries-retail, read:1-20-industries-logistics, read:1-21-industries-agriculture, read:1-22-industries-construction, read:1-23-industries-cybersecurity, read:1-24-industries-human-resources, read:1-25-topics-retrieval-and-rag-web-research, read:1-26-topics-simulating-people, read:1-27-topics-voice-agents, read:1-28-industries-office-work, read:1-29-topics-training-agents, read:1-30-topics-context]
---
# Run 2026-12-29-0100-snapshot-reading-841a

## What happened

- **read:1-01-topics-agentic-software-development:** Read 5 papers. Numbers held. Corrected that some of Meta's merged changes skip the AI reviewer or are reviewed after the merge. Default stays, low confidence
- **read:1-02-topics-multi-agent-systems:** Read 1 paper. Added one case where a team first won. Default stays
- **read:1-03-projects-guided-development:** Read 2 papers. One author rated their own tool, grade now C. One note overstated how well limits on files held
- **read:1-04-industries-customer-service:** Read 1 paper. The gain in income was calculated, not measured, and AI made under half of the calls. Default now has a condition
- **read:1-05-practice-process-architecture:** Read 2 papers. One grade lowered to B. Default stays
- **read:1-06-topics-retrieval-and-rag-questions-to-databases:** Read 1 paper. Numbers held, sizes added. Default stays
- **read:1-07-industries-health-and-life-sciences:** Read three trials beyond the summary. Numbers held. The chatbot trial ran in two large hospitals, not health centres.
- **read:1-08-practice-process-moving-old-code:** Read five papers. Corrected two: fixed steps are cheaper but less often fully right, and Google's model started 74% of changes, of which people corrected half.
- **read:1-09-practice-process-ci-cd-and-release:** Read the review bottleneck. The paper on agents in CI could not be opened (ACM refuses, the university copy shows a bot check).
- **read:1-10-practice-process-security:** Not read: IEEE Access answered without the text, and no open copy was found. The note still rests on the summary.
- **read:1-11-practice-languages-infrastructure:** Read the open version. One scanner is stricter than the other, so the default is now one strict scanner.
- **read:1-12-industries-legal:** Not read: SAGE and the university copies show a bot check. The note still rests on the summary.
- **Gap found (reason 3, gap:blocked-papers):** Three papers behind default choices could not be opened by a run: agents in CI (10.1145/3793302.3793585), dependencies by agents (10.1109/access.2026.3764482), AI-powered lawyering (10.1177/2755323x261427048)
- **read:1-13-industries-public-sector:** Read beyond the summary. Numbers held. One expert, and training material close to the reference answers.
- **read:1-14-practice-process-monitoring-and-gardening:** Read the open version. Corrected: simple statistics found 67% against 74% for the agent, so they now come first in the default.
- **read:1-15-industries-scientific-research:** Read two papers. Numbers held. Added one run each, possible training on the answers, and costs.
- **read:1-16-industries-finance:** Read two papers. The claims pipeline reached 90 and 96% in two identical runs, and its retries showed no effect.
- **read:1-17-industries-travel:** Read two papers. Corrected: fixed rules chose better than agents on one of two tests. The default changed.
- **read:1-18-industries-media-and-marketing:** Read two papers. Corrected: advertisements made with an agent got no more clicks, and nobody worked alone in the study.
- **read:1-19-industries-retail:** Read two papers. Numbers held. Added that searching is the weak part and paying is not.
- **read:1-20-industries-logistics:** Read two papers. Corrected: the 43% for addresses comes from a test on stored data. Daily use covers one province and repaired over 40% of marked addresses.
- **read:1-21-industries-agriculture:** Read the study part. A third of farmers found answers hard to understand, and there was no comparison group.
- **read:1-22-industries-construction:** Read two papers. Numbers held. The score for the real check is 80.7%, with half points for partly right answers.
- **read:1-23-industries-cybersecurity:** Read two papers. Corrected the phishing trial: the 77% is a joint score, and people did accept the agent's wrong "harmless". The default now adds a sample of closed alarms.
- **read:1-24-industries-human-resources:** Read beyond the summary. Corrected: 67 to 82 is a gap in points, not a share of cases. A vote of models lowers it.
- **read:1-25-topics-retrieval-and-rag-web-research:** Read three papers. Corrected two: the fall in support is 42 points, not 42%, and only one of two research agents invents many links.
- **read:1-26-topics-simulating-people:** Read the digital twins paper, which held. The Nature paper could not be opened (Nature and OSF refused), so its note rests on the summary.
- **read:1-27-topics-voice-agents:** Read two papers. Corrected: the 85% belongs to another model that thinks first. A text model that does not think first reached 54%, close to the best voice agent.
- **read:1-28-industries-office-work:** Read beyond the summary. Two hours holds for users. Over all who were given it, it is 1.4 hours.
- **read:1-29-topics-training-agents:** Read three papers. Numbers held. The small model for care planning was not in real use yet.
- **read:1-30-topics-context:** Read two papers. Numbers held. On records of coding agents a simple cut keeps far more than a summary by a model.
