# Source registry

Where runs look first, and why each source can be trusted. The addresses were tried on 2026-12-27, but the sources themselves are not reviewed yet. That is the first source check.

- **Why we trust it** says for what. A company's documentation is reliable for what its product does, not for how well it works.
- **Failures** counts runs in a row that could not reach it. Three failures put it in the next source check.
- A source that is no longer good stays in the list, marked as dropped, with the reason.

| source | kind | why we trust it, and for what | limits | last checked | failures |
|---|---|---|---|---|---|
| [Anthropic: News](https://www.anthropic.com/news) | news | Not reviewed yet |  | never | 0 |
| [Anthropic: Articles](https://claude.com/blog) | news | Not reviewed yet |  | never | 0 |
| [Anthropic: Research](https://www.anthropic.com/research) | research and engineering | Not reviewed yet |  | never | 0 |
| [Anthropic: Engineering](https://www.anthropic.com/engineering) | research and engineering | First-hand accounts by the people who build Claude and Claude Code. Good for how those products work and which designs they tried | A company writing about its own products, so grade C for how well they work. Not an independent test | 2026-12-28 | 0 |
| [Anthropic: Customers](https://claude.com/customers) | case studies | Not reviewed yet |  | never | 0 |
| [Anthropic: Claude Academy](https://academy.claude.com) | learning and examples | Not reviewed yet |  | never | 0 |
| [Anthropic: Claude Code docs](https://code.claude.com/docs/llms.txt) | learning and examples | Not reviewed yet |  | never | 0 |
| [OpenAI: News](https://openai.com/news/) | news | Not reviewed yet |  | never | 0 |
| [OpenAI: Developer blog](https://developers.openai.com/blog) | news | Not reviewed yet |  | never | 0 |
| [OpenAI: Research](https://openai.com/research/) | research and engineering | Not reviewed yet |  | never | 0 |
| [OpenAI: Stories](https://openai.com/stories/) | case studies | Not reviewed yet |  | never | 0 |
| [OpenAI: Academy](https://academy.openai.com) | learning and examples | Not reviewed yet |  | never | 0 |
| [OpenAI: Cookbook](https://developers.openai.com/cookbook) | learning and examples | Not reviewed yet |  | never | 0 |
| [OpenAI: Codex docs](https://developers.openai.com/codex) | learning and examples | Not reviewed yet |  | never | 0 |
| [Microsoft and GitHub: Azure blog](https://azure.microsoft.com/en-us/blog/) | news | Not reviewed yet |  | never | 0 |
| [Microsoft and GitHub: GitHub AI blog](https://github.blog/ai-and-ml/) | news | Not reviewed yet |  | never | 0 |
| [Microsoft Research](https://www.microsoft.com/en-us/research/blog/) | research and engineering | Not reviewed yet |  | never | 0 |
| [Microsoft and GitHub: Agent Framework blog](https://devblogs.microsoft.com/agent-framework/) | research and engineering | Not reviewed yet |  | never | 0 |
| [Microsoft and GitHub: Customers](https://www.microsoft.com/en-us/customers/) | case studies | Not reviewed yet |  | never | 0 |
| [Microsoft Learn](https://learn.microsoft.com/en-us/training/) | learning and examples | Not reviewed yet |  | never | 0 |
| [Microsoft and GitHub: Azure AI architectures](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/) | learning and examples | Not reviewed yet |  | never | 0 |
| [Google: AI blog](https://blog.google/technology/ai/) | news | Not reviewed yet |  | never | 0 |
| [Google: DeepMind](https://deepmind.google/discover/blog/) | research and engineering | Not reviewed yet |  | never | 0 |
| [Google: Use cases](https://cloud.google.com/transform/101-real-world-generative-ai-use-cases-from-industry-leaders) | case studies | Not reviewed yet |  | never | 0 |
| [Google: ADK docs](https://google.github.io/adk-docs/) | learning and examples | Not reviewed yet |  | never | 0 |
| [AWS: Machine learning blog](https://aws.amazon.com/blogs/machine-learning/) | news | Not reviewed yet |  | never | 0 |
| [Meta: AI blog](https://ai.meta.com/blog/) | news | Not reviewed yet |  | never | 0 |
| [Alibaba Cloud: Blog](https://www.alibabacloud.com/blog) | news | Not reviewed yet |  | never | 0 |
| [LangChain: Blog](https://www.langchain.com/blog) | news | Not reviewed yet |  | never | 0 |
| [Hugging Face: Blog](https://huggingface.co/blog) | news | Not reviewed yet |  | never | 0 |
| [Hugging Face: Papers](https://huggingface.co/papers) | research and engineering | Not reviewed yet |  | never | 0 |
| [arXiv](https://arxiv.org) | papers | Moderators check that a paper is on topic, scholarly in form and not copied. Good for finding new research early, often months before a journal | Not peer review, and arXiv says so. A paper here starts at grade B at best, and most licences do not allow copying the text. Its search interface refuses calls made too quickly | 2026-12-28 | 0 |
| [OpenAlex](https://openalex.org) | papers | Not reviewed yet |  | never | 0 |
| [OpenReview](https://openreview.net/) | papers | Nonprofit platform where conferences such as ICLR run peer review, with the reviews often public. Good for seeing if a paper was accepted and what reviewers doubted | Being listed does not mean accepted, so look for the decision. Refuses automated reading here: conference pages load in a browser, and the API and PDFs answered 403 with a check for robots. Read the paper on arXiv instead | 2026-12-28 | 1 |
| [ACL Anthology](https://aclanthology.org/) | papers | Not reviewed yet |  | never | 0 |
| [ACM](https://dl.acm.org/) | papers | Not reviewed yet | Refuses automated reading. Find its papers through OpenAlex and read the author's free copy | never | 0 |
| [IEEE](https://ieeexplore.ieee.org/) | papers | Not reviewed yet | Refuses automated reading. Find its papers through OpenAlex and read the author's free copy | never | 0 |
| [MCP](https://modelcontextprotocol.io/specification) | standards and security | Not reviewed yet |  | never | 0 |
| [A2A](https://a2a-protocol.org/latest/) | standards and security | Not reviewed yet |  | never | 0 |
| [OWASP GenAI](https://genai.owasp.org/) | standards and security | Open community project, about 30,000 members by its own count, with published governance rules. Good for shared names of security risks, including a top 10 for agents (2026) and quarterly summaries of real incidents | Expert agreement, not measured tests of how often a risk occurs. Paid for by sponsors, some of whom sell AI security products. Lists change each year, so name the edition. Readable from here | 2026-12-28 | 0 |
| [SWE-bench](https://www.swebench.com/) | independent tests | Run by the academic team that built the test, and it publishes the code to repeat it. Good for what each version contains and for comparing models in one shared setup (the bash-only view) | It shows whether a change passes the tests, not whether a maintainer would merge it. OpenAI stopped using the Verified set in February 2026 because of faulty tests and leaked answers. OpenAI helped build that set, and AI companies support the project | 2026-12-28 | 0 |
| [Terminal-Bench](https://www.tbench.ai/) | independent tests | Hosted by Stanford, Harbor and the Laude Institute. Shows the 95% error range, cost and tokens beside each score. Good for agents that work in a terminal | The scores load in a browser, so a run that only reads the page text sees none. Scores belong to one version (4.1 on this date). Who checks submitted results was not found | 2026-12-28 | 0 |
| [METR](https://metr.org/) | independent tests | Nonprofit funded by donations that publishes its methods, error ranges and conflict of interest policy. Good for measured studies of what agents can do and how benchmark scores compare with real work | Its notes get less review than its research posts, and it says so. AI companies give it access and tokens. Samples are often small, and results are about the models of that time | 2026-12-28 | 0 |
| [Stanford AI Index](https://hai.stanford.edu/ai-index) | industry surveys | Yearly report from Stanford's HAI institute, steered by a group from universities and industry, with its data public. Good for wide trends in adoption, investment, performance and policy | Collects others' data, so follow a number to its first source before you grade it. The steering group includes a co-founder of Anthropic. The 2026 edition covers up to early 2026 and reports SWE-bench Verified near 100%, a test that OpenAI stopped using because of faults. Report page is readable from here, the full report was not opened | 2026-12-28 | 0 |
| [DORA](https://dora.dev/) | industry surveys | Yearly research on software delivery since 2014, with its questions and definitions published. Good for how teams work and which practices go with better delivery | Run by Google Cloud, which sells related services. Mostly surveys, so it shows links between things and not causes | 2026-12-28 | 0 |
| [Superpowers](https://github.com/obra/superpowers) | agent development methods | Not reviewed yet |  | never | 0 |
| [Spec Kit](https://github.com/github/spec-kit) | agent development methods | GitHub's own open-source toolkit for writing a specification before the code. Good for how that method is meant to work, step by step | The project page gives no measured results, only links to articles by others. Its many stars show interest, not that it works. Add-ons from the community are listed without being checked | 2026-12-28 | 0 |
| [Martin Fowler](https://martinfowler.com/) | engineering practice | Signed articles by experienced engineers, mostly from Thoughtworks, with a long series on coding with AI. Good for clear explanations and honest accounts of what went wrong | Experience and opinion, so grade D unless an article measures something. The AI series calls its own impressions possibly incomplete and tentative. Thoughtworks sells consulting | 2026-12-28 | 0 |
| [Thoughtworks Radar](https://www.thoughtworks.com/radar) | engineering practice | Twice a year about 18 senior technologists rate tools and methods they met in client work, from Adopt to Caution. Good for spotting what teams really use and what to be careful with | The opinion of one consulting firm, so grade D. It says it does not try to cover the whole market, and old entries are not updated | 2026-12-28 | 0 |
| [Google SRE](https://sre.google/) | engineering practice | Not reviewed yet |  | never | 0 |
| [Software Engineering Institute](https://www.sei.cmu.edu/) | engineering practice | Not reviewed yet |  | never | 0 |
| [ACM SIGSOFT](https://www2.sigsoft.org/) | engineering practice | Not reviewed yet |  | never | 0 |
| [CNCF](https://www.cncf.io/) | cloud, security and governance | Not reviewed yet |  | never | 0 |
| [OpenSSF](https://openssf.org/) | cloud, security and governance | Not reviewed yet |  | never | 0 |
| [NIST](https://www.nist.gov/artificial-intelligence) | cloud, security and governance | The US government's measurement and standards institute. Good for shared terms and for its risk framework, which is free and not tied to a vendor | Its guidance is voluntary. The overview page says little about agents. A second version of the risk framework is a draft open for comments until 2027-02-08, so the 2023 version still stands | 2026-12-28 | 0 |
| [agentic.ai](https://agentic.ai) | leads only | Not reviewed yet | A directory of tools. Helps find things, never counts as evidence | never | 0 |
