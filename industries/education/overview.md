---
status: Answered
confidence: medium
applies_to: "Tutors built on language models, for school and university students. Mostly chat tutors and not agents that act"
tested: no
reviewed: "2026-12-29"
next_review: "2027-03-29"
independent_sources: 15
disagreement: "Careful tutors helped in some trials, and access to a tutor lowered grades in one. The design and the way of use seem to explain the difference"
---
# Education

Which uses of agents and tutors help people learn, measured in real courses.

## Short answer

Use a tutor that guides and does not answer, give it the right solutions to the exercises, tie it to the lesson, and plan when students use it. Good designs match human tutors on the topic at hand. On a broad standard test the gain is small: a two-year trial in 18 schools found about as much as from the same exercises without AI. Simply adding a tutor to a course did harm in one large trial, and most students seldom use it. Always test students without the tool.

*Changed on 2026-12-28: more careful than before, because two large trials from October 2026 found no gain on broad tests and grades. A two-year trial from August 2026 found a small one.*

*Changed on 2026-12-29: confidence lowered from high to medium. High now needs a strong source that was reviewed critically, and none of these has been yet.*

## What is known

### Learning with a tutor

- With a plain GPT-4 chat, high school students did 48% better in practice and 17% worse in the exam without it. A tutor that gave hints and had the right solutions removed the harm, and brought no gain either. The plain chat was wrong in half of the exercises. Students did not notice that they had learned less. ([high school mathematics](../../sources/papers/doi.org-10.1073-pnas.2422633122-c17165.md))
- College students learned more in less time with a specially designed tutor than in an active class (194 students, two lessons, about 49 minutes against 60). It too had worked solutions in its instructions. ([tutor or class](../../sources/papers/doi.org-10.1038-s41598-025-97652-6-7ccf4a.md))
- In ten British schools a tutor was about as good as human experts on tests close to the lessons, and better than videos and hints. After a mistake 57% got the next question right, against 43% with videos and hints. On an outside standard test there was no clear advantage after ten weeks. Google ran the trial. ([second British tutoring trial](../../sources/papers/services.google.com-fh-files-misc-learnlm_oct26.pdf-1fbdf4.md))
- In a trial with 2,379 American students, courses with a tutor got lower grades, clearly so only in the half of the students whose course was taught both ways. Only 14.6% of the students ever used it, so the reason is not clear. ([tutor inside university courses](../../sources/papers/docs.iza.org-dp18989.pdf-de13a5.md))
- In 18 American schools a tutor inside daily exercises raised results in mathematics a little over two years, about as much as the same exercises without AI. Students seldom wrote to it after a mistake. ([two years with an AI tutor](../../sources/papers/doi.org-10.3386-w35620-7edc2f.md))
- Students with AI knew a little more after one task, and perhaps still a week later. The gain lasted for those who let it explain and faded for those who let it write. They chose the way themselves, so this may not be the cause. ([essays with and without AI](../../sources/papers/2607.08849.md))
- In another trial the group with ChatGPT improved its essays most and did not learn more. ([lazy thinking with ChatGPT](../../sources/papers/doi.org-10.1111-bjet.13544-974b7b.md))
- Students who looked things up with ChatGPT found it easier than with Google and gave weaker reasons. ([easy search and shallow reasons](../../sources/papers/doi.org-10.1016-j.chb.2024.108386-1be480.md))
- A helper that explains but never shows finished code was used by 700 students for a semester. Its effect on learning was not measured. ([CodeAid](../../sources/papers/doi.org-10.1145-3613904.3642773-d5b23d.md))
- Practice conversations work. In a trial 84 medical students who practised with an artificial patient scored 10.5 points higher at asking about an illness. ([practising with an artificial patient](../../sources/papers/doi.org-10.1038-s41746-025-01841-6-66e2d5.md))
- Open and tested designs exist, but nobody has shown their effect on learning: a tutor that remembers the learner, and a classroom of agents that more than 500 students at Tsinghua University used. ([tutor that remembers the learner](../../sources/papers/2604.26962.md), [classroom of agents](../../sources/papers/doi.org-10.1007-s11390-025-6000-0-3773f7.md))

### Safety of the answers

- Human tutors passed 94.7% of 94,385 messages by the model unchanged. Fewer than 3 in 1,000 had a mistake in mathematics. A year before it was 74.4%. ([second British tutoring trial](../../sources/papers/services.google.com-fh-files-misc-learnlm_oct26.pdf-1fbdf4.md), [first British tutoring trial](../../sources/papers/2512.23633.md))
- A program that plays a student and wants the solution got tutors to give it away. The best trick worked in 74% of talks. A tutor that thinks first or a second agent that checks lowered this to 3 or 4% for one model, but only to 38 or 61% for a smaller one. ([students who want the answer](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.1412-2b823a.md))

