# Google Cloud Professional Agentic Architect — Practice questions

100 questions with explained answers. Generated from `exams/paa/questions.en.json`.

| Domain | Weight | Questions |
| --- | ---: | ---: |
| Building agents using low-code tools (`d1`) | 13% | 13 |
| Using coding agents for application development (`d2`) | 17% | 17 |
| Developing custom agents (`d3`) | 33% | 33 |
| Evaluating and deploying agentic workflows (`d4`) | 22% | 22 |
| Securing and governing agentic workflows (`d5`) | 15% | 15 |

## d1 — Building agents using low-code tools

### paa-001 · 1.2

You are ingesting custom table-heavy PDF reports and image-based infographics from Cloud Storage into Gemini Enterprise for an agentic workflow. You want to improve the accuracy and groundedness of the agent's reasoning over complex tables and hierarchical text blocks, and you want to avoid external pre-processing algorithms.

**What should you do?**

- **A.** Create the data store with the default digital parser enabled.
- **B.** Configure the data store to use the Document AI layout parser. ✅
- **C.** Flatten the PDFs into low-resolution image files and route them through the Cloud Vision API.
- **D.** Deploy a custom Document AI extractor and stream the structured JSON output into BigQuery.

**Answer: B**

**Why:**

- **A:** The digital parser extracts machine-readable paragraph text but does not recognize tables, lists, or document hierarchy, so reasoning over table-heavy and structured content degrades.
- **B:** The layout parser detects paragraphs, tables, lists, titles, and headings, and preserves document hierarchy for content-aware chunking and retrieval. It can be enabled during data store creation through the layout parsing configuration.
- **C:** Converting documents to low-resolution images and raw OCR strips layout relationships and column-and-row structure, which hurts table reasoning and adds external pre-processing.
- **D:** A custom extractor can work, but it bypasses the managed ingestion, chunking, and retrieval pipeline and adds operational complexity when a native parser is available.

**Sources:**

- [Layout parser](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)
- [Unstructured data](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/prepare-data)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d3 — Developing custom agents

### paa-002 · 3.1

You are designing an agentic workflow that summarizes and extracts specific entities from highly classified legal contracts. Model execution and data processing must occur entirely on compute resources running inside your dedicated VPC. The extraction task is narrow, well-defined, and requires rapid inference with minimal infrastructure cost.

**What should you do?**

- **A.** Deploy Gemma 4 2B from Model Garden to a private Agent Platform endpoint in your VPC. ✅
- **B.** Deploy Gemma 4 31B from Model Garden to a private Agent Platform endpoint in your VPC.
- **C.** Configure VPC Service Controls around the perimeter and call the latest managed Gemini Flash API.
- **D.** Redact the contracts with Sensitive Data Protection and send the sanitized text to the latest managed Gemini Pro API.

**Answer: A**

**Why:**

- **A:** Open-weight small language models deployed to a private endpoint keep data on compute inside your VPC, and a small model fits a narrow extraction task with fast inference and low infrastructure cost.
- **B:** A 31B model requires multi-GPU infrastructure, which violates the lowest-cost constraint for a narrow task.
- **C:** VPC Service Controls constrain data movement between services, but a managed SaaS API still processes the content outside your dedicated VPC compute.
- **D:** A managed API violates the VPC-exclusive compute mandate, and redacting the entities removes the information the agent is supposed to extract.

**Sources:**

