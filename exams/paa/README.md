# Professional Agentic Architect (`paa`)

Google Cloud Certified Professional Agentic Architect study materials: blueprint, 300-question bank and study plan.

## What the certification covers

A Professional Agentic Architect designs and manages autonomous, AI-driven agentic workflows on Google Cloud. The exam assesses five areas:

| Domain | Weight | Sub-objectives |
| --- | ---: | --- |
| **1. Building agents using low-code tools** | ~13% | 1.1 Configure agentic workflows and behavior in Workflow Builder and CX Agent Studio (pages, transition routes, event handlers, system instructions, prompt templates). 1.2 Connect enterprise data to Gemini Enterprise (proprietary data, Agent Search, multimodal ingestion). |
| **2. Using coding agents for application development** | ~17% | 2.1 Use coding agents effectively: MCP servers, custom skills, tool access, secure sandboxes, refactoring, runtime optimization, vulnerability patching. 2.2 Customize coding agents: skills, plugins, extensions, hooks, rules, subagents in Antigravity; Agents CLI to build, scale, govern and optimize agents. |
| **3. Developing custom agents** | ~33% | 3.1 Model selection, ADK, sessions and memory, skills and plugins. 3.2 RAG, embeddings, vector retrieval, Agent Identity permissions, Agent Registry and MCP servers. 3.3 MCP and A2A, multi-agent workflows and orchestration. |
| **4. Evaluating and deploying agentic workflows** | ~22% | 4.1 Test sets and golden data, evaluation pipelines, ADK evals, Gen AI evaluation service, custom autoraters, response and retrieval quality. 4.2 Runtime selection, deployment, scaling, troubleshooting, monitoring and cost. |
| **5. Securing and governing agentic workflows** | ~15% | 5.1 OAuth 2.0 for tools, Agent Identity, Principal Access Boundary policies, Agent Gateway, Agent Registry, Model Armor. 5.2 Safety frameworks and guardrails, human-in-the-loop, secure data access and identity propagation. |

Source: [Professional Agentic Architect exam guide](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf) (effective November 2026).

## Exam facts

| | |
| --- | --- |
| Format | Part 1: proctored multiple-choice exam (Pearson). Part 2: hands-on labs in Google Skills, offered after passing Part 1 |
| Length | 2 hours |
| Questions | 50–60 multiple choice |
| Fee | $200 plus tax where applicable |
| Languages | English, Japanese |
| Validity | 1 year |
| Prerequisites | None; Google recommends 3+ years of cloud experience including 1+ year building agentic solutions on Google Cloud |

Official preparation resources: the [Professional Agentic Architect Certification learning path](https://www.skills.google/paths/4525) and the GEAR paths [Govern and Secure Enterprise Agents](https://www.skills.google/paths/4461), [Build High-Performance Multi-Agent Systems](https://www.skills.google/paths/4459) and [Deploy Production Ready Agents](https://www.skills.google/paths/3802).

## In-scope tools

Agent Development Kit (ADK), Agent Gateway, Agent Identity, Agent Registry, Agent Retrieval and Vector Search, Agent Runtime (formerly Agent Engine), Agent Search (formerly Vertex AI Search), Agent2Agent (A2A), Agents CLI in Agent Platform, Antigravity (CLI, SDK, App), BigQuery, Cloud Run, Cloud SQL, Cloud Storage, Firestore, Gemini Enterprise, Gemini LLMs, Gen AI evaluation service, Cloud Logging and Cloud Trace, Google Kubernetes Engine (GKE), Memorystore for Redis, Model Armor, Model Context Protocol (MCP) servers, Model Garden, RAG Engine, Sensitive Data Protection, Skill Registry, Workflow Builder (formerly Agent Designer).

## Question bank

`questions.en.json` holds 300 questions, balanced to the blueprint: d1 = 40, d2 = 50, d3 = 100, d4 = 65, d5 = 45. Every question has a scenario, four options, an explanation for each option, official sources, a verification date and a volatility flag.

### Five fixed exam forms

The bank is sized so the practice lab can serve **five non-overlapping 60-question forms (A–E)** at the blueprint weights. Each form takes every fifth question of each domain, so the five forms together use all 300 questions exactly once.

| | d1 | d2 | d3 | d4 | d5 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Each form (A, B, C, D or E) | 8 | 10 | 20 | 13 | 9 | 60 |
| All five forms | 40 | 50 | 100 | 65 | 45 | 300 |

Forms are derived from the bank, not stored separately: if the number of questions per domain changes, form sizes change with it, and the lab falls back to random papers if the bank does not hold five complete forms. Random papers remain available and sample proportionally to blueprint weights at 50, 60 or all 300 questions.

| File | Purpose |
| --- | --- |
| [`questions.en.json`](questions.en.json) | Source of truth |
| [`practice.en.md`](practice.en.md) | Generated readable version with answers and explanations |
| [`../questions.schema.json`](../questions.schema.json) | JSON Schema |
| [`../README.md`](../README.md) | Format, validation and contribution workflow |

Validate and rebuild after any edit:

```bash
python3 utils/validate_questions.py --urls
python3 utils/build_practice.py
```

## Study plan

A four-week plan that fits around a full-time job. Adjust the pace to your starting point.

| Week | Focus | What to do |
| --- | --- | --- |
| 1 | Domains 1 and 2 | Read [guide sections 1 and 2](../../guide_en.md). Do every d1 and d2 question in practice mode. Build one small Workflow Builder or CX Agent Studio agent and one Antigravity session with an MCP server and a rule or skill. |
| 2 | Domain 3, part 1 (3.1–3.2) | Read guide section 3. Build an ADK agent with a FunctionTool, callbacks and a session service. Deploy it to Agent Runtime with managed sessions and Memory Bank. Create a RAG Engine or Agent Search data store with the layout parser and chunking. |
| 3 | Domain 3, part 2 (3.3) and Domain 4 | Build a two-agent ADK workflow (graph or Workflow class) with a JoinNode and an `output_key`. Expose one agent over A2A and call one remote MCP server. Create an evalset, run `adk eval`, and run a Gen AI evaluation report with a custom autorater. Read guide section 4. |
| 4 | Domain 5 and exam rehearsal | Read guide section 5. Configure a Model Armor template, an Agent Gateway egress policy in dry-run, and a PAB policy in a sandbox project. Take two timed 60-question exams. Review every missed question by domain and re-read the linked source. |

### Exam-day habits

- Read the last sentence of the scenario first, then the constraints. Underline words like *only*, *without code changes*, *before enforcing*, *minimum cost*, *deterministic*.
- If two options both seem to work, one violates a constraint or adds unnecessary machinery. Managed native capability usually beats custom glue unless the scenario demands the custom path.
- Prompts and system instructions guide behavior; they do not enforce it. Look for the platform control when the scenario uses words like *never*, *ensure*, *enforce*, *guarantee*.
- Watch for wrong-layer answers: VPC Service Controls for content filtering, sticky sessions for durable state, Cloud Armor for agent tool governance, MCP for agent-to-agent delegation.
- Do not leave blanks. Mark uncertain items, answer them with your best elimination, and use the review screen before submitting.

## Question status

`status` is `ai-checked` when the sources were fetched and the claims were checked by an AI reviewer, and `verified` after a human re-checked the question against the source. `volatile: true` marks answers that depend on model names, limits, prices or preview features.

Found an error? Open an issue with the "Wrong answer" template and include the question id and the page that contradicts it.