### When agents do the students' work

- In a course with a target of 100,000 lines, 58% of 33 students could not explain any part of the code that their agents had written. The agents had even written 69% of the specifications. ([whose code is it](../../sources/papers/2611.21501.md))
### Marking

- Two marked examples for each grade help a model more than a team of agents does. All designs were poor on very good essays. ([marking essays](../../sources/papers/2601.22386.md))

## Approaches compared

| Approach | Tests close to the lesson | Exams and broad tests |
|---|---|---|
| Plain chat | Better while the tool is there | Worse in one trial |
| Tutor that gives hints, part of the lesson | About as good as a human tutor | No clear gain so far |
| Tutor added to a course, use is optional | Not measured | Lower grades in one trial, few users |

## Best choice for each type of job

| Job | Default | Choose something else when |
|---|---|---|
| Learning a skill | A tutor that gives hints and asks for the next step, with the right solutions in its instructions, at a fixed time in the lesson | The skill does not matter and only the result does: a plain assistant is faster |
| Work that is graded | Grade what students can explain and change without the tool | The course teaches work with agents: grade the plan and the review as well |

## Practical examples

- The British trials ran in normal mathematics lessons, with a human tutor who checked each message. ([second British tutoring trial](../../sources/papers/services.google.com-fh-files-misc-learnlm_oct26.pdf-1fbdf4.md))

## Open questions

- What makes students talk with a tutor after a mistake?
- Does the tutor work as well without a person who checks?
- What do agents add that act for the teacher, such as marking or planning?

## Where to look next

- [Scaled trial in British classrooms](https://www.socialscienceregistry.org/trials/18079) is the registered plan behind the second British trial.
- [Randomised trial on self-regulated learning](https://doi.org/10.1007/s10648-026-10133-8) tests support for school students who plan their own learning. Abstract read only.

## Sources

- [Generative AI without guardrails can harm learning: Evidence from high school mathematics](../../sources/papers/doi.org-10.1073-pnas.2422633122-c17165.md), grade A
- [AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting](../../sources/papers/doi.org-10.1038-s41598-025-97652-6-7ccf4a.md), grade A
- [Measuring the impact of AI tutoring, from near transfer to standardised tests: An expanded RCT in UK mathematics classrooms](../../sources/papers/services.google.com-fh-files-misc-learnlm_oct26.pdf-1fbdf4.md), grade C
- [The Effects of Course-Integrated AI Tutoring on Student Performance and Engagement: A Randomized University Trial](../../sources/papers/docs.iza.org-dp18989.pdf-de13a5.md), grade B
- [Experimental Evidence on the Learning Impact of Generative AI](../../sources/papers/2607.08849.md), grade B
- [AI tutoring can safely and effectively support students: An exploratory RCT in UK classrooms](../../sources/papers/2512.23633.md), grade C
- [Is This Code Mine? Student Ownership When AI Agents Write the Spec and the Code](../../sources/papers/2611.21501.md), grade B
- [One Click Away: AI Tutoring with Khanmigo in a Two-Year School Experiment](../../sources/papers/doi.org-10.3386-w35620-7edc2f.md), grade B
- [Specialists or Generalists? Multi-Agent and Single-Agent LLMs for Essay Grading](../../sources/papers/2601.22386.md), grade B
- [Evaluating Answer Leakage Robustness of LLM Tutors against Adversarial Student Attacks](../../sources/papers/doi.org-10.18653-v1-2026.acl-long.1412-2b823a.md), grade A
- [DeepTutor: Towards Agentic Personalized Tutoring](../../sources/papers/2604.26962.md), grade B
- [From MOOC to MAIC: Reimagine Online Teaching and Learning Through LLM-Driven Agents](../../sources/papers/doi.org-10.1007-s11390-025-6000-0-3773f7.md), grade A
- [A large language model digital patient system enhances ophthalmology history taking skills](../../sources/papers/doi.org-10.1038-s41746-025-01841-6-66e2d5.md), grade A
- [Beware of metacognitive laziness: Effects of generative artificial intelligence on learning motivation, processes, and performance](../../sources/papers/doi.org-10.1111-bjet.13544-974b7b.md), grade A
- [Cognitive ease at a cost: LLMs reduce mental effort but compromise depth in student scientific inquiry](../../sources/papers/doi.org-10.1016-j.chb.2024.108386-1be480.md), grade A
- [CodeAid: Evaluating a Classroom Deployment of an LLM-based Programming Assistant that Balances Student and Educator Needs](../../sources/papers/doi.org-10.1145-3613904.3642773-d5b23d.md), grade A