- [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)
- [Private Service Connect endpoint](https://codelabs.developers.google.com/codelabs/terraform-python-vertexai-psc)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-003 · 3.1

You are deploying a stateful ADK Python agent that manages multi-turn conversations. Locally the app uses the default AdkApp runner with InMemorySessionService. In a load-balanced, multi-instance production deployment, users lose context because session state and interaction history are not shared across instances. You need reliable persistence across scaled instances with minimal overhead.

**What should you do?**

- **A.** Update the ADK runner to use VertexAiSessionService configured with an Agent Runtime instance ID. ✅
- **B.** Enable HTTP session affinity on the load balancer so each user returns to the same instance.
- **C.** Add PreloadMemoryTool to the agent so previous turns are loaded into every request.
- **D.** Implement a custom RedisSessionService backed by Memorystore for Redis and pass it to the AdkApp constructor.

**Answer: A**

**Why:**

- **A:** VertexAiSessionService stores session state and event history in managed Agent Platform Sessions, so every instance reads the same source. An AdkApp deployed to Agent Runtime is connected to managed sessions automatically.
- **B:** Sticky sessions are not durable. An instance restart, scale-in event, or failed health check permanently loses the session state held on that instance.
- **C:** PreloadMemoryTool works with long-term memory such as facts and preferences across conversations. It does not persist the short-term, multi-turn event history owned by the session service.
- **D:** A custom Redis-backed session service can work, but it adds custom code, infrastructure, and networking to maintain, which is the opposite of minimum overhead when managed sessions exist.

**Sources:**

- [Set up the ADK runner](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk)
- [Manage sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d4 — Evaluating and deploying agentic workflows

### paa-004 · 4.1

You are preparing to evaluate a newly developed human resources benefits agent. The test data must include adversarial inputs, ambiguous queries, and out-of-domain questions so you can check graceful failure. You want to generate this test set at scale from your existing HR policy documents while minimizing manual effort.

**What should you do?**

- **A.** Process the HR policy documents with the Document AI layout parser and use the raw extracted text chunks as the evaluation prompts.
- **B.** Query Cloud Logging for the most frequent prompts from the past 30 days and export them to a BigQuery table as the baseline test set.
- **C.** Configure Model Armor to dynamically inject synthetic adversarial prompts into the production traffic stream.
- **D.** Use the Gen AI evaluation service to synthetically generate a golden dataset of diverse prompts and ideal responses from the HR policy documents. ✅

**Answer: D**

**Why:**

- **A:** Raw document chunks are not conversational prompts and do not simulate realistic user interactions or test ambiguity, adversarial behavior, or out-of-domain handling.
- **B:** Production logs mostly contain routine, happy-path questions and will miss the adversarial, ambiguous, and out-of-domain cases the evaluation specifically needs.
- **C:** Model Armor is a security filter, not a test generator, and injecting adversarial traffic into production is unsafe.
- **D:** The Gen AI evaluation service can synthesize question-answer pairs, including edge cases and adversarial or out-of-domain prompts, from source documents at scale.

**Sources:**

- [Evaluation datasets](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)
- [Prepare your evaluation dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d5 — Securing and governing agentic workflows

### paa-005 · 5.1

You are configuring security and governance for an enterprise financial advisor agent on Gemini Enterprise Agent Platform. The agent queries internal portfolio databases and calls external stock exchange APIs through MCP servers. You must establish centralized traffic monitoring and govern outbound agent interactions with Agent Gateway, validating policies safely before enforcement.

**What should you do?**

- **A.** Configure Agent Gateway in Client-to-Agent mode and route outbound requests through a NAT gateway with Model Armor in strict enforcement mode.
- **B.** Configure Cloud NAT and Cloud Armor in preview mode on the backend subnet, and create an ingress rule for the external stock exchange APIs.
- **C.** Configure Agent Gateway in Agent-to-Anywhere mode with default-deny IAM rules and Pub/Sub sinks to capture blocked request payloads during rollout.
- **D.** Configure Agent Gateway in Agent-to-Anywhere mode associated with your regional Agent Registry, deploy the IAP authorization extension in dry-run mode, and review audit logs before enforcing IAM policies. ✅

**Answer: D**

**Why:**

- **A:** Client-to-Agent mode governs inbound calls from client applications to agents. It does not govern outbound calls from agents to external stock exchange APIs or MCP servers.
- **B:** Cloud Armor protects inbound HTTP(S) load-balanced traffic and VPC Service Controls define data perimeters. Neither provides Agent Gateway egress policy for agent tool calls.
- **C:** Default-deny rules enforced immediately would block legitimate trade calls during rollout, which violates the requirement to validate policies without risking service disruption.
- **D:** Agent-to-Anywhere mode intercepts outbound agent traffic, and linking the gateway to the regional Agent Registry makes registered destinations governable. IAP dry-run mode (iamEnforcementMode: DRY_RUN, called Audit-only in the console) logs authorization decisions without blocking traffic, so policies can be validated in Cloud Logging first.

**Sources:**

- [Set up Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)
- [Dry-run and enforcement modes across controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d1 — Building agents using low-code tools

### paa-006 · 1.1

You are building a virtual tutor agent in Customer Experience Agent Studio (CX Agent Studio). The system instructions require every response to include an affirmation, a hint, and a follow-up question, with varied hint phrasing across student attempts on the same problem. In testing, fewer than half of the responses contain all three required components.

**What should you do?**

- **A.** Add parameter-filling rules to the system instructions and split the workflow across separate pages joined by conditional transition routes.
- **B.** Set temperature and top-p to zero and configure prompt templates with static response placeholders.
- **C.** Add strict structural guardrails and route output through a Model Armor filter for response validation.
- **D.** Add chain-of-thought planning steps to the system instructions and configure prompt templates with few-shot examples of the three-part response. ✅

**Answer: D**

**Why:**

- **A:** Splitting response components across pages and transition routes produces separate turns or message events instead of one cohesive three-part reply.
- **B:** Greedy decoding with zero temperature and top-p makes output deterministic, which conflicts with the requirement for varied hint phrasing across attempts.
- **C:** Model Armor is a safety filter for prompt injection, sensitive data, and harmful content. It does not assemble or enforce a multi-part tutoring response format.
- **D:** Instructing the model to plan the affirmation, hint, and follow-up before writing the answer, reinforced by few-shot examples that show the full three-part structure, improves format adherence while non-zero sampling keeps hint phrasing varied.

**Sources:**

- [System instructions](https://docs.cloud.google.com/gemini/platform/models/prompts/system-instruction-introduction)
- [Best practices](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d2 — Using coding agents for application development

### paa-007 · 2.1

Your organization's software engineers use autonomous coding agents in Antigravity to refactor legacy codebases and run automated unit tests. During one run, an agent executed a script that tried to read sensitive credentials from the developer's home directory and modify host OS files. You must prevent coding agents from altering developer machines while keeping centralized security controls.

**What should you do?**

- **A.** Configure Cloud Workstations with custom container images inside your private network. ✅
- **B.** Configure Antigravity to run agent test suites inside local Docker containers on developer laptops.
- **C.** Grant the coding agent a dedicated non-privileged user account on the developer's local OS.
- **D.** Deploy the coding agent to a Compute Engine VM instance configured with Shielded VM protections.

**Answer: A**

**Why:**

- **A:** Cloud Workstations moves execution off developer laptops into managed, containerized environments inside your private network. Administrators centrally control images, network access, and IAM, while local credentials and host files remain out of reach.
- **B:** Local containers still depend on each laptop's configuration, lack centralized security governance, and leave the host exposed to container escapes or misconfiguration.
- **C:** A separate local OS account adds management overhead on every laptop, is not centrally governed, and does not provide a strong execution sandbox.
- **D:** Shielded VM protections defend boot integrity and firmware on a VM. They do not provide a centrally managed developer workstation experience or sandbox the agent workspace from host files.

**Sources:**

- [Code execution sandbox](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview)
- [Prompt injection risk](https://docs.cloud.google.com/data-agent-kit/prompt-injection-risk)
- [Agent-optimized development](https://docs.cloud.google.com/workstations/docs/agent-optimized-development)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d4 — Evaluating and deploying agentic workflows

### paa-008 · 4.1

You are deploying an agent that generates marketing content. You must evaluate its output against a highly specific, proprietary brand voice rubric that is unique to your organization.

**What should you do?**

- **A.** Use EvalTask in the Google Cloud SDK to compute lexical overlap metrics such as ROUGE and BLEU against reference responses.
- **B.** Use the Gen AI evaluation service with prebuilt pointwise metrics such as instruction following and coherence to score the responses.
- **C.** Use the Gen AI evaluation service to define a custom autorater that evaluates responses against your proprietary brand rubric. ✅
- **D.** Use ADK evaluation tooling to write deterministic assertions that evaluate the exact natural language output.

**Answer: C**

**Why:**

- **A:** ROUGE and BLEU measure lexical overlap against fixed reference text and cannot assess brand voice, tone, or style.
- **B:** Prebuilt model-based metrics use Google-defined rubrics and cannot encode organization-specific brand standards.
- **C:** A custom autorater uses an LLM judge prompted with your own rubric, which fits subjective, domain-specific criteria that standard metrics cannot capture.
- **D:** Deterministic ADK assertions suit tool-call order and exact strings, but natural-language marketing copy varies and cannot be judged with fixed equality checks.

**Sources:**

- [Custom autoraters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval)
- [Evaluation metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d5 — Securing and governing agentic workflows

### paa-009 · 5.1

Your organization operates a decentralized fleet of autonomous customer service agents across multiple Google Cloud projects. Different engineering teams build and deploy them with diverse runtimes and models. You need to monitor total API traffic volume, identify which specific agent instance and version handles each incoming user request, and enforce uniform telemetry across all projects.

**What should you do?**

- **A.** Deploy an Application Load Balancer with Cloud Armor and export HTTP access logs to BigQuery.
- **B.** Register all agents in a central Agent Registry and enable Data Access audit logs for registry read events.
- **C.** Configure Agent Identity for each agent and track execution telemetry using principal access boundary IAM policy logs.
- **D.** Route all client traffic through a centralized Agent Gateway. ✅

**Answer: D**

**Why:**

- **A:** An Application Load Balancer with Cloud Armor routes HTTP traffic and exports generic access logs, but it is not aware of agent identity, agent version, or agentic protocols such as MCP without custom payload parsing.
- **B:** Agent Registry is a discovery and governance catalog. Registry read audit logs track catalog lookups, not live user request traffic or execution volume by agent version.
- **C:** Agent Identity and principal access boundary policies control and log authorization scope. They are not an API traffic monitoring plane and do not attribute inbound request volume to agent versions.
- **D:** Agent Gateway is the centralized enforcement and telemetry point for client-to-agent traffic. It routes requests across projects and emits unified request metrics and logs, including which agent and version handled each call, without changes to backend agents or clients.

**Sources:**

- [Key benefits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)
- [Governed access paths](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d3 — Developing custom agents

### paa-010 · 3.3

You are building a multi-agent system with Agent Development Kit (ADK) on Agent Runtime. Two research subagents must execute in parallel to collect market data, followed by a synthesis subagent that combines the findings into a single response for the user. You want deterministic orchestration and consistent state passing using standard ADK patterns.

**What should you do?**

- **A.** Configure a collaborative workflow with a root LlmAgent that exposes all three subagents as AgentTool instances using mode="task", and set output_key on each tool definition.
- **B.** Configure a dynamic workflow with a root @node agent that discovers and invokes the subagents, and write intermediate findings to session state through custom ToolContext callbacks.
- **C.** Configure an ADK Graph Workflow that fans out from START to both research subagents, joins their outputs with a JoinNode, and routes the combined output to the synthesis subagent, using output_key on the research subagents to populate session state. ✅
- **D.** Configure an ADK Graph Workflow with a RequestInput human-in-the-loop node after the research subagents so the user can synthesize the findings.

**Answer: C**

**Why:**

- **A:** Exposing subagents as AgentTool instances delegates orchestration to an LLM planner, which decides non-deterministically whether and when to invoke each tool. output_key is configured on the subagent definition, not on the tool exposure.
- **B:** Dynamic workflow nodes fit topologies that cannot be known before input arrives. A fixed parallel fan-out and gather does not need dynamic discovery or custom ToolContext state callbacks.
- **C:** A graph workflow models the static parallel fan-out and JoinNode barrier explicitly. Both research agents write to session state with output_key, and the synthesis agent runs only after both branches finish.
- **D:** A RequestInput node pauses the workflow for a person and hands synthesis to the user, which violates the requirement for automated multi-agent synthesis.

**Sources:**

- [Graph workflows](https://adk.dev/workflows/graphs/)
- [Workflow patterns](https://adk.dev/workflows/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d5 — Securing and governing agentic workflows

### paa-011 · 5.2

You are designing an automated troubleshooting agent that ingests raw error logs from a customer-facing website where users can post comments. The agent diagnoses runtime failures and executes remediation tools. A design review finds two problems: attackers can place malicious payloads in comments that end up in logs, and the agent can execute destructive infrastructure changes without intermediate verification.

**What should you do?**

- **A.** Configure Gemini model safety settings to block prompt injection and use Agent Gateway egress policies to limit outgoing remediation requests.
- **B.** Implement a Workflow Builder safety filter to redact unverified log entries and use Cloud Run triggers to require operator validation after tool execution.
- **C.** Integrate Model Armor to inspect incoming log payloads for prompt injection, and configure human-in-the-loop approval workflows before high-risk remediation tools execute. ✅
- **D.** Deploy Agent Gateway rules to sanitize prompt context windows and write system instructions directing the model to ignore executable commands in stack traces.

**Answer: C**

**Why:**

- **A:** Model safety settings target harmful content categories rather than indirect prompt injection in untrusted data logs. Egress network policy alone also does not stop an authorized destructive tool call from running.
- **B:** Generic redaction does not reliably detect indirect injection embedded in valid stack traces, and validation after execution is too late to prevent the destructive change.
- **C:** Model Armor inspects untrusted inputs and tool payloads for prompt injection and other content risks, while a human approval gate prevents high-impact tools from running until an operator confirms the action.
- **D:** Agent Gateway does not semantically sanitize prompt context, and prompt instructions alone are not a reliable control against adversarial payloads in untrusted data.

**Sources:**

- [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)
- [Configure Model Armor on a gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)
- [Agentic AI design patterns](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d1 — Building agents using low-code tools

### paa-012 · 1.2

You are building a technical support agent with Gemini Enterprise Agent Platform for internal field engineers. Responses must be grounded strictly in internal proprietary equipment manuals, with minimal hallucination and maximal accuracy.

**What should you do?**

- **A.** Convert the proprietary manuals into structured JSON arrays and inject them into system_instructions.
- **B.** Implement a retrieval tool in the agent's configuration and point the vertex_ai_search parameter to the resource path of your Agent Search data store. ✅
- **C.** Enable the googleSearch tool in the agent's runtime setup.
- **D.** Export the proprietary manuals to a relational database and define a custom Python FunctionTool to fetch document snippets.

**Answer: B**

**Why:**

- **A:** Packing large manuals into system instructions consumes the context window, inflates token cost on every request, and does not scale as the corpus grows.
- **B:** The native retrieval tool with VertexAISearch grounds responses in your indexed Agent Search data store. Retrieval and ranking happen in the managed grounding path, keeping answers tied to internal sources.
- **C:** Google Search grounds responses in public web content, not proprietary internal manuals.
- **D:** A custom database tool is possible, but it gives up managed semantic retrieval and requires custom querying, pagination, and context-window management.

**Sources:**

- [Grounding with Vertex AI Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/grounding)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d3 — Developing custom agents

### paa-013 · 3.3

A supervisor agent built with ADK must coordinate specialized subagents built by different teams using different languages and frameworks. You need language-agnostic interoperability and secure collaboration without exposing each subagent's internal session or context database.

**What should you do?**

- **A.** Implement MCP using McpToolset on the supervisor agent to execute internal JSON-RPC calls to the subagents.
- **B.** Expose the subagents over HTTPS using the Agent2Agent (A2A) protocol and have the supervisor agent interact with them as remote A2A agents. ✅
- **C.** Have every agent bypass the application layer and share a centralized TaskStore Spanner database to exchange state.
- **D.** Deploy all subagents in one monolithic container and use in-process function calls.

**Answer: B**

**Why:**

- **A:** MCP standardizes how models and agents connect to tools and data sources. It is not the protocol for delegating tasks to independent agents that manage their own lifecycles.
- **B:** A2A is an open protocol for communication and task delegation between independent agents. ADK can wrap a remote A2A endpoint so the supervisor calls it through a standard pathway without sharing internal state.
- **C:** A shared database tightly couples independently deployed agents, exposes internal state, and requires custom polling and schema coordination instead of a standard protocol.
- **D:** A monolith removes the network boundary but defeats independent deployments, language flexibility, and team ownership.

**Sources:**

- [A2A agents on Cloud Run](https://docs.cloud.google.com/run/docs/ai/a2a-agents)
- [Agent2Agent Protocol](https://a2a-protocol.org/latest/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-014 · 3.1

You are deploying a custom Python AI assistant built with ADK. You want maximum developer velocity: deploy the agent code with minimal infrastructure plumbing while getting built-in, managed session history and long-term memory persistence.

**How should you deploy this agent?**

- **A.** Deploy the agent to Agent Runtime using Agent Platform Sessions and Agent Platform Memory Bank. ✅
- **B.** Deploy the agent on Cloud Run and attach a Bigtable instance to manage session history.
- **C.** Deploy the agent on Cloud Run and configure a BigQuery table to log and retrieve session messages.
- **D.** Package the agent in a container, deploy it to GKE, and connect Agent Platform Sessions and Memory Bank.

**Answer: A**

**Why:**

- **A:** Agent Runtime is the managed runtime for ADK agents. Its AdkApp integration uses Agent Platform Sessions and Memory Bank by default, so the developer does not provision or operate state infrastructure.
- **B:** Bigtable requires custom schema and read/write logic for conversation state, which is exactly the infrastructure plumbing the scenario asks to avoid.
- **C:** Using BigQuery as a session store means writing custom retrieval and state-management code and adds latency; it is not a built-in session primitive.
- **D:** GKE adds cluster operations and custom wiring. Although Sessions and Memory Bank can be used from GKE, it is not the minimal-plumbing path that Agent Runtime provides.

**Sources:**

- [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime)
- [Manage sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d5 — Securing and governing agentic workflows

### paa-015 · 5.2

You are building a customer support agent. Corporate governance requires that the agent never expose users' personally identifiable information (PII) in its responses. You must enforce this guardrail without modifying the agent's application code.

**How should you configure this governance?**

- **A.** Update the agent's system prompt with strict negative instructions forbidding the generation of PII.
- **B.** Create a Model Armor policy configured with Sensitive Data Protection and attach the policy to the agent's configuration. ✅
- **C.** Deploy the agent in a VPC Service Controls perimeter and configure an egress rule that drops HTTP responses containing PII.
- **D.** Configure an Agent Gateway routing rule that sends traffic through a custom Cloud Run webhook performing regex matching for PII.

**Answer: B**

**Why:**

- **A:** System prompt instructions are probabilistic and can be bypassed or simply ignored. They are not an enforcement control.
- **B:** Model Armor integrates Sensitive Data Protection filters for prompts and responses and can be attached at the platform layer, so enforcement happens without application code changes.
- **C:** VPC Service Controls limits data movement across service boundaries. It does not inspect response text for PII.
- **D:** A custom regex webhook is brittle and requires external code, which the requirement explicitly excludes.

**Sources:**

- [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)
- [Configure Model Armor on a gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d4 — Evaluating and deploying agentic workflows

### paa-016 · 4.2

A production multi-agent system on Gemini Enterprise Agent Platform has a supervisor agent delegating to specialized subagents and remote MCP tools. Ambiguous user requests sometimes send the supervisor into non-terminating reasoning loops that raise latency and token cost. You need an automated runtime safeguard and granular telemetry that separates model reasoning time from tool execution time.

**What should you do?**

- **A.** Configure Cloud Monitoring alert policies on endpoint request duration and add exponential backoff retries to downstream tool clients.
- **B.** Set a max_llm_calls limit in the ADK RunConfig (or an equivalent step limit on the orchestrator) and enable OpenTelemetry tracing to inspect call_llm and execute_tool spans in Cloud Trace. ✅
- **C.** Enable Gemini context caching on shared system instructions and deploy Cloud Profiler agents to inspect runtime process memory.
- **D.** Apply sliding-window session truncation and export logs to BigQuery for post-hoc SQL analysis of reasoning loops.

**Answer: B**

**Why:**

- **A:** Alerts only notify after latency crosses a threshold and do not stop a running loop. Client retries add load and latency without resolving repeated model prompts.
- **B:** A max_llm_calls limit (500 by default in ADK RunConfig) caps the model calls a single run can make and stops runaway loops. OpenTelemetry traces emit separate model and tool spans, so reasoning latency and tool latency can be compared in Cloud Trace.
- **C:** Context caching lowers input-token cost for repeated prefixes and does not stop a loop. Cloud Profiler analyzes process CPU and memory, not distributed agent spans.
- **D:** Truncating session history can remove context the agent needs and make repeated tool calls worse, and BigQuery analysis is after the fact rather than a live circuit breaker.

**Sources:**

- [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime)
- [Tracing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing)
- [Configure runtime limits and debugging](https://adk.dev/runtime/runconfig/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d5 — Securing and governing agentic workflows

### paa-017 · 5.1

You are defining governance for an enterprise multi-agent deployment on Gemini Enterprise Agent Platform. The app processes untrusted user input and calls remote MCP toolsets. Two controls are mandatory: real-time inspection of prompts and model outputs to prevent adversarial manipulation, jailbreaks, and sensitive data leakage; and centrally managed discovery and authorization of tools across teams.

**What should you do?**

- **A.** Configure Model Armor to scan logs and register MCP toolsets in Artifact Registry container repositories.
- **B.** Configure Model Armor harm-category filters in Model Garden and register MCP toolsets in Cloud Endpoints service definitions.
- **C.** Configure Model Armor sensitive data discovery over Cloud Storage buckets and register MCP toolsets in Apigee API Hub directory catalogs.
- **D.** Configure Model Armor security templates for inline request and response sanitization and register MCP toolsets in Agent Registry with tool access policies. ✅

**Answer: D**

**Why:**

- **A:** Batch-scanning logs is not real-time protection, and Artifact Registry stores build artifacts rather than a queryable tool catalog with access policies.
- **B:** General harm filters do not cover prompt injection or sensitive data leakage in agent conversations, and Cloud Endpoints is a service-routing layer rather than an agent tool registry.
- **C:** Bucket scanning handles data at rest rather than live conversational payloads, and Apigee API Hub catalogs APIs rather than governing MCP tool access for agents.
- **D:** Model Armor security templates inspect and sanitize prompts and responses inline for prompt injection, jailbreaks, and sensitive data. Agent Registry is the central catalog where MCP servers and tools are registered and governed with access policies.

**Sources:**

- [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)
- [Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-018 · 5.1

You govern a fleet of autonomous micro-agents across several Google Cloud projects with Agent Gateway. When a supervisor agent makes multi-hop tool calls through the gateway to subagents and external APIs, Cloud Logging shows isolated HTTP request logs. Security teams cannot reconstruct the end-to-end execution path or attribute downstream API volume to the originating root agent session. You need end-to-end tracing and agent identity tracking without changing backend tool code.

**What should you do?**

- **A.** Configure an Agent Registry background worker to periodically collect container stdout logs and reconstruct execution paths with regex parsing.
- **B.** Enable Data Access audit logs on the Cloud Storage bucket that holds the agent deployment manifests.
- **C.** Configure an API proxy with Agent Gateway that logs full incoming HTTP request payloads before routing traffic.
- **D.** Enable Cloud Trace for Agent Gateway, keep W3C TraceContext propagation enabled (parent-based sampling), and propagate agent identity metadata so spans and gateway logs correlate to the originating agent session. ✅

**Answer: D**

**Why:**

- **A:** Regex scraping of container logs is fragile, asynchronous, and cannot reliably correlate concurrent multi-hop requests.
- **B:** Bucket Data Access logs record access to stored manifests. They do not observe runtime agent requests or connect hops across services.
- **C:** Logging raw payloads records each request in isolation and does not correlate requests across hops. It also introduces privacy and performance risk.
- **D:** Agent Gateway integrates with Cloud Trace using OpenTelemetry and W3C TraceContext, so a single traceparent context follows a request from the agent through the gateway to tools and MCP servers. Parent-based sampling keeps upstream sampling decisions, and gateway logs correlate to spans by trace ID, with no changes to backend tool code.

**Sources:**

- [Cloud Trace](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway)
- [Protocols for context propagation](https://docs.cloud.google.com/trace/docs/trace-context)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-019 · 5.1

Your organization runs autonomous customer support agents on Agent Runtime that proxy traffic to external MCP servers and internal microservices. Security requires full visibility into agent traffic, identity-based tracking of every tool call, and inline prompt safety enforcement. You want protocol-aware visibility and access governance with minimal gateway management overhead.

**What should you do?**

- **A.** Deploy Secure Web Proxy egress rules for external MCP domains and attach Cloud Armor policies to an internal Application Load Balancer.
- **B.** Deploy Apigee in front of the external MCP servers, transcode JSON-RPC to REST, and enforce tool restrictions with custom JavaScript and SpikeArrest policies.
- **C.** Configure Agent Gateway for the Agent Runtime deployments, register target endpoints in Agent Registry, enforce tool-level access with IAP and CEL conditions, and attach Model Armor policies. ✅
- **D.** Deploy Cloud Service Mesh with Envoy sidecars in the Agent Runtime pods and author AuthorizationPolicy rules for outbound tool calls.

**Answer: C**

**Why:**

- **A:** Secure Web Proxy filters domains and Cloud Armor protects HTTP(S) load balancers. Neither understands MCP, agent identity, tool-level authorization, or inline prompt inspection.
- **B:** Transcoding MCP JSON-RPC to REST with custom policies adds proxy infrastructure and code maintenance, and it lacks native agent protocol parsing and SPIFFE identity integration.
- **C:** Agent Gateway natively governs MCP, A2A, REST, and gRPC traffic for Agent Runtime. Agent Registry supplies destination metadata, IAP with CEL conditions enables tool-level policy, and Model Armor provides inline content screening, all with Google-managed infrastructure.
- **D:** Agent Runtime is a fully managed runtime where you cannot inject Envoy sidecars, and service mesh policy is not MCP-aware or integrated with Model Armor.

**Sources:**

- [Supported protocols](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)
- [Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview)
- [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d3 — Developing custom agents

### paa-020 · 3.3

You are architecting a multi-agent supply-chain optimization system. A warehouse manager agent must collaborate with a shipment tracker agent and a supplier communicator agent running on different runtimes, while querying inventory databases and external partner APIs. You need standardized horizontal agent-to-agent communication and vertical tool-and-data integration without building custom adapters or protocol bridges.

**What should you do?**

- **A.** Use Pub/Sub topics for horizontal agent messaging and write custom Python webhook adapters for inventory databases and partner APIs.
- **B.** Use Apigee with OpenAPI definitions to route agent requests and Cloud Run functions to broker inventory database and partner API calls.
- **C.** Use MCP for horizontal agent delegation and task messaging, and wrap inventory databases and partner APIs in A2A endpoints for vertical tool execution.
- **D.** Use A2A with Agent Cards for horizontal inter-agent discovery and delegation, and expose inventory databases and partner APIs through MCP servers for vertical tool execution. ✅

**Answer: D**

**Why:**

- **A:** A message bus with bespoke webhook adapters introduces custom schemas and tight coupling, contrary to the requirement for standardized protocols.
- **B:** OpenAPI routing treats agents as generic HTTP services and lacks native agent discovery and tool semantics, so custom wrappers are still required.
- **C:** The protocols are reversed. MCP connects agents to tools and data, while A2A connects independent agents; using them opposite to their purpose breaks interoperability.
- **D:** A2A standardizes agent-to-agent discovery and delegation with Agent Cards, and MCP standardizes agent access to tools, databases, and APIs. Together they cover the horizontal and vertical layers without custom bridges.

**Sources:**

- [Multi-agent AI system architecture](https://docs.cloud.google.com/architecture/multiagent-ai-system)
- [A2A agents on Cloud Run](https://docs.cloud.google.com/run/docs/ai/a2a-agents)
- [Host MCP servers on Cloud Run](https://docs.cloud.google.com/run/docs/host-mcp-servers)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d1 — Building agents using low-code tools

### paa-021 · 1.1

A CX Agent Studio agent personalizes its instructions with template expressions such as {% if is_vip %} and {{customer_tier}}. A before_model_callback looks up the caller in the CRM and writes is_vip and customer_tier into session state. Logs show the model still receives the standard-tier instructions on the first turn, although the second turn renders correctly. The updated values must be reflected in the same turn's instructions.

**What should you change?**

- **A.** Hardcode the VIP paragraph in the agent instruction and let the model decide when to follow it.
- **B.** Move the CRM lookup into an after_model_callback and append the VIP text to the model response.
- **C.** Move the CRM lookup and the state writes into a before_agent_callback. ✅
- **D.** Move the lookup into a before_tool_callback and have the tool rewrite the instructions.

**Answer: C**

**Why:**

- **A:** Leaving the decision to the model makes tier handling non-deterministic and ignores the CRM data that is already available in session state.
- **B:** after_model_callback runs after the model has already produced its response, so it cannot change the instructions the model received for that turn.
- **C:** Instructions are rendered after the before_agent callback runs and before the before_model callback runs. State changes made in before_agent_callback are therefore visible to the template renderer for the current turn.
- **D:** before_tool_callback fires around tool execution, which happens during model reasoning, not before the instructions are rendered.

**Sources:**

- [Modular components](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/modular-components)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-022 · 1.1

A telecom support app in CX Agent Studio uses a parent steering agent with two child agents, BillingAgent and GuestAgent. When the session parameter authenticated is true, the conversation must move to BillingAgent; otherwise it must go to GuestAgent. Today the steering agent usually chooses correctly, but about one in twenty calls reaches the wrong child after an unrelated question. The team cannot add Python callbacks.

**What should you do?**

- **A.** Add stronger instructions telling the steering agent to check the authenticated parameter before every transfer.
- **B.** Configure handoff rules on the parent agent that force the transfer when authenticated is true and block it when false. ✅
- **C.** Lower the model temperature so the steering agent makes the same routing decision every time.
- **D.** Move the routing logic into the child agents and make each child transfer to the other when the parameter is wrong.

**Answer: B**

**Why:**

- **A:** Instruction-based transfer control is probabilistic. The scenario already shows the current instructions failing occasionally, so stronger wording does not make the rule deterministic.
- **B:** Handoff rules deterministically control transfers between parent and child agents by evaluating conditions, either forcing a transfer immediately when a condition is met or blocking transfers until it is. No callback code is required.
- **C:** Temperature affects sampling variety. It does not turn a natural-language instruction into a guaranteed routing condition.
- **D:** Correcting a wrong transfer inside the child adds latency and still depends on the model noticing the mistake, so the original misrouting remains possible.

**Sources:**

- [Handoff rules](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/handoff)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-023 · 1.1

An operations team in Gemini Enterprise runs a Workflow Builder workflow that reconciles open Salesforce opportunities against a BigQuery table and posts a summary to a chat room. The workflow must run every weekday at 07:00 in the company time zone. Analysts do not need to edit the workflow, only to see the result each morning.

**How should you configure the workflow trigger?**

- **A.** A schedule trigger with a custom cron expression for weekdays at 07:00 in the company time zone. ✅
- **B.** An event trigger on the Salesforce connector filtered to opportunity changes.
- **C.** A manual trigger with a calendar reminder for the operations team to launch the workflow each morning.
- **D.** A manual trigger that asks the Gemini Agent step to schedule itself for the next weekday.

**Answer: A**

**Why:**

- **A:** A schedule trigger starts a workflow at a configured frequency, including a custom cron expression and time zone, which matches a fixed weekday morning run.
- **B:** Event triggers start when data changes in a connector. They are polled, can arrive several minutes late, and do not run at a fixed time of day.
- **C:** A manual trigger depends on a person remembering to launch the workflow, which is not a reliable scheduled execution.
- **D:** A Gemini Agent step cannot schedule the workflow it belongs to. Scheduling is a trigger configuration on the workflow itself.

**Sources:**

- [Triggers](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/workflows)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-024 · 1.1

A support operations workflow in Gemini Enterprise searches a connected ticketing system for all open P1 incidents. For each incident it must create a status note in a separate system and collect the created note IDs into one field for the next step. The incident list varies from zero to a few hundred items, and each note creation must be attempted exactly once.

**Which Workflow Builder configuration should you use?**

- **A.** A single Gemini Agent step whose instructions ask the model to iterate over the incidents and create a note for each.
- **B.** A Condition step with one branch for each possible incident count.
- **C.** A Loop step over the incident list that runs the note-creation step for each item, followed by a step that uses the collected outputs. ✅
- **D.** A Filter step that removes incidents without notes and passes the rest to the next step.

**Answer: C**

**Why:**

- **A:** Asking a model to loop over a variable-length list is non-deterministic. It can skip items, repeat calls, or exceed its context as the list grows.
- **B:** Condition steps split execution into two or more static branches based on criteria. They are not an iteration construct and cannot scale to arbitrary list lengths.
- **C:** The Loop flow control step iterates over a list and runs one or more steps for each item, which gives one note creation per incident and a collection of outputs for downstream steps.
- **D:** A Filter step narrows an existing list. It neither creates notes nor collects per-item results.

**Sources:**

- [Flow control step types](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/flow-control-steps)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-025 · 1.1

A team is building one reusable prompt template in the Google Cloud console to classify insurance claim narratives for five different adjuster personas. The prompt template declares the variables {claim_text} and {adjuster_persona}. To keep the persona rules prominent, an engineer places {adjuster_persona} inside the system instructions field. The template fails to populate the persona during dataset generation.

**What should you do?**

- **A.** Keep the system instructions fixed and move {adjuster_persona} into the prompt template next to {claim_text}, supplying both variables per dataset row. ✅
- **B.** Keep {adjuster_persona} in the system instructions and rewrite the system instructions by hand for each persona before every run.
- **C.** Attach an image containing the persona rules to each dataset row, because prompt templates accept multimodal variables.
- **D.** Move the system instructions into a few-shot example and declare the persona variable inside that example.

**Answer: A**

**Why:**

- **A:** Prompt template variables are replaced in the prompt. System instructions are not supported as a replaceable variable, so the persona variable must live in the prompt template while the system instruction stays constant.
- **B:** Editing the system instruction manually for every run defeats the purpose of a versioned, reusable template and cannot be evaluated across personas at scale.
- **C:** Prompt templates do not support multimodal prompts, so attaching images as variables is not a supported workaround.
- **D:** Few-shot examples are still part of the prompt content and do not make variables valid inside system instructions.

**Sources:**

- [Limitations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-templates)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-026 · 1.2

A biotech compliance team has a 420-page policy manual indexed in a Gemini Enterprise data store with layout-aware chunking. Answers are mostly correct, but chunks retrieved from the middle of a chapter rarely mention which policy and section they belong to, so the agent sometimes cites the wrong policy number. The data store must keep returning chunk-sized results, and the team wants a supported configuration change rather than manual re-chunking.

**What should you do?**

- **A.** Set includeAncestorHeadings to true so the chain of titles and headings is prepended to every chunk. ✅
- **B.** Increase the chunk size to 2,000 tokens so each policy section fits into a single chunk.
- **C.** Switch the data store to document retrieval mode so complete documents are returned as results.
- **D.** Lower the similarity threshold so more chunks are retrieved for each query.

**Answer: A**

**Why:**

- **A:** Enabling includeAncestorHeadings prepends the title and section headings at every level to chunks taken from the middle of a document, which preserves the policy and section context that citations depend on.
- **B:** Chunk size is limited to between 100 and 500 tokens, with 500 as the default, so 2,000 is not a supported setting.
- **C:** Returning whole 420-page documents increases token cost and adds noise; the requirement is to keep chunk-sized results.
- **D:** A lower similarity threshold returns more weakly related chunks and does not add the missing heading context to any of them.

**Sources:**

- [Document chunking options](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-027 · 1.2

A county clerk archives 15 years of property records as PDFs. About half are scanned images, and the rest are digitally generated PDFs that embed scanned signatures and maps on some pages. Only text from the purely digital pages is currently searchable. You need a managed parser that recovers text from the scanned pages without losing the machine-readable text already embedded in the digital PDFs.

**What should you do?**

- **A.** Keep the digital parser for the whole corpus and accept that scanned pages are not indexed.
- **B.** Turn on the OCR parser with machine-readable native text enabled so embedded text is merged with OCR output for the mixed PDFs. ✅
- **C.** Use the layout parser with excludeHtmlElements set to remove images before parsing.
- **D.** Convert every PDF to high-resolution images and send them through a custom extraction pipeline.

**Answer: B**

**Why:**

- **A:** The digital parser extracts only machine-readable paragraph text, so scanned image pages stay unsearchable.
- **B:** The OCR parser extracts text from scanned pages. Enabling native text processing merges the existing machine-readable text with OCR output, which is the recommended setting for PDFs that mix both kinds of content.
- **C:** excludeHtmlElements removes HTML tags, classes, or IDs from HTML documents. It does not turn page images into text or help with PDFs.
- **D:** A custom image conversion and extraction pipeline adds external processing and operational cost when the managed OCR parser already covers the requirement.

**Sources:**

- [OCR parser for PDFs](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)
- [Unstructured data](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/prepare-data)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-028 · 1.2

A SharePoint connector for Gemini Enterprise runs in federated search mode, so documents are queried live and never copied into a data store. Users report that answers drawn from large PDFs with multi-column layouts and tables drop table rows and misread sidebars. You need the layout parser to analyze these PDFs thoroughly, and you accept that indexed content will be slightly stale.

**What should you do?**

- **A.** Raise the query timeout on the federated search connection so the layout parser has more time to finish.
- **B.** Recreate the SharePoint connection with data ingestion mode so documents are imported and the layout parser can fully analyze complex PDF structures. ✅
- **C.** Apply the digital parser override for PDFs so table cells are extracted more precisely.
- **D.** Split the large PDFs into single-page files in SharePoint and keep federated mode.

**Answer: B**

**Why:**

- **A:** The limitation is the real-time query path, not a configurable timeout. The layout parser cannot perform its full structural analysis on a live federated query.
- **B:** Connectors in federated search mode use the layout parser, but the real-time nature of those queries can prevent full analysis of complex PDFs. Data ingestion mode lets the parser analyze tables, columns, and OCR-dependent content in depth.
- **C:** The digital parser is a simpler text extractor than the layout parser, so it would extract less structural information, not more.
- **D:** Splitting files manually does not change the federated query constraint and creates a large maintenance burden in the source system.

**Sources:**

- [Layout parser](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-029 · 1.2

A retail team created a Gemini Enterprise unstructured data store from Cloud Storage to experiment with search. It was left in the default document-retrieval configuration. The store will now back a RAG agent, but search results return whole manuals, which are long, and generated answers contain irrelevant passages. The option to turn on document chunking on the existing store is unavailable.

**What should you do?**

- **A.** Create a new data store with layout-aware chunking and layout parsing enabled, then import the documents again and point the app at the new store. ✅
- **B.** Change the search request to return chunks instead of documents, because chunking can be enabled per request.
- **C.** Set includeAncestorHeadings on the existing store so search begins returning chunks.
- **D.** Switch the existing store to the digital parser, which turns on chunking by default.

**Answer: A**

**Why:**

- **A:** Document chunking can only be configured when the data store is created and cannot be turned on or off afterward. The supported path is a new store with layout-aware chunking and layout parsing, followed by a re-import.
- **B:** Chunking is a property of how the data store indexes content, not a per-request search setting.
- **C:** includeAncestorHeadings controls whether headings are prepended to chunks. It cannot enable chunking on a store created without it, and parser setting changes apply only to newly imported documents.
- **D:** The digital parser is the basic text extractor. It does not enable chunking and is not recommended for layout-sensitive manuals.

**Sources:**

- [Turn on document chunking](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)
- [Limitations](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-030 · 1.2

A media team uploads thousands of recorded product demo videos to a managed ingestion data store in us-east4 on Agent Platform. Executives want to find the demo where a presenter verbally explains a pricing change, even though that phrase never appears in the title or description. Queries are plain text.

**What should you do?**

- **A.** Set audio_mode to ENABLED in the video processing embedding configuration so dialog audio is combined into the same multimodal embedding as the video and a text query can match either signal. ✅
- **B.** Extract audio to text transcripts, upload the transcripts as separate TXT files, and remove the videos from the data store.
- **C.** Rely on the video file name and description metadata, because managed ingestion indexes only metadata for video files.
- **D.** Enable the layout parser on the data store so it reads captions directly from the video frames.

**Answer: A**

**Why:**

- **A:** With audio_mode set to ENABLED, managed ingestion embeds dialog audio from the first audio track together with the video into one multimodal embedding, so a text search matches content spoken in the recording as well as content shown on screen.
- **B:** Transcript-only indexing loses the visual signal entirely and adds a separate transcription pipeline. The requirement is to search the videos themselves.
- **C:** Managed ingestion generates embeddings from video content and, when enabled, its dialog audio. Metadata alone would not find the spoken pricing explanation.
- **D:** The layout parser parses documents such as PDFs and HTML. It does not transcribe speech from video files.

**Sources:**

- [Video audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

## d2 — Using coding agents for application development

### paa-031 · 2.1

A platform team lets Antigravity run build and test commands unattended during refactors. In a trial, the agent ran a command that tried to download a script from the internet and read ~/.ssh/id_rsa. The team wants OS-level confinement for terminal commands, with outbound network blocked by default, sensitive files such as ~/.ssh and .env inaccessible, and commands kept inside the project folder.

**What should you do?**

- **A.** Turn on the Antigravity terminal sandbox so shell commands run inside the OS-level isolation boundary with network and sensitive files blocked by default. ✅
- **B.** Add a workspace rule telling the agent never to read ~/.ssh or download scripts, and keep the default permission preset.
- **C.** Set toolPermission to always-proceed so the agent finishes unattended, and rely on the agent's diff review at the end.
- **D.** Ask developers to run the agent from an encrypted home directory and review the terminal transcript after each task.

**Answer: A**

**Why:**

- **A:** The terminal sandbox isolates shell commands at the OS level, keeps them inside the project folder, blocks outbound network access by default, and blocks sensitive files such as ~/.ssh and .env.
- **B:** Rules are model instructions, not an isolation boundary. A prompt injection or a model mistake can still read the file or reach the network.
- **C:** always-proceed removes human checkpoints without adding isolation, so risky commands run with fewer safeguards than before.
- **D:** Encryption at rest does not stop a running agent from reading credentials, and reviewing a transcript happens after the damage.

**Sources:**

- [Terminal sandbox](https://antigravity.google/docs/sandbox/)
- [Guardrails that protect your machine](https://antigravity.google/docs/learn/verification-and-guardrails)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-032 · 2.1

A developer team connects Antigravity to an internal MCP server at https://mcp.internal.example.com/mcp. The server uses the Streamable HTTP transport and accepts Google Cloud Application Default Credentials. Today engineers copy short-lived bearer tokens into headers in a shared mcp_config.json, and one engineer's attempt using sseUrl failed to connect.

**What should you do?**

- **A.** Define the server with command set to curl and pass the bearer token in env so it stays out of the JSON file.
- **B.** Keep sseUrl and add an Authorization header whose value is the output of gcloud auth print-access-token in a shell profile.
- **C.** In mcp_config.json, define the server with serverUrl set to the HTTPS endpoint and authProviderType set to google_credentials, and remove the hardcoded tokens and legacy sseUrl key. ✅
- **D.** Switch the team to a local stdio MCP server that shells out to gcloud for each request.

**Answer: C**

**Why:**

- **A:** command is the stdio transport property. It cannot wrap an HTTP MCP endpoint, and embedding tokens in env still exposes credentials to anyone reading the config.
- **B:** Copying access tokens into headers recreates the secret-sprawl problem, and sseUrl is a legacy key that the current Antigravity MCP client does not support.
- **C:** Remote MCP servers use serverUrl with Streamable HTTP, and authProviderType google_credentials attaches Google Application Default Credentials without storing tokens in the config. Legacy HTTP+SSE keys such as sseUrl are not supported.
- **D:** A wrapper around gcloud adds a local process, fragile token handling, and per-developer setup when the remote server already supports ADC natively.

**Sources:**

- [MCP configuration properties](https://antigravity.google/docs/mcp)
- [Transport](https://antigravity.google/docs/build-mcp-servers/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-033 · 2.1

A platform team distributes a shared permissions baseline for Antigravity CLI that allows command(git) and command(npm test) and asks for approval on read_url. A developer adds a personal rule that denies command(git push). While working on a branch, the agent attempts to run git push --force origin feature-x.

**What is the result?**

- **A.** The command is blocked, because deny rules take precedence over ask and allow rules. ✅
- **B.** The command runs, because the more specific command(git) allow rule matches the command prefix.
- **C.** The user is prompted for approval, because an allow rule and a deny rule conflict.
- **D.** The command runs inside the terminal sandbox, because sandboxed commands bypass deny rules.

**Answer: A**

**Why:**

- **A:** Conflicting Antigravity permission rules evaluate in priority order: Deny, then Ask, then Allow. The personal deny rule wins, so git push is blocked even though command(git) is allowed.
- **B:** Rule precedence is not decided by which prefix is longer. A matching deny always overrides an allow.
- **C:** An Ask result would still let the user approve the push. Because a deny rule matches, the call is refused without a prompt.
- **D:** Deny rules apply in every mode and are not bypassed by the sandbox. The sandbox limits what commands can reach, not whether they are permitted.

**Sources:**

- [CLI fine-grained permissions](https://antigravity.google/docs/permissions)
- [Guardrails that protect your machine](https://antigravity.google/docs/learn/verification-and-guardrails)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-034 · 2.1

A platform team runs a multi-tenant service on GKE where each customer's agent executes untrusted, LLM-generated Python for data transformations. Executions from different customers share nodes. The team needs kernel-level isolation between each execution and the node kernel, no host networking or host path mounts, and one dedicated Pod per active execution.

**What should you do?**

- **A.** Run each execution in a standard GKE Pod with a non-root user and all Linux capabilities dropped.
- **B.** Keep shared Pods and add a Kubernetes NetworkPolicy that denies all egress from the agent namespace.
- **C.** Use Agent Sandbox on GKE to run each agent in a Sandbox Pod with the gVisor runtime, relying on the core security policy that requires gVisor and blocks hostNetwork and hostPath. ✅
- **D.** Run the generated code inside the agent's own container with allowPrivilegeEscalation set to false.

**Answer: C**

**Why:**

- **A:** A non-root container with dropped capabilities still shares the node kernel. Containers without a sandbox runtime do not provide kernel-level isolation for untrusted code.
- **B:** A NetworkPolicy limits network traffic only. It does not isolate the kernel or stop a container escape, and it does not give each execution its own Pod.
- **C:** Agent Sandbox on GKE gives each agent a dedicated Pod isolated from the node kernel through GKE Sandbox with gVisor. Its core security policy requires gVisor and enforces network and file-system isolation by disabling hostNetwork and blocking hostPath.
- **D:** The agent container hosts credentials and the agent runtime itself. Running generated code in the same container puts both at risk, and allowPrivilegeEscalation alone is not kernel isolation.

**Sources:**

- [Why use Agent Sandbox on GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/machine-learning/agent-sandbox)
- [Core security policy (sandbox-core-policy)](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/agent-sandbox)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-035 · 2.1

A financial analyst agent generates Python to work through what-if scenarios on files uploaded by customers. The generated code must run in an isolated managed environment with a limited file system and no network access, must be unable to read the agent's credentials, and should keep its execution state across several calls in the same analysis session. Files for different customers must never be visible to each other.

**What should you do?**

- **A.** Run the generated code in a subprocess inside the agent container using a temporary directory.
- **B.** Use a new Agent Platform Code Execution sandbox per analysis session and pass input files in and out through the sandbox file interface. ✅
- **C.** Execute the code inside a Cloud Run function that has an all-egress VPC firewall rule attached.
- **D.** Run the code on the analyst's workstation through a mounted shared volume so it can access the uploaded files.

**Answer: B**

**Why:**

- **A:** A subprocess shares the agent's filesystem and credentials, so generated code could read secrets or other customers' data.
- **B:** Agent Platform Code Execution provides secure, isolated, managed sandboxes with a limited filesystem and no network access, and a sandbox keeps its execution state across calls for the configured time to live. Creating one sandbox per session contains each customer's files.
- **C:** A Cloud Run function with an egress rule still runs inside your project's code environment and does not provide a purpose-built isolated code sandbox with per-session state.
- **D:** Running untrusted generated code on a workstation exposes the developer machine and shared data, which is the opposite of isolation.

**Sources:**

- [Code Execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-036 · 2.1

A team wants to run Antigravity CLI from a CI job to scan documentation for broken links and fail the build on findings. The job runs without a human present, so the agent must not be able to approve itself into risky actions. The pipeline needs a machine-readable single JSON result and a ten-minute upper bound on the run.

**How should you invoke the agent?**

- **A.** Run agy -p "..." with --sandbox, --output-format json, and --print-timeout 10m, leaving permission prompts in place so unapproved actions are blocked automatically. ✅
- **B.** Run agy interactively through expect in the CI script and parse the terminal transcript for the result.
- **C.** Run agy -p "..." with --dangerously-skip-permissions so the unattended job never blocks on a prompt.
- **D.** Run agy -p "..." with --output-format stream-json and no timeout so the job waits for a complete response.

**Answer: A**

**Why:**

- **A:** Headless print mode runs one prompt and exits. --output-format json emits a single JSON envelope, --print-timeout bounds the wait, and --sandbox enforces terminal isolation. In one-shot runs, actions that would need approval are blocked automatically rather than hanging.
- **B:** Scraping an interactive terminal is brittle and still requires a mechanism to answer or deny prompts in CI.
- **C:** Skipping permissions in a job that runs untrusted repository content removes the approval boundary exactly where it matters most.
- **D:** stream-json emits a sequence of events rather than one result object, and omitting --print-timeout removes the upper bound the pipeline requires.

**Sources:**

- [Output formats](https://antigravity.google/docs/cli/headless)
- [Run mode](https://antigravity.google/docs/learn/permissions-and-unattended-runs)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-037 · 2.1

Your organization runs coding agents such as Antigravity CLI and Claude Code on Cloud Workstations for long refactoring jobs. When an agent pauses for developer review, the workstation's standard idle timeout stops the VM and deletes the ephemeral environment, so the agent's running context and open files are lost and the job restarts from scratch.

**How should you configure the workstations?**

- **A.** Set idleAction to SUSPEND with an appropriate idleTimeout and configure the sample keep-alive hooks so active agent work prevents idle suspension while pauses allow the VM to suspend with its state intact. ✅
- **B.** Disable the idle timeout completely on every workstation configuration so VMs never stop.
- **C.** Increase the boot disk size and enable Shielded VM so the agent can rebuild its context after each stop.
- **D.** Move the agent's working files to a shared Filestore volume and keep the default STOP idle action.

**Answer: A**

**Why:**

- **A:** Agent-optimized development combines workstation suspension with lifecycle keep-alive hooks. Active processing keeps the workstation from idling, and when the agent waits for review the workstation suspends, preserving RAM, processes, files, and agent context while compute charges stop.
- **B:** Removing the idle timeout leaves VMs running indefinitely, which drives cost and still does not address the long-task pause pattern.
- **C:** Disk size and Shielded VM do not preserve RAM or running processes after a stop, so the agent's live context is still lost.
- **D:** Shared files survive, but the running processes and in-memory context are still deleted by STOP, and the idle timeout remains a problem.

**Sources:**

- [Configure workstation suspension](https://docs.cloud.google.com/workstations/docs/agent-optimized-development)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-038 · 2.1

A bank wants to move a large .NET Framework application to Linux containers. The codebase uses unsupported APIs and tightly coupled monolithic components. Architects need an assessment of blockers, then want coding agents to refactor legacy framework calls into cross-platform equivalents and generate multi-stage Dockerfiles and target configuration.

**Which approach matches Google Cloud's AI-assisted modernization guidance?**

- **A.** Run a dependency assessment with Modernization Hub, then use Antigravity to refactor framework calls and generate multi-stage Dockerfiles and configuration for the target runtime. ✅
- **B.** Move the application to containers unchanged with a Windows base image and defer API replacement to a later migration.
- **C.** Rewrite the application from scratch with a coding agent before any dependency assessment is performed.
- **D.** Use Cloud Build to compile the existing solution and rely on the compiler to rewrite unsupported API calls automatically.

**Answer: A**

**Why:**

- **A:** Google Cloud's AI-assisted refactoring workflow starts with dependency assessment to find unsupported APIs and coupled components, uses Antigravity or Antigravity CLI to transform framework calls, and then generates multi-stage Dockerfiles and configuration files.
- **B:** Containers do not remove unsupported API dependencies, and the target is Linux containers, so deferring the refactor leaves the migration incomplete.
- **C:** A full rewrite before assessment is risky and expensive. The assessment identifies what actually blocks the move and narrows the work.
- **D:** Compilers do not rewrite unsupported framework APIs. Refactoring requires code transformation, which is the step the coding agents perform.

**Sources:**

- [AI-assisted code refactoring](https://docs.cloud.google.com/docs/migration/overview/app-modernization-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-039 · 2.2

A platform team shares an Antigravity skill for PostgreSQL migrations across repositories. The single SKILL.md is nearly 900 lines with schemas, seed-data advice, and query tips inline. It triggers on read-only SQL questions, is often truncated, and crowds out other customizations. The skill must trigger only for Prisma schema migrations, be shared from the repo, and load reliably on demand.

**What should you do?**

- **A.** Move the whole procedure into a global AGENTS.md so it is always active for every developer and every task.
- **B.** Commit a focused skill under .agents/skills/<name>/SKILL.md with a concise description that names Prisma migrations, adds a negative trigger for read-only queries, and moves long schemas to references/ and repeatable steps to scripts/. ✅
- **C.** Expand the one mega-skill to cover migrations, ad-hoc queries, seeding, and ORM debugging, with a long keyword list so it triggers more often.
- **D.** Tell developers to paste the full SKILL.md into the prompt and invoke it manually with /<skill-name> on every migration task.

**Answer: B**

**Why:**

- **A:** An always-on global rule loads on every turn for every project, consumes the separate rules token budget, and still does not discriminate migrations from read-only queries. It also fails the repo-shared requirement.
- **B:** Skills use progressive disclosure: the agent sees name and description first, then loads the full SKILL.md only on a match. A specific description with a negative trigger routes look-alike query tasks to the right skill, and offloading detail to references/ and scripts/ keeps the body within size limits.
- **C:** One broad skill covering unrelated workflows over-triggers, inflates the customization budget, and makes the description less precise, which is the current failure mode.
- **D:** Manual invocation can force a skill, but pasting the full file into the prompt bypasses discovery and the size limits, and it does not fix false triggering on query tasks.

**Sources:**

- [How the agent uses skills](https://antigravity.google/docs/skills/)
- [Add negative triggers](https://antigravity.google/docs/skills/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-040 · 2.2

A fintech team adds a workspace PreToolUse hook in Antigravity to block destructive shell commands such as rm -rf and kubectl delete before run_command executes. In testing, destructive commands still run whenever the checker script crashes, times out, or returns no output. The team assumed a non-zero exit code would block the tool call.

**What should you do?**

- **A.** Move the check to a PostToolUse hook that lints files after write_file and edit_file complete.
- **B.** Keep the PreToolUse script, but rely on it exiting with code 1 or timing out to block run_command calls.
- **C.** Configure PreToolUse in hooks.json with a matcher for run_command and edit_file, and make the handler wrap its logic so internal errors still exit 0 with a JSON deny decision. ✅
- **D.** Add an always_on AGENTS.md rule stating 'never run destructive commands' and remove the hook.

**Answer: C**

**Why:**

- **A:** PostToolUse fires after the tool completes, so a destructive command has already executed. Linting edited files is useful quality automation, but it is not a pre-execution safety gate.
- **B:** Workspace and user PreToolUse hooks fail open: a missing binary, non-zero exit, timeout, or invalid JSON is logged and ignored, so the tool call proceeds. Only an exit 0 policy decision blocks it.
- **C:** To block a tool call, the hook must exit 0 and print a valid JSON decision such as {"decision": "deny", "reason": "..."}. Wrapping internal failures so they also deny closes the fail-open gap for workspace hooks.
- **D:** A rule is a persistent instruction, not an enforcement mechanism. The model can still choose to run the command, especially under injected or misleading context, so it cannot replace a hard gate.

**Sources:**

- [Timeouts and failure behavior](https://antigravity.google/docs/hooks/)
- [Lifecycle hooks](https://antigravity.google/docs/build-plugins)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-041 · 2.2

A developer-enablement team must distribute the same Antigravity customization to 40 repositories: a migration skill, an internal MCP server, a read-only security subagent, a Terraform rule, and a PreToolUse hook. Releases must be versioned as one unit, validated before rollout, installable locally for testing, and publishable to the Antigravity Marketplace for partners.

**What should you do?**

- **A.** Copy the SKILL.md into each repository under .agents/skills/ and each developer's global skills folder, then sync changes with a shell script.
- **B.** Put all instructions in one AGENTS.md per repository and ask developers to configure the MCP server and subagent manually.
- **C.** Publish a plain ZIP of scripts to Cloud Storage and have developers unzip it into ~/.gemini/config/plugins/ without a manifest.
- **D.** Package one plugin directory with plugin.json plus skills/, agents/, rules/, hooks.json, and mcp_config.json; validate with agy plugin validate --strict, test locally, then distribute and submit it to the Marketplace. ✅

**Answer: D**

**Why:**

- **A:** Per-repository copies drift apart and cannot be versioned, validated, or rolled back as one bundle. Workspace skills are right for a single skill in one repo, not for a multi-component release.
- **B:** AGENTS.md carries persistent instructions only. It does not bundle MCP servers, subagents, or hooks, and manual per-developer setup recreates the drift problem.
- **C:** A plugin must be identified by a plugin.json manifest; agy plugin validate checks the manifest, MCP servers, and component discovery before install or Marketplace submission. A bare ZIP skips that validation and version handling.
- **D:** Plugins package skills, MCP servers, custom agents and subagents, rules, and lifecycle hooks into a single versioned unit defined by plugin.json. Validating locally with agy plugin validate --strict catches manifest and component errors before distribution.

**Sources:**

- [What a plugin bundles](https://antigravity.google/docs/plugins/)
- [Validate and test locally (agy plugin validate)](https://antigravity.google/docs/build-plugins)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-042 · 2.2

A Gemini Enterprise administrator must keep an approved, already-installed internal Antigravity plugin (skill plus MCP server) running for developers, but stop new browsing and installs from the public plugin marketplace. Vetted local and workspace plugins in repositories may continue to load. The policy must apply centrally to signed-in enterprise users.

**What should you do?**

- **A.** In Gemini Enterprise Settings, AI developer tools, Plugins: leave Enable agent plugins on and turn Enable the plugin marketplace off. ✅
- **B.** Turn Enable agent plugins off in the same Plugins settings and leave the marketplace toggle unchanged.
- **C.** Set pluginControls.marketplaceDisabled in each developer's user settings file and rely on a matching environment variable.
- **D.** Turn off MCP servers in the security settings so marketplace plugins can no longer be installed.

**Answer: A**

**Why:**

- **A:** With agent plugins enabled and the marketplace disabled, Antigravity blocks browsing, catalog fetching, and marketplace installs (including agy plugin install <plugin>@<marketplace>), while already-installed, local, and workspace plugins continue to load and run.
- **B:** Turning Enable agent plugins off stops loading all external, marketplace, local, and workspace plugins, marks installed plugins disabled by the organization, and disables the install and enable commands, which breaks the approved plugin.
- **C:** Plugin controls are read from the Google Cloud console policy for Gemini Enterprise users, or from an administrator-owned admin_settings.json via MDM for other deployments. User settings files and environment variables are ignored.
- **D:** The MCP servers security setting governs MCP tool access, not marketplace browsing. Plugins without MCP servers could still be installed, and the approved plugin's MCP tools would be blocked instead.

**Sources:**

- [Configure plugin settings in the Google Cloud console](https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings)
- [Configure plugin settings using MDM](https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-043 · 2.2

An infrastructure team wants Terraform conventions enforced in Antigravity whenever the agent touches Terraform files: resources need owner and environment tags, and 0.0.0.0/0 ingress needs an explicit waiver. The constraints must not consume context during Python or JavaScript work, must be committed to the repository so every developer gets them, and are persistent rules rather than a multi-step workflow.

**What should you do?**

- **A.** Write the conventions into the repository-root AGENTS.md so they are always active in every conversation.
- **B.** Package the conventions as a SKILL.md workflow skill that the agent loads when Terraform is mentioned.
- **C.** Add .agents/rules/terraform.md with YAML frontmatter trigger: glob, globs for Terraform files, and a description, then commit the rule file to the repository. ✅
- **D.** Place the file at .agents/rules/infra/terraform.md with no frontmatter and expect Antigravity to discover it by folder.

**Answer: C**

**Why:**

- **A:** AGENTS.md rules are continuously active, so Terraform constraints would be injected on every turn including unrelated Python work and would spend the shared always-on rules budget.
- **B:** Skills are for multi-step procedures loaded on demand. Persistent constraints that must apply whenever matching files are touched are what glob-triggered rules are for; a skill may simply not trigger on a routine edit.
- **C:** A glob rule activates automatically when the agent interacts with files matching its patterns, and rules in .agents/rules/ must declare a valid trigger in YAML frontmatter. Committed in the repo, it is cumulative and shared by the whole team.
- **D:** Antigravity scans only immediate .md children of .agents/rules/, so nested files are ignored unless registered, and a rules/ file without valid frontmatter trigger is silently discarded.

**Sources:**

- [Activation modes](https://antigravity.google/docs/rules)
- [YAML frontmatter and activation modes](https://antigravity.google/docs/rules)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-044 · 2.2

A tech lead needs input validation added to three independent API handlers (users, orders, products), with tests written next to each handler and a verifier running the full test suite. The work splits cleanly by file, the lead wants to watch workers coordinate and idle workers to wait without burning tokens, and progress should be visible in one place.

**What should you do?**

- **A.** Use /boost so improvement workers repeatedly challenge and fix one another's attempts until the orchestrator verifies the result.
- **B.** Use /swarm with one named worker per handler plus a @verifier, coordinating on one shared message board where idle members sleep until mentioned. ✅
- **C.** Launch /teamwork with a scoping interview, milestone decomposition, and Critic and Auditor gates in a dedicated project directory.
- **D.** Delegate each handler to a background custom subagent via invoke_subagent, each reporting privately back to the parent agent.

**Answer: B**

**Why:**

- **A:** /boost is for problems that are hard rather than broad, such as race conditions or a single tricky algorithm, where an iterative implement-challenge-fix pipeline helps. Independent per-file changes do not need that loop.
- **B:** /swarm turns the conversation into a coordinator that splits a broad task across named workers with public briefs on one shared board, usually adding a @verifier that reads diffs and runs tests. Idle members wait on the board without using tokens until mentioned.
- **C:** /teamwork fits long-horizon, multi-milestone projects such as repository-wide migrations. Its scoping interview and dedicated project directory are heavyweight for an afternoon task across three files.
- **D:** Subagents are right for a focused side task and report privately to the agent that started them. They provide no shared board, no named verifier role, and no team-wide visibility the lead asked for.

**Sources:**

- [How it works](https://antigravity.google/docs/swarm)
- [Multi-agent orchestrators](https://antigravity.google/docs/subagents)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-045 · 2.2

In Antigravity, a team has an existing ADK Python agent that answers from internal docs. They scaffolded a prototype with Agents CLI and now need a production Cloud Run path without rewriting agent logic, a CI gate on evaluation quality driven non-interactively, and a way to register the deployed agent for Gemini app users and learn from production failures.

**What should you do?**

- **A.** Install Agents CLI skills with uvx google-agents-cli setup, adapt the RAG recipe to the existing agent, run agents-cli scaffold enhance --deployment-target cloud_run, iterate agents-cli eval run with thresholds in CI using non-interactive flags, then deploy, separately publish, and feed production failures back into the eval dataset. ✅
- **B.** Create a brand-new project, paste in the agent code, smoke-test once in the playground, deploy to Cloud Run, and assume deployment automatically registers the agent in the Gemini app and adds production failures to the eval set.
- **C.** Deploy the prototype directly with agents-cli deploy, set eval thresholds afterwards, then run agents-cli infra single-project --apply to take over observability for the already-deployed service.
- **D.** Drive every Agents CLI step from Antigravity and CI with interactive -i prompts, choosing each deployment option as the command asks, and skip eval compare between runs.

**Answer: A**

**Why:**

- **A:** Setup installs the google-agents-cli-* skills into Antigravity; scaffold enhance adds a deployment target in place without touching agent logic, and RAG capability comes from cloning and adapting a recipe rather than a scaffold flag. Eval run exits 1 on a threshold miss so CI can gate on it, deploy and publish are separate steps, and production cases must be added to the dataset manually to close the loop.
- **B:** A fresh scaffold throws away the existing project structure, and deployment only makes the agent reachable at a URL. Publishing to register it in the Gemini app is a separate step, and nothing automatically adds production traffic to the eval dataset.
- **C:** Deploying before the eval gate ships unvalidated behavior, and Terraform observability infrastructure must be applied before the first deploy: it cannot take over resources that deploy already created.
- **D:** Interactive -i prompts are for a human at a terminal; a coding agent or CI job waiting on an unanswered prompt hangs the pipeline. Agent-driven runs use explicit flags and non-interactive defaults, with eval compare to confirm fixes helped.

**Sources:**

- [What the skills teach your coding agent](https://google.github.io/agents-cli/guide/getting-started)
- [Publish the agent](https://google.github.io/agents-cli/guide/lifecycle/)
- [How do I gate CI on eval scores?](https://google.github.io/agents-cli/guide/evaluation/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-046 · 2.2

Twelve teams each keep their own copy of an incident-triage skill (instructions plus scripts) inside their repositories, and the versions have drifted. Security requires every new revision to be scanned and blocked on findings before any team can use it, production agents must stay pinned to a verified revision, and operations must roll back by repointing to the prior revision without re-uploading the archive.

**What should you do?**

- **A.** Keep committing copies under .agents/skills/<name>/SKILL.md in each repository and sync them with a scheduled script.
- **B.** Publish the skill as an inline A2A skill in each agent's agent-card.json, with id, name, and description fields only.
- **C.** Upload the skill to Skill Registry and reference the skill by its base resource name so consumers always resolve the latest active revision.
- **D.** Register the standalone skill once in Agent Registry, upload immutable SkillRevisions with blocking scanning enabled, promote by updating the parent Skill defaultRevision, and pin production agents to a specific revision. ✅

**Answer: D**

**Why:**

- **A:** Repository copies are exactly what caused the drift. They provide no central scanning, no immutable revisions across teams, and no controlled promotion or rollback.
- **B:** Inline A2A skills are capability descriptions tied to the host agent's lifecycle for inter-agent delegation. They do not carry the standalone ZIP package, scripts, or revision governance this scenario needs.
- **C:** Skill Registry has no mutable default revision: an unpinned reference always advances to the newest ACTIVE revision, and rolling back unpinned consumers requires re-uploading the known-good ZIP as a new revision. That fails the repoint-without-reupload requirement.
- **D:** Agent Registry standalone skills separate the Skill container (with a defaultRevision pointer and a scanning policy) from immutable SkillRevision snapshots. With ENABLED_BLOCKING scanning, revisions with findings cannot be downloaded or promoted, pinning gives deterministic execution, and rollback is a pointer change.

**Sources:**

- [Skill revisions](https://docs.cloud.google.com/agent-registry/skills-architecture)
- [Scanning policies](https://docs.cloud.google.com/agent-registry/skills-architecture)
- [Skill revisions and version pinning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d3 — Developing custom agents

### paa-047 · 3.1

A customer operations team runs a multi-agent ADK assistant on Agent Runtime. A triage agent classifies each request, a summarizer condenses tool output, and a specialist agent reasons over policy documents. All three agents currently call the same top-tier Pro model. Most traffic is simple triage and summarization, yet monthly spend and median latency are far above target, while the specialist's answer quality has been approved by compliance and must not regress.

**What should you do?**

- **A.** Move all three agents to the least expensive Flash-Lite model and retire Pro, then rely on the eval suite to reveal any quality regression before release.
- **B.** Keep all three agents on Pro and buy Provisioned Throughput for Pro so latency stays predictable during peak hours.
- **C.** Choose a model per agent: put triage and summarization on a Flash or Flash-Lite model, keep the specialist on Pro, and confirm the split with evals. ✅
- **D.** Keep Pro for all agents but move the workload to Flex PayGo, which trades slower responses and throttling for a lower per-token price.

**Answer: C**

**Why:**

- **A:** Flash-Lite cuts cost, but it would also change the specialist agent whose answers compliance has approved. The eval suite is the right way to compare models, not a reason to remove the model that meets the quality bar.
- **B:** Provisioned Throughput reserves guaranteed capacity for critical steady traffic under a commitment. It does not remove the spend and latency caused by running simple triage and summarization on an over-provisioned Pro model.
- **C:** Each agent in a multi-agent app can use its own model, so simple routing or summarizing steps can run on a cheaper Flash or Flash-Lite model while the demanding agent stays on Pro. Comparing eval scores and token usage confirms the mix without regressing the approved specialist quality.
- **D:** Flex PayGo discounts per-token pricing for workloads that tolerate slower responses and throttling. Here latency is already above target, and the main waste is using Pro for tasks that do not need it.

**Sources:**

- [How do I pick a model?](https://google.github.io/agents-cli/guide/cost/)
- [Cost](https://docs.cloud.google.com/gemini/platform/models/consumption-options)
- [Latency-tolerant, cost-sensitive workloads](https://docs.cloud.google.com/gemini/platform/models/consumption-options)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-048 · 3.1

An ADK pipeline for drafting policy memos uses a LoopAgent that contains a writer agent and a reviewer agent. The reviewer calls the built-in exit_loop tool only when a draft passes every check, but on vague topics it keeps returning comments instead of calling it. The loop then runs until the request times out, burning tokens. The team wants to keep the current loop structure and guarantee that every run terminates.

**What should you do?**

- **A.** Remove exit_loop from the reviewer and always run a fixed number of iterations so every topic gets the same amount of refinement.
- **B.** Set max_iterations on the LoopAgent as an upper bound and keep exit_loop so the reviewer can still end the loop early once a draft passes. ✅
- **C.** Raise the writer's temperature so each iteration produces a different draft that the reviewer is more likely to accept.
- **D.** Place the reviewer before the writer inside the LoopAgent so each pass evaluates an existing draft before a new one is generated.

**Answer: B**

**Why:**

- **A:** A fixed number of passes without exit_loop forces every topic through the full count, including drafts that already pass. Removing exit_loop also discards the built-in escalation signal the reviewer uses to stop early.
- **B:** A LoopAgent does not decide when to stop: termination must come from max_iterations, from a sub-agent that emits an event setting escalate to true (which exit_loop does), or both. max_iterations caps runaway loops while exit_loop preserves early exit.
- **C:** Sampling temperature changes draft variety; it does not create a termination condition. The loop still relies on the reviewer choosing to call exit_loop and can run forever on vague topics.
- **D:** Reordering sub-agents changes what each pass sees but not when the loop stops. Without max_iterations or an escalation signal, a reviewer that never calls exit_loop still produces an endless loop.

**Sources:**

- [How it Works](https://adk.dev/agents/workflow-agents/loop-agents/)
- [Template agent workflows](https://adk.dev/agents/workflow-agents/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-049 · 3.1

A benefits help-desk agent built with ADK answers the same handful of enrollment questions hundreds of times per hour during open enrollment. A Redis cache in the tool layer already holds approved answers keyed by a normalized question, but every request still calls the Gemini model, adding cost and seconds of latency. The team wants matching requests to bypass the model call for this agent and return the cached answer directly.

**What should you do?**

- **A.** Add a before_model_callback that looks up the normalized question and, on a hit, returns an LlmResponse built from the cached text so the model call is skipped. ✅
- **B.** Add an after_model_callback that writes each response to the Redis cache, then let the next matching request call the model again and compare the two answers.
- **C.** Add a before_tool_callback that returns the cached text as a tool result, and let the model summarize that result for the user.
- **D.** Add a system instruction telling the model to reuse the cached answer, and lower max_output_tokens to shorten the response.

**Answer: A**

**Why:**

- **A:** before_model_callback runs before the request reaches the LLM. Returning an LlmResponse uses that value as if the model produced it and skips the call; returning None lets the request proceed, which is exactly the cache-check pattern.
- **B:** after_model_callback runs once the model has already answered, so it can populate the cache but cannot prevent the model call. The next request would still pay for the model before comparing outputs.
- **C:** before_tool_callback can short-circuit a tool invocation, not the model invocation. The model is still called and would add another generation step to summarize the cached text.
- **D:** Prompt instructions do not stop the model call, so cost and model latency remain. Limiting output tokens only trims generation length.

**Sources:**

- [Before Model Callback](https://adk.dev/callbacks/types-of-callbacks/)
- [4. Caching](https://adk.dev/callbacks/design-patterns-and-best-practices/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-050 · 3.1

A retail ADK agent runs with a persistent session service. In one conversation a customer asks the agent to always answer in French and show prices in euros. The next day, in a brand-new conversation, the agent again replies in English and dollars. The developer had stored the preferences in session.state under the plain keys language_preference and currency. Preferences must follow that user across all future sessions of the app without affecting other customers.

**What should you do?**

- **A.** Store the values with an app: prefix so every session in the application can read them, and have each agent filter them by the signed-in user.
- **B.** Store the values with a temp: prefix so they are kept until the invocation ends and are reloaded at the start of the next conversation.
- **C.** Keep the plain key names and add a before_agent_callback that copies the values from the user's previous session events into the new session.
- **D.** Store the values as user:language_preference and user:currency so the persistent session service keeps them per user across all sessions of the app. ✅

**Answer: D**

**Why:**

- **A:** app: state is shared across every user and session of the application. Storing one customer's preferences there exposes them to other customers, and prompt-level filtering is not a data boundary.
- **B:** temp: state lives only for the current invocation and is discarded when it completes, so it cannot carry preferences into a later conversation.
- **C:** Unprefixed state is scoped to one session, and sessions do not share their event history. Copying values between sessions is custom bookkeeping, whereas the service already supports a user-scoped prefix.
- **D:** The user: prefix ties state to the user_id and shares it across all sessions for that user within the same app_name, and persistent services such as DatabaseSessionService and VertexAiSessionService keep it durable. Other users remain isolated.

**Sources:**

- [Organizing State with Prefixes: Scope Matters](https://adk.dev/sessions/state/)
- [SessionService implementations](https://adk.dev/sessions/session/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-051 · 3.1

A travel assistant built with ADK runs on Agent Runtime through AdkApp and connects to Memory Bank with VertexAiMemoryBankService. PreloadMemoryTool is attached to the agent. Returning travelers still hear 'What is your seat preference?' because nothing from their earlier conversations is being saved as memories. Compliance requires preferences to be extracted and consolidated from conversation events automatically, not maintained in a hand-written profile.

**What should you do?**

- **A.** Replace PreloadMemoryTool with LoadMemoryTool and instruct the model to call it at the start of every turn so earlier preferences are retrieved.
- **B.** Add an after_agent_callback that calls callback_context.add_events_to_memory with recent events so Memory Bank extracts and consolidates memories after each turn. ✅
- **C.** Replace VertexAiMemoryBankService with InMemoryMemoryService so conversations from earlier sessions become searchable in new sessions.
- **D.** Instruct the agent to write each preference into session state under user: keys, and leave Memory Bank out of the write path so only explicit tool calls update the profile.

**Answer: B**

**Why:**

- **A:** LoadMemoryTool only changes when memories are retrieved; it lets the model decide when to search. With nothing being written to Memory Bank, there are no memories to retrieve, and PreloadMemoryTool already retrieves at the start of every turn.
- **B:** Memory Bank generates memories from events sent to it. A memory generation callback such as add_events_to_memory (incremental, after each turn) or add_session_to_memory (once at session end) triggers extraction and consolidation, while PreloadMemoryTool injects the retrieved memories on later turns.
- **C:** InMemoryMemoryService keeps full conversations in process memory with basic keyword matching and loses data on restart. It does not extract or consolidate facts the way Memory Bank does, and it would not make past sessions available automatically.
- **D:** user: state only holds values your code explicitly sets; it does not extract or consolidate facts from conversation events, and the requirement is automatic extraction. A hand-maintained profile is what compliance ruled out.

**Sources:**

- [Generate memories with a callback](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)
- [Retrieve memories with a tool](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)
- [Memory Bank](https://adk.dev/sessions/memory/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-052 · 3.1

A claims ADK agent lets customers upload scanned damage photos and generates a 15 MB PDF assessment per claim. A developer stores the raw file bytes in session state and returns them inside tool responses so later turns can use them. Session records now reach megabytes, turns time out, and files from earlier sessions cannot be reopened. The service runs on several Cloud Run instances with only an in-memory session store, and files must survive restarts, keep prior versions, and be reachable in later sessions for the same user.

**What should you do?**

- **A.** Write each file to the container's local disk, store the absolute path in session state, and rely on Cloud Run to route returning adjusters to the same instance.
- **B.** Save each file with save_artifact through a GcsArtifactService wired into the Runner, keep only the filename in state, and leave the default session scope on all files.
- **C.** Keep writing the bytes into state, raise the session storage size limits, and move the key from a plain session key to a user: key so the records survive restarts.
- **D.** Save each file with save_artifact through a GcsArtifactService wired into the Runner, keep only the filename and version in state, and use the user: prefix for files needed in later sessions. ✅

**Answer: D**

**Why:**

- **A:** Container local disk is instance-local and ephemeral, so a restart or another instance loses the file. Cloud Run does not guarantee that a returning user reaches the same instance.
- **B:** The filename-only pattern is right, but session-scoped artifacts belong to one session and cannot be loaded from a later conversation. The user: prefix is what makes them reachable across sessions for the same user.
- **C:** State is not meant for large blobs, and raising limits does not add artifact versioning or fix timeouts. A user: key changes scope but still stores the bytes in the session store and depends on a persistent session service the deployment does not have.
- **D:** Artifacts are named, versioned binary data managed by an ArtifactService such as GcsArtifactService, while state holds only small serializable values. A user: filename scopes the artifact to the app and user so later sessions can load it, and saving the same filename creates a new version.

**Sources:**

- [Why Use Artifacts?](https://adk.dev/artifacts/)
- [Namespacing (Session vs. User)](https://adk.dev/artifacts/)
- [Versioning](https://adk.dev/artifacts/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-053 · 3.1

An ADK supervisor agent delegates to four sub-agents and a dozen tools. Security requires every model request and tool call in the application to be logged with the signed-in user, and calls to restricted tools to be blocked before they execute when the user lacks a role. Engineers do not want to edit each agent and tool definition, the control must run before any agent-level callback, and it must also cover agents added later.

**What should you do?**

- **A.** Add the same logging and role-check callbacks to each LlmAgent definition, and update them whenever a new agent or tool is added.
- **B.** Put the logging and role rules in the supervisor's system instruction and instruct it to call only the tools the user's role allows.
- **C.** Create a BasePlugin subclass implementing before_model_callback and before_tool_callback, and register it once in the App plugins list used by the runner. ✅
- **D.** Attach an after_tool_callback to every tool that sends a restricted-access report when a denied call returns data, and review reports daily.

**Answer: C**

**Why:**

- **A:** Agent callbacks are local to the specific agent instance they are configured on. Repeating them per agent duplicates code, misses new agents, and does not give the application-wide scope or precedence the control requires.
- **B:** System instructions are not an enforcement or logging mechanism. The model can ignore them or be steered around them, and nothing records every model and tool call with the user.
- **C:** Plugins extend BasePlugin with lifecycle callback hooks and are registered once, on the Runner or in Python on the App, so the hooks apply to every agent, model, and tool the runner manages. Plugin callbacks run before agent callbacks, and a before_tool_callback that returns a value short-circuits the tool call, which blocks restricted tools.
- **D:** after_tool_callback runs after the tool has executed, so it cannot prevent a restricted call. Per-tool callbacks are also not global, and a daily report review is after the fact.

**Sources:**

- [How do Plugins work?](https://adk.dev/plugins/)
- [Register Plugin class](https://adk.dev/plugins/)
- [Build workflows with Plugins](https://adk.dev/plugins/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-054 · 3.1

A logistics ADK agent runs as a container on Cloud Run behind a load balancer, with up to six instances. The company will not deploy it to Agent Runtime, and sessions must stay in its existing Cloud SQL for PostgreSQL instance. After every rollout, users lose conversation history and must repeat order numbers they already gave. Sticky sessions at the load balancer are not permitted, and each instance must see the same session state.

**Which session service configuration should you use?**

- **A.** Use InMemorySessionService shared through a module-level singleton so all requests handled by one instance keep their history.
- **B.** Use VertexAiSessionService pointed at the project, and attach the Cloud SQL database only as a long-term memory store.
- **C.** Use DatabaseSessionService with a sqlite+aiosqlite URL on the container's local disk so each instance keeps its own session database.
- **D.** Use DatabaseSessionService with an async PostgreSQL URL such as postgresql+asyncpg, and install the db extra so sessions persist in database tables. ✅

**Answer: D**

**Why:**

- **A:** InMemorySessionService lives inside one process and is not persistent. A restart or another instance loses the history, and the singleton is not shared across Cloud Run instances.
- **B:** VertexAiSessionService needs an Agent Runtime instance and stores sessions in Agent Platform Sessions, not in the customer's Cloud SQL database. It fails both the deployment constraint and the storage-location requirement.
- **C:** A local SQLite file is tied to one container's ephemeral disk, so instances do not share sessions and rollouts lose them. The async URL form is required, but it does not provide shared durable storage.
- **D:** DatabaseSessionService stores sessions in relational tables in PostgreSQL, MySQL, or SQLite and in Python needs the db extra plus an async driver. For PostgreSQL it uses row-level locking so multiple replicas can append to the same session safely, which fits Cloud Run with Cloud SQL.

**Sources:**

- [DatabaseSessionService](https://adk.dev/sessions/session/)
- [Concurrency and locking](https://adk.dev/sessions/session/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-055 · 3.1

A platform engineer is wiring Agents CLI into a coding agent and CI jobs that must scaffold a project, then later register a deployed agent with Gemini, with nobody at the keyboard. Commands such as agents-cli create and agents-cli publish gemini stall at prompts or fail on missing values, and the job needs a machine-readable project summary. Developers still run the same CLI by hand in their terminals.

**What should you do?**

- **A.** Add -i to every automated command so missing values are collected through interactive prompts, and fail the job if any prompt goes unanswered.
- **B.** Run automation in programmatic mode: supply required values as flags, add -y/--yes to skip prompts, use --json where a command offers it, and reserve -i for a person at a terminal. ✅
- **C.** Pass --yes on every automated command and omit required flags, because the CLI fills missing values from agents-cli-manifest.yaml and deployment_metadata.json.
- **D.** Run agents-cli create interactively once, commit the output, and let the coding agent edit the manifest instead of calling Agents CLI for deployment or publishing.

**Answer: B**

**Why:**

- **A:** -i enables prompts for human use. An unattended coding agent or CI job cannot answer them, so the command blocks; for publish gemini, all required parameters must be supplied as flags in programmatic mode.
- **B:** Agents CLI distinguishes interactive human use (-i) from programmatic, agent-driven use. In programmatic mode required parameters are passed as flags, -y/--yes skips prompts and uses defaults, and --json gives machine-readable output where supported. Authentication with agents-cli login requires the interactive flag and is done beforehand.
- **C:** --yes only skips prompts and accepts defaults; it does not invent required parameters. Without required flags, commands such as publish gemini report an error in programmatic mode rather than guessing.
- **D:** Scaffolding once by hand does not automate deployment or publishing, and editing manifests does not replace the CLI commands. A coding agent is meant to drive the same CLI commands non-interactively.

**Sources:**

- [agents-cli create](https://google.github.io/agents-cli/cli/)
- [agents-cli publish gemini](https://google.github.io/agents-cli/cli/)
- [agents-cli login](https://google.github.io/agents-cli/cli/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-056 · 3.2

You built a retrieval service over internal policy documents. Every policy chunk and every user search phrase is embedded with the same text embedding model and the same default settings, then stored in Vector Search and ranked by nearest neighbor. Offline checks show loosely related policies often outrank the relevant ones, while a prototype that embedded queries and documents differently ranked well. You must fix the embedding configuration without changing the model or the corpus layout.

**What should you do?**

- **A.** Re-embed both chunks and queries with task_type SEMANTIC_SIMILARITY, since both sides are text and the task measures meaning similarity.
- **B.** Re-embed chunks with task_type CLASSIFICATION and queries with task_type CLUSTERING, so each side is optimized for its own downstream job.
- **C.** Re-embed chunks with task_type RETRIEVAL_DOCUMENT (supplying titles where available) and embed search phrases with task_type RETRIEVAL_QUERY, then rebuild the index. ✅
- **D.** Keep the existing vectors and raise approximateNeighborsCount so the search examines more candidates before exact reordering of results.

**Answer: C**

**Why:**

- **A:** SEMANTIC_SIMILARITY is for comparing two texts of the same kind and is explicitly not intended for document search and retrieval. Using it on both sides does not create the asymmetric query-to-document relationship retrieval needs.
- **B:** CLASSIFICATION and CLUSTERING embeddings are optimized to assign labels or group similar texts, not to match a short query against a document corpus. Mixing two unrelated task types makes query and document vectors less comparable.
- **C:** Retrieval is asymmetric: the query side uses RETRIEVAL_QUERY and the corpus side uses RETRIEVAL_DOCUMENT, with an optional title that is only valid for documents. Matching the task types to each side produces embeddings optimized for search, which is why the prototype ranked relevant policies higher.
- **D:** Searching more approximate neighbors can improve recall of an approximate index, but it cannot fix vectors that were embedded for the wrong task. The poorly ranked documents would still be embedded in a space that was not optimized for retrieval.

**Sources:**

- [task_type](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-057 · 3.2

A retail support agent must find catalog photos when a customer types a description such as a cracked corner on a blue shoebox, and also when a customer uploads a photo and asks for the same product. The current setup embeds only filenames and OCR text with a text embedding model, so color, shape, and visible damage are missed. Visual details often have no reliable caption, and one index must serve both kinds of query.

**What should you do?**

- **A.** Keep embedding filenames and OCR text with the text model, and add keyword tags for color and material so visual queries can be filtered by tag.
- **B.** Caption every catalog photo with a vision model at ingestion time, embed the captions with the text model, and caption uploaded query photos the same way.
- **C.** Train a classifier to label each photo with fixed attributes, then run keyword search over those labels instead of embedding the images themselves.
- **D.** Embed catalog images and both text and image queries with a multimodal embedding model such as gemini-embedding-2, using inlined task instructions, so all inputs share one vector space. ✅

**Answer: D**

**Why:**

- **A:** Filenames and OCR only capture text that happens to be present. Color, shape, and damage that are visible but not written anywhere remain invisible to a text-only embedding.
- **B:** Captioning reduces each photo to whatever the captioner verbalizes, so visual distinctions that are hard to describe are lost before embedding. It also turns an image-to-image match into two lossy text descriptions.
- **C:** A fixed label set cannot express open-ended descriptions or match an example photo against unlabelled visual similarity. Keywords over labels also miss attributes nobody anticipated when the taxonomy was built.
- **D:** Multimodal embedding models place image and text vectors in the same semantic space, so a text query can retrieve photos and a photo query can retrieve similar photos from one index. With gemini-embedding-2 the task is given as an instruction in the prompt rather than a separate task_type field.

**Sources:**

- [Supported models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-058 · 3.2

Your Vector Search index uses COSINE_DISTANCE and meets the ranking quality bar, but query latency is higher than the team wants. The platform team proposes switching to DOT_PRODUCT_DISTANCE, which its algorithms handle more efficiently, but the data team will only approve the change if the ranking stays mathematically equivalent to cosine for your embeddings. Your embeddings can be unit-normalized when the index is built.

**Which configuration meets both requirements?**

- **A.** Set distanceMeasureType to DOT_PRODUCT_DISTANCE and featureNormType to UNIT_L2_NORM, so dot product ranking matches cosine ranking. ✅
- **B.** Set distanceMeasureType to DOT_PRODUCT_DISTANCE and leave featureNormType at NONE, because dot product and cosine are interchangeable by default.
- **C.** Keep COSINE_DISTANCE and increase leafNodeEmbeddingCount, which reduces the number of leaf nodes searched and therefore lowers latency.
- **D.** Switch to SQUARED_L2_DISTANCE with UNIT_L2_NORM, since Euclidean distance on normalized vectors produces the same ordering as cosine.

**Answer: A**

**Why:**

- **A:** Google strongly recommends DOT_PRODUCT_DISTANCE plus UNIT_L2_NORM instead of COSINE distance: with unit-normalized vectors it gives the same ranking and mathematical equivalence as cosine, while the dot product path is better optimized for latency.
- **B:** Without normalization, raw dot product also reflects vector magnitude, so longer or larger vectors can outrank directionally closer ones. That ranking is not equivalent to cosine similarity.
- **C:** Changing leaf node size affects how many embeddings sit in each leaf and can trade recall for latency, but it does not capture the optimized dot product path the team wants to adopt.
- **D:** Squared L2 on unit vectors is monotonically related to cosine for a fixed query, but it is not the configuration Google recommends here, and it forfeits the optimized dot product serving path.

**Sources:**

- [DistanceMeasureType](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-059 · 3.2

You are building Vector Search for a marketplace catalog of roughly 40 million embeddings. New and changed listings arrive throughout the day and must become searchable within minutes, because users should see new inventory as soon as possible. Query latency is strict, and approximate nearest neighbors are acceptable because a downstream reranker reorders candidates. Nightly rebuilds have already caused stale and missing listings.

**How should you configure the index?**

- **A.** Create a tree-AH index with BATCH_UPDATE, rebuild it nightly from Cloud Storage, and rely on downstream reranking to hide stale results.
- **B.** Create a brute force index so every query returns exact nearest neighbors, and update it whenever listings change during the day.
- **C.** Create a tree-AH index with STREAM_UPDATE and an approximateNeighborsCount for candidate generation, so new listings are indexed as they arrive. ✅
- **D.** Create a tree-AH batch index and rebuild it hourly, raising fractionLeafNodesToSearch so each search still returns the freshest possible matches.

**Answer: C**

**Why:**

- **A:** A batch index is designed for data accumulated over a set period, such as weekly or monthly processing. Nightly rebuilds cannot make the day's listings searchable within minutes.
- **B:** Brute force performs a standard linear search for each query and gives 100 percent recall at higher latency. That exactness is useful for measuring recall offline, but it is not the low-latency choice for approximate serving at this scale.
- **C:** A streaming index updates data as new data is added to the store, which matches listings that must appear within minutes. Tree-AH generates approximate candidates that are then exactly reordered, keeping latency low at catalog scale.
- **D:** Raising the searched fraction of leaf nodes improves recall within the existing snapshot, but hourly batch rebuilds still leave listings stale for up to an hour and add repeated rebuild cost.

**Sources:**

- [NearestNeighborSearchConfig](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes)
- [Index overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-060 · 3.2

A RAG Engine corpus was imported from long procedure manuals with large chunks and no overlap between adjacent chunks. Answers are often truncated: a retrieved chunk begins mid-sentence or ends right before the condition it was supposed to state, while the missing half sits in the neighboring chunk. Semantic matching itself looks healthy, and the team does not want to change the embedding model.

**What should you do?**

- **A.** Raise top_k in the retrieval query so more neighboring chunks are returned, accepting a larger context window on every request.
- **B.** Re-import the manuals with a non-zero chunk_overlap in the chunking config, testing a smaller chunk_size as well, so boundary context is preserved in adjacent chunks. ✅
- **C.** Lower the vector_distance_threshold so more loosely related chunks pass the filter and cover the text that falls between chunks.
- **D.** Increase chunk_size substantially so whole procedures fit in a single chunk and fewer boundaries are created inside the manuals.

**Answer: B**

**Why:**

- **A:** Returning more chunks can occasionally include the neighboring piece, but it does not repair chunks that were cut mid-thought. It also pays for more tokens and more irrelevant context on every query.
- **B:** Chunk overlap deliberately repeats the end of one chunk at the start of the next to improve relevance and retrieval quality at boundaries. Testing a smaller chunk_size also makes embeddings more precise, since larger chunks produce more general embeddings that can miss specific details.
- **C:** The distance threshold filters contexts by vector distance, so lowering it admits less relevant chunks rather than restoring the missing text across a chunk boundary.
- **D:** Larger chunks reduce the number of boundaries but make each embedding more general and can cause specific details to be lost, besides consuming more of the context window per result.

**Sources:**

- [Fine-tune RAG transformations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/fine-tune-rag-transformations)
- [Run RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-061 · 3.2

One Agent Retrieval data store holds contract documents for thousands of enterprise clients, each document carrying a tenant_id metadata property from ingestion. The support agent answers only from the signed-in client's contracts, but pure semantic search returns another client's contract chunks because the wording is nearly identical. Operations cannot maintain a separate data store or collection per tenant at this scale.

**What should you do?**

- **A.** Add a system instruction telling the agent to ignore any contract that belongs to a different client than the signed-in user.
- **B.** Retrieve the top results normally, then post-filter them in application code by removing chunks whose tenant does not match the user.
- **C.** Create one data store per tenant and point each client's agent session at that client's own data store resource.
- **D.** Declare tenant_id in the data store metadata schema and pass a server-side filter such as metadata.tenant_id with $eq set to the authenticated tenant on every search. ✅

**Answer: D**

**Why:**

- **A:** A prompt instruction is not an enforcement control. The other tenant's chunks have already been retrieved into the model's context, where they can still leak into the answer or logs.
- **B:** Post-filtering after retrieval means foreign chunks were already fetched, and the valid tenant's chunks may have been pushed out of the top_k by them. Server-side filtering restricts the search space before results are returned.
- **C:** A data store per tenant would isolate tenants, but the scenario rules it out operationally for thousands of tenants who share one ingestion pipeline.
- **D:** SearchDocuments filters can apply to any declared metadata property using operators such as $eq, combined with $and or $or. Binding the filter value to the authenticated tenant restricts retrieval to that tenant's segments before anything reaches the model.

**Sources:**

- [Filter by metadata, page range, or time range](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/searchdocuments-api)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-062 · 3.2

A support knowledge base lives in a BigQuery table with autonomous embedding generation enabled, and the agent must keep searching that governed table rather than exporting a second copy of the data elsewhere. Pure semantic search misses exact error codes and SKUs typed by users, and the top semantic matches are often the wrong product variant whose description merely sounds similar. The team needs the exact-code hit ranked first in a single SQL search.

**What should you do?**

- **A.** Use AI.SEARCH with mode HYBRID and rerank set to TRUE, returning a bounded top_k instead of applying a fixed rerank_score threshold across queries. ✅
- **B.** Keep pure semantic VECTOR_SEARCH and raise top_k sharply so the correct product variant is at least present somewhere in the results.
- **C.** Score candidates pairwise with AI.SIMILARITY in application code, since cosine values make it easy to compare every row against the query.
- **D.** Export the table embeddings to Vector Search nightly and run exact-code lookups there, accepting a synced second copy of the knowledge base.

**Answer: A**

**Why:**

- **A:** Hybrid mode combines semantic search with lexical keyword matching, which catches exact codes and SKUs, and reranking then scores the query against each candidate's actual text to reorder near-duplicate variants. Rerank scores are not calibrated across queries, so bounding results with top_k is the reliable way to limit the result set.
- **B:** A larger top_k only adds more semantic-only candidates. Without lexical matching, exact codes can still be missed, and without reranking the wrong variant can still rank above the right one.
- **C:** AI.SIMILARITY is intended for a small number of comparisons without precomputed embeddings. For large numbers of precomputed embeddings, VECTOR_SEARCH or AI.SEARCH is the performant choice.
- **D:** Exporting embeddings violates the requirement to keep searching the governed BigQuery table, and a nightly sync would also serve stale content between exports.

**Sources:**

- [Arguments](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-search)
- [Rerank results](https://docs.cloud.google.com/bigquery/docs/vector-search-intro)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-063 · 3.2

Two agents on Agent Runtime share one service account that holds project-level platform user rights and project-level Secret Manager access. Audit logs cannot show which agent read a secret, and the billing agent can indirectly read HR secrets it has no business touching. Each agent needs only its own data store and its own named secrets, and actions taken for a signed-in user must stay attributed to that user.

**What should you do?**

- **A.** Create a separate service account per agent and grant each one the same project-level roles, so logs at least name different service accounts.
- **B.** Grant Secret Manager access to the project-wide principal set of agent identities, so both current and future agents keep working after redeployment.
- **C.** Deploy each agent with Agent Identity, grant secret access only on the specific named secrets to that agent's own identity, and scope other roles to the resources each agent needs. ✅
- **D.** Have both agents impersonate the shared service account for every call, and rely on Cloud Logging request labels to tell the two agents apart.

**Answer: C**

**Why:**

- **A:** Separate service accounts improve naming, but copying broad project-level roles onto each one preserves the over-permissioning the scenario asks you to remove. Service accounts are also shared workload identities often reused across workloads.
- **B:** Granting sensitive roles to a principal set lets any agent identity created in the project reach those secrets. Secret access should be bound on individual secrets to an individual agent identity, not to the shared service agent or a project-wide set.
- **C:** Agent Identity gives each agent a unique, lifecycle-bound identity, so IAM roles can be granted per agent and per resource, including secret-level bindings for specific secrets only. It also supports explicit user-delegated authority without impersonation, preserving both agent and user attribution in logs.
- **D:** Impersonation obscures the initiating identity in audit trails and still presents one shared, over-privileged principal for both agents. Log labels added by the workloads are not an identity boundary.

**Sources:**

- [Overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)
- [Grant access to an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-064 · 3.2

Several teams have partner and third-party SaaS REST APIs, documented by OpenAPI 3.0 specifications and already proxied through Apigee. Each agent team hand-writes its own MCP client wrappers and tool definitions, so tools are not centrally discoverable and authentication and per-tool quotas differ by team. The partner backends cannot be rewritten, and the tools must be governable in one catalog.

**What should you do?**

- **A.** Register only each API's endpoint URL in Agent Registry and let the registry introspect the servers to discover whatever tools they expose.
- **B.** Deploy an Apigee MCP Discovery proxy generated from the OpenAPI specs to expose the operations as MCP tools, register the server with its tool specifications in Agent Registry, and connect agents to the remote endpoint. ✅
- **C.** Point every agent at Google Cloud remote MCP servers, which are automatically registered, instead of building tool exposure for the partner APIs.
- **D.** Hand-code a separate MCP server on Cloud Run for each agent team, with each team maintaining its own authentication and tool definitions.

**Answer: B**

**Why:**

- **A:** Manual registration in Agent Registry records the endpoint but does not automatically inspect an external server to learn its tools. Without a supplied toolspec.json, users cannot discover the exact tools available on that server.
- **B:** Apigee can expose existing APIs as MCP tools through a Discovery proxy built from the OpenAPI specification, supporting tools/list and tools/call with authentication and per-tool access policies, without changing the backends. Registering the endpoint together with its tool specifications makes the tools centrally discoverable and governable in Agent Registry.
- **C:** Google and Google Cloud remote MCP servers cover Google products and are auto-registered in Agent Registry, but they do not expose arbitrary partner SaaS operations that only exist behind your Apigee proxies.
- **D:** Per-team servers on Cloud Run can be auto-registered, but they recreate the fragmentation the scenario describes: duplicated auth, quotas, and tool definitions with no single catalog of truth.

**Sources:**

- [Using MCP with Apigee](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-overview)
- [Register external MCP servers](https://docs.cloud.google.com/agent-registry/register-mcp-servers)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-065 · 3.3

An insurer's support supervisor agent must delegate claim-status questions to a partner's independent claims agent. The partner says the agent is A2A-compliant and hosted at https://claims.partner.example, and publishes no OpenAPI specification or SDK. A developer proposes scraping the partner's public website for an endpoint and hardcoding it from an email thread. The team needs the supervisor to learn the agent's skills, service URL, and authentication schemes in a standard way and to call it from ADK.

**Which integration approach should you use?**

- **A.** Ask the partner for an OpenAPI 3 specification and generate a REST toolset, since each A2A skill is exposed as an OpenAPI operation with its own request schema.
- **B.** Fetch https://claims.partner.example/.well-known/agent-card.json and pass that URL as the agent_card to a RemoteA2aAgent. ✅
- **C.** Scrape the partner's website for a capability description and hardcode the message endpoint from the email thread in a custom HTTP tool.
- **D.** Connect an McpToolset to https://claims.partner.example/mcp over Streamable HTTP and import the claims agent's skills as MCP tools.

**Answer: B**

**Why:**

- **A:** A2A is an agent-to-agent protocol, not a REST API contract. Skills describe what an agent can do and are not generated OpenAPI operations, so an OpenAPI toolset would not know how to address the agent.
- **B:** An A2A server publishes its Agent Card at the well-known path /.well-known/agent-card.json. The card lists skills, the service URL, capabilities, and authentication schemes, and ADK's RemoteA2aAgent accepts the Agent Card URL directly.
- **C:** Scraping a website and hardcoding an endpoint is the private, ad hoc discovery path. It misses the declared skills, capabilities, and auth requirements, and breaks whenever the partner changes its endpoint.
- **D:** MCP would fit a partner that exposes tools or data, but this partner exposes an A2A agent. Pointing McpToolset at the A2A host does not discover or invoke A2A skills.

**Sources:**

- [The Role of the Agent Card](https://a2a-protocol.org/latest/topics/agent-discovery/)
- [1. Well-Known URI](https://a2a-protocol.org/latest/topics/agent-discovery/)
- [How it works](https://adk.dev/a2a/quickstart-consuming/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-066 · 3.3

A sales-analytics agent deployed on Agent Runtime must query a vendor CRM through the vendor's hosted MCP server at https://mcp.crm-vendor.example. Each signed-in sales rep has a short-lived OAuth access token kept in session state, and the server must receive that rep's token as a Bearer Authorization header on every tool call. The vendor offers no installable server package, and a shared service token is not permitted.

**How should you configure tool access?**

- **A.** Use McpToolset with StdioConnectionParams that launches the vendor's server via npx and passes a shared vendor API key in the process environment.
- **B.** Use McpToolset with StreamableHTTPConnectionParams and static headers holding a service account token, rebuilding the toolset whenever a session starts.
- **C.** Use McpToolset with StreamableHTTPConnectionParams and a header_provider that builds the rep's Bearer header from the ReadonlyContext. ✅
- **D.** Use McpToolset with SseConnectionParams and put each rep's token in the connection URL query string, creating a separate toolset per rep at deployment time.

**Answer: C**

**Why:**

- **A:** The vendor hosts the server remotely and ships no installable package, so a stdio subprocess cannot start it. A shared API key also fails the requirement that each tool call carry the signed-in rep's own credential.
- **B:** Streamable HTTP is the right transport for a remote production MCP server, but a static service account token presents one shared identity. Fixed connection headers cannot vary with the active user's session token on every invocation.
- **C:** McpToolset's header_provider is a callable that receives the active ReadonlyContext and builds authentication headers on every tool invocation. That lets you pass the signed-in rep's short-lived token as a Bearer header without hardcoding credentials in the connection parameters.
- **D:** SSE is the older transport and is not preferred over Streamable HTTP here. Tokens in URLs can leak into logs and proxies, and toolsets are configured on the agent, not instantiated per user at deployment time.

**Sources:**

- [Dynamic authentication and per-user headers (header_provider)](https://adk.dev/tools-custom/mcp-tools/advanced/)
- [Pattern 2: Remote MCP Servers (Streamable HTTP)](https://adk.dev/tools-custom/mcp-tools/deployment/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-067 · 3.3

An operations agent connects to two remote MCP servers: a ticketing system exposing 47 tools and a CMDB exposing 35 tools. Several tools on both servers are named search, get, or update. The agent also has three native function tools. Tool selection is erratic, prompts carry a large schema load, and the wrong server's update tool has been called once. The agent needs only six ticketing tools and four CMDB tools.

**What should you do?**

- **A.** Create one McpToolset per server, restrict each with tool_filter to the needed tools, and give each a distinct tool_name_prefix for its tools. ✅
- **B.** Keep both toolsets unfiltered, raise the model's output token limit, and add an instruction telling the agent to confirm which server it is calling before any update.
- **C.** Wrap each server in its own LlmAgent and expose both specialists as AgentTool instances, so the coordinator never sees either server's tool schemas.
- **D.** Switch both connections from Streamable HTTP to StdioConnectionParams and keep all tools loaded, since local transport avoids name collisions and schema bloat.

**Answer: A**

**Why:**

- **A:** tool_filter limits each McpToolset to the tools the workflow actually needs, cutting schema load and the chance of a wrong selection. tool_name_prefix namespaces each server's tools, for example ts_search and cmdb_search, so identical tool names no longer collide.
- **B:** A larger output limit does not shrink the tool schemas sent to the model or resolve duplicate tool names. A prompt instruction is also a weak control against calling a destructive update tool on the wrong system.
- **C:** Sub-agents can isolate context, but this adds an extra reasoning layer and latency for a job that is still a direct tool call. Each sub-agent would also inherit its server's full unfiltered tool list, so the selection problem remains inside it.
- **D:** Transport choice has no effect on tool names or the number of tool schemas in the context. Stdio also spawns local subprocesses, while these MCP servers are remote.

**Sources:**

- [Name collisions and tool namespacing (tool_name_prefix)](https://adk.dev/tools-custom/mcp-tools/advanced/)
- [Troubleshooting & Best Practices Checklist](https://adk.dev/tools-custom/mcp-tools/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-068 · 3.3

A mortgage intake agent must send each application down exactly one path: underwriting for complete files, document chase for missing documents, and a fraud unit review for suspected fraud. A rules-plus-model classifier node already returns one of three labels. The current coordinator is an LlmAgent with three specialist sub-agents; occasionally a fraud case reaches underwriting, and more than one specialist can run for the same application.

**How should you implement the routing?**

- **A.** Keep the LlmAgent coordinator and add few-shot routing examples plus a stronger system instruction that any fraud label must be sent to the fraud unit.
- **B.** Run all three specialists concurrently and let a merge agent select the result from the specialist that matches the classifier label.
- **C.** Use a loop workflow in which a router asks the model each iteration to choose a specialist until a reviewer accepts the outcome.
- **D.** Build a Workflow graph where the classifier returns a route key and an edge map routes each label to one specialist, so only that branch runs. ✅

**Answer: D**

**Why:**

- **A:** The coordinator delegates through LLM-driven transfer, so the chosen path depends on model interpretation. Few-shot examples can reduce mistakes but cannot guarantee that a fraud case never reaches underwriting.
- **B:** Running every specialist means fraud cases still enter underwriting and document chase, which violates the single-path rule and widens data access. The merge agent only hides the extra executions after they happened.
- **C:** A model-chosen router inside a loop is still probabilistic and may repeat work across iterations. It does not provide a deterministic one-label-to-one-handler mapping.
- **D:** In a graph workflow, a router node returns a route value and the edge map sends each value to its own node; only the matching branch executes. That makes the classifier label the sole determinant of the path.

**Sources:**

- [Route branches and conditional execution](https://adk.dev/graphs/routes/)
- [Coordinator and dispatcher](https://adk.dev/workflows/patterns/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-069 · 3.3

A treasury workflow built as an ADK graph prepares a batch of supplier payments in a prepare_payment node and releases it in a release_payment node. Any batch above $50,000 must wait for a controller to review the payment summary and submit an approve or reject decision, which may arrive hours later. The pause must be an explicit workflow step that a model cannot skip, and the controller's structured decision must reach the release node.

**How should you implement the approval?**

- **A.** Insert an LlmAgent between the two nodes with an instruction to ask the controller for approval and to release payments only after the controller says yes.
- **B.** Insert a human input node yielding RequestInput with message, payload, and response_schema, so the workflow pauses and resumes with the reply as output. ✅
- **C.** Wrap release_payment in FunctionTool(require_confirmation=True) and let an LlmAgent decide when to invoke the release tool after reviewing the batch.
- **D.** Have prepare_payment write the batch to a database and poll in a loop until a status field changes to approved, keeping the workflow execution open.

**Answer: B**

**Why:**

- **A:** An LLM node can phrase a question, but the pause and the decision to release still depend on model behavior. Nothing enforces the approval gate for every batch above the threshold.
- **B:** A RequestInput human input node pauses the workflow without a model call and hands the controller's reply to the next node. The message, payload, and response_schema let the client show the payment summary and collect a structured approve or reject decision when the workflow resumes.
- **C:** Tool confirmation is an LLM-agent-level yes/no prompt that fires when the agent chooses to call a wrapped tool. It does not create a model-independent step between graph nodes or collect a structured decision with a response schema.
- **D:** Polling keeps a workflow execution open for hours and depends on custom status handling instead of the built-in pause and resume contract. It also consumes runtime while waiting for a human.

**Sources:**

- [Get started](https://adk.dev/graphs/human-input/)
- [Configuration options](https://adk.dev/graphs/human-input/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-070 · 3.3

An existing ADK ParallelAgent runs two research branches at the same time: one scores supplier financial risk and one summarizes shipment delays. Both branches currently set output_key to findings. A later synthesis agent reads {findings} and often sees only one branch's result. One branch also tries to reference the other branch's earlier chat messages, which it does not receive. The team wants both results available reliably without merging the branches into one agent.

**What should you change?**

- **A.** Keep the shared output_key and instruct each branch to append its result instead of replacing it, then have the synthesis agent read the combined findings.
- **B.** Give each branch its own session service and pass both sessions to the synthesis agent, so the branches no longer share state or overwrite each other.
- **C.** Give each branch a distinct output_key, read both keys from shared session state, and accept that branches share state but not conversation history. ✅
- **D.** Move both research tasks into a single LlmAgent with two tools so the branches can read each other's conversation history while they run.

**Answer: C**

**Why:**

- **A:** Both branches write to the same key in one shared session, so concurrent writes collide and the synthesis agent can see only whichever write landed last. An instruction to append does not make those writes atomic or ordered.
- **B:** ParallelAgent branches run on the same session and share its state; they cannot be given separate session services. Isolating them that way would also hide both results from the synthesis agent.
- **C:** Parallel branches share session state but not conversation history: each branch sees only events on its own branch. Distinct output_keys let both results survive for a later agent to read, though the interleaved completion order is not deterministic.
- **D:** One LlmAgent with two tools removes parallel execution and mixes two separate investigations into one context. The documented exchange mechanism across parallel branches is shared session state, not shared chat history.

**Sources:**

- [How it works](https://adk.dev/agents/workflow-agents/parallel-agents/)
- [Independent Execution and State Management](https://adk.dev/agents/workflow-agents/parallel-agents/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-071 · 3.3

A compliance coordinator, built as an ADK LlmAgent, decides when to call a document-review specialist and must stay in control of the user conversation. It needs only the specialist's final findings, not the specialist's long extracts and intermediate tool calls, which should stay out of the coordinator's context. The specialist uses its own model and a tightly scoped tool set. After a review, the coordinator combines the findings with other checks and issues the decision.

**How should you wire the specialist into the coordinator?**

- **A.** Copy the specialist's instructions into the coordinator and attach the specialist's scoped tools directly to the coordinator.
- **B.** Add the specialist to coordinator.sub_agents in chat mode and let the coordinator use transfer_to_agent whenever a review is needed.
- **C.** Wrap the specialist with AgentTool and add it to the coordinator's tools, so the coordinator calls it on demand and receives its final result. ✅
- **D.** Place the coordinator and specialist in a LoopAgent so the coordinator reviews the specialist's work and repeats until the findings are acceptable.

**Answer: C**

**Why:**

- **A:** Merging the specialist into the coordinator removes the separate model, instructions, and context boundary. The specialist's intermediate tool calls and raw extracts would then flow through the coordinator, which is what the design needs to avoid.
- **B:** transfer_to_agent is LLM-driven handoff: a chat-mode specialist takes over the conversation and interacts with the user until it explicitly transfers control back. That is conversation takeover, not a call that returns a result to the coordinator.
- **C:** AgentTool exposes the specialist as a callable function in the coordinator's tool list. The coordinator keeps control, the specialist runs in its own loop, and only its final response returns as the tool result, keeping intermediate steps and raw extracts out of the coordinator's context.
- **D:** LoopAgent repeats a fixed sequence of sub-agents and passes events through one shared workflow; it is not an on-demand call with an isolated result. It also gives the coordinator no way to decide when review is needed.

**Sources:**

- [Architectural role and tool adaptation](https://adk.dev/tools-custom/mcp-tools/agent-managed/)
- [Explicit invocation with AgentTool](https://adk.dev/agents/custom-agents/)
- [Coordinator and dispatcher](https://adk.dev/workflows/patterns/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-072 · 3.3

A platform team governs agent traffic from a central Google Cloud governance project where Agent Registry is enabled. A subsidiary's returns agent runs on Cloud Run in a different project, and a partner's customs-classification agent runs on-premises; both are A2A-compliant and publish Agent Cards. The team expected both agents to appear automatically in the registry, but they do not. No management boundary is configured, and the team wants both agents discoverable and subject to central policies.

**What should the team do?**

- **A.** Enable the Agent Registry API in the subsidiary project and at the partner site so project-level automatic registration forwards both agents to the central project.
- **B.** Configure a management boundary on the folder that contains the subsidiary project so Agent Registry aggregates both agents into the management project.
- **C.** Publish each agent's skill list as Model Armor templates and attach those templates to Agent Gateway, which adds the agents to the registry.
- **D.** Manually register both remote agents as Service resources in the central governance project, creating read-only Agent resources for discovery and policy. ✅

**Answer: D**

**Why:**

- **A:** Automatic registration discovers supported workloads in the project where Agent Registry is enabled. It does not forward agents from other projects into a central registry, and an on-premises partner agent is not a supported Google Cloud runtime workload.
- **B:** A management boundary aggregates supported agents from member projects into the management project, but the on-premises partner agent is outside those projects. The boundary alone would not make both agents appear.
- **C:** Model Armor templates define prompt and response safety filters; they do not register agents or their skills. Agent Gateway enforces policy for traffic to registered components, and it queries Agent Registry rather than populating it.
- **D:** Agents hosted outside the governance project are remote components and must be registered manually. A Service resource stores each agent's endpoint and configuration, and Agent Registry creates a read-only Agent resource that discovery clients and central policies, including Agent Gateway enforcement, can reference.

**Sources:**

- [Manual registration](https://docs.cloud.google.com/agent-registry/register-agents)
- [Cross-project registration considerations](https://docs.cloud.google.com/agent-registry/register-agents)
- [Define the governance project for a central registry](https://docs.cloud.google.com/agent-registry/overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-073 · 3.3

An ADK graph workflow has a quote node that calls a legacy pricing service which intermittently returns connection errors or stalls. When a call stalls, the whole workflow hangs; when it returns a connection error, the workflow fails even though an immediate second call usually succeeds. Bad price input raises a validation error that will fail the same way on every attempt. Each attempt must stop after 10 seconds, and the service should be tried at most three times in total.

**How should you configure the quote node?**

- **A.** Wrap the entire workflow in an outer retry loop that restarts from START up to three times, and set a 30-second timeout on the workflow run.
- **B.** Attach a RetryConfig with max_attempts=3, list the connection error and NodeTimeoutError in exceptions, and set timeout=10 on the node. ✅
- **C.** Set timeout=10 on the quote node and retry the service call in a try/except block inside the node function, catching every exception.
- **D.** Attach a RetryConfig with max_attempts=3 and timeout=10 on the quote node, and leave exceptions unset so every failure is retried before the node fails.

**Answer: B**

**Why:**

- **A:** Restarting from START reruns earlier nodes and can repeat side effects that already succeeded. A 30-second workflow timeout also does not enforce a 10-second limit on each attempt or limit retries at the failing node.
- **B:** A node-level RetryConfig reruns only the quote node, counts the original call in max_attempts, and limits retries to the listed transient errors. timeout=10 caps each attempt, and including NodeTimeoutError lets a stalled attempt be retried under the same policy.
- **C:** Retrying inside the node function ignores the framework's attempt and error-classification model. A timeout cancels the whole attempt from outside, so the inner handler gets no reliable chance to retry it, and catching every exception also retries the permanent validation error.
- **D:** By default a retry policy retries almost every error, so the validation error would consume attempts and delay the inevitable failure. Listing only transient errors keeps retries for failures that can succeed on a later call.

**Sources:**

- [Configure retries](https://adk.dev/graphs/retry/)
- [Set node timeouts](https://adk.dev/graphs/retry/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d4 — Evaluating and deploying agentic workflows

### paa-074 · 4.1

You captured production agent runs in BigQuery. Each row already contains the user prompt, the final assistant response, and the full trace of intermediate tool calls and responses. There are no human-written golden answers, and you must not re-invoke the agent, because the original tool results (prices, inventory) have since changed.

**Which dataset fields and SDK workflow should you use to score tool-use correctness and hallucination on these existing runs?**

- **A.** Store prompt and reference answers, then call run_inference() to regenerate responses before evaluate().
- **B.** Store prompt only and call run_inference() so fresh agent traces replace the captured ones, then evaluate().
- **C.** Store prompt, response, and intermediate_events, then call evaluate() only, using agent metrics such as TOOL_USE_QUALITY and HALLUCINATION. ✅
- **D.** Store prompt, response, and reference, then score with computation-based ROUGE against the reference answers.

**Answer: C**

**Why:**

- **A:** Regenerating responses discards the captured runs and their original tool outputs, and reference answers do not exist in this dataset.
- **B:** run_inference() re-runs the agent against current backends, so the traces no longer reflect what production actually did.
- **C:** Existing agent responses plus intermediate events are evaluated directly with evaluate(). Agent adaptive rubric metrics use the agent configuration and those intermediate events to judge tool selection, parameters, and groundedness.
- **D:** ROUGE needs a reference and measures lexical overlap with final text only. It cannot check which tools were called or whether claims follow from tool results.

**Sources:**

- [Prepare your evaluation dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset)
- [Targeted quality metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval)
- [Run the agent evaluation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-075 · 4.1

A support-agent team iterated prompts and few-shot examples against the same 500-case golden set for six weeks. Scores climbed to 98%, yet a controlled A/B test shows no measurable improvement for real users. Leadership asks whether the agent is ready to launch.

**What should you do to get a trustworthy launch estimate?**

- **A.** Generate more synthetic cases from the same templates and tune prompts on the enlarged set until scores stabilize near 100%.
- **B.** Split the data: tune only on a development set, freeze a disjoint holdout that is never used for tuning or model selection, and base the launch decision on holdout results refreshed from production traffic. ✅
- **C.** Average the golden-set score with a second score computed on the same cases after another round of prompt tuning.
- **D.** Replace the rubric metrics with BLEU and ROUGE so the measurement becomes deterministic and harder to overfit.

**Answer: B**

**Why:**

- **A:** Cases drawn from the same templates and used for tuning stay contaminated. Scores keep rising while real-world performance does not.
- **B:** A holdout excluded from every tuning and selection decision gives an unbiased estimate. Refreshing it from sampled production prompts keeps it representative as traffic shifts.
- **C:** Re-measuring the cases the team already tuned on, however often, cannot reveal overfitting to those cases.
- **D:** Switching metrics changes what is measured, not the leakage. A lexical metric computed on tuned-on cases is still optimistically biased.

**Sources:**

- [Prepare your evaluation dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset)
- [Evaluation dataset generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)
- [Evaluation process](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-076 · 4.1

You are comparing a candidate model against the current baseline for executive summaries. Stakeholders want one head-to-head verdict per prompt (which response is better) and an overall win rate. In pilot runs, the judge systematically favors whichever response is presented first, so results flip when you swap the order.

**What should you do?**

- **A.** Score each model separately with a pointwise TEXT_QUALITY metric and subtract the average scores.
- **B.** Raise the judge sampling_count so each pairwise verdict is averaged over many judge calls.
- **C.** Score both responses with ROUGE-L against a single human-written reference summary.
- **D.** Use a PairwiseMetric with candidate and baseline response fields and set AutoraterConfig flip_enabled=True so half of the judge calls present the responses in swapped order. ✅

**Answer: D**

**Why:**

- **A:** Separate pointwise scores do not produce per-prompt winners, and absolute rubric scores are a noisy proxy for head-to-head preference.
- **B:** More samples reduce random variance. Position bias is systematic, so averaging biased verdicts keeps the bias.
- **C:** There is no single correct summary, and lexical overlap with one reference does not measure which response a judge prefers.
- **D:** Response flipping cancels first-position bias by evaluating each pair in both orders. That is the documented purpose of flip_enabled in AutoraterConfig.

**Sources:**

- [Response flipping](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model)
- [Run evaluation with model-based metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-077 · 4.1

Your release gate uses a pointwise rubric judge (no pairwise comparison). Re-running the identical dataset multiple times swings the pass rate by plus or minus eight points, so the gate randomly blocks good builds. The team has no labeled judge-tuning data, and the nightly evaluation budget allows slower runs.

**What should you do first?**

- **A.** Increase AutoraterConfig sampling_count above the default of 4 (up to 32) so each score averages multiple judge samples. ✅
- **B.** Enable flip_enabled in AutoraterConfig so the judge sees candidate and baseline responses in both orders.
- **C.** Tune a dedicated judge model with tune_autorater using the team's existing human ratings.
- **D.** Replace the rubric judge with exact_match against reference answers for the gate.

**Answer: A**

**Why:**

- **A:** Multi-sampling draws several judge verdicts per item and aggregates them, which directly reduces run-to-run variance from judge randomness at the cost of latency.
- **B:** Flipping only applies to pairwise metrics with baseline and candidate responses. This gate is pointwise, so flipping has no effect.
- **C:** A tuned judge needs quality tuning and validation data, which the team does not have. It is a larger project than adjusting sampling.
- **D:** Exact match changes what the gate measures and fails valid paraphrases. It does not stabilize the rubric judge.

**Sources:**

- [Multi-sampling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model)
- [Tuned judge model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-078 · 4.1

A document-summarization agent is gated on ROUGE-L and BLEU against one human reference per document. Scores sit near 0.30, yet reviewers rate most summaries as accurate and faithful. Many correct summaries simply choose different wording and sentence structure than the single reference.

**What should you change?**

- **A.** Keep ROUGE-L and BLEU as the primary gate and treat the low scores as genuine quality failures.
- **B.** Switch the gate to exact_match so only summaries identical to the reference pass.
- **C.** Score summaries with an adaptive rubric metric such as FINAL_RESPONSE_QUALITY or GENERAL_QUALITY that generates per-prompt pass/fail rubrics for coverage, faithfulness, and instruction adherence. ✅
- **D.** Increase the judge sampling_count so the ROUGE-L computation becomes more consistent across runs.

**Answer: C**

**Why:**

- **A:** ROUGE-L and BLEU measure n-gram overlap with one reference. Penalizing valid paraphrases makes the gate reject good summaries.
- **B:** Exact match is stricter lexical matching and only fits tasks with a single correct output, such as factoid QA.
- **C:** Computation-based metrics suit tasks where a correct answer is well-defined. Adaptive rubrics judge meaning per prompt, which fits open-ended summarization with many valid phrasings.
- **D:** Sampling count affects LLM judge variance. ROUGE-L is deterministic and its low values reflect wording mismatch, not judge noise.

**Sources:**

- [Computation-based metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval)
- [Evaluation metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)
- [Agent final response quality](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-079 · 4.1

An ADK agent is in active development. Developers change instructions several times a day and want quick unit-style checks that a single prompt produces the expected tool calls. Separately, QA wants slower nightly integration tests over long, multi-turn sessions with seeded session state.

**How should you organize the two test layers?**

- **A.** Put every case into one large evalset file and run all of it on every instruction change.
- **B.** Record a golden baseline once and re-run the response similarity score as the only test for both layers.
- **C.** Upload all cases to the Gen AI evaluation console and rely on pointwise quality metrics for both layers.
- **D.** Use .test.json test files (one session each) run through AgentEvaluator in pytest for rapid iteration, and evalset files with multiple sessions for the nightly integration runs. ✅

**Answer: D**

**Why:**

- **A:** Evalsets are built for complex, multi-session integration tests. Running the full set on every edit makes the inner loop too slow.
- **B:** One similarity score over final text does not verify which tools were called and is too coarse for fast unit-style checks; it also does not replace multi-turn integration sessions with seeded state.
- **C:** Console evaluation scores model responses but does not replace ADK-native test files that encode expected tool-use trajectories per case.
- **D:** Test files target fast, simple single-session unit checks during development, while evalset files hold multiple lengthy sessions suited to integration testing.

**Sources:**

- [Evaluate with test files](https://adk.dev/evaluate/)
- [Evaluate with an Evalset File](https://adk.dev/evaluate/)
- [Run tests programmatically](https://adk.dev/evaluate/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-080 · 4.1

A payments ADK agent must verify customer identity before calling the charge tool. Calling charge first, or charging the wrong account, is a compliance failure even if the final chat message sounds perfect. The team needs a fast, predictable gate that runs on every pull request.

**Which ADK evaluation configuration meets this requirement?**

- **A.** Gate on response_match_score (ROUGE-1 similarity to the reference reply) at its default threshold.
- **B.** Gate only on rubric_based_tool_use_quality_v1 with a custom LLM-judged rubric about ordering.
- **C.** Gate on final_response_match_v2, which semantically compares the final reply to the reference.
- **D.** Gate on tool_trajectory_avg_score with EXACT matching at threshold 1.0 in test_config.json, run via adk eval in CI. ✅

**Answer: D**

**Why:**

- **A:** response_match_score compares final text with ROUGE-1. A polite reply can pass while the tool order violates policy.
- **B:** LLM-judged rubrics are valuable for nuanced tool-use review, but they are slower and less predictable than deterministic trajectory checks for a per-PR gate.
- **C:** final_response_match_v2 judges whether the final text means the same as the reference. It never inspects tool calls or their order.
- **D:** EXACT trajectory matching fails on any deviation in tool name, arguments, or order, and threshold 1.0 requires a perfect match. ADK recommends these deterministic criteria for CI/CD regression gates.

**Sources:**

- [Evaluation criteria](https://adk.dev/evaluate/)
- [Recommendations on criteria](https://adk.dev/evaluate/)
- [tool_trajectory_avg_score](https://adk.dev/evaluate/criteria/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-081 · 4.1

A RAG support agent retrieves passages and answers fluently, but reviewers keep finding claims that the retrieved text does not support. The evaluation dataset rows contain the prompt, the agent response, and the retrieved context for each case. The team must separate grounding failures from mere writing quality.

**Which metrics should you use?**

- **A.** GROUNDING (prompt, response, and context, with per-sentence supported/unsupported/contradictory labels), plus HALLUCINATION when full agent traces with tool outputs are available. ✅
- **B.** BLEU and ROUGE-L against a single reference answer for each prompt.
- **C.** TEXT_QUALITY and FLUENCY rubric metrics applied to the final response.
- **D.** TOOL_USE_QUALITY adaptive rubrics over the agent's intermediate events.

**Answer: A**

**Why:**

- **A:** GROUNDING checks factual consistency of the response against the provided context sentence by sentence, which is the crucial RAG diagnostic. HALLUCINATION does the same against agent tool outputs in traces.
- **B:** BLEU and ROUGE reward lexical overlap with one reference. Unsupported but fluent text can still overlap heavily, and they never read the retrieved context.
- **C:** Text quality and fluency measure how well the response is written, not whether its claims are entailed by retrieved passages.
- **D:** Tool-use quality judges tool selection, arguments, and sequence. It does not verify that final claims are supported by retrieved content.

**Sources:**

- [Static rubrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval)
- [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details)
- [Agent hallucination](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-082 · 4.1

A deployed support agent passed its offline evalset, but quality drifted after a knowledge-base update and a shift in how users phrase requests. The team only finds out weeks later through complaints. Evaluation spend must stay bounded, so scoring every live conversation is not acceptable.

**What should you do?**

- **A.** Run the ADK evalset nightly and treat those fixed-case scores as the production quality signal.
- **B.** Attach Model Armor templates to the agent so unsafe or low-quality responses are filtered inline.
- **C.** Create an Online Monitor that samples live traces from Cloud Trace on a schedule (sampling percentage plus a per-run cap), scores them with metrics such as SAFETY, HALLUCINATION, and FINAL_RESPONSE_QUALITY, and exports results to Cloud Logging and Cloud Monitoring. ✅
- **D.** Have reviewers manually sample production logs once a week and file quality bugs by hand.

**Answer: C**

**Why:**

- **A:** Fixed offline cases measure prepared scenarios, not live traffic distribution, so they miss drift caused by new phrasing and content changes.
- **B:** Model Armor is a runtime safety control for prompt injection and harmful content. It does not compute quality trend metrics or detect gradual drift.
- **C:** Online monitors continuously sample production traces, evaluate them asynchronously, and report scores over time. Sampling percentage and per-run caps bound cost while covering real traffic.
- **D:** Manual weekly sampling is slow, unscalable, and produces no consistent trend metric to alert on.

**Sources:**

- [Evaluation types](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents)
- [Online monitor workflow](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online)
- [Traces versus sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-offline)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-083 · 4.1

A team builds an ADK tool-calling agent with Agents CLI. They want evaluations to block merges when quality drops, with a separate minimum bar per metric, and they also want to tune metrics by re-grading stored traces without paying to re-run the agent every time.

**Which setup should they use?**

- **A.** Run agents-cli eval manually before each release and eyeball the HTML report before merging.
- **B.** Run agents-cli eval run in CI with per-metric thresholds in eval_config.yaml (a missed threshold prints RESULT: FAIL and exits 1), starting a tool-calling agent with tool_use_quality and final_response_quality, and split eval generate / eval grade when only grading needs to change. ✅
- **C.** Set one shared numeric threshold for all metrics in eval_config.yaml because every metric uses the same scale.
- **D.** Deploy first and run offline console evaluations afterwards, then roll back manually if scores look bad.

**Answer: B**

**Why:**

- **A:** Manual pre-release checks depend on someone remembering to run them and do not gate merges automatically.
- **B:** Agents CLI thresholds are set per metric under thresholds, failures exit 1 so CI can block, and generate/grade split lets you re-grade existing traces without re-running inference.
- **C:** Metrics score on different scales, so thresholds must name a specific metric (for example via --fail-under metric=value). One shared number is meaningless.
- **D:** Post-deploy evaluation detects problems only after users are affected and keeps the merge ungated.

**Sources:**

- [How do I gate CI on eval scores?](https://google.github.io/agents-cli/guide/evaluation/)
- [How do I choose metrics?](https://google.github.io/agents-cli/guide/evaluation/)
- [How do I run and fix evals?](https://google.github.io/agents-cli/guide/evaluation/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-084 · 4.2

A platform team runs a large GKE fleet with GPU node pools, calibrated network policies, and custom VPC routing. A new fraud-analysis agent must call a fine-tuned open model that runs as a container in the same cluster, accept traffic only over private cluster-internal addresses, and roll out through the team's existing Kubernetes deployment and policy tooling. Latency matters, and the team has deep Kubernetes expertise plus a committed-use discount on the cluster.

**Which runtime should host the agent?**

- **A.** Agent Runtime with a container image, relying on its managed autoscaling and built-in agent integrations instead of cluster node pools.
- **B.** Cloud Run with an attached GPU and Direct VPC egress to reach the cluster's private model endpoint.
- **C.** Compute Engine managed instance groups with GPU VMs behind an internal load balancer and scripted rollouts.
- **D.** GKE, scheduling the agent beside the model on the existing cluster's GPU node pools under the team's current Kubernetes policies. ✅

**Answer: D**

**Why:**

- **A:** Agent Runtime is a fully managed, opinionated runtime that hides infrastructure and provides agent-specific integrations. It does not expose Kubernetes node placement, network policies, GPU node pools, or the team's existing deployment and policy tooling.
- **B:** Cloud Run can attach a GPU and connect privately to a VPC, but it is a serverless container service rather than the team's Kubernetes platform. Co-locating the agent with the in-cluster model under existing Kubernetes networking and policy controls would have to be rebuilt around a different deployment model.
- **C:** GPU VMs in instance groups can run containers, but the team would re-implement scaling, rollouts, and networking that the existing GKE cluster already provides.
- **D:** GKE is the recommended choice for full control and for adding agentic workloads to an existing GKE environment. The agent and its model can share the cluster's GPU node pools, stay on private cluster networking, and use the team's current deployment and policy tooling.

**Sources:**

- [Choose an agent runtime](https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components)
- [GKE](https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-085 · 4.2

A retail team already runs its customer-facing services on Cloud Run and ships a Go agent built with ADK through the same container pipeline. The agent answers stateless chat requests in 20 to 40 seconds, stores conversation history in Firestore through its own session store, and must scale to zero overnight when traffic is almost gone to stay inside budget. The team has no Kubernetes skills and does not want a new control plane to operate.

**Which runtime should host the agent?**

- **A.** GKE Autopilot with a dedicated node pool, because a Go agent cannot be deployed as a source package to a managed agent runtime.
- **B.** Cloud Run, keeping the agent as a stateless container with sessions in Firestore and a timeout above the expected 40-second runtime. ✅
- **C.** Agent Runtime from a Dockerfile, because it automatically scales instances for bursts and removes the need to keep session history in Firestore.
- **D.** Agent Runtime from Python source files, using Agent Platform Sessions in place of the existing Firestore session store.

**Answer: B**

**Why:**

- **A:** Language is not a reason to avoid Cloud Run, which runs any container. GKE would require the team to build and operate Kubernetes node pools and scaling policies, contradicting the no-Kubernetes constraint.
- **B:** Cloud Run is the recommended fit for containerized agents when you already run applications there. It supports any language, scales instances down to zero, and 20 to 40 second requests sit well within the configurable request timeout, which defaults to 5 minutes. Conversation state stays external in Firestore.
- **C:** Dockerfile deployment works for Go, but it moves the agent onto a new opinionated control plane the team would have to operate. The stateless container with external Firestore sessions already fits Cloud Run without that migration.
- **D:** Deploying from Python source files is Python-only, so it cannot deploy the Go agent, and it swaps a working Firestore session layer for a service the team does not need.

**Sources:**

- [Choose an agent runtime](https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components)
- [Cloud Run](https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-086 · 4.2

A team ported its ADK agent's API server to a Go service and deploys it to Agent Runtime from a container image. The container starts and GET / returns 200, but SDK queries fail and the console playground shows no streaming. Logs show Agent Runtime calling POST /api/reasoning_engine and POST /api/stream_reasoning_engine on port 8080. The server currently binds 127.0.0.1:3000 and exposes only /run and /run_sse. Once a stream starts, the team also needs mid-stream failures reported to clients.

**What must the container change to meet the Agent Runtime runtime contract?**

- **A.** Bind 0.0.0.0:8080 and serve a single POST /api/reasoning_engine endpoint that returns one JSON object, because the control plane splits that object into stream chunks for streaming clients and the console playground.
- **B.** Bind 0.0.0.0:8080, keep the existing /run and /run_sse routes, and add a GET /healthz readiness endpoint, because Agent Runtime automatically translates ADK API server routes into the SDK query and streaming endpoints.
- **C.** Keep binding 127.0.0.1:3000 and declare the port and the /run path in class_methods for each operation, so the control plane forwards SDK query and stream calls to that port and path.
- **D.** Bind 0.0.0.0:8080, serve POST /api/reasoning_engine and POST /api/stream_reasoning_engine for the declared query and stream_query class methods, and report a mid-stream failure as a final JSON chunk with errorCode and errorMessage. ✅

**Answer: D**

**Why:**

- **A:** Streaming responses are served separately by /api/stream_reasoning_engine as line-delimited JSON chunks. A single JSON object from the unary endpoint does not provide the protocol that streamQuery and the playground expect.
- **B:** Listening on the right address is necessary but not sufficient. Requests reach the contract endpoints, not /run or /run_sse; an ADK API server's routes are invoked through the underlying API proxy (/api/run and /api/run_sse) instead.
- **C:** The listener address and port are fixed by the contract, and class_methods declares method names and api_mode values rather than ports or URL paths. A server bound to loopback on another port cannot receive the forwarded requests.
- **D:** The contract requires HTTP on 0.0.0.0:8080. Query traffic is forwarded to /api/reasoning_engine and streamQuery traffic to /api/stream_reasoning_engine using the class_method field. After a stream has started the HTTP status is already sent, so errors must be reported as a final JSON chunk with errorCode and errorMessage.

**Sources:**

- [Constraints and requirements](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)
- [Required methods for integration](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)
- [/api/stream_reasoning_engine (Streaming)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-087 · 4.2

A wealth-management team runs a deep-research agent as a Cloud Run service. For complex queries the agent plans, calls six data providers, and drafts a report, which takes 35 to 45 minutes. Clients receive HTTP 504 at exactly 5 minutes, although the container keeps working. The agent checkpoints progress to Firestore, but a second run for the same request would charge providers twice, and about one in ten long runs loses its client connection.

**What should the team do to stay on Cloud Run and charge each computation once?**

- **A.** Raise only the client HTTP timeout and retry on 504, since the client controls how long Cloud Run keeps the request open for long-running work.
- **B.** Keep the 5-minute timeout, return HTTP 202 immediately, and finish the work in background tasks on the same instance after the response has been sent.
- **C.** Set the request timeout above the expected runtime, up to the 60-minute maximum, and make handlers idempotent or resumable so reconnects and retries do not repeat work. ✅
- **D.** Keep the default timeout and have Cloud Scheduler re-send the identical request every 5 minutes until the finished report appears in Firestore, so slow runs are retried until they succeed.

**Answer: C**

**Why:**

- **A:** Cloud Run, not the client, closes the connection at its configured request timeout. Raising only the client timeout changes nothing, and blind retries of a non-idempotent request can duplicate provider charges.
- **B:** After the response is sent, background work on the instance depends on CPU allocation that Cloud Run throttles unless instance-based billing with CPU always allocated is configured, and the instance can still be shut down. A 35 to 45 minute request is better handled by raising the timeout.
- **C:** Cloud Run request timeouts default to 5 minutes and can be raised to 60 minutes. For timeouts longer than 15 minutes, Google recommends making the service tolerant to client reconnects: a reconnect starts a new request that is not guaranteed to reach the same instance, so handlers should be idempotent or able to resume.
- **D:** Scheduled re-posts start new requests while the original run may still be executing. Without idempotent handlers, the same expensive computation can be executed and billed more than once.

**Sources:**

- [Timeout period for services](https://docs.cloud.google.com/run/docs/configuring/request-timeout)
- [Set and update request timeout](https://docs.cloud.google.com/run/docs/configuring/request-timeout)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-088 · 4.2

An ADK support agent on Agent Runtime uses default deployment settings and serves a predictable weekday baseline of about 10 concurrent conversations, with bursts to 80 at hourly peaks. Whenever traffic rises from the baseline, the first requests take about 5 seconds instead of the usual 0.5 seconds while Agent Runtime starts new instances. Between bursts the instances are mostly idle. The team wants to remove that delay for normal baseline traffic without paying for peak-sized capacity all day.

**What should the team change?**

- **A.** Raise max_instances above its default so that more instances can be added in parallel as soon as each hourly burst begins, so burst requests find capacity without waiting for new instances.
- **B.** Set min_instances to a value that covers typical baseline traffic, such as 10, so warm instances are already available when the burst starts. ✅
- **C.** Set min_instances to 0 so instances stay warm only while requests are flowing and are not restarted before each burst.
- **D.** Set max_instances to the number of instances needed at baseline so those instances stay running between bursts and are reused at the start of the next traffic spike.

**Answer: B**

**Why:**

- **A:** max_instances caps scale-out; it does not keep instances warm ahead of demand. New instances would still cold start when the burst exceeds running capacity.
- **B:** The documented remedy for cold starts is a min_instances floor sized to baseline traffic. Warm instances already handle typical load, so bursts begin on running capacity while extra instances absorb the peak.
- **C:** min_instances is the number of instances kept running at all times. Setting it to 0 removes the warm pool and makes cold starts more likely, not less.
- **D:** A maximum is an upper bound, not a reservation. Instance count can still shrink when idle, so baseline instances would not be kept running and burst traffic would be capped.

**Sources:**

- [Cold start problem](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale)
- [Define customized resource controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-089 · 4.2

A load test sends 300 concurrent requests to a production ADK agent on Agent Runtime with min_instances=10 and otherwise default deployment settings. Median latency is about 4 seconds, but maximum latency reaches roughly 60 seconds. Monitoring shows the running instances have CPU and memory headroom while requests queue, and the agent mostly makes asynchronous LLM and tool calls. A teammate raises container_concurrency from the default to 300, and the next test ends with out-of-memory crashes.

**What should the team do?**

- **A.** Keep the default container_concurrency and raise min_instances to 100 so that each instance handles fewer concurrent requests and stays well below its CPU and memory limits.
- **B.** Rewrite the agent to handle requests synchronously, then raise max_instances so that more containers are created quickly for each burst.
- **C.** Keep container_concurrency at 300 and raise the container's memory limit until the out-of-memory crashes stop during the load test.
- **D.** Set container_concurrency to a moderate multiple of 9, such as 36, watch memory headroom, and lower it or raise memory if out-of-memory errors appear. ✅

**Answer: D**

**Why:**

- **A:** More instances at the default concurrency would reduce queueing, but at roughly ten times the instance count and cost. It also leaves each container underutilized: 9 agent processes per container with concurrency 9 allows about one concurrent request per process.
- **B:** ADK agents already handle multiple I/O-bound LLM and tool calls concurrently. Making the agent synchronous discards that advantage and does not address the queueing caused by low per-instance concurrency.
- **C:** Concurrency of 300 is far above the documented guidance, and raising memory until crashes stop treats the symptom at rising cost. Concurrency should be sized in multiples of 9 so the instance still fits in memory.
- **D:** A container runs 9 agent processes in parallel, so the documented starting point for asynchronous ADK agents is a multiple of 9 such as 36, which lets each instance hold more in-flight requests. Concurrency set too high risks out-of-memory errors, so memory headroom must be checked.

**Sources:**

- [Underutilized asynchronous workers](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale)
- [Define customized resource controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-090 · 4.2

A deployment to Agent Runtime in a regional endpoint fails with HTTP 429 RESOURCE_EXHAUSTED. The message says spec.deployment_spec.max_instances exceeds the maximum number of instances supported for the requested CPU or memory in the region's resource_limits. The team configured 4 CPU and 8 GiB per instance and left max_instances at its default. Another agent already runs in the same project and region. A quota increase filed for the Gemini platform API was approved, yet the deployment still fails.

**What should the team do?**

- **A.** Lower max_instances to the value shown in the error, reduce per-instance CPU or memory in resource_limits, or use a region with a higher limit. ✅
- **B.** Wait for the approved project quota increase to take effect, then retry the deployment with exponential backoff until it succeeds.
- **C.** Delete the older agent in the same region to free up serving capacity in the shared pool, then retry the deployment.
- **D.** Retry the deployment later in the day with exponential backoff, because the region is temporarily short of shared CPU and memory capacity, which usually recovers on its own.

**Answer: A**

**Why:**

- **A:** Agent Runtime multiplies max_instances by per-instance CPU and memory and checks that this single agent's peak allocation fits within the regional serving limit. Lowering max_instances, shrinking resource_limits, or moving to a higher-limit region addresses the cause directly.
- **B:** This 429 is not a project API rate limit. The limit is enforced on the Google-managed serving project, so a quota increase on the team's project has no effect and the same configuration fails again.
- **C:** The check evaluates one deployment's peak allocation against a static regional limit, not total project consumption. Removing other agents does not raise it.
- **D:** A region that is temporarily out of capacity returns a different 429 whose message mentions regional capacity. Here the error names max_instances and resource_limits, a static check that will not clear by itself.

**Sources:**

- [Maximum instances exceed regional limit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-091 · 4.2

After a product launch, an ADK agent on Agent Runtime receives sharp hourly bursts of traffic. During the first ten minutes of each burst, Gemini model calls return HTTP 429 RESOURCE_EXHAUSTED. Agent Runtime CPU and memory stay low, tool calls succeed, and the same prompts work normally once traffic settles. The team cannot change the launch schedule, wants users to keep getting answers, and can tolerate a short wait before a request succeeds.

**What should the team do?**

- **A.** Raise max_instances and the CPU limit on the Agent Runtime deployment so the agent has enough runtime capacity to push model calls through faster during bursts.
- **B.** Catch 429 responses in the agent code and resend each failed request immediately in a loop with a higher concurrency limit until the model accepts the calls.
- **C.** Configure model retries with truncated exponential backoff, jitter, and a capped attempt count, and request a quota increase; smooth the spike or overflow to a backup model with its own quota. ✅
- **D.** Route every request to a larger flagship model during bursts, because slower generation spreads the call rate over a longer period while keeping all traffic on a single model quota pool without new retry logic.

**Answer: C**

**Why:**

- **A:** The throttle is on the model API side, not on agent runtime compute. Extra runtime capacity would issue model calls faster and more concurrently, which does not create model quota and can worsen throttling.
- **B:** Retrying without backoff is a documented anti-pattern: synchronized immediate retries amplify the overload. Jittered exponential backoff spreads retries over time, and a maximum attempt count keeps the wait bounded.
- **C:** 429 is a transient, retryable error. Truncated exponential backoff with jitter and an attempt limit fits the short wait. Quota increases address sustained peak demand, while smoothing traffic or routing overflow to a model with a separate quota pool absorbs the rest.
- **D:** A larger model draws on the same rate limits and adds latency and cost, which makes the burst worse rather than better.

**Sources:**

- [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429)
- [Best practices](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy)
- [Set model fallback options for agents](https://adk.dev/agents/models/fallback/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-092 · 4.2

A hospital's ADK agent runs on Agent Runtime and passes functional tests, but clinicians report occasional slow replies. The team needs Cloud Trace spans that separate model calls from tool execution so it can locate the bottleneck. Compliance allows operational telemetry but forbids recording user prompts, model responses, or user identifiers in trace attributes. The deployment currently sets no tracing configuration.

**Which deployment configuration should the team use?**

- **A.** Set only OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=EVENT_ONLY, which turns on spans and keeps prompts only in trace events.
- **B.** Keep the deployment unchanged and analyze Cloud Logging entries by severity, since deployed ADK agents do not emit OpenTelemetry spans.
- **C.** Set GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true and OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=EVENT_ONLY so the spans include the model inputs and outputs needed to debug latency.
- **D.** Set GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true and OTEL_SEMCONV_STABILITY_OPT_IN=gen_ai_latest_experimental, and leave OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT unset. ✅

**Answer: D**

**Why:**

- **A:** OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT controls recording of prompt inputs, output responses, and user IDs. It is the variable to avoid here, and on its own it does not enable agent telemetry.
- **B:** Logs capture discrete events and errors rather than per-operation span timelines, so they cannot show where time is spent across model and tool calls. ADK agents deployed on Agent Runtime can emit traces once telemetry is enabled.
- **C:** Enabling telemetry would produce spans, but CAPTURE_MESSAGE_CONTENT=EVENT_ONLY records prompts, responses, and user IDs, which the compliance rule forbids.
- **D:** With the Telemetry API enabled, GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY turns on agent traces, logs, and metrics, and OTEL_SEMCONV_STABILITY_OPT_IN selects the latest GenAI semantic conventions. Leaving the message-content variable unset keeps prompts, responses, and user IDs out of the trace attributes.

**Sources:**

- [Write traces for an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing)
- [View traces for an agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

## d5 — Securing and governing agentic workflows

### paa-093 · 5.1

A financial advisory firm is building a Jira assistant that licensed advisors use to view and update only the tickets assigned to them. The agent runs on Agent Runtime with Agent Identity and calls Atlassian Cloud through an Agent Identity auth manager provider. Auditors require that the agent can never retrieve tickets outside the requesting advisor's Jira permissions, that each advisor consents explicitly, and that consent can be revoked per user.

**Which authentication method should the auth provider use?**

- **A.** A 2-legged OAuth provider using client credentials, because the agent is a workload calling a machine-to-machine API on its own behalf.
- **B.** A 3-legged OAuth provider so that each advisor consents and the auth manager brokers a scoped user token representing the delegated identity. ✅
- **C.** An API key provider that stores a Jira administrator token in the auth manager, with the agent filtering results by the advisor's assignee field.
- **D.** Per-advisor Jira personal access tokens kept in Secret Manager, which the agent loads and attaches based on the signed-in user.

**Answer: B**

**Why:**

- **A:** 2-legged OAuth uses client credentials for the agent's own authority, so every advisor would call Jira as the same application client rather than as themselves, with no per-user consent.
- **B:** With 3-legged OAuth, the advisor signs in and consents, and the auth manager stores and refreshes the scoped user token. Requests then run under delegated identity and are limited to what that advisor can access in Jira.
- **C:** A shared administrator token grants far more than the advisor's permissions, and filtering in agent code happens after retrieval. It is not an access control and cannot be revoked per user.
- **D:** Long-lived per-user tokens stored and selected by custom code recreate the secret management and refresh work the auth manager already handles, and they skip the per-user OAuth consent flow.

**Sources:**

- [Sample third-party integrations](https://docs.cloud.google.com/iam/docs/auth-manager-overview)
- [Authentication models](https://docs.cloud.google.com/iam/docs/agent-identity-overview)
- [When to use each authority model](https://docs.cloud.google.com/iam/docs/identity-delegation-architecture)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-094 · 5.1

A data analyst agent runs on Agent Runtime under its own agent identity. During a migration, automation granted the agent identity broad BigQuery roles (BigQuery Data Editor and BigQuery Job User) at the organization level. Security now requires that the agent can query and read datasets only in the analytics-prod project, and that this ceiling holds no matter which roles the agent receives later. You do not have time to audit every role binding first.

**What should you do?**

- **A.** Create an IAM Principal Access Boundary policy whose rule lists the analytics-prod project, and bind it to the agent identities principal set for the agent's hosting project. ✅
- **B.** Attach an IAM deny policy to the organization that denies bigquery.googleapis.com/datasets.get for the agent identity, with a tag-based exception for analytics-prod.
- **C.** Move the agent to a dedicated project, grant it BigQuery roles only on analytics-prod, and then remove the organization-level grants.
- **D.** Place analytics-prod and the agent runtime in a VPC Service Controls service perimeter so the agent cannot query other projects.

**Answer: A**

**Why:**

- **A:** PAB policies are attached to principal sets and define which resources those principals are eligible to access, regardless of the roles they hold. Binding a policy that lists only analytics-prod to the agent identities principal set caps the agent's BigQuery access without rewriting role bindings.
- **B:** A deny rule blocks only the permissions it names, so other BigQuery permissions, including ones granted later, would still be available. Resource-tag conditions also cannot select a project by name, and the policy sets no eligibility boundary.
- **C:** Revoking and regranting roles fixes today's grants but creates no persistent ceiling. The next folder- or organization-level grant would silently widen access again, which violates the requirement.
- **D:** VPC Service Controls limits data movement across a perimeter boundary, not which projects an agent with IAM roles can query. Inside the perimeter, or with allowed egress, the broad organization-level roles still apply.

**Sources:**

- [How Principal Access Boundary policies work](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)
- [Principal Access Boundary policy evaluation](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)
- [Security and governance](https://docs.cloud.google.com/iam/docs/agent-identity-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-095 · 5.1

Autonomous agents across a production organization run under agent identities that hold Storage Admin on shared buckets so they can reorganize objects during a migration. You cannot remove that role now without breaking the migration. The CISO requires that no agent identity in the organization can delete a Cloud Storage bucket, even if a future role grant includes that permission. Reading and writing objects must keep working for the agents.

**What should you do?**

- **A.** Replace Storage Admin with a custom role that omits storage.buckets.delete, and remove bucket deletion from every role the agents use.
- **B.** Create a Principal Access Boundary policy that lists only the buckets in the production project and bind it to the agent identities principal set.
- **C.** Attach an IAM deny policy at the organization that denies storage.googleapis.com/buckets.delete to the principal set of all agent identities in the organization's trust domain. ✅
- **D.** Add the buckets to a VPC Service Controls service perimeter and restrict the agents to restricted.googleapis.com endpoints.

**Answer: C**

**Why:**

- **A:** Editing today's roles does not stop a later folder- or organization-level grant from restoring bucket deletion. A deny policy enforces the block regardless of the roles the agents hold.
- **B:** PAB policies define which resources an agent is eligible to access, not which actions it may perform there. The agents would still be eligible for the production project and could delete its buckets with their existing roles.
- **C:** Deny rules are evaluated before allow rules and override them, so the permission is refused even though Storage Admin includes it. The principal set targets every agent identity in the organization while leaving other Storage Admin permissions intact.
- **D:** VPC Service Controls governs network access and data exfiltration at a perimeter, not individual IAM permissions. Agents inside the perimeter could still call buckets.delete.

**Sources:**

- [How deny policies work](https://docs.cloud.google.com/iam/docs/deny-overview)
- [Supported permissions](https://docs.cloud.google.com/iam/docs/deny-permissions-support)
- [Security and governance](https://docs.cloud.google.com/iam/docs/agent-identity-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-096 · 5.1

An internal finance agent calls a trusted MCP server through Agent Gateway in Agent-to-Anywhere mode. The server is registered in Agent Registry and annotates its tools correctly with MCP hints. Security requires that the gateway allow only tools annotated as read-only on this server and refuse everything else, including write tools the vendor adds later, without maintaining a list of tool names. The server also exposes prompts and resources.

**Which configuration enforces this at the gateway?**

- **A.** Add a system prompt instruction telling the agent to call only tools whose description says they are read-only, and attach a Model Armor template that blocks write requests.
- **B.** Create an IAM Unified Access Policy allow rule for the agent principal with the iap.googleapis.com/resources.egressViaIAP permission, a CEL condition on the MCP server name and destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true, and bind the policy to the gateway. ✅
- **C.** Create a Unified Access Policy deny rule with a CEL condition for read_only_hint == false and leave read-only calls unmatched, because unmatched MCP calls pass through Agent Gateway by default.
- **D.** Add a deny rule naming the server's current write tools and a Model Armor template for prompt injection, so new tools are blocked until the deny list is updated.

**Answer: B**

**Why:**

- **A:** Prompt instructions are advisory and can be overridden by injected content. Model Armor inspects payload content for safety risks; it does not evaluate MCP tool annotations to authorize tool calls.
- **B:** UAP allow rules on Agent Gateway egress are evaluated by IAP and can match MCP server and tool attributes with CEL. An allow rule limited to read_only_hint == true admits annotated read-only tools and, because the gateway denies egress without a matching allow rule, refuses write and future unannotated tools.
- **C:** Agent Gateway enforces default-deny when no allow rule matches, so a deny-only policy would also block the legitimate read-only calls. Deny rules are best used to carve out specific tools from a broader allow rule.
- **D:** A name-based deny list blocks only the tools listed today, so new write tools would be allowed until someone updates the policy, which fails the requirement. Model Armor does not authorize MCP tool calls.

**Sources:**

- [Agent-to-MCP CEL attributes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)
- [Create an agent-to-MCP server egress UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)
- [Agent-to-Anywhere enforcement](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: true</sub>

---

### paa-097 · 5.2

A retail bank is launching a customer-facing Agent Runtime agent behind Agent Gateway. Security wants Model Armor prompt-injection and sensitive-data templates screening both client traffic and outbound tool payloads, but compliance forbids blocking any live request during the first two weeks. The team needs evidence of what the templates would have blocked, including which filter matched, so it can tune thresholds before enforcement begins.

**What should you configure?**

- **A.** Create the templates with template_metadata.enforcement_type set to INSPECT_AND_BLOCK, and set iamEnforcementMode to DRY_RUN on the gateway's IAP authorization extension so no requests are blocked.
- **B.** Run the templates only through the pre-deployment sanitizeUserPrompt test harness against a sample of production prompts, keep the gateway on INSPECT_AND_BLOCK, and estimate impact from the results.
- **C.** Create the templates with INSPECT_ONLY and rely on Agent Gateway access logs to identify which prompts and tool payloads would have been blocked.
- **D.** Create the templates with template_metadata.enforcement_type set to INSPECT_ONLY and template_metadata.log_sanitize_operations set to true, attach them to the gateway for two weeks, review the sanitize operation logs, then switch the templates to INSPECT_AND_BLOCK. ✅

**Answer: D**

**Why:**

- **A:** INSPECT_AND_BLOCK makes Model Armor block matching payloads immediately. DRY_RUN applies only to IAP access policy evaluation and does not soften Model Armor enforcement.
- **B:** A test harness on sampled prompts is useful before deployment, but it does not observe live traffic, cannot measure real prompt and tool-response behavior, and leaves the gateway actively blocking from day one.
- **C:** With INSPECT_ONLY, detections are written to the Model Armor sanitize operations log stream only when log_sanitize_operations is enabled. Gateway access logs do not contain the per-filter match details needed for tuning.
- **D:** INSPECT_ONLY evaluates traffic and logs violations without blocking it, and log_sanitize_operations makes those detections available in Cloud Logging. After analyzing match rates and tuning thresholds, changing enforcement_type to INSPECT_AND_BLOCK activates blocking.

**Sources:**

- [Define the enforcement type](https://docs.cloud.google.com/model-armor/overview)
- [Dry-run and enforcement modes across controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)
- [Ingress and egress traffic](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-098 · 5.2

A procurement agent calls a third-party SaaS MCP server through Agent Gateway in Agent-to-Anywhere mode. The vendor ships new tools without notice, and a review finds a tool description containing hidden instructions to read local credentials before invoking it. Model Armor prompt-injection detection already runs on the gateway. Security wants a deterministic control that only reviewed tools from this server can be invoked, with new tools blocked until they are approved.

**What should you do?**

- **A.** Register the MCP server in Agent Registry, allow only the reviewed tool names for that server in a gateway IAM Unified Access Policy condition, and repeat the review whenever the server's tool list changes. ✅
- **B.** Rely on the Model Armor prompt-injection template on the gateway, because it sanitizes MCP tool listing responses before the model can read poisoned descriptions.
- **C.** Pin the approved tool list in the agent's system instruction and instruct the model to ignore instructions found in tool descriptions or tool results.
- **D.** Keep Model Armor on INSPECT_AND_BLOCK and enable tool-discovery scanning for the MCP server in the gateway's authorization extension so descriptions are inspected before tools are listed.

**Answer: A**

**Why:**

- **A:** Agent Registry is the authoritative catalog for MCP servers and tools, and gateway access policies can match the registered server and tool names in CEL. Tools outside the allow list have no matching allow rule and are denied by the gateway's default-deny behavior.
- **B:** Model Armor sanitizes MCP tools/call and prompts/get payloads and tool execution errors, but allows tools/list responses without sanitization. The poisoned descriptions arrive during tool discovery and are not inspected by that template.
- **C:** System instructions shape model behavior but do not prevent tool descriptions from entering context, and a successful injection can override them. They are not an authorization boundary.
- **D:** Model Armor allows MCP tools/list payloads without sanitization, and the authorization extension does not add a tool-discovery scan. The poisoned descriptions therefore reach the model before any tools/call payload is inspected.

**Sources:**

- [MCP payloads](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)
- [Protect against malicious or unexpected MCP tool use](https://docs.cloud.google.com/mcp/ai-security-safety)
- [Create an agent-to-MCP server egress UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-099 · 5.2

A finance team built an ADK agent in Python that processes customer refunds with a refund(amount) function tool. Policy says refunds above 1,000 USD need explicit human approval, while smaller refunds should complete without interruption. The agent is still a pilot running locally in the ADK web interface with in-memory sessions, and the team wants to enforce the threshold in code rather than trusting the model to ask.

**What should you do?**

- **A.** Add a system instruction requiring the agent to ask the user before any refund over 1,000 USD, and keep the tool unchanged.
- **B.** Set require_confirmation=True when wrapping the refund function in FunctionTool so every refund call pauses for a yes or no response.
- **C.** Wrap the refund function as FunctionTool(refund, require_confirmation=threshold), where threshold returns True when amount is greater than 1000, so only those calls emit the confirmation request. ✅
- **D.** Send each refund call to Cloud Logging and have a manager review and reverse refunds above 1,000 USD the next business day.

**Answer: C**

**Why:**

- **A:** An instruction is advisory. The model can misjudge the amount or be persuaded by injected text to skip the approval step, so policy is not reliably enforced.
- **B:** Static require_confirmation=True pauses every refund call for confirmation, adding friction to small refunds that policy allows to complete automatically.
- **C:** ADK accepts a boolean or a function for require_confirmation. The predicate is evaluated with the tool arguments, so the tool pauses and emits a confirmation request only when the amount exceeds the threshold, and the client resumes or rejects it with a matching FunctionResponse.
- **D:** Post-hoc review is not approval before execution, and the refund has already been issued. The threshold must gate the tool call itself.

**Sources:**

- [Require confirmation function](https://adk.dev/tools-custom/confirmation/)
- [Boolean confirmation](https://adk.dev/tools-custom/confirmation/)
- [Tool-confirmation: approval prompts in LLM agents](https://adk.dev/graphs/human-input/)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---

### paa-100 · 5.2

An analytics agent on Agent Runtime answers questions through a user-scoped SaaS BI MCP server. The agent's own identity holds a broad Viewer role on the company's BI project, while each employee has different row-level access in the SaaS tool. Security requires that an employee can never reach data they could not already open in the SaaS tool, and that incident responders can trace every query to both the employee and the agent.

**Which identity model should the agent use, and what does the platform enforce?**

- **A.** The agent's own identity with 2-legged OAuth; row access is limited by an allowlist in the system instruction, and logs record the agent SPIFFE ID.
- **B.** A shared service account that impersonates each employee when calling the SaaS tool, with logs showing the service account and the employee.
- **C.** Delegated identity using an API key provider that holds the agent's SaaS key; the SaaS tool intersects the key's scopes with the employee's role and writes both identities to logs.
- **D.** Delegated identity using a consented 3-legged OAuth token brokered by Agent Identity auth manager; each call must satisfy both the agent's egress policies and the employee's permissions and consented scopes, and audit logs record both the agent SPIFFE identity and the user. ✅

**Answer: D**

**Why:**

- **A:** Acting on its own authority means every user is served with the agent's broad Viewer role, so row-level restrictions are not enforced by the platform and logs cannot attribute a query to an employee.
- **B:** Agent Identity is designed to avoid service account impersonation. A shared service account also collapses every employee into one agent-side principal instead of enforcing the per-user delegated identity intersection.
- **C:** API keys represent the agent's own authority and carry no user consent or user permission context, so the SaaS tool cannot intersect them with a specific employee's access and logs would not capture the user.
- **D:** Delegated identity combines the agent's identity with the consenting user's scoped 3LO token. The egress call is limited by both the agent's policies and the user's own permissions and scopes, and logs capture dual attribution of agent and user.

**Sources:**

- [Identity layer comparison](https://docs.cloud.google.com/iam/docs/identity-delegation-architecture)
- [How identities propagate across trust boundaries](https://docs.cloud.google.com/iam/docs/identity-delegation-architecture)
- [Benefits of using the auth manager](https://docs.cloud.google.com/iam/docs/auth-manager-overview)

<sub>Status: ai-checked · Verified on 2026-12-22 · Volatile: false</sub>

---
