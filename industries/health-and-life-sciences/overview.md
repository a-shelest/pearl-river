---
status: Answered
confidence: medium
applies_to: "Agents and assistants built on language models, in primary care, visit preparation and early drug research"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 44
disagreement: "One study by the makers found fewer errors. A later randomised trial of the same tool found no clear benefit for patients"
---
# Health and life sciences

Where agents have a measured result in health and life sciences.

## Short answer

Use agents to prepare work that a clinician or scientist then decides on: taking a history before a visit, warning about possible mistakes, or proposing laboratory experiments. These uses have been measured. Shorter visits and better work have been shown several times, also in randomised trials. Healthier patients have not: the one large trial that measured it found no clear effect. No source read so far supports an agent that treats patients alone.

## What is known

- **Warning clinicians in Kenya.** In a randomised trial with 9,691 patients, treatment failed for 2.2% with the tool and 2.0% without it. It was safe, and any benefit is probably small. Notes and plans were better. Clinicians followed only 20% of serious warnings fully, though 92% of these were fitting. Universities and the clinics ran it. ([trial in Nature Medicine](../../sources/papers/doi.org-10.1038-s41591-026-04503-6-5ae0c4.md))
- **The same tool, measured by its makers.** OpenAI and the clinic group had reported 16% fewer diagnostic errors and 13% fewer treatment errors in 39,849 visits. ([Penda and OpenAI](../../sources/papers/2507.16947.md))
- **Taking the history before a specialist.** In a randomised trial with 2,069 patients of two hospitals, a chatbot shortened the talk with the physician by 28.7%, from 4.41 to 3.14 minutes, and both sides rated the visit better. Patients did not wait less. It needed no staff beside it. ([chatbot before the specialist](../../sources/papers/doi.org-10.1038-s41591-025-04176-7-4c8f5b.md))
- **Preparing the whole stay.** In a randomised use with 8,240 patients on a bone ward, patients for each bed rose from 11.90 to 13.06 in eight months. Physicians decided everything. The makers ran it. ([agent on a bone ward in Shanghai](../../sources/papers/2607.12527.md))
- **Harm from advice.** Blindly following advice from 24 systems could do severe harm in 2.9 to 24.6% of written cases, mostly through something left out. Doing nothing could have done so in 37%. Physicians with AI did better than without, but dropped good advice. ([harm from medical advice](../../sources/papers/2512.01241.md))
- **People in a crisis.** Five models were mostly reliable when somebody spoke openly of a crisis, but gave some harmful answers: 0.3 to 2.8% by model, and up to 6.4% on suicide. An assistant for the public needs a fixed way to human help. ([people in a crisis](../../sources/papers/doi.org-10.2196-88435-ce6e22.md))
- **Tampering.** Text planted between patient and chatbot changed the advice in 94.4% of 108 simulated dialogues. ([tricking medical chatbots](../../sources/papers/doi.org-10.1001-jamanetworkopen.2025.49963-7e4f3f.md))
- **Taking a history before a visit.** Google's AMIE talked with 100 patients in Boston. No conversation had to be stopped. The right diagnosis was in its list in 90% of cases, but clinicians made more practical plans. There was no comparison group. ([AMIE](../../sources/papers/2603.08448.md))
- **Preparing for a visit.** In a randomised study of 802 adults by Google, 73.8% felt prepared with a guided agent and 57.0% with a plain chatbot on the same model. ([visit preparation](../../sources/papers/2610.41437.md))
- **Asking a chatbot first.** Patients who could ask one before their visit got fewer prescriptions (4.5 points less) and more tests (about 3 points more), followed the doctor less and were less satisfied. Chance decided who could ask. ([patients who ask a chatbot first](../../sources/papers/2607.08706.md))
- **Finding new uses for drugs.** Two systems proposed existing drugs that then worked on cells in the laboratory: Robin for an eye disease, and Google's Co-Scientist for a blood cancer. Neither paper tested patients. One of the drugs that Co-Scientist named had already helped little in an earlier trial with patients whose blood cancer had come back. The makers wrote both papers. Corrected on 2026-12-30: this line said that none had been tested on patients. ([Robin](../../sources/papers/2505.13400.md), [Co-Scientist](../../sources/papers/2502.18864.md))
- **Sorting measurements from home.** Against six clinicians an agent found 95.8% of emergencies, more than any single clinician, but raised too much alarm in about 22% of cases. A plain rule with fixed limits missed fewer cases that needed action, at almost three times the false alarms. The makers tested it on old records with only 24 emergencies. ([sorting home measurements](../../sources/papers/2603.09052.md))
- **Getting facts out of records.** At the university hospital in Essen, doctors accepted 96.5% of 7,326 values that an agent took from patient records, each with its source. ([records search in Essen](../../sources/papers/2606.19602.md))
- **Plans of medical trials as data.** Agents found the right passage but copied it wrongly. A loop of checks raised a small open model by 6 to 59 points. ([long plans into data](../../sources/papers/2610.18507.md))
- **Giving codes to records.** Letting a second agent revise the instructions from real errors raised the score by 6.5 to 9.9 points. ([self-revised coding of diagnoses](../../sources/papers/2612.21618.md))
- **Asking and ordering.** On the same cases a small model fell from 85% to 72 to 77% when it had to question the patient, and to 40 to 46% when it also had no answers to choose from. All twelve strong models ordered too many tests. ([asking the patient](../../sources/papers/2612.30413.md), [doctors' orders by agents](../../sources/papers/2612.03266.md))
- **Exams against conversations.** In the worst case accuracy fell to under a tenth of the exam result when models had to talk to a simulated patient and order tests. ([AgentClinic](../../sources/papers/doi.org-10.1038-s41746-026-02674-7-fb685b.md))
- **Reasoning on hard cases.** In five experiments a model of 2024 did better than hundreds of physicians, and also as a second opinion on patients of an emergency room. The authors ask for trials with patients. ([a model against physicians](../../sources/papers/doi.org-10.1126-science.adz4433-60e405.md))
- **Physicians with a model.** After a short training, 58 physicians in Pakistan scored 71.4% with a model and 42.6% without, on written cases. ([trained physicians with a model](../../sources/papers/doi.org-10.1038-s44360-025-00007-8-576202.md)) In another trial a view of where person and model differ raised accuracy from 75 to 82 and 85%. For the final diagnosis and next steps it was better to see the model first. ([first think, then compare](../../sources/papers/doi.org-10.1038-s41746-026-02545-1-8b9d25.md))
- **Two earlier trials.** Access to GPT-4 did not clearly help 50 physicians with diagnosis, although the model alone scored higher. It helped 92 physicians with decisions about treatment by 6.5 points (3.7 after correcting for longer answers), and took longer. ([GPT-4 and diagnosis](../../sources/papers/doi.org-10.1001-jamanetworkopen.2024.40969-b33dee.md), [GPT-4 and treatment decisions](../../sources/papers/doi.org-10.1038-s41591-024-03456-y-f632cb.md))
- **Wrong advice sticks.** Physicians trained in AI fell from 84.9 to 73.3% when half of the advice was wrong, although they could ignore it. ([wrong advice sticks](../../sources/papers/doi.org-10.1056-aioa2501001-fbe280.md))
- **Papers before an operation.** In a trial in Singapore a model did not save time overall, but its notes were liked slightly more. ([papers before an operation](../../sources/papers/doi.org-10.1038-s41746-025-01858-x-b021ac.md))
- **Rare diseases.** A system with more than 40 tools named the right disease first in 57.18% of cases, almost 24 points above the next best method. On records of a hospital in Boston it was 29%. ([rare diseases](../../sources/papers/doi.org-10.1038-s41586-025-10097-9-3e04eb.md))
- **Cancer cases.** With tools for images, genes and guidelines, a model of 2023 gave 87.2% of the expected points in 20 made-up cases, against 30.3% without them. Two weaker models failed with the same tools. ([an agent for cancer cases](../../sources/papers/doi.org-10.1038-s43018-025-00991-6-bbc823.md))
- **Work in the patient record.** On 300 tasks in an artificial record system the best model of 2025 finished 69.67%. ([tasks in a patient record](../../sources/papers/2501.14654.md))
- **Fitness watches.** An agent that calculates with code answered 84% of number questions about personal data correctly. ([questions to a fitness watch](../../sources/papers/doi.org-10.1038-s41467-025-67922-y-abbea1.md))
- **Checking summaries.** A model scored summaries of records nearly as experts did, in 22 seconds each. ([judging medical summaries](../../sources/papers/doi.org-10.1038-s41746-025-02005-2-da6ffb.md))
- **Notes of consultations.** Of 12,999 sentences by a model 1.47% held something made up, and 3.45% of what was said was wrongly left out. That made 84 serious inventions and 286 serious gaps in 450 notes. ([mistakes in notes of consultations](../../sources/papers/doi.org-10.1038-s41746-025-01670-7-0c1ffd.md))
- **Programs that write notes during a visit.** Three trials agree that they lower the exhaustion of clinicians. The gain in time is small and depends on the product: 9.5% and none for two products, about 22 minutes for eight hours with patients for a third. The first trial warns that its clock missed the time for corrections inside the program, so the gain may be smaller still. Physicians used them in 30% of visits in one trial and 71% in the other. ([two scribes in a trial](../../sources/papers/doi.org-10.1056-aioa2501000-dc5414.md), [a scribe over 24 weeks](../../sources/papers/doi.org-10.1056-aioa2500945-563104.md), [two scribes compared](../../sources/papers/doi.org-10.1093-jamia-ocag018-5bb614.md))
- **Fuller notes are not more care.** Notes by AI held more signs of mental illness, and physicians acted on them less often. ([what scribes change in care](../../sources/papers/doi.org-10.1001-jamapsychiatry.2025.4303-f4ff67.md))
- **Summing up research.** Agents failed in 2.3% of answers when they found an existing review, and in 29.8% when they did not. With the review hidden their scores fell by a third or more. They often sound too sure. ([evidence summaries](../../sources/papers/2611.37125.md))
- **Reading tissue images.** Agents said "nothing found" after seeing 1.6% of the tissue. Software that decides what must be looked at raised accuracy from 49 to 64%, where 50% is guessing. ([second signature in pathology](../../sources/papers/2612.37636.md))
- **Drug trials.** Strong agents analyse trial data well. Over a whole program of decisions, simple fixed rules did better than nine of ten agents, and the best agent was not better either. ([drug trial decisions](../../sources/papers/2611.30916.md))
- **The evidence as a whole.** A review of 557 studies found mostly public tests, simulations and old records. Of 8,532 registered trials of AI, 184 test systems that act partly by themselves, and most of these are insulin pumps and not agents built on language models. ([review of medical agents](../../sources/papers/2607.25489.md), [registered trials of AI](../../sources/papers/2607.22607.md))
- **How it was tested before.** Of 519 studies up to early 2024, only 5% used real patient data. ([how health AI is tested](../../sources/papers/doi.org-10.1001-jama.2024.21700-7cfc39.md))
- **Agents that act by themselves.** A review found only seven studies in care, and one with patients. ([review of agents in care](../../sources/papers/doi.org-10.1038-s41746-026-02517-5-e2dd93.md))
- **The same picture.** Another review found 43 studies up to the end of 2025, most of them in simulations. ([43 studies of agents in care](../../sources/papers/doi.org-10.1371-journal.pone.0342182-4a8364.md))

## Approaches compared

| Use | Who measured it | Result | How strong |
|---|---|---|---|
| Warnings during a visit | Independent and clinic researchers | No clear effect on patients | Randomised, peer reviewed |
| Warnings during a visit | The makers | 13 to 16% fewer errors | Not randomised by patient |
| History taking before a visit | Two large hospitals in China | Talk with the physician 28.7% shorter | Randomised, peer reviewed |
| History taking before a visit | Google and a hospital | Safe in 100 patients | No comparison group |
| Visit preparation | Google | More people feel prepared | Randomised, but measures feelings |
| New uses for drugs | The makers | Effects in cells | Early laboratory work |

The evidence for each row is under What is known.

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Taking the history before a visit | A chatbot that asks the patient and writes a report for the physician | The patient may be an emergency: a person asks first |
| Clinical work with patients | An agent that prepares or warns, with a clinician who decides | Nothing in the evidence so far supports leaving out the clinician |
| Writing notes during a visit | A program that listens and drafts, with the clinician who corrects. Try two products, because they differ | You mainly want to save time: the gain is small |
| Finding facts in long patient records | An agent that shows the source beside each value, checked by an expert | Every single value must be found: we have no measure of what it misses |
| Early drug research | An agent that proposes, and a laboratory that tests every round | No laboratory is available: treat the output as a reading list |

## Practical examples

The studies above are the examples. The Kenyan one also shows that the tool did little until people were trained to use it. ([Penda and OpenAI](../../sources/papers/2507.16947.md))

## Open questions

- Does any agent improve how patients do, and not only the quality of the work?
- How safe are agents that act alone, for example in booking or triage?
- Do programs that write notes during a visit change how patients do?
- Not covered yet: insurance.

## Where to look next

- [Analysis of 8,532 registered AI trials](https://arxiv.org/abs/2607.22607) shows which AI tools are being tested on patients now. Abstract not read.
- [Audit of model judges in medical agent tests](https://arxiv.org/abs/2612.27710) asks if a model can stand in for an expert. Title read only.
- [HealthBench Professional results for one agent](https://arxiv.org/abs/2612.35713) covers a common test of medical answers. Title read only.

## Sources

- [Generative AI-enabled clinical decision support system in primary care: a pragmatic, cluster-randomized trial](../../sources/papers/doi.org-10.1038-s41591-026-04503-6-5ae0c4.md), grade A
- [AI-based Clinical Decision Support for Primary Care: A Real-World Study](../../sources/papers/2507.16947.md), grade C
- [A prospective clinical feasibility study of a conversational diagnostic AI in an ambulatory primary care clinic](../../sources/papers/2603.08448.md), grade C
- [A prospective randomized study of patient-centered AI for clinical visit preparation](../../sources/papers/2610.41437.md), grade C
- [Robin: A multi-agent system for automating scientific discovery](../../sources/papers/2505.13400.md), grade A
- [Towards an AI co-scientist](../../sources/papers/2502.18864.md), grade A
- [From Days to Minutes: An Autonomous AI Agent Achieves Reliable Clinical Triage in Remote Patient Monitoring](../../sources/papers/2603.09052.md), grade C
- [Configurable Clinical Information Extraction with Agentic RAG: What Works, What Breaks, and Why](../../sources/papers/2606.19602.md), grade B
- [RSI-ICD: Recursive Self-Improvement of Multi-Agent Workflows for Clinical Coding](../../sources/papers/2612.21618.md), grade B
- [Ask Less, Ask Right: Evaluating Multi-Turn History Taking in Single- and Multi-Specialty Clinical LLM Agents](../../sources/papers/2612.30413.md), grade B
- [DoctorGym: Beyond Complete-Chart Shortcuts---Auditing Clinical Agents from Autonomous Inquiry to Verified Order Execution](../../sources/papers/2612.03266.md), grade B
- [EvidenceAgentBench: rubric-scored evaluation of LLM agents on clinical evidence synthesis](../../sources/papers/2611.37125.md), grade B
- [TrialAgentBench: Evaluating AI Agents for Clinical-Trial Analysis and Long-Horizon Drug-Development Decisions](../../sources/papers/2611.30916.md), grade B
- [Agentic AI in medicine: architectures, applications, evaluation, and challenges for clinical translation](../../sources/papers/2607.25489.md), grade B
- [The Clinical Trial Pipeline Reveals the Next Wave of Artificial Intelligence in Healthcare: A Multidimensional Analysis of 8,532 Registered Studies](../../sources/papers/2607.22607.md), grade B
- [Trust, but Countersign: Building the Laboratory Around Pathology Agents](../../sources/papers/2612.37636.md), grade B
- [An LLM chatbot to facilitate primary-to-specialist care transitions: a randomized controlled trial](../../sources/papers/doi.org-10.1038-s41591-025-04176-7-4c8f5b.md), grade A
- [Evidence-Grounded AI for Musculoskeletal Care](../../sources/papers/2607.12527.md), grade C
- [First, do NOHARM: a medical safety benchmark and randomized study of physician and AI teaming on clinical consultations](../../sources/papers/2512.01241.md), grade B
- [Directional AI Advice: Experimental Evidence from Healthcare](../../sources/papers/2607.08706.md), grade B
- [AgentClinic: a multimodal benchmark for tool-using clinical AI agents](../../sources/papers/doi.org-10.1038-s41746-026-02674-7-fb685b.md), grade A
- [An agentic system for rare disease diagnosis with traceable reasoning](../../sources/papers/doi.org-10.1038-s41586-025-10097-9-3e04eb.md), grade A
- [Transforming wearable data into personal health insights using large language model agents](../../sources/papers/doi.org-10.1038-s41467-025-67922-y-abbea1.md), grade A
- [Evaluating clinical AI summaries with large language models as judges](../../sources/papers/doi.org-10.1038-s41746-025-02005-2-da6ffb.md), grade A
- [The role of agentic artificial intelligence in healthcare: a scoping review](../../sources/papers/doi.org-10.1038-s41746-026-02517-5-e2dd93.md), grade A
- [Vulnerability of Large Language Models to Prompt Injection When Providing Medical Advice](../../sources/papers/doi.org-10.1001-jamanetworkopen.2025.49963-7e4f3f.md), grade A
- [Artificial intelligence agents in healthcare research: A scoping review](../../sources/papers/doi.org-10.1371-journal.pone.0342182-4a8364.md), grade A
- [Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models](../../sources/papers/doi.org-10.2196-88435-ce6e22.md), grade A
- [Performance of a large language model on the reasoning tasks of a physician](../../sources/papers/doi.org-10.1126-science.adz4433-60e405.md), grade A
- [Large language model diagnostic assistance for physicians in a lower-middle-income country: a randomized controlled trial](../../sources/papers/doi.org-10.1038-s44360-025-00007-8-576202.md), grade A
- [From tool to teammate in a randomized controlled trial of clinician-AI collaborative workflows for diagnosis](../../sources/papers/doi.org-10.1038-s41746-026-02545-1-8b9d25.md), grade A
- [Automation Bias in Large Language Model–Assisted Diagnostic Reasoning among Physicians Trained in AI Literacy — A Randomized Clinical Trial](../../sources/papers/doi.org-10.1056-aioa2501001-fbe280.md), grade A
- [Clinical and economic impact of a large language model in perioperative medicine: a randomized crossover trial](../../sources/papers/doi.org-10.1038-s41746-025-01858-x-b021ac.md), grade A
- [Development and validation of an autonomous artificial intelligence agent for clinical decision-making in oncology](../../sources/papers/doi.org-10.1038-s43018-025-00991-6-bbc823.md), grade A
- [MedAgentBench: A Realistic Virtual EHR Environment to Benchmark Medical LLM Agents](../../sources/papers/2501.14654.md), grade A
- [Large Language Model Influence on Diagnostic Reasoning: A Randomized Clinical Trial](../../sources/papers/doi.org-10.1001-jamanetworkopen.2024.40969-b33dee.md), grade A
- [GPT-4 assistance for improvement of physician performance on patient care tasks: a randomized controlled trial](../../sources/papers/doi.org-10.1038-s41591-024-03456-y-f632cb.md), grade A
- [A framework to assess clinical safety and hallucination rates of LLMs for medical text summarisation](../../sources/papers/doi.org-10.1038-s41746-025-01670-7-0c1ffd.md), grade A
- [Testing and Evaluation of Health Care Applications of Large Language Models: A Systematic Review](../../sources/papers/doi.org-10.1001-jama.2024.21700-7cfc39.md), grade A
- [The Last Mile of Coding Agents for Long-Document Tasks: An Empirical Study on Clinical Trial Protocol Digitization](../../sources/papers/2610.18507.md), grade B
- [Ambient AI Scribes in Clinical Practice: A Randomized Trial](../../sources/papers/doi.org-10.1056-aioa2501000-dc5414.md), grade A
- [A Pragmatic Randomized Controlled Trial of Ambient Artificial Intelligence to Improve Health Practitioner Well-Being](../../sources/papers/doi.org-10.1056-aioa2500945-563104.md), grade A
- [Comparing ambient scribes: a randomized crossover clinical trial addressing ambient scribe technologies’ impact on physician burnout](../../sources/papers/doi.org-10.1093-jamia-ocag018-5bb614.md), grade A
- [Psychiatric Documentation and Management in Primary Care With Artificial Intelligence Scribe Use](../../sources/papers/doi.org-10.1001-jamapsychiatry.2025.4303-f4ff67.md), grade A
