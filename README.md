<div align="center">

![Professional Agentic Architect — 300 scenario questions, five timed exam forms, study guide](assets/readme/banner.svg)

[![Practice questions](https://img.shields.io/badge/practice_questions-300-4f46e5?style=flat-square)](exams/paa/questions.en.json)
[![Explained answers](https://img.shields.io/badge/answers-explained_for_every_option-0f766e?style=flat-square)](#how-every-question-works)
[![Timed exam](https://img.shields.io/badge/timed_exam-50_or_60_questions_·_120_min-f59e0b?style=flat-square)](practice/index.html)
[![Study guide](https://img.shields.io/badge/study_guide-5_domains-1e293b?style=flat-square)](guide_en.md)
[![Offline](https://img.shields.io/badge/works-offline-334155?style=flat-square)](#run-it-locally)

**A free, community-maintained study kit for the Google Cloud Professional Agentic Architect certification (PAA).**
300 scenario questions with explained answers, five non-overlapping 60-question mock exams at the real blueprint weights, a domain-by-domain study guide, and an offline practice lab that runs in your browser with no sign-up.

[**▶ Open the practice lab**](practice/index.html) · [**Read the study guide**](guide_en.md) · [**Browse the question bank**](exams/paa/questions.en.json) · [**Exam blueprint**](exams/paa/README.md)

</div>

> **Reading this on GitHub?** GitHub displays `practice/index.html` as source code. Clone or download the repository and open the file in your browser (see [Run it locally](#run-it-locally)), or turn on GitHub Pages with the included workflow (**Settings → Pages → Source: GitHub Actions**) to publish the lab at `https://<your-username>.github.io/professional-agentic-architect/`.

---

## What is in this repository

| Folder | What it contains |
| --- | --- |
| [`practice/`](practice/) | A single-file offline practice lab: practice mode, timed exam, review missed, flagged questions, per-domain readiness, dark mode. No build step, no dependencies, no tracking. |
| [`exams/paa/`](exams/paa/) | The 300-question bank (`questions.en.json`), a generated readable version (`practice.en.md`) and the domain blueprint. |
| [`guide_en.md`](guide_en.md) | The full study guide: exam mechanics, the five domains, service comparisons, architecture signals and common traps. |
| [`exams/questions.schema.json`](exams/questions.schema.json) | The JSON Schema the question bank follows. |
| [`utils/`](utils/) | Python 3 standard-library scripts: validate the bank (optionally checking every source URL), build the practice data file and regenerate `practice.en.md`. |
| [`.github/workflows/`](.github/workflows/) | CI that validates every question and checks all source links weekly, plus a workflow that publishes the lab to GitHub Pages. |

### A look at the practice lab

| Answer a question, then learn why every option is right or wrong | Pick a fixed form (A–E) or a random paper and set the timer |
| --- | --- |
| [![A practice question after answering: the correct option is green, the chosen wrong option is red, and every option has an explanation](assets/readme/practice-question.png)](practice/index.html) | [![Timed exam setup: Form A selected from five fixed 60-question forms, with a 300-question bank and blueprint-weighted domains](assets/readme/practice-exam.png)](practice/index.html) |
| **Finish a timed exam and see accuracy by domain** | **Track readiness across all 300 questions** |
| [![Exam results: 78% score, 39 of 50 correct, with a per-domain accuracy breakdown](assets/readme/practice-results.png)](practice/index.html) | [![Practice lab home: readiness stats for 300 questions, five domain cards with 40, 50, 100, 65 and 45 questions](assets/readme/practice-home.png)](practice/index.html) |

## Start in three steps

1. **Read the blueprint.** [The exam overview](exams/paa/README.md) maps the five domains and their weights so you know where to spend your time. Domain 3 (Developing custom agents) is a third of the exam.
2. **Practice on real scenario questions.** Open [`practice/index.html`](practice/index.html) in a browser. Every answer explains why each of the four options is right or wrong and links to the official documentation page it came from. Progress, flagged questions and exam history are saved in your browser's local storage.
3. **Sit a timed exam.** Choose one of five fixed 60-question forms (A–E, no shared questions) or a random 50-question, 60-question or full-bank (300) paper, at 120 or 60 minutes or untimed. Then review by domain and retry only what you missed. If you score below your target, read the matching section of [`guide_en.md`](guide_en.md) before retrying.

## Run it locally

The practice lab is a static page. Clone the repository and open it:

```bash
git clone <your-fork-or-clone-url> professional-agentic-architect
cd professional-agentic-architect
open practice/index.html        # macOS · use xdg-open on Linux or start on Windows
```

Or serve it:

```bash
python3 -m http.server 8080
# then visit http://localhost:8080/practice/
```

Everything works offline. The only external requests are the documentation links you choose to click.

## The exam

| | |
| --- | --- |
| **Certification** | Google Cloud Certified Professional Agentic Architect |
| **Exam code used here** | `paa` |
| **Format** | Two parts: Part 1 is a proctored multiple-choice exam delivered by Pearson; Part 2 is a set of hands-on labs in Google Skills that you are invited to after passing Part 1 |
| **Questions and time** | 50–60 multiple-choice questions in 2 hours |
| **Fee** | $200 (plus tax where applicable) |
| **Languages** | English, Japanese |
| **Validity** | 1 year |
| **Prerequisites** | None. Google recommends 3+ years building, testing, deploying and managing cloud solutions, including 1+ year building agentic solutions on Google Cloud |
| **Official guide** | [Professional Agentic Architect Certification exam guide (PDF)](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf) |
| **Official training** | [Professional Agentic Architect Certification learning path](https://www.skills.google/paths/4525) — and the companion GEAR paths: [Govern and Secure Enterprise Agents](https://www.skills.google/paths/4461), [Build High-Performance Multi-Agent Systems](https://www.skills.google/paths/4459), [Deploy Production Ready Agents](https://www.skills.google/paths/3802) |

A Google Cloud Certified Professional Agentic Architect designs and manages autonomous, AI-driven agentic workflows on Google Cloud. The role combines LLM application design, agent patterns, code, data integration, evaluation, deployment, security and cost awareness.

## Exam blueprint and question bank

Weights are taken from the official exam guide (effective November 2026). The bank is balanced to match them and is large enough for five non-overlapping 60-question exam forms.

| Domain | Weight | What it tests | Questions in the bank | Study guide |
| --- | ---: | --- | ---: | --- |
| **1. Building agents using low-code tools** | 13% | Workflow Builder and CX Agent Studio: pages, transition routes, event handlers, handoffs, triggers, system instructions, prompt templates. Connecting Gemini Enterprise to enterprise data and multimodal content. | 40 | [Section 1](guide_en.md#1-building-agents-using-low-code-tools-13-of-the-exam) |
| **2. Using coding agents for application development** | 17% | Configuring coding agents with MCP servers, skills and tool access; secure sandboxes (Cloud Workstations, GKE Agent Sandbox, Antigravity); refactoring, runtime optimization and vulnerability patching; Antigravity skills, plugins, hooks, rules, subagents; Agents CLI. | 50 | [Section 2](guide_en.md#2-using-coding-agents-for-application-development-17-of-the-exam) |
| **3. Developing custom agents** | 33% | Model selection; ADK agents, tools, callbacks, artifacts and plugins; sessions and Memory Bank; RAG, embeddings, vector search and Agent Retrieval; Agent Identity permissions; MCP, A2A and multi-agent orchestration. | 100 | [Section 3](guide_en.md#3-developing-custom-agents-33-of-the-exam) |
| **4. Evaluating and deploying agentic workflows** | 22% | Golden datasets, synthetic data, Gen AI evaluation service, custom autoraters, ADK evals; tool-trajectory and RAG quality metrics; continuous evaluation; Agent Runtime vs Cloud Run vs GKE; scaling, quotas, cost and observability. | 65 | [Section 4](guide_en.md#4-evaluating-and-deploying-agentic-workflows-22-of-the-exam) |
| **5. Securing and governing agentic workflows** | 15% | OAuth 2.0 for agent-to-tool calls, Agent Identity, Principal Access Boundary policies, Agent Gateway modes and IAP conditions, Agent Registry, Model Armor, human-in-the-loop guardrails, identity propagation. | 45 | [Section 5](guide_en.md#5-securing-and-governing-agentic-workflows-15-of-the-exam) |
| **Total** | **100%** | | **300** | |

### Five fixed exam forms

| | d1 | d2 | d3 | d4 | d5 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Each form (A, B, C, D or E) | 8 | 10 | 20 | 13 | 9 | 60 |
| All five forms | 40 | 50 | 100 | 65 | 45 | 300 |

Forms A–E never share a question: each form takes every fifth question within each domain. Together they use the whole bank. Take them in order for a 300-question review, or take one form at a time as a full mock exam. The random paper mode still samples 50, 60 or all 300 questions proportionally to the blueprint.

### How every question works

Each question follows the same structure, and the validator enforces it:

- **Scenario** — a realistic role, system, constraint and symptom. No trivia, no definitions to recite.
- **One best answer** among four plausible options; the other three are mistakes engineers actually make.
- **An explanation for every option** — why the right answer works, and the specific reason each distractor fails.
- **Official sources** — one to three links to Google Cloud documentation, ADK docs or the A2A/MCP specifications, with the section heading used. The validator fetches every URL; CI does it weekly so stale links surface quickly.
- **A verification date** and a **volatile** flag for answers that depend on a model name, limit, price or preview feature.

The bank is in [`exams/paa/questions.en.json`](exams/paa/questions.en.json); the schema is in [`exams/questions.schema.json`](exams/questions.schema.json). A readable version with answers is generated in [`exams/paa/practice.en.md`](exams/paa/practice.en.md).

## The practice lab

| Feature | What it does |
| --- | --- |
| **Practice mode** | Filter by domain, shuffle questions, submit an answer, read the full explanation, follow the source link, flag anything to revisit. Keyboard shortcuts: `1–4` or `A–D` answer, `Enter` next, `F` flag, arrows navigate. |
| **Timed exam** | Pick one of five fixed, non-overlapping 60-question forms (A–E), or a random paper of 50 questions, 60 questions or all 300 questions with optional domain filters. Set 120 minutes, 60 minutes or untimed. Fixed forms and random papers follow blueprint weights; answer options are shuffled. The countdown auto-submits, warns under five minutes, and the result shows score, time used and a per-domain breakdown. |
| **Review** | Review missed questions from practice, flagged questions, or the entire bank with explanations expanded. |
| **Readiness** | Per-domain accuracy, overall coverage, best exam score and the last ten exam attempts are stored locally in your browser. Nothing is sent anywhere. |
| **Themes and accessibility** | Light and dark themes, responsive layout, visible focus states, semantic controls, reduced-motion support, keyboard navigation. |

## Reading list

These are the official resources worth bookmarking. Each question links to the exact page it was written from.

**Start here**
- [Professional Agentic Architect exam guide (PDF)](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf)
- [Professional Agentic Architect learning path](https://www.skills.google/paths/4525)
- [Certification page and sample questions form](https://cloud.google.com/learn/certification/agentic-architect)

**Low-code and enterprise data**
- [Workflow Builder overview](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder) · [Triggers, steps and flow control](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/workflows)
- [CX Agent Studio](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio) · [Handoff rules](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/handoff)
- [Parse and chunk documents](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents) · [Prepare third-party data](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/prepare-data)

**Coding agents**
- [Antigravity documentation](https://antigravity.google/docs) · [MCP](https://antigravity.google/docs/mcp) · [Permissions](https://antigravity.google/docs/permissions) · [Terminal sandbox](https://antigravity.google/docs/sandbox/)
- [Cloud Workstations for coding agents](https://docs.cloud.google.com/workstations/docs/agent-optimized-development)
- [Agent Sandbox on GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/machine-learning/agent-sandbox)
- [Agents CLI](https://google.github.io/agents-cli/) · [Agents CLI evaluation guide](https://google.github.io/agents-cli/guide/evaluation/)

**Agents, data and orchestration**
- [Agent Development Kit](https://adk.dev/) · [ADK workflows](https://adk.dev/workflows/) · [Graph routes](https://adk.dev/graphs/routes) · [Callbacks](https://adk.dev/callbacks/types-of-callbacks) · [MCP tools](https://adk.dev/tools-custom/mcp-tools/advanced)
- [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime) · [Runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)
- [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions) · [Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank)
- [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) · [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview) · [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/grounding)
- [Agent2Agent protocol](https://a2a-protocol.org/latest/) · [Multi-agent AI system architecture](https://docs.cloud.google.com/architecture/multiagent-ai-system)

**Evaluation and operations**
- [Agent evaluation on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation)
- [Gen AI evaluation service: datasets](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset) · [Judge model configuration](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model)
- [ADK evaluation](https://adk.dev/evaluate/) · [Cloud Trace](https://docs.cloud.google.com/trace/docs/overview)
- [Optimize and scale Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale)

**Security and governance**
- [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)
- [Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview)
- [Agent Identity overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview)
- [IAM Unified Access Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)
- [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)
- [Principal access boundary policies](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)

## How to read a question

Many of these questions are compact on purpose: the right answer often turns on one phrase in the scenario, and facts an engineer would normally confirm (traffic volume, exact budget, whether a tool is read-only) are left out. Train the habit, not just the content:

- **Find the deciding phrase.** "No application code changes", "validate before enforcing", "lowest infrastructure cost", "deterministic routing", "the data never leaves the VPC".
- **Pick the proportionate fix.** The right option usually fixes the root cause with the least new machinery: a managed setting, a native control, or a standard protocol before custom glue.
- **Separate guidance from guarantees.** A prompt or system instruction shapes model behavior; it does not enforce a rule. If something must always hold, the answer is a platform control: gateway policy, IAM, Model Armor, validation code, or human approval.
- **Check every constraint.** The correct option satisfies all of them. A cheaper model that breaks data residency, or a stricter rollout that blocks live trades, fails the scenario.
- **Learn the trap.** Read all four explanations, not just the right one. Distractors reuse the misconceptions that the real exam tests.

## Repository layout

```text
.
├── README.md
├── CONTRIBUTING.md
├── LICENSE                      # CC BY-NC 4.0 for the content
├── LICENSE-CODE                 # MIT for the scripts and practice app
├── guide_en.md                  # Assembled study guide
├── index.html                   # Redirect to practice/ on GitHub Pages
├── assets/readme/               # Banner and practice lab screenshots
├── practice/
│   ├── index.html               # Offline practice lab (single file)
│   └── data.js                  # Generated from exams/paa/questions.en.json
├── exams/
│   ├── README.md                # Question format and validation
│   ├── questions.schema.json
│   └── paa/
│       ├── README.md            # Exam blueprint and study plan
│       ├── questions.en.json    # Source of truth: 300 questions
│       └── practice.en.md       # Generated readable version
├── utils/
│   ├── validate_questions.py    # Schema, consistency and URL checks
│   └── build_practice.py        # Builds practice/data.js and practice.en.md
└── .github/workflows/           # Weekly validation and GitHub Pages deploy
```

## Contributing

Corrections, sharper explanations, new questions and additional translations are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) first.

```bash
python3 utils/validate_questions.py --urls   # schema + every source URL
python3 utils/build_practice.py              # refresh data.js and practice.en.md
```

- **Found a wrong answer?** Open an issue with the "Wrong answer" template. Include the question id and the documentation page that contradicts it.
- **Adding a question:** write it from public official documentation, verify the link and section heading, and make sure it is not a recalled exam item.
- **Never submit a question from a real exam, a braindump or an official practice test.** Questions recalled from live exams are not accepted and will be removed.

## License

- The study guide, practice questions and generated files are licensed under [Creative Commons Attribution-NonCommercial 4.0 International](LICENSE) (CC BY-NC 4.0). Share and adapt them for non-commercial use, such as your own study, a study group or a free course, with attribution.
- The scripts in `utils/` and the practice app in `practice/` are licensed under the [MIT License](LICENSE-CODE).

## Disclaimer

This is an independent, unofficial community project. It is not affiliated with, sponsored by or endorsed by Google. Google Cloud, Gemini, Agent Platform, Agent Gateway, Agent Registry, Antigravity and other marks are trademarks of Google LLC. Certification details, product names and features change; always confirm the current [official exam guide](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf) and product documentation before relying on any detail here.
