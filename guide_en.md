# Professional Agentic Architect — Study Guide

This guide prepares you for the **Google Cloud Professional Agentic Architect** certification (exam code `paa` in this repository). It is written for experienced cloud architects and engineers who want the architecture decisions, product boundaries and exam signals in one place, not a paraphrase of the documentation.

The guide follows the official exam guide effective **November 2026**. Every section covers one domain, maps its sub-objectives, compares the services you are expected to choose between, and lists the traps that wrong options usually represent. Product names match the current Gemini Enterprise Agent Platform documentation.

> **Unofficial community resource.** Not affiliated with or endorsed by Google. Certification details and product behavior change; confirm against the [official exam guide](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf) and the live documentation.

## Exam at a glance

| | |
| --- | --- |
| Certification | Google Cloud Certified Professional Agentic Architect |
| Format | Part 1: proctored multiple-choice exam delivered by Pearson. Part 2: hands-on labs in Google Skills, offered after passing Part 1 |
| Length | 2 hours |
| Questions | 50–60 multiple choice |
| Fee | $200 (plus tax where applicable) |
| Languages | English, Japanese |
| Validity | 1 year |
| Prerequisites | None. Recommended: 3+ years building, testing, deploying and managing cloud solutions, including 1+ year building agentic solutions on Google Cloud |
| Official guide | [professional_agentic_architect_exam_guide_english.pdf](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf) |
| Official training | [Professional Agentic Architect Certification learning path](https://www.skills.google/paths/4525) |

## Blueprint

| Domain | Weight | Sub-objectives |
| --- | ---: | --- |
| [1. Building agents using low-code tools](#1-building-agents-using-low-code-tools-13-of-the-exam) | ~13% | 1.1 Configure agentic workflows and behavior using low-code tools. 1.2 Connect enterprise data to Gemini Enterprise. |
| [2. Using coding agents for application development](#2-using-coding-agents-for-application-development-17-of-the-exam) | ~17% | 2.1 Use coding agents effectively. 2.2 Customize coding agents for enterprise workflows. |
| [3. Developing custom agents](#3-developing-custom-agents-33-of-the-exam) | ~33% | 3.1 Design and build agentic workflows in code. 3.2 Integrate enterprise domain knowledge. 3.3 Orchestrate and coordinate agentic workflows. |
| [4. Evaluating and deploying agentic workflows](#4-evaluating-and-deploying-agentic-workflows-22-of-the-exam) | ~22% | 4.1 Evaluate agents in development and in production. 4.2 Deploy and scale production workloads. |
| [5. Securing and governing agentic workflows](#5-securing-and-governing-agentic-workflows-15-of-the-exam) | ~15% | 5.1 Configure agent security and governance. 5.2 Implement secure agent behavior and execution. |

Domain 3 is a third of the exam. Domain 4 is another fifth. Together, custom agents, evaluation and deployment account for 55% of the score. Low-code tools are the smallest domain by weight, but its scenarios are concrete and easy to get right once you know how Workflow Builder, CX Agent Studio and Gemini Enterprise data stores actually behave.

## How to use this guide

1. **Skim the blueprint table above, then read [Section 3](#3-developing-custom-agents-33-of-the-exam) first** if you already build agents with ADK. It is the longest section and anchors most cross-domain scenarios.
2. **Read the "Exam signals" bullets in each subsection.** They translate phrases in a scenario into the architectural choice the exam expects.
3. **Practice after each section.** Open the [practice lab](practice/index.html) and filter to the matching domain. Read the explanation for every option, including the ones you eliminated correctly.
4. **Use the comparison tables as recall prompts.** Cover the right-hand column and explain each row aloud. If you cannot justify a choice with a constraint, re-read that subsection.
5. **Finish with two timed exams** in the practice lab at 60 questions and 120 minutes, then review every missed question against its linked source.

## A mental model for the whole exam

Almost every Professional Agentic Architect question is a choice between four layers. Asking "which layer does this decision belong to?" eliminates most wrong options.

| Layer | Question it answers | Representative controls and services |
| --- | --- | --- |
| **Model and prompt** | What does the model see and how is it instructed? | Gemini models, system instructions, few-shot and chain-of-thought templates, grounding, context caching, model selection (Flash vs Pro, SLM vs LLM). |
| **Agent logic and tools** | How does the agent plan, call tools, keep state and hand off work? | ADK agents, callbacks, tools and MCP servers, sessions and Memory Bank, artifacts, graph and dynamic workflows, A2A. |
| **Data** | What knowledge can the agent retrieve, and who can see it? | Gemini Enterprise data stores, parsers and chunking, RAG Engine, Vector Search, Agent Search, BigQuery, Agent Identity and IAM. |
| **Platform and governance** | What is guaranteed regardless of model behavior? | Agent Runtime, Cloud Run and GKE, Agent Gateway, Agent Registry, Model Armor, IAP and Principal Access Boundary policies, human-in-the-loop, observability. |

Three recurring rules separate the right answer from the plausible one:

- **Guidance versus guarantee.** A system prompt or instruction file shapes behavior. If a rule must always hold — no PII in responses, no writes without approval, no access to destructive tools — the answer is a platform control: Model Armor with Sensitive Data Protection, a gateway policy, a human approval gate, least-privilege IAM or validation code.
- **Native managed capability first.** When the platform has a purpose-built control (layout parser, VertexAiSessionService, Agent Registry, managed code execution sandbox, Agent Gateway), the right answer is rarely a custom webhook, a self-managed Redis, a regex filter or a bespoke extractor. The custom option usually fails a "minimal overhead", "without code changes" or "managed" constraint.
- **Right protocol for the right boundary.** MCP connects an agent to tools and data. A2A connects independent agents. Using one for the other's job is a common distractor.

Now start with [Domain 1](#1-building-agents-using-low-code-tools-13-of-the-exam), or jump straight to the domain where your practice score is weakest.

---

## 1. Building agents using low-code tools (13% of the exam)

This domain tests configuring Google Cloud's low-code agent surfaces rather than coding them: Workflow Builder, CX Agent Studio, and the Gemini Enterprise / Agent Search data layer. Questions ask which control is deterministic and how enterprise data is parsed, chunked, permissioned and cited.

### 1.1 Configuring agentic workflows and behavior with Workflow Builder and CX Agent Studio

**Workflow Builder (formerly Agent Designer)** builds *workflows*: agents in the Gemini Enterprise web app that run a sequence of steps when a trigger fires.

- **Triggers.** *Manual* runs start when a user types `@<workflow name>` in chat. *Schedule* triggers take a frequency from minutes to months, or a cron expression, plus a time zone. *Event* triggers fire on connector data changes, scoped by connector and filter, and are starting conditions, not canvas nodes.
- **Steps.** A *Gemini Agent* node is the AI step: instructions, knowledge, connected apps, skills, model and output shape. Connector actions split into read-only search (per-action, with deterministic filters) and mutative add/update (one connector toggle, gated by human review). *Request info* is the human-in-the-loop step. Output can be JSON matching your schema.
- **Variables.** Outputs of one step become typed inputs to the next.

**Deterministic vs non-deterministic work.** Flow-control steps carry the orchestration logic: *condition* branches on a variable with comparison operators (AND/OR); *filter* narrows a list; *loop* runs inner steps per item. Gemini Agent nodes are probabilistic: the model picks which enabled tool to call and how to phrase results. "Route refunds over $500 to a human" is therefore a condition on structured JSON output, not a sentence inside the agent node. Limits: one subagent level, 50 subagents per chat root, 100 nodes, sequential subagents.

**Schedules are a classic trap.** A *workflow* schedule trigger lives on the canvas (Runs); a *chat agent* schedule lives on the Schedule tab (Chats). Chat-agent schedules run on the author's delegated credentials, which expire every **14 days** and must be refreshed manually or runs stop. Schedules need multi-region locations, may slip up to 5 minutes, and runs touching other people need approval.

**CX Agent Studio** targets conversational agents (voice and chat):

| Scenario | Use |
|---|---|
| Guided process, approvals, connector write-back, scheduled or event-driven runs | Workflow Builder: visual flow control, HITL steps, connectors |
| Conversational agent with parent/child routing, voice or web channels | CX Agent Studio agents: instructions, tools, handoff rules, callbacks |
| Deterministic state-machine logic (sequential data capture, authentication) | **Flow-based agent** backed by a Dialogflow CX flow; not for intent classification or canned replies |

**Instructions as templates.** CX Agent Studio instructions support modular components rendered before each model call. `{{variable}}` is static substitution (a missing value leaves the placeholder literal). `{variable}` is dynamic tracking: the value stays literal and changes are appended to history, preserving prefix caching. Control-flow (`{% if %}`) and channel or modality tags add conditional text. Ordering matters: `before_agent_callback`, then instruction rendering, then `before_model_callback`, then the model. A variable driving an `{% if %}` branch must be set in `before_agent_callback`; setting it in `before_model_callback` only affects the next turn.

**Callbacks** are Python hooks that run outside the model, so they are deterministic, but each invocation pays sandbox overhead (no private network, no `pip install`). Prefer built-ins first.

| Callback | Returning a value |
|---|---|
| `before_agent_callback` (before the agent handles the turn) | `Content` is returned and the agent is not invoked |
| `before_model_callback` (before each LLM request) | `LlmResponse` replaces the model call (guardrail, canned answer) |
| `after_model_callback` (after each model response) | `LlmResponse` replaces the response (redaction, reformatting) |
| `before_tool_callback` (before a tool executes) | A dict becomes the tool result; the tool is skipped |
| `after_tool_callback` (after a tool returns) | A dict overrides the tool response |

**Handoff rules** make parent/child transfers deterministic: force a transfer when a condition is met, or block transfers until it is met. Conditions use variables (text, number, boolean; one AND/OR operator; blocking rules cannot use code) or a Python snippet. Instruction-only routing is non-deterministic.

**Flows as deterministic islands.** A flow-based agent hands the conversation to a Dialogflow CX flow via `DetectIntent` until `END_SESSION`, then control returns. These flows are the "state-based workflows" of pages, transition routes and event handlers. Only explicitly mapped inputs cross into the flow (not app variables or `_session`), and mapped inputs are reinjected every turn; treat each flow as a black box.

**System instructions vs prompt templates.** [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction) are processed before the prompt; use them for persona, rules, tone, output format and context the user should not edit. They don't prevent jailbreaks. In-console [prompt templates](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-templates) parameterize a prompt with `{curly_brace}` variables; they cannot replace system instructions and do not support multimodal prompts. Pair them with [prompt design strategies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies): few-shot examples to pin format and tone, and explicit reasoning steps (chain-of-thought) for multi-step tasks — never an example that gives the answer before its reasoning.

**Exam signals**
- "Run every Monday and post a digest" → workflow schedule trigger; "remind me daily in my own chat" → chat agent schedule, with the 14-day refresh.
- "An approver must sign off before a Jira ticket changes" → Request info step plus a mutative connector toggle.
- "Skip the LLM on banned input" → `before_model_callback`; "redact output" → `after_model_callback`.

### 1.2 Connecting enterprise data to Gemini Enterprise

**Apps, data stores and connectors.** A Gemini Enterprise app (engine) answers from connected data stores; several per app is blended search. Each data store holds one data type, and third-party connectors create one data store per entity type. See [apps and data stores](https://docs.cloud.google.com/gemini/enterprise/docs/apps-data-stores).

| Dimension | Data federation | Data ingestion (indexing) |
|---|---|---|
| Where data lives | Queried in place at request time | Copied into the Gemini Enterprise index |
| Freshness and quality | Live, good for fast-changing tickets; no index, so quality can be lower | Bounded by sync schedule; full layout parsing and chunking |
| Data exposure | Query text reaches third-party backends under their terms | Stays in your project region (CMEK supported) |

**One-time vs periodic.** Imports from Cloud Storage or BigQuery are one-time: refreshing means re-importing with `reconciliationMode` `INCREMENTAL` (upsert by ID) or `FULL` (rebase, removing documents no longer in the source). Connectors schedule their own syncs: full syncs every 3 hours to 3 days (entity-only or identity-only full syncs can stretch to 7 days); incremental entity syncs every 3 hours by default, required to run more often than full syncs; and identity syncs that resolve group membership for ACLs.

**Parsing.** Set `documentProcessingConfig.defaultParsingConfig` at data store creation, with per-file-type overrides under `parsingConfigOverrides`.

| Parser | Use when | Behavior |
|---|---|---|
| **Layout** (default in Gemini Enterprise; recommended) | Documents where hierarchy matters | Detects paragraphs, tables, lists, titles, headings and images in PDF, HTML, DOCX, PPTX, XLSX, XLSM; enables layout-aware chunking |
| **Digital** | Simple machine-readable text, or as fallback | Paragraph text only; used automatically for unsupported file types (such as TXT under layout) and when an API request omits `defaultParsingConfig` |
| **OCR** | Scanned PDFs or PDFs with text inside images | PDF only; first 500 pages. Set `useNativeText: true` for mixed PDFs so machine-readable text merges with OCR output |

Layout parsing adds image and table annotation: each detected image or table is stored with a generated description in the same chunk, and that annotation influences retrieval and can be cited. For HTML, `excludeHtmlElements`, `excludeHtmlClasses` and `excludeHtmlIds` strip boilerplate such as `nav`, `footer` or cookie banners. Parser changes on an existing data store apply only to new imports. Full layout capability needs ingestion mode.

**Chunking for RAG.** Layout-based chunking makes search return relevant chunks instead of whole documents. `chunkSize` is in tokens, 100–500 with a default of 500; `includeAncestorHeadings: true` prepends section headings to mid-document chunks. Chunking cannot be switched on or off after data store creation. Requests can return up to 5 previous and 5 next adjacent chunks.

```json
"documentProcessingConfig": {
  "chunkingConfig": {
    "layoutBasedChunkingConfig": { "chunkSize": 400, "includeAncestorHeadings": true }
  },
  "defaultParsingConfig": { "layoutParsingConfig": {} }
}
```

**Multimodal ingestion.** Images inside documents are handled by layout-parser annotation. Video and audio use [Agent Retrieval managed ingestion](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores): one data store holds either documents (`UNSTRUCTURED`) or video (`VIDEO`), not both, and managed ingestion is available only in `us-east4` and `europe-west4`. Video is sliced into fixed windows of 5.01–80 seconds (default 30). With `audio_mode: ENABLED` the first audio track is multiplexed into the same multimodal embedding as the frames, so queries match spoken dialogue; other tracks are ignored. Embeddings are fixed to `gemini-embedding-2` at 768 dimensions; oversized files are skipped.

**Metadata and ACLs.** Attach metadata with a JSONL/NDJSON sidecar (document `id`, `structData` or `jsonData`, `content.uri`) or as BigQuery columns; it powers filters and facets. For permission-aware answers over custom sources, set `"aclEnabled": "true"` at data store creation and supply ACL metadata (`acl_info` or a dedicated column) — see [Configure access controls](https://docs.cloud.google.com/gemini/enterprise/docs/identity). Third-party connectors derive ACLs from identity syncs instead.

**Grounding and citations with Agent Search.** Grounded answers cite supporting passages. Agent Search's check grounding API validates an answer candidate (up to 4,096 tokens) against up to 200 facts and returns a support score from 0 to 1 plus claim-level citations in under 500 ms. Claims are sentences and must be wholly entailed by a fact. `citationThreshold` (0–1, default 0.6) trades citation count for confidence and can filter hallucinated claims.

**Exam signals**
- "Scanned contracts plus native-text PDFs must be searchable" → ingestion mode, OCR parser with `useNativeText: true`.
- "Citations must point to the exact section" → layout parser with chunking and `includeAncestorHeadings`.
- "New hires must never retrieve documents they can't open in the source" → ACL-enabled store or connector identity sync, never a prompt instruction.
- "Search training videos by what is said" → video data store in Agent Retrieval with `audio_mode: ENABLED`.

### Common traps

- Storing policy logic in instructions and expecting determinism; use conditions, handoff rules, callbacks or flows when the model must not decide.
- Confusing chat-agent schedules (14-day credential refresh) with workflow schedule triggers.
- Putting large static manuals in a node's Knowledge box (loaded in full every turn) instead of a chunked data store.
- Expecting chunking to be toggleable after store creation, or a parser change to re-parse existing documents.
- Treating `{variable}` and `{{variable}}` as interchangeable, or setting an `{% if %}` variable in `before_model_callback` and expecting this turn to change.
- Using the digital parser for scanned PDFs (OCR stops at page 500), or assuming federated connectors match ingested search quality or sync in real time.

### Sources

- https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/workflows
- https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/flow-control-steps
- https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/schedule-chat-agent
- https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/modular-components
- https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/callback
- https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/handoff
- https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents
- https://docs.cloud.google.com/gemini/enterprise/docs/connectors/introduction-to-connectors-and-data-stores

## 2. Using coding agents for application development (17% of the exam)

This domain covers the developer-facing half of agentic architecture: configuring coding agents to reach real tools without becoming a privilege-escalation path, containing them in sandboxes, and applying them to modernization and vulnerability work. It then productizes those practices as skills, rules, hooks, plugins, and subagents, governed through Gemini Enterprise and the skill registries.

### 2.1 Using coding agents effectively

The main exam surface is **Antigravity**: App, CLI (`agy`, Gemini CLI's successor), IDE extensions, and a Python SDK. **Claude Code on Google Cloud** points the same kind of agent at Agent Platform models with Google Cloud credentials. For enterprises, Antigravity is licensed and governed through Gemini Enterprise. All run with the developer's reach on a workstation, so ask: *what can the agent touch?*

**Connecting MCP servers.** `mcp_config.json` holds one `mcpServers` map; each entry declares one transport—`command` for local `stdio` (`args`, `env`, `cwd`) or `serverUrl` for remote Streamable HTTP (`headers`, `oauth`). Global config is `~/.gemini/config/mcp_config.json`; workspace config `.agents/mcp_config.json`. `agy mcp add|list|enable|disable|remove` edits the global file. `authProviderType: "google_credentials"` attaches ADC only for trusted Google domains, `localhost`, or a `unix://` socket.

```json
{
  "mcpServers": {
    "sqlite-explorer": { "command": "node", "args": ["/usr/local/bin/sqlite-mcp-server.js"] },
    "bigquery": { "serverUrl": "https://bigquery.googleapis.com/mcp/", "authProviderType": "google_credentials" }
  }
}
```

Tools lazy-load by default; mark frequent ones `"eager": true` under `tools.<name>`. MCP tools default to **Ask**, matched by `mcp(server/tool)` or `mcp(server/*)`.

**Permissions.** Operations are `action(target)` values evaluated against Deny, Ask, and Allow with strict precedence **Deny > Ask > Allow**. Actions: `read_file`, `write_file`, `command`, `read_url`, `execute_url`, `download_url`, `mcp`. Workspace access is allowed by default; `write_file` implies `read_file`; denying read denies write. Repo `mcp_config.json` stays blocked in Restricted Mode until the workspace is trusted.

| Control | Values | Effect |
|---|---|---|
| CLI `toolPermission` | `request-review` (default), `proceed-in-sandbox`, `strict`, `always-proceed` | Prompts unless allowed; runs only sandboxed commands without prompts; prompts on every tool action; or skips prompting (`--dangerously-skip-permissions`) |
| CLI mode | `default`, `accept-edits`, `auto`, `plan` | `auto` approves workspace edits, sandboxes commands, and auto-evaluates commands outside the sandbox; `plan` analyzes read-only first |
| App preset | Request Review (default), Auto, Turbo | Auto needs the sandbox and is absent for work/enterprise accounts; Turbo disables the sandbox |

**Terminal sandbox.** Built on native OS primitives—Linux namespaces, macOS `sandbox-exec`, Windows AppContainer—with no VM or image startup cost. Project and temp directories are writable, but `~/.ssh`, `.env`, `~/.git-credentials`, user config, and network access are blocked by default. `read_url` grants become the network allowlist; `write_file` grants become read-write mounts. Enable it in `~/.gemini/antigravity-cli/settings.json` (`"enableTerminalSandbox": true`) or with `agy --sandbox`. Without host support both are ignored, `auto` is hidden, and `proceed-in-sandbox` degrades to `request-review`. It is containment, not a mode.

**Headless mode for CI.** `agy -p` runs one prompt and exits; the answer goes to stdout, diagnostics to stderr. `--output-format` is `text`, `json` (one envelope with `status`, `response`, `usage`), or `stream-json` (NDJSON `init`, `step_update`, `result`). Runs have no default timeout, hence `--print-timeout`. Unapproved actions are soft-denied: the run continues, exits `0`, and logs to stderr—so check `status` and stderr, and pin `--mode`, `--model`, and allow rules.

**Platform-level secure sandboxes.** The terminal sandbox protects a workstation; these protect the fleet.

| Environment | Isolation | Choose it for / constraint |
|---|---|---|
| Cloud Workstations, agent-optimized | Managed container VM; centralized image, IAM, VPC-SC | Long idle-prone human+agent sessions; default stop deletes the VM, so use `IdleAction.SUSPEND` |
| GKE Agent Sandbox | Dedicated Pod with gVisor or microVM; default-deny NetworkPolicy | Untrusted generated code at scale; you run the controller and must choose a runtime |
| Agent Platform Code Execution | Managed sandbox; limited filesystem, no network | Agent-run snippets; preinstalled libraries only, no snapshots, TTL up to 14 days |

Workstations agent-optimized pairs suspension with keep-alive hooks: a hook starts `/google/scripts/keep_alive.sh` during agent work and kills it while awaiting review, so the idle timer suspends the VM with RAM, processes, and agent context intact while compute billing stops. GKE Agent Sandbox uses `Sandbox`, `SandboxClaim`, `SandboxWarmPool`, and `SandboxTemplate` to hand out pre-warmed, kernel-isolated Pods in under a second; template Pods get a default-deny NetworkPolicy, and Pod snapshots (gVisor only) preserve state.

**Refactoring, runtime optimization, and vulnerability patching.** Modernization Hub assesses .NET/Java archives in Cloud Storage, reports blockers, and proposes transformation paths without provisioning machines; Antigravity or its CLI then refactors framework calls, decomposes monoliths, and generates multi-stage Dockerfiles for GKE or Cloud Run. Lambda-to-Cloud-Run is the same recipe: convert event handlers to stateless HTTP handlers, containerize, autoscale. Containerizing also optimizes runtime—fewer servers to patch, smaller images, faster cold starts. For vulnerabilities, reproduce with a failing test or proof-of-concept inside the sandbox, patch minimally, rerun tests, and review the diff; plan mode and narrow permissions keep exploit code off real hosts.

**Threat model.** Coding agents are indirect-prompt-injection targets: instructions hide in repository files, dependency READMEs, issues, web pages, or MCP output. Risks are injection-driven tool abuse, credential theft (`.env`, SSH keys, ambient ADC), host modification via unsandboxed commands, and over-broad grants (`command(*)` in Allow, `always-proceed`). Mitigate with least-privilege rules, sandboxing, blocking hooks, workspace trust, diff review, and organizational controls: internet-free Cloud Workstations, VPC Service Controls, Principal Access Boundaries, and Model Armor.

**Exam signals**
- "Agent needs database and ticketing tools" → MCP server scoped by `mcp(server/tool)`.
- "Pipeline must never hang on approval" → `agy -p` with `--sandbox`, `--print-timeout`, pinned `--mode`.
- "Session idles overnight and must resume without idle compute charges" → `IdleAction.SUSPEND` plus keep-alive hooks.
- "Hosts run untrusted generated code" → GKE Agent Sandbox with gVisor; for snippets, Code Execution.

### 2.2 Customizing coding agents for enterprise workflows

Customizations are files, mostly under `.agents/`, so they are reviewed and shared like code. Rules encode invariants, skills encode procedures, hooks enforce at runtime, subagents divide work, and plugins package all of it.

**Skills.** A skill is `.agents/skills/<name>/SKILL.md` with YAML frontmatter (`name`, required `description` saying when to use it) plus optional `references/`, `scripts/`, `examples/`, and `resources/`. Progressive disclosure exposes only names and descriptions each turn; when relevant, the agent reads `SKILL.md`, then pulls references or runs scripts on demand. Keep bodies short, offload detail to `references/`, and add negative triggers ("Don't use for...") when skills overlap. Read budgets are about 800 lines/45 KiB per file; user skills share a 20,000-token customization budget with subagents, workflows, and MCP tools.

```markdown
---
name: db-migration
description: Creates and validates PostgreSQL migrations. Use for schema changes; don't use for ad-hoc queries.
---
Run `scripts/check_migration.sh --help` first, then follow references/rollback.md before editing.
```

**Rules.** Rules load from `AGENTS.md`/`GEMINI.md` and `.agents/rules/*.md` at the workspace and parent folders up to the repository root. `rules/` files require frontmatter: `trigger` is `always_on`, `model_decision` (only path and description inject until needed), `glob` (activates on `globs` like `"*.proto, **/*.go"`), or `manual` (@-mention only). A missing or misspelled trigger silently discards the rule. Scanning is one level deep; nested folders need `.agents/rules.json`. Rule for "always use X"; skill for "how we do Y".

**Hooks.** `hooks.json` (workspace `.agents/hooks.json`, global `~/.gemini/config/hooks.json`, or a plugin) binds `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `SessionStart`, and `Stop` to commands selected by a `matcher` regex on tool names. Input is JSON on stdin, output JSON on stdout. `PreToolUse` returns `decision`: `allow`, `auto_approve`, `deny`, `ask`, `force_ask`, or `deny_unless_prior_grant`, plus optional `reason`, argument `overwrite`, and `permissionOverrides`. `PostToolUse` can set `overwriteResult` to redact secrets. Default timeout is 30 seconds. User and workspace hooks **fail open** on crashes or bad JSON, so a safety gate must catch its own errors and exit `0` with `{"decision": "deny", "reason": "..."}`; enterprise admin hooks fail closed.

**Plugins and subagents.** A plugin is a directory with `plugin.json` (or `.antigravity-plugin/plugin.json`) plus optional `skills/`, `agents/`, `rules/`, `hooks.json`, `mcp_config.json`, and `scripts/`; `agy plugin validate` checks it. Custom subagents live in `.agents/agents/<name>.md` with frontmatter for `name`, `description`, a `tools` allowlist, `model` (`inherit`, `flash`, `pro`), and dependent customizations. They start with clean context and inherit the workspace, use an isolated Git worktree (`branch`), or share storage. Subagents report privately to the parent; `/swarm` adds named workers and a verifier on a shared board; `/teamwork` (paid) adds scope interviews and milestone gates; `/boost` (paid) iterates implement–challenge–verify.

**Enterprise controls.** **Settings > AI developer tools** in Gemini Enterprise is Antigravity's admin plane. The plugin toggles differ: **Enable agent plugins** governs whether any external, marketplace, local, or workspace plugin (with its MCP servers, skills, hooks) loads or runs; turning it off also disables the marketplace and install/enable commands. **Enable the plugin marketplace** only blocks browsing and catalog installs—installed, local, and workspace plugins keep working. Policies fail closed if they cannot be fetched, and console policy overrides MDM `pluginControls` in `admin_settings.json` for signed-in Gemini Enterprise users. The page also sets outside-workspace file access, terminal auto-execution, sandbox mode, MCP allowlists, authorized models, and logging.

**Agents CLI.** `uvx google-agents-cli setup` installs the `agents-cli` binary plus seven `google-agents-cli-*` skills teaching a coding agent the agent lifecycle; it augments Antigravity. The loop is spec → `agents-cli create` (ADK Python default; Go, experimental Java/Kotlin/TypeScript, LangChain, Claude Agent SDK, or custom templates) → build → `agents-cli eval run` → `deploy` (Agent Runtime, Cloud Run, GKE) → `publish` → observe in Cloud Trace and BigQuery. `eval run` executes the dataset, grades traces against built-in or custom metrics, writes HTML/JSON reports, and with `thresholds` prints `RESULT: PASS|FAIL` and exits `1` on a miss—CI gates on that exit code. In **agent mode** the coding agent reads the skills and chooses commands; in **human mode** a developer or script invokes them directly.

**Sharing, versioning, and registries.** Committing `.agents/` shares customizations with a team; plugins distribute them; registries govern them across projects.

| Store | Versioning | Governance |
|---|---|---|
| Repository `.agents/` | Git | Reviewed like code; no central policy |
| Skill Registry | `Skill` plus immutable `SkillRevision` per create/update; base name resolves to latest active | Pin agents to a revision resource name; roll back by re-uploading the known-good ZIP |
| Agent Registry standalone skills | `Skill` with mutable `defaultRevision`; immutable revisions, publishers, lifecycle | `ENABLED_BLOCKING` scanning (default) blocks download or promotion on findings; private skills use a `private-` prefix |

Agent Registry also indexes inline A2A skills from Agent Cards. Lifecycle: Draft → Active → Disabled (recoverable) → Deprecated → Decommissioned (terminal).

**Exam signals**
- "Team conventions whenever a `.tf` file is touched" → glob-triggered rule.
- "Block commits with API keys regardless of model behavior" → fail-closed `PreToolUse` hook.
- "Security approves each skill revision before use" → Agent Registry blocking scans; pin the revision.
- "Prompts must not regress in CI" → `agents-cli eval run` thresholds and exit code.

### Common traps

- Treating Allow as absolute: Ask beats Allow, and Deny beats both.
- Confusing App Auto with CLI `auto`; both need the sandbox and are absent for work/enterprise accounts.
- Assuming `agy -p` fails loudly on a blocked action; it continues and exits `0`.
- Relying on a workspace `PreToolUse` hook to fail closed; execution errors fail open unless it catches its own errors and denies.
- Picking the Marketplace toggle to block all plugins; that requires turning Enable agent plugins off.
- Expecting a movable `defaultRevision` in Skill Registry; only Agent Registry has one—Skill Registry serves the latest active revision unless consumers pin one.
- Pointing Code Execution at repository work—it has no network and no custom libraries.

### Sources

- https://antigravity.google/docs/permissions
- https://antigravity.google/docs/sandbox/
- https://antigravity.google/docs/cli/headless
- https://antigravity.google/docs/hooks/
- https://antigravity.google/docs/skills/
- https://docs.cloud.google.com/workstations/docs/agent-optimized-development
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/machine-learning/agent-sandbox
- https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings
- https://google.github.io/agents-cli/guide/lifecycle/

## 3. Developing custom agents (33% of the exam)

This domain is the engineering core: about one question in three asks you to choose a model, an ADK construct, a retrieval service, or an orchestration pattern for a scenario. Questions pair a constraint (latency, residency, tenant isolation, cost, auditability) with plausible options and reward the one matching both the constraint and the product's default behaviour. 3.1 covers the agent and its runtime services, 3.2 the knowledge and tools it uses, 3.3 how agents cooperate under governance.

### 3.1 Choosing models and building agents with ADK

**Model selection.** Order the criteria: quality on your own eval set, data handling and residency, latency, then cost per successful task (including retries and extra tool turns). "Largest" and "cheapest" are both wrong defaults.

| Option | Choose when | Trade-off |
|---|---|---|
| Gemini Pro (SaaS) | Planning, complex tool use, long-context synthesis | Highest token cost and latency; usually the orchestrator or hard cases |
| Gemini Flash (SaaS) | Default agent tier: balanced tool calling, multimodality, cost | May miss nuance Pro handles; verify on evals |
| Flash-Lite or fine-tuned SLM | High-volume classification, extraction, routing; edge or on-device latency limits | Narrow scope; needs tuning and its own evals |
| Open-weight model on a Model Garden endpoint | Weights or prompts must stay inside your boundary, tuned self-managed models, or steady high utilization beats per-token pricing | Pay for idle GPUs; you own patching, scaling, evaluation |

SaaS Gemini models process data in your chosen location with no infrastructure; open-weight models (Gemma, Llama, Mistral) deploy from Model Garden to private endpoints you control, and organization policies can restrict which models are deployable. Self-hosting wins on residency, customization, and sustained utilization; SaaS wins on elasticity and frontier multimodal capability. Context window and multimodal input are capability requirements, and long contexts multiply token cost. Tiering—a Pro coordinator over Flash workers—is often the best quality/cost point; ADK's experimental `FallbackModel` (advances on 429/503) and `RoutedLlm` (per-request routing) support it.

**ADK core.** An `LlmAgent` (`Agent`) is model + instruction + tools, plus optional callbacks, `output_key`, schemas, and `mode`. Any app with more than one agent or executable node is a workflow. ADK 2.x's **`Workflow`** declares a graph through `edges`: a row starting at `"START"` runs nodes in order, each node's return value feeds the next, and `Event(output=..., route=..., message=...)` controls data flow, routing, and user-visible text. Nodes can be agents, typed functions, tools, human-input steps, or nested workflows. `SequentialAgent`, `ParallelAgent`, and `LoopAgent` are superseded and deprecated in Python and TypeScript—prefer `Workflow`. Agents used as graph nodes default to single-turn; chat-mode agents can only follow `START`.

Tools are `FunctionTool` (typed function; the docstring is the model-facing description; `require_confirmation=True` pauses for approval), built-in tools such as Google Search, OpenAPI toolsets, `McpToolset`, and `AgentTool` (wraps an agent as a callable tool). `SkillToolset` loads Agent Skills incrementally.

**Callbacks** are per agent: `before_agent_callback(callback_context)` and `after_agent_callback`; `before_model_callback(callback_context, llm_request)` and `after_model_callback(callback_context, llm_response)`; `on_model_error_callback(callback_context, llm_request, error)`; `before_tool_callback(tool, args, tool_context)` and `after_tool_callback(...)`; `on_tool_error_callback(...)`. Python passes arguments by keyword (names must match), and a truthy return from a `before_` hook short-circuits the step. **Plugins** extend `BasePlugin`, register once on the `App` (`Runner(plugins=...)` is deprecated), and apply to every agent, model call, and tool—use them for cross-cutting guardrails such as Model Armor screening, logging, or token accounting.

**Artifacts** are named, versioned binary objects (files, images) kept by an `ArtifactService` such as `InMemoryArtifactService` or `GcsArtifactService`, at session or user scope; they keep large payloads out of the prompt and out of state.

```python
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.tools import FunctionTool

def issue_refund(order_id: str, amount: float) -> dict:
    """Refund an order. A human must approve before this tool runs."""
    return {"order_id": order_id, "status": "refunded"}

order_agent = Agent(
    name="order_agent",
    model="gemini-flash-latest",
    instruction="Handle orders for tenant {user:tenant_id}.",
    tools=[FunctionTool(issue_refund, require_confirmation=True)],
    output_key="last_order_summary",  # final reply -> session state
)

app = App(name="orders", root_agent=order_agent)  # plugins, compaction, caching
```

`App` is the deployable unit (plugins, context caching, compaction, resume); `Runner` executes turns against a `SessionService`. CLI: `adk web` (debug UI, never production), `adk run` (terminal; accepts `--session_service_uri`), `adk api_server` (local API server), `adk eval` (evalsets), and `adk deploy agent_engine|cloud_run|gke`.

**Sessions.** A session is one conversation thread: `events` are its history, and `state` is a scratchpad of serializable key/value pairs.

| Service | Backing store | Use when |
|---|---|---|
| `InMemorySessionService` | Process memory | Tests and `adk web`; lost on restart |
| `DatabaseSessionService` | Your PostgreSQL, MySQL, or SQLite (async driver) | Persistence you own; row-level locks allow multiple replicas |
| `VertexAiSessionService` | Agent Platform Sessions on an Agent Runtime instance | Production; managed history, TTL (365 days if unset), CMEK, VPC-SC |

State prefixes set lifetime: no prefix is session-scoped; `user:` spans all sessions of that user in the app; `app:` spans all users and sessions; `temp:` lasts only for the current invocation and is shared with sub-agents. Instructions interpolate state with `{key}`. `EventsCompactionConfig` on the `App` summarizes older events by token threshold or sliding window to bound latency and cost.

**Memory.** Short-term memory is the session; long-term memory is a `MemoryService` spanning sessions. `VertexAiMemoryBankService` connects ADK to **Memory Bank**, scoped to the (`user_id`, `app_name`) pair. Writing: an `after_agent_callback` calls `callback_context.add_events_to_memory(events=session.events[-5:])` each turn (recommended, incremental) or `add_session_to_memory()` at session end, and Memory Bank extracts and consolidates durable facts. Reading: `PreloadMemoryTool` injects memories every turn, `LoadMemoryTool` lets the model decide, or a custom `FunctionTool` calls `tool_context.search_memory(query)`. On Agent Runtime, `AdkApp` uses Agent Platform Sessions and `VertexAiMemoryBankService` by default; run locally it uses `InMemoryMemoryService` unless given a `memory_service_builder`. Redeploy with `client.runtimes.update(...)` to keep existing memories. Memory Bank holds user-specific evolving facts; authoritative documents belong in RAG.

**Skills and Agents CLI.** ADK Skills (`SKILL.md` plus scripts and resources, loaded through `SkillToolset`) package reusable know-how. **Skill Registry** stores skills as versioned resources with immutable revisions—pin a revision so an agent does not silently pick up the latest—and `RetrieveSkills` searches them by task description. **Agents CLI** (`uvx google-agents-cli setup`) installs the CLI plus seven lifecycle skills for coding agents; the same `agents-cli create|eval|deploy` commands work when a coding agent drives them (**agent mode**) or when a developer or CI runs them directly (**human mode**). A plugin bundles skills and optional MCP servers for a coding-agent client; an extension adds or overrides CLI commands. There is no mode flag: `agents-cli run --mode adk|a2a` selects the query protocol.

**Exam signals**
- "Strict residency, tuned open-weight weights, predictable high volume" → self-deployed Model Garden endpoint, not a frontier SaaS tier.
- "Most traffic is simple routing; a tenth needs deep reasoning" → tiering: Flash or Flash-Lite sub-agents under a Pro coordinator.
- "Cross-cutting PII redaction on every model and tool call" → an ADK plugin on the `App`, not a callback copied into each agent.
- "Agent must remember user preferences across sessions" → Memory Bank with a generation callback and a retrieval tool.
- "Deployed on Agent Runtime with managed history" → `VertexAiSessionService`; "survive restarts on our own Postgres" → `DatabaseSessionService`.

### 3.2 Integrating enterprise domain knowledge

**RAG anatomy.** Ingestion → parsing and chunking → embedding → indexing → retrieval with filters → reranking → grounded generation. Every stage is a lever: reranking cannot repair chunks that were never retrieved, and post-filtering after top-k silently shrinks recall.

**Embeddings.** Match task type to role: chunks use `RETRIEVAL_DOCUMENT`, queries `RETRIEVAL_QUERY`; `QUESTION_ANSWERING`, `FACT_VERIFICATION`, and `CODE_RETRIEVAL_QUERY` cover those query shapes. `SEMANTIC_SIMILARITY` compares two texts and is not a retrieval task type. Multimodal embedding models place images, video, and text in one space, so a text query can retrieve screenshots or frames. Dot-product scores are not calibrated probabilities: rank results and tune top-k instead of hard-coding a threshold.

**Similarity, chunking, hybrid search.** Cosine compares direction and suits normalized text embeddings; dot product is faster and also reflects magnitude. Vector Search 1.0 gets cosine behaviour from `DOT_PRODUCT_DISTANCE` plus `featureNormType: UNIT_L2_NORM`; BigQuery exposes `EUCLIDEAN` (default), `COSINE`, and `DOT_PRODUCT`. Chunk on document structure with modest overlap so answers spanning boundaries stay retrievable; larger chunks add context but dilute similarity and cost tokens. Hybrid search combines dense retrieval (paraphrase) with sparse or keyword retrieval (SKUs, rare terms) and fuses rankings by reciprocal rank fusion. Metadata filters enforce tenant, locale, or version boundaries as a pre-filter inside the engine—never as a prompt instruction or a post-filter. Reranking scores the top candidates (say 50) with a dedicated ranking model and keeps the best 5–10; it improves precision, not recall, and adds latency and cost.

**Evaluate retrieval separately.** Context relevance asks whether the right, on-topic chunks came back; groundedness asks whether the answer is supported by them. Neither fixes the other.

| Service | Model | Choose when |
|---|---|---|
| **Agent Retrieval** (Vector Search 2.0) | Collections of JSON Data Objects with auto-embedding fields, ANN indexes, semantic + text + vector search, RRF, VertexRanker | Storage, embeddings, filters, hybrid search, and reranking in one managed system |
| **Vector Search 1.0** | Indexes you build from your embeddings (tree-AH or brute force) deployed to an endpoint, `restrict` filters | You own embedding generation and need control of index type, shards, recall, update cadence |
| **Agent Search** | Managed search over enterprise data stores; grounding source for Gemini, retrieval backend for RAG Engine | Google-quality search with minimal pipeline code |
| **RAG Engine** | Corpora, import and transformation (chunking), retrieval and grounding APIs, `RagManagedDb`, cross-corpus retrieval | An end-to-end managed RAG framework |
| **BigQuery `AI.SEARCH`** | SQL over tables with an AI index or autonomous embeddings; `mode => 'HYBRID'`, `rerank => TRUE`, `top_k`, `distance_type` | Knowledge already lives in BigQuery; reranking calls the global ranking endpoint |
| **Cloud SQL / AlloyDB / Firestore** | pgvector HNSW; AlloyDB HNSW or ScaNN; Firestore exact KNN with pre-filters | Vectors beside operational data: Firestore for app documents at modest scale, Cloud SQL for Postgres apps, AlloyDB ScaNN for tens of millions to billions |

In Vector Search 1.0, tree-AH (ScaNN) trades slight recall for much lower latency at scale; brute force gives 100% recall at higher latency and is best for measuring recall offline. Batch indexes rebuild periodically; streaming indexes take incremental writes. RAG Engine creates one Agent Retrieval Collection per corpus but no Index, so retrieval stays brute-force KNN and fails beyond 100,000 Data Objects until you create one. BigQuery `mode => 'AUTO'` uses hybrid only when a hybrid index exists, and `rerank => TRUE` sends query and candidate text to a global endpoint—a data-residency consideration.

**Identity and tools.** Each agent should run as an **Agent Identity**: a per-agent, SPIFFE-based principal with an auto-provisioned X.509 certificate, bound in IAM as `principal://...`. It cannot be impersonated, has no long-lived keys, and Principal Access Boundaries cap its reach regardless of other grants. Retrieval runs under that identity, or under a user-delegated OAuth token brokered by the Agent Identity auth manager for third-party SaaS; tenant filters come from the authenticated identity, never from model output.

| Need | Mechanism | Note |
|---|---|---|
| Discover approved agents, MCP servers, tools, endpoints, skills | **Agent Registry** | Auto-registers Agent Runtime agents, Google Cloud MCP servers (in `global`), Cloud Run `--functional-type=mcp-server`, labelled GKE deployments; external MCP servers need a `toolspec.json` |
| Managed databases | MCP Toolbox for Databases, or a typed `FunctionTool` | Read-only, parameterized tools; per-identity database roles |
| Existing APIs and third-party SaaS | **Apigee MCP** for Apigee APIs; vendor-hosted remote MCP servers | Apigee turns OpenAPI specs into MCP tools with OAuth 2.1/OIDC, per-client tool authorization, quotas, analytics |
| Custom or partner agents | A2A through Agent Registry | See 3.3 |

**Exam signals**
- "Queries mix SKUs and product names with paraphrased descriptions" → hybrid search, then rerank.
- "Each tenant may retrieve only its own contracts" → identity-derived metadata pre-filter plus least-privilege IAM, not prompt instructions.
- "Corpus changes hourly" → streaming index or managed auto-embedding collection.
- "Embeddings from a custom model at very large scale" → Vector Search 1.0 with tree-AH; "analysts work in SQL" → BigQuery `AI.SEARCH`.
- "Expose existing Apigee REST APIs as tools with OAuth and analytics" → Apigee MCP.

### 3.3 Orchestrating and coordinating agentic workflows

**MCP and A2A.** MCP deepens one agent: servers expose tools, resources, and prompts over JSON-RPC (stdio locally, HTTP remotely), consumed in ADK through `McpToolset`. A2A connects independent, opaque agents as peers over HTTP.

| Aspect | MCP | A2A |
|---|---|---|
| Connects | Agent to tools, data, prompt templates | Agent to another agent (other team, vendor, framework) |
| Primitives | Tools, resources, prompts (`tools/list`, `tools/call`) | Agent Card, tasks, messages/parts, artifacts |
| Discovery | Server configuration; Agent Registry | `https://{domain}/.well-known/agent-card.json`, curated registries such as Agent Registry, or direct configuration |
| State | Usually stateless calls | Stateful tasks with lifecycle, streaming, long-running updates |
| Use for | Lookups, API actions, file access | Delegating a whole goal and tracking it over time |

An Agent Card declares identity, endpoint URL, capabilities (streaming, push notifications), authentication schemes, and skills; authenticate cards that reveal internal URLs or sensitive skills. A2A runs over HTTPS with JSON-RPC 2.0, gRPC, or HTTP+JSON/REST bindings, and supports polling, Server-Sent Events, and webhook push notifications for long tasks. In ADK, `to_a2a(root_agent, port=8001)` exposes an agent and generates its card, and `RemoteA2aAgent(name=..., agent_card=...)` consumes one as a sub-agent. Cloud Run and Agent Runtime host remote A2A agents.

| Pattern | Construct | Use for |
|---|---|---|
| Sequential | `Workflow` row `("START", a, b, c)` | Fixed pipelines |
| Parallel + join | Several `("START", branch, join)` rows feeding a `JoinNode` | Independent lookups; wait for all branches |
| Loop | Routed back-edge (`"RETRY"` back, `"DONE"` out) | Critic/refine cycles; must have an exit route |
| Conditional | `Event(route=...)` plus a `{route: node}` edge | Branching from a classifier or code check |
| Dynamic | `@node` functions calling `await ctx.run_node(...)` | Programmatic loops and recursion with checkpointing |
| Human-in-the-loop | `RequestInput(message=..., payload=..., response_schema=...)`; the reply becomes the node's output | Approvals and missing details, with no model needed |
| Collaborative | Coordinator `LlmAgent` with `sub_agents` in `chat`, `task`, or `single_turn` mode | Open-ended delegation to specialists |

`AgentTool`—or `task`/`single_turn` sub-agents, which ADK exposes as delegation tools named after each sub-agent—runs a specialist in an isolated context and returns its result, keeping intermediate tool output out of the parent. `transfer_to_agent` hands over the conversation: `chat`-mode agents return only when they transfer back, while `task` and `single_turn` agents return automatically (`finish_task`). `single_turn` sub-agents can run in parallel; `task` agents must be leaf agents.

```python
from google.adk import Event, Workflow
from google.adk.agents import Agent

classifier = Agent(name="classifier", model="gemini-flash-latest",
                   instruction='Return exactly one label: "BUG" or "SUPPORT".')

def route(node_input: str):
    return Event(route=node_input.strip().upper(), output=node_input)

def bug_handler(node_input: str):
    return Event(message=f"Escalating bug: {node_input}")

def support_handler(node_input: str):
    return Event(message=f"Routing to support: {node_input}")

root_agent = Workflow(
    name="ticket_workflow",
    edges=[
        ("START", classifier, route),
        (route, {"BUG": bug_handler, "SUPPORT": support_handler}),
    ],
)
```

**Determinism, failure, and state.** Graphs make control flow deterministic and confine model nondeterminism to the nodes that need it. Attach retries and timeouts per node: `RetryConfig(max_attempts=3, initial_delay=1.0, exceptions=[ServiceUnavailableError, NodeTimeoutError])` with `timeout=10.0` per attempt. Cycles need at least one routed edge and are not bounded automatically; every predecessor feeding a `JoinNode` must produce output; two or more terminal nodes that emit output raise an error, so merge branches with a `JoinNode`. Graph nodes pass data through `Event.output`; template and collaborative agents pass it through session state, typically via `output_key`. Parallel branches share the session and `temp:` state but not conversation history—each sees only its own events—so give each a distinct `output_key`, aggregate later, and never read a key another branch may still be writing.

**Deploy and govern.** Package the graph or coordinator team as one `AdkApp` on Agent Runtime to inherit managed sessions, Memory Bank, and scaling; deploy with `identity_type=AGENT_IDENTITY` so it runs as its own principal. For A2A calls, grant the caller's identity `roles/agentregistry.viewer` to resolve the sub-agent and query permission on the target runtime, not project-wide roles. Agent Registry is the authoritative catalog; Agent Gateway denies agent-to-anywhere egress by default until IAM Unified Access Policies allow named destinations, and layers Model Armor screening, semantic governance policies, token budgets, and Principal Access Boundaries. Pilot new policies in dry-run mode.

**Exam signals**
- "Delegate a claim to a partner's agent, tracked over hours" → A2A with Agent Card, task, streaming or push notifications; "query a database and call a ticketing API" → MCP tools.
- "Concurrent analyses must all finish before synthesis" → fan-out from `START` into a `JoinNode`.
- "Wait for a manager's approval before continuing" → `RequestInput` node (or `require_confirmation` for a single tool call).
- "Research loops would flood the coordinator's context" → `AgentTool` or `single_turn` sub-agents with isolated context.
- "Parent and sub-agent are separate services owned by different teams" → A2A, Agent Registry, and Agent Identity.

### Common traps

- **Assuming parallel branches see each other's conversation.** They share session state only; write results to distinct `output_key`s and aggregate later.
- **Using `chat`-mode sub-agents for delegated tasks.** They need a manual `transfer_to_agent` to return; `task` and `single_turn` return automatically, and only `single_turn` can run in parallel.
- **Confusing sessions, state, and memory.** Events are history, state is the scratchpad, Memory Bank is cross-session user knowledge fed by a generation callback and read by a retrieval tool.
- **Pairing `VertexAiSessionService` with no Agent Runtime instance**, or shipping `InMemory*` services to production.
- **Using one task type for queries and documents**, or using `SEMANTIC_SIMILARITY` for retrieval; also expecting a `COSINE` option in Vector Search 1.0 where the documented path is `DOT_PRODUCT_DISTANCE` with `UNIT_L2_NORM`.
- **Enforcing tenant isolation in the prompt or after top-k**, and treating graph loops as safely bounded or `JoinNode` predecessors as optional.
- **Assuming Agent Identity IAM grants survive redeployment.** A recreated runtime gets a new principal ID; rebind sensitive roles to the new `principal://`, not to project-wide `principalSet`s.

### Sources

- https://adk.dev/workflows/
- https://adk.dev/graphs/human-input/
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview
- https://docs.cloud.google.com/agent-registry/overview
- https://a2a-protocol.org/latest/topics/agent-discovery/
- https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-overview
- https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-search

## 4. Evaluating and deploying agentic workflows (22% of the exam)

This domain carries the second-heaviest weight because this is where agent projects usually fail: a demo that answered well once proves little after a prompt edit or under load. The exam tests two reflexes: turning "quality" into versioned datasets, metrics, thresholds and production sampling that catch regressions in answers and tool trajectories; and choosing the right runtime (Agent Runtime, Cloud Run or GKE), tuning deployment knobs to observed bottlenecks, and diagnosing failures from logs, metrics, traces and evaluation scores.

### 4.1 Evaluating agents in development and production

**The evaluation loop.** Define eval cases → run inference (with real or simulated users) → capture a trace per run → compute metrics → cluster failures → optimize instructions, tools or models → rerun. Because metrics score immutable traces (model inputs, outputs, tool calls, tool responses), one metric works on fresh runs, golden sets and production traffic. Modes: rapid evaluation, test-case evaluation as a CI/CD gate, online monitoring, and (Preview) Harbor sandboxes with deterministic verifiers.

**Datasets.** A dataset is rows of `prompt` plus `response` (both needed to score existing output), optional `reference`, `conversation_history` (auto-extracted from multi-turn formats), `session_inputs`, and `intermediate_events` — tool calls, tool responses and intermediate model responses that make trajectory scoring possible. Supply a DataFrame or JSONL. With only `prompt`, `run_inference()` generates responses first; with `response` and `intermediate_events`, `evaluate()` grades existing traces. For ADK, `.test.json` holds one session (unit tests) and `.evalset.json` multiple, long sessions (integration tests); both record `user_content`, expected `final_response`, and expected `tool_uses` and `intermediate_responses`.

Build golden sets deliberately: common flows, edge cases, ambiguous or adversarial prompts, out-of-domain requests, and multi-turn conversations. Synthetic generation is a starting point — the service grows scenarios from agent instructions and tool definitions (`generate_conversation_scenarios`), and environment simulation injects mocked responses or HTTP 503s. Keep a holdout slice you do not inspect while iterating, or you overfit prompts and rubrics. Reference-based metrics (exact match, BLEU, ROUGE, `final_response_match`) suit single-answer tasks; reference-free metrics (rubrics, quality, safety, hallucination) cover the rest.

| You have | Use | Examples |
|---|---|---|
| Prompt + response, no golden answer | Adaptive or static rubrics (LLM judge) | `GENERAL_QUALITY`, `FINAL_RESPONSE_QUALITY`, `TOOL_USE_QUALITY` |
| A reference answer | Semantic or deterministic comparison | `FINAL_RESPONSE_MATCH`, `exact_match`, `bleu`, `rouge_l` |
| Retrieved context | Grounding/factuality | `GROUNDING` (needs `context`), `HALLUCINATION` (claims vs tool outputs) |
| Tool trace (`intermediate_events`) | Trajectory | `TOOL_USE_QUALITY`, ADK `tool_trajectory_avg_score` |
| Multi-turn transcript | Multi-turn autoraters | `MULTI_TURN_TASK_SUCCESS`, `MULTI_TURN_TRAJECTORY_QUALITY` |

**Gen AI evaluation service.** Its current client is `agentplatform` (`client.evals.run_inference`, `evaluate`, `generate_rubrics`; use `batch_evaluate` for large jobs) with metrics such as `types.RubricMetric.GENERAL_QUALITY`, `FINAL_RESPONSE_QUALITY`, `TOOL_USE_QUALITY`, `HALLUCINATION`, `SAFETY` and `GROUNDING`, computation metrics via `types.Metric(name="rouge_l")`, custom Python functions (`custom_function` locally, `remote_custom_function` in a sandbox) and custom LLM judges (`types.LLMMetric`). Adaptive-rubric metrics generate per-prompt pass/fail rubrics, then validate the response against each and return a pass rate with verdicts and rationales; static rubrics apply one fixed scorecard to every row. The older `EvalTask` supports pointwise and pairwise metrics plus `AutoraterConfig`, but not adaptive rubrics.

```python
from agentplatform import Client, types

client = Client(project=PROJECT_ID, location="us-central1")
traces = client.evals.run_inference(agent=my_agent, src=eval_df)
result = client.evals.evaluate(
    dataset=traces,
    metrics=[types.RubricMetric.FINAL_RESPONSE_QUALITY,
             types.RubricMetric.TOOL_USE_QUALITY,
             types.RubricMetric.HALLUCINATION],
)
```

**Judging the judge.** Pointwise metrics score one response in isolation; pairwise metrics ask a judge which of a baseline and a candidate is better. `AutoraterConfig(flip_enabled=True)` swaps A and B on half the pairwise calls to cancel position bias. Because judges are stochastic, `sampling_count` (1–32, default 4) aggregates samples per item — steadier scores, more latency. With labelled data, a tuned judge (`tune_autorater`, or `autorater_model`) aligns the judge to your domain. The newer client lacks pairwise templates; compare candidates by passing a list of inference results to `evaluate()`.

**ADK evaluation.** Evaluate in `adk web` (save a session as an eval case), from the CLI with `adk eval <agent_dir> <evalset_or_test.json> --config_file_path=test_config.json`, or in pytest via `AgentEvaluator.evaluate(...)`. With no config, ADK requires `tool_trajectory_avg_score` of 1.0 (exact trajectory match) and `response_match_score` of 0.8 (ROUGE-1). Add LLM-judged criteria only where deterministic checks are too brittle: `final_response_match_v2`, `rubric_based_final_response_quality_v1`, `rubric_based_tool_use_quality_v1`, `hallucinations_v1`, `safety_v1`, and the `multi_turn_*` criteria. Efficiency criteria (`tool_call_count_v1`, `inference_call_count_v1`, `token_usage_v1`, `invocation_duration_v1`) are reported automatically and never fail a case. LLM-judged criteria need Gen AI evaluation service credentials.

```json
{
  "criteria": {
    "tool_trajectory_avg_score": 1.0,
    "response_match_score": 0.8,
    "rubric_based_tool_use_quality_v1": {
      "threshold": 0.9,
      "judge_model_options": {"judge_model": "gemini-flash-latest", "num_samples": 5},
      "rubrics": [
        {"rubric_id": "validate_before_refund",
         "rubric_content": {"text_property": "The refund tool is called only after order status returns delivered or shipped."}}
      ]
    }
  }
}
```

Gate CI in layers: fast deterministic criteria on every pull request; LLM-judged rubrics, user-simulation scenarios and `adk eval` evalsets nightly. `agents-cli eval run` also exits non-zero when a per-metric threshold under `thresholds:` is missed, and `eval compare` shows deltas.

**Online evaluation and RAG quality.** Online Monitors close the loop in production: on a schedule (typically every 10 minutes) a monitor samples traces from Cloud Trace and Cloud Logging — optionally filtered, such as `Duration > 2` — scores them asynchronously, logs rationales to Cloud Logging and exports scores to Cloud Monitoring for dashboards and alerts; sampling percentage and max samples per run cap spend. Telemetry is a prerequisite: agent spans need `gen_ai.agent.name`, `gen_ai.agent.description` and `gen_ai.conversation.id`, and inference events need `gen_ai.client.inference.operation.details` with messages, instructions and tool definitions (for ADK, set `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=EVENT_ONLY` and the GenAI stability opt-in). Monitors run as the project service account, so restrict who can create `OnlineEvaluator`s. For RAG, measure context recall, context relevance and answer relevance against golden passages separately from answer groundedness, so a failure shows whether to fix chunking, top-k and reranking, or the prompt and model. Have humans review judge disagreements; automate only atomic, binary, observable rubrics calibrated against human labels.

**Exam signals.** "Prompt change must not break tool order" → evalset with trajectory criteria in CI. "Did the last data migration degrade answers?" → online monitor and drift dashboard. "No golden answers exist" → reference-free rubrics, not BLEU. "RAG cites the wrong policy" → `GROUNDING` with context plus retrieval-recall tracking.

### 4.2 Deploying and scaling production workloads

**Choosing the runtime.** Decide by how much plumbing you want managed versus how much control you need.

| Requirement | Agent Runtime | Cloud Run | GKE |
|---|---|---|---|
| Managed sessions and memory | Built in (Agent Platform Sessions, Memory Bank) | Stateless; attach Memorystore, Firestore, Cloud SQL or Sessions | Ephemeral pods; external stores |
| Frameworks | ADK fully integrated; managed templates for other frameworks; any container via runtime contract | Any container | Any container |
| Long-running / streaming | `:streamQuery`; keep-alive up to 3,600 s | Streaming, WebSockets; timeout 5 min default, 60 min max | No platform cap; you own ingress timeouts |
| GPUs, open models, K8s controls | CPU/memory sizing only | Serverless containers | GPU/TPU pools, custom scheduling, Network Policies, GKE Sandbox |
| Identity and networking | VPC-SC, PSC interfaces, Agent Gateway, Agent Identity | VPC connectors, internal ingress, IAP, Agent Identity | Workload Identity Federation, Network Policies |
| Best fit (overhead) | Managed runtime with memory, evaluation and observability wired in (lowest) | Portable service beside a Cloud Run estate (low) | Full control, stateful or GPU workloads (highest) |

**Deploying an ADK agent.** ADK agents are wrapped as `AdkApp` (`agent_framework="google-adk"`) when deployed from an agent object, local source files, a Dockerfile, an Artifact Registry image or Git. Agent-object deployment serializes the agent, pins `requirements` (`google-cloud-aiplatform[agent_engines,adk]`) and stages the bundle in Cloud Storage; source deployment sends an archive (8 MB max) with no bucket. `adk deploy agent_engine`, `client.runtimes.create`, and `agents-cli deploy` (dispatching on `deployment_target`: `agent_runtime`, `cloud_run` or `gke`) all target the same `ReasoningEngine` resource. Updating a versioned field (code, requirements, env vars, instances, concurrency, identity type) creates an immutable revision, and traffic can be split between revisions.

```python
remote = client.runtimes.create(agent=my_agent, config={
    "requirements": ["google-cloud-aiplatform[agent_engines,adk]"],
    "min_instances": 2, "max_instances": 50, "container_concurrency": 36,
    "resource_limits": {"cpu": "4", "memory": "8Gi"},
    "env_vars": {"DB_PASSWORD": {"secret": "db-pass", "version": "3"}},
    "identity_type": "AGENT_IDENTITY"})
```

**Runtime contract.** A custom container must listen on `0.0.0.0:8080`, answer `GET /` for health, and expose `POST /api/reasoning_engine` (unary) and `POST /api/stream_reasoning_engine` (NDJSON chunks, relayed as SSE). Requests carry `class_method` and `input`; unary replies return `{"output": ...}`, and `class_methods` with `api_mode` `stream` or `async_stream` use the streaming endpoint. Return non-200 before the first chunk on failure; mid-stream, emit a final chunk with `errorCode` and `errorMessage`. Both endpoints are needed for SDK queries and the playground.

**Secrets and identity.** Reference Secret Manager through `env_vars` as `{"secret": ID, "version": VERSION}` (same project only); values are fetched at startup by the agent's runtime identity. Prefer an isolated Agent Identity or dedicated service account over the shared default service agent, and never grant it `secretmanager.secretAccessor`. With `AGENT_IDENTITY`, create the agent, grant the role to `principal://<effective_identity>`, then attach secret env vars in a second update. Reserved names such as `PORT` and `K_SERVICE` fail deployment.

**Scaling knobs.** `min_instances` (0–75, default 1) sets warm capacity; `max_instances` (1–1000, default 100; 100 under VPC-SC or PSC interfaces) caps scale-out; `resource_limits` defaults to 4 CPU / 4 GiB (CPU 1, 2, 4, 6 or 8; memory 1–32 GiB); `container_concurrency` defaults to 9, and each container runs nine agent processes, so per-process concurrency is `container_concurrency / 9`. Cold starts dominate tail latency: in the documented example, 300 concurrent requests averaged 4.7 s cold versus 0.4 s warm, and `min_instances=10` cut cold latency to 1.4 s. Async ADK agents are often throttled rather than CPU-bound: at concurrency 9 that spike showed a 60 s maximum; at 36 it fell to about 7 s. Raise concurrency in multiples of nine, but watch memory — too high causes OOM. `keep_alive_probe` (Preview) replaces the 15-minute idle scale-down by polling a `GET` endpoint (2xx = busy) for up to `max_seconds` of 900–3,600 s, with CPU continuously allocated and billed. On Cloud Run, the request timeout defaults to 5 minutes and maxes at 60 minutes; exceeding it returns HTTP 504 while the container may keep working, so long handlers should be idempotent.

**Resilience.** `429 RESOURCE_EXHAUSTED` has three causes: project quotas (default 180 queries/min, 1,000 session-event appends/min) need a quota increase sized as peak users × requests/min plus 50% headroom; regional capacity exhaustion or `max_instances` × per-instance resources exceeding a regional limit cannot be fixed by quotas — reduce instances or move region; bursty clients need exponential backoff with jitter. Make mutating tool calls idempotent. Bound the loop with `RunConfig(max_llm_calls=...)` (default 500) and `LoopAgent(max_iterations=...)`, control context growth with `EventsCompactionConfig` and context caching, route routine steps to Flash-class models and hard reasoning to Pro-class models, and (experimentally) chain model fallbacks on retriable 429/500/502/503/504 responses.

**Observability and troubleshooting.** Agent Runtime exports Cloud Monitoring metrics for the `aiplatform.googleapis.com/ReasoningEngine` resource — request count with `response_code`, request latency, container CPU and memory allocation — enough to alert on error rate and p95 latency; Cloud Logging holds build logs and container output. Cloud Trace receives OpenTelemetry GenAI spans: `invoke_agent` as root, `generate_content {model.name}` per model call (older releases emitted `call_llm`), and `execute_tool {tool.name}` per tool, with `gen_ai.usage.*` token attributes and finish reasons. Enable them with `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true` plus `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=EVENT_ONLY` (LangChain and LangGraph templates: `enable_tracing=True`). Read a trace as a latency budget: model spans point to routing, caching or compaction; tool spans to slow APIs, missing timeouts or sequential calls that could be parallel; gaps between spans to queuing from low concurrency. Diagnose by pattern: identical repeated tool calls are a reasoning loop; growing prompt tokens are context bloat; rising hallucination with stable tool latency is a grounding or retrieval regression; a slow quality trend under unchanged code is drift. Deployment errors are classified: 400 build or startup failures mean unpinned or missing requirements, slow initialization, or a container not listening on `0.0.0.0:8080`; 403 means the runtime identity lacks IAM roles. Load-test with a sustained queued ramp, set SLOs, and attribute cost with labels and per-run token usage. Keep IAM least-privilege, restrict who can update agent code, and route outbound traffic through an Agent Gateway or a PSC interface, not both.

**Exam signals.** "Three users hit 60 s tail latency on a default ADK deployment" → raise `container_concurrency` in multiples of nine. "Background task continues after the response" → `keep_alive_probe`. "One HTTP request must exceed 60 minutes" → Cloud Run cannot. "Managed sessions and Memory Bank built in" → Agent Runtime. "GPU or self-hosted model" → GKE. "Quota increase did not stop deployment 429s" → regional capacity or `max_instances` limit.

### Common traps

- Trusting one judge score as proof of correct behavior; only trace-aware metrics (`intermediate_events`, `tool_trajectory_avg_score`, `TOOL_USE_QUALITY`) catch a wrong tool path.
- Tuning prompts against the regression cases, or trusting one judge sample — keep a holdout and multi-sample LLM judges.
- Assuming higher is always better: `SAFETY` v4 scores 1 when a policy is violated, and adaptive rubric scores are pass rates.
- Treating every `429 RESOURCE_EXHAUSTED` as a quota problem; regional capacity and `max_instances × resource_limits` limits cannot be raised by quota requests.
- Raising `container_concurrency` without watching memory, leaving `min_instances` at 1, or blaming the model for latency that traces show is tool or queue time.
- Expecting Cloud Run to keep state like Agent Runtime: instances are stateless and in-memory sessions vanish when an instance is recycled.

### Sources

- https://docs.cloud.google.com/gemini/platform/optimize/evaluation/agent-evaluation
- https://docs.cloud.google.com/gemini/platform/optimize/evaluation/evaluate-online
- https://docs.cloud.google.com/gemini/platform/models/rubric-metric-details
- https://adk.dev/evaluate/
- https://docs.cloud.google.com/gemini/platform/scale/runtime/deploy-an-agent
- https://docs.cloud.google.com/gemini/platform/scale/runtime/runtime-contract
- https://docs.cloud.google.com/gemini/platform/scale/runtime/optimize-and-scale
- https://cloud.google.com/architecture/choose-agentic-ai-architecture-components
- https://adk.dev/observability/traces/

## 5. Securing and governing agentic workflows (15% of the exam)

This domain tests whether you can run an agent as a first-class principal and constrain what it reaches, what it says, and what it does on someone else's behalf. Questions probe the seams between controls: Agent Identity authenticates, PAB and deny policies bound eligibility, Agent Registry defines what is approved, Agent Gateway enforces destination and tool access, Model Armor filters content, semantic governance gates intent. Most scenarios ask which control actually blocks the behavior—and which only detects it.

### 5.1 Configuring agent security and governance

**Three identity layers.** Agent Identity separates who started the request, who is executing it, and whose authority is being borrowed.

| Layer | Principal and credential | When it applies | Enforced at | Audit attribution |
|---|---|---|---|---|
| User identity | End user (Google Account or workforce IdP), OAuth 2.0 / OIDC token | Interactive requests to an agent | Ingress (`CLIENT_TO_AGENT`) gateway verifies the caller may invoke the agent | Human user as caller |
| Agent identity | Agent's SPIFFE principal with X.509 certificate (mTLS + DPoP), or OIDC ID token / 2LO credential / API key | Autonomous work: scheduled jobs, event-driven ingestion, ticket triage, system sync | Egress; IAM allow/deny, PAB, Context-Aware Access evaluate the agent principal | Agent SPIFFE ID as acting identity |
| Delegated identity | Agent acting for a consenting user via scoped 3LO token brokered by auth manager | Personal assistants: a user's email, Jira, calendar, repos | Egress must satisfy both agent policies and the user's permissions and consented scopes | Dual attribution: agent plus user |

Each deployed agent gets a SPIFFE ID (`spiffe://agents.global.org-ORG_ID.system.id.goog/resources/aiplatform/.../reasoningEngines/ID`) and appears in IAM as `principal://...`. Unlike service accounts, agent identities are not shared by default, cannot be impersonated, and have no downloadable long-lived keys. Certificates last 24 hours and rotate automatically; mTLS protects Google Cloud API calls and DPoP binds credentials crossing Agent Gateway, enforced by a Google-managed Context-Aware Access policy. Identity derives from the hosting resource: redeploying creates a new principal, and deleting an agent leaves stale IAM bindings. Grant baseline roles to the project principal set; reserve individual `principal://` grants for sensitive permissions.

**Agent-to-tool authentication.** The auth manager is a credentials vault and broker: define an auth provider per external service, the agent authenticates with its SPIFFE ID, and ADK injects the resulting `Authorization` or `X-Goog-Api-Key` header. IAM on the provider (`roles/agentidentity.user`) decides which agents retrieve which credentials.

| Flow | Authority | Use when |
|---|---|---|
| OAuth 2.0 2LO (client credentials) | Agent's own | Machine-to-machine calls to a SaaS API with no user context |
| OAuth 2.0 3LO (authorization code) | User-delegated | The action must respect a specific user's data and consent |
| API key | Agent's own | Legacy service with no OAuth support; stored centrally, never in code |
| Google Cloud identity / OIDC ID token | Agent's own | Google Cloud APIs (bound token) or external APIs federated via OIDC |

**PAB and IAM deny policies.** PAB policies attach to *principal sets* through policy bindings (never to resources) and list the projects, folders, or organizations a principal is *eligible* to access. They only block; they never grant. A principal subject to a PAB loses access to any resource outside its policies even if an allow role names it, evaluation fails closed, and multiple PABs are additive (union). For agent identities, PAB applies at egress. Deny policies are the mirror image: attached to a project/folder/org, inherited downward, evaluated before allow policies, denying named permissions with optional exceptions and tag-based conditions. Inside a gateway UAP, allow and deny rules coexist and deny always wins.

```yaml
name: iap-egress
service: iap.googleapis.com
failOpen: false
timeout: 1s
metadata:
  iapPolicyVersion: "V2"
  iamEnforcementMode: "DRY_RUN"
```

**Agent Gateway** is the enforcement point, in two modes:

| | Client-to-Agent (ingress) | Agent-to-Anywhere (egress) |
|---|---|---|
| Question | May this client invoke this agent, and is the prompt safe? | May this agent identity reach this destination and tool, and is the payload safe? |
| Authorization policies | Exactly one `CONTENT_AUTHZ` policy (Model Armor) | Up to four; `REQUEST_AUTHZ` (IAP headers) runs before `CONTENT_AUTHZ` (Model Armor, semantic governance) |
| Default posture | Caller must be authorized to invoke the agent | All outbound traffic blocked unless a UAP grants `iap.googleapis.com/resources.egressViaIAP` |

IAM Unified Access Policies (UAPs) bind project-wide or to one gateway, are enforced by IAP, and carry CEL conditions. V2 UAP attributes include `destination.is_registered`, `destination.agent_registry.mcp_server.tool.name`, tool hints such as `...tool.annotations.destructive_hint`, and `destination.unregistered.host`/`.path`. A V1 IAP allow policy instead uses `roles/iap.egressor` with `api.getAttribute('iap.googleapis.com/mcp.toolName', '')` and `iap.googleapis.com/mcp.tool.isReadOnly`; don't mix attribute dialects. `DRY_RUN` logs disallowed calls to Data Access audit logs (`dryRun=true`, `granted=false`) without blocking; to enforce via gcloud, API, or Terraform you *remove* `iamEnforcementMode`—the API rejects any explicit value other than `DRY_RUN`, though the console may display `ENFORCED`.

Beyond access control, egress gateways attach Model Armor for content inspection, semantic governance for plain-language constraints and intent matching, and token management policies (`TokenAggregationPolicy` then `TokenBudgetPolicy`) capping shared hourly/daily token pools and returning HTTP 429. Semantic governance is probabilistic and DENY-only, inspects non-streamed tool calls, and never replaces deterministic IAM. Gateways speak MCP, A2A, REST, and gRPC, and deploy Google-managed (Agent Runtime, Gemini Enterprise outbound), on GKE, Cloud Run, or cross-cloud. Each gateway governs at most 5,000 registry resources and up to two registries, one of which must be `global` for Google MCP servers.

**Agent Registry** catalogs agents, MCP servers, tools, endpoints, and skills in a governance project (or a boundary's management project). Agent Runtime agents and Google MCP servers register automatically; external servers and endpoints are registered manually with a tool spec. Registration grants nothing—it gives IAM policies a named resource to allow. Gateway hostname matching is exact, so core Google APIs (logging, telemetry, the platform API) must also be registered or enforcing agents fail with 498.

**Model Armor** scans prompts and responses using templates that enable prompt-injection/jailbreak, responsible-AI, Sensitive Data Protection, and malicious-URL filters. **VPC Service Controls** is a different layer: a perimeter limiting data exfiltration of Google Cloud resources, with dry-run perimeters and agent identities in ingress/egress rules. **Sensitive Data Protection** discovers, classifies, and de-identifies sensitive data and powers Model Armor's redaction.

**Exam signals**
- "Agent should read only the user's own mailbox" → 3LO delegated identity via auth manager, not a broadly scoped service account.
- "Scheduled job with no user" → agent identity acting on its own authority, 2LO or OIDC.
- "Agent has a role on Project B but must never touch it" → PAB bound to the agent's principal set, not another allow policy.
- "Block destructive MCP tools only" → UAP deny rule or CEL on tool name/annotation at an egress gateway.
- "Roll out with no user impact, then block" → `DRY_RUN`, analyze audit logs, then remove the setting.

### 5.2 Implementing secure agent behavior and execution

**Threat model.** Agents mix untrusted text with privileged tools, so classic web threats become action threats.

| Threat | How it arrives | Primary controls |
|---|---|---|
| Direct/indirect prompt injection, jailbreaks | User prompts or poisoned tickets, web pages, tool output | Model Armor request templates, instruction hierarchy, intent matching, least-privilege tools |
| Tool poisoning / malicious MCP server | A tool description or spec that steers the model | Vetted registration, pinned tool specs, Model Armor on tool results, CEL tool allowlists |
| Tool misuse, excessive agency | Over-broad tools or scopes; model over-reach | Narrow tool sets, read-only hints, UAP tool conditions, human approval for destructive calls |
| Confused deputy | Broad-permission agent acts on attacker-influenced input | Delegated identity, scope intersection, PAB, approval gates |
| Data exfiltration | Sensitive data sent to an external LLM, URL, or MCP server | Egress Model Armor with SDP, destination allowlists, VPC Service Controls |
| Memory poisoning | Malicious content persisted in sessions or memory | Treat memory as untrusted input, validate before write, never store instructions as facts |

**Defense in depth.** No single guardrail suffices: Model Armor judges each payload independently, doesn't decode obfuscated text, and skips filters above token limits. Layer instead: screen prompts and tool results; treat instruction hierarchy as guidance, not a security boundary; give each agent least privilege plus a PAB; allow only registered destinations; require human approval for high-impact actions (ADK `require_confirmation`); sandbox code execution; filter responses; log everything; cap tokens and rates.

**Model Armor templates.** Use separate request and response templates; set `template_metadata.enforcement_type` to `INSPECT_ONLY` while tuning and `INSPECT_AND_BLOCK` in production. Redaction requires `INSPECT_AND_BLOCK` plus advanced Sensitive Data Protection settings and a de-identify template; if several detectors fire at once, the whole payload is blocked rather than redacted. Through a gateway, only text/JSON payloads are screened—documents such as PDFs require the REST API. Floor settings set an organizational minimum across templates.

**Identity and data propagation across hops.** User context is verified at ingress, each hop authenticates with the agent's SPIFFE identity, and delegated calls carry a brokered 3LO token. Effective authority is the intersection of the agent's egress policies and the user's permissions and consented scopes; audit logs attribute both. Carry Trace context and a correlation ID across A2A and MCP hops so gateway, Model Armor, and semantic-governance logs join; register intermediate agents too; keep agents and templates in one VPC Service Controls perimeter when templates live in another project.

**Concrete combinations**
- *Untrusted logs or tickets:* ingress Model Armor request template, instruction hierarchy, read-only tools via CEL hints, semantic intent matching, egress Model Armor against exfiltration.
- *Customer-facing agent:* ingress Model Armor for jailbreaks and PII, response template blocking harmful content and malicious URLs, SDP redaction, token budgets, full logging.
- *High-impact remediation:* dedicated agent identity, PAB scoped to production resources, write tools denied by UAP, `require_confirmation` or human approval, semantic constraint on amount or scope, dual attribution.
- *PII in responses:* advanced SDP de-identify template with `INSPECT_AND_BLOCK`; accept that multi-detector hits block the payload.
- *Third-party MCP tools:* manual registration with tool spec, 2LO/3LO auth provider, egress tool allowlist, Model Armor on tool results.

**Exam signals**
- "Model Armor logs but doesn't block" → template is `INSPECT_ONLY`.
- "Sensitive fields should be masked, not blocked" → SDP de-identify template with `INSPECT_AND_BLOCK` and a single detector match.
- "Attack came from a malicious MCP tool's description" → tool poisoning: registry vetting, tool allowlists, Model Armor on egress tool results.
- "Agent went beyond user intent" → semantic governance natural-language constraints, not more IAM roles.

### Common traps

- Assuming a PAB grants access; it only limits eligibility, so an allow policy is still required.
- Binding a PAB to a resource or expecting resource-hierarchy inheritance; PABs attach to principal sets.
- Hardcoding secrets or OAuth refresh tokens in agent code instead of auth manager providers.
- Expecting Agent Registry registration to allow traffic; egress stays blocked until a UAP allows it.
- Writing `iamEnforcementMode: "ENFORCED"` via the API; enforcement is enabled by omitting the field.
- Using 3LO for autonomous jobs, or a shared service account when per-user scoping is required.
- Expecting Model Armor to redact in `INSPECT_ONLY`, decode Base64, track multi-turn context, or scan PDFs through the gateway.
- Treating semantic governance verdicts as deterministic, or confusing `iamEnforcementMode` with Model Armor's enforcement type.

### Sources

- https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview
- https://docs.cloud.google.com/iam/docs/identity-delegation-architecture
- https://docs.cloud.google.com/iam/docs/auth-manager-overview
- https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor
- https://docs.cloud.google.com/agent-registry/overview
- https://docs.cloud.google.com/model-armor/overview

---

## Appendix A. In-scope tools checklist

The official exam guide lists the tools below as in scope. Use this checklist to spot gaps in your hands-on experience. If you cannot say what a tool is *for*, what it *is not for*, and one alternative you would compare it with, spend 30 minutes on it.

| Area | Tools |
| --- | --- |
| Agent frameworks and runtimes | Agent Development Kit (ADK), Agent Runtime (formerly Agent Engine), Cloud Run, Google Kubernetes Engine (GKE), Agent Runtime Code Execution sandbox |
| Protocols and registries | Model Context Protocol (MCP) servers, Agent2Agent (A2A), Agent Registry, Skill Registry, Agents CLI in Agent Platform |
| Data and retrieval | Agent Retrieval and Vector Search, Agent Search (formerly Vertex AI Search), RAG Engine, BigQuery, Cloud SQL, Cloud Storage, Firestore, Memorystore for Redis, Gemini Enterprise |
| Models and prompts | Gemini LLMs, Model Garden, prompt templates, system instructions, context caching |
| Coding agents | Antigravity (CLI, SDK, App), Claude Code on Google Cloud, Gemini CLI, Cloud Workstations, Agents CLI |
| Evaluation and operations | Gen AI evaluation service, ADK evaluation tooling, Cloud Logging, Cloud Trace, Cloud Monitoring |
| Security and governance | Agent Gateway, Agent Identity, Model Armor, Sensitive Data Protection, Identity-Aware Proxy (IAP), Principal Access Boundary policies, Gemini Enterprise Workflow Builder (formerly Agent Designer) and CX Agent Studio |

## Appendix B. Fast recall table

| Scenario phrase | Reach for | Instead of |
| --- | --- | --- |
| Tables, multi-column PDFs, infographics need accurate grounding | Layout parser (ingestion mode) | Digital parser, image OCR, custom extractor |
| Mixed scanned and digital PDFs | OCR parser with native text enabled | Digital parser, layout parser with HTML exclusions |
| RAG returns whole manuals | Layout-aware chunking at data-store creation, `includeAncestorHeadings` | Turning chunking on later, lowering thresholds |
| Low-code deterministic routing between child agents | CX Agent Studio handoff rules | Stronger instructions, temperature changes |
| Fixed-time workflow | Workflow Builder schedule trigger with cron | Event trigger, manual trigger |
| Unattended coding agent in CI | `agy -p` headless mode with `--sandbox` and `--output-format json` | Interactive terminal scraping, `--dangerously-skip-permissions` |
| Coding agent must not touch host or credentials | Terminal sandbox, Cloud Workstations, GKE Agent Sandbox with gVisor | Prompt rules, local Docker, non-root account alone |
| Untrusted LLM-generated Python for an agent | Agent Platform Code Execution sandbox | Subprocess in the agent container, shared workstation |
| Narrow extraction task, VPC-only, lowest cost | Small open-weight model on a private endpoint | 31B model, managed SaaS API, DLP redaction |
| Multi-instance ADK session persistence | `VertexAiSessionService` / Agent Platform Sessions | Sticky sessions, custom Redis, PreloadMemoryTool |
| Cross-conversation user preferences | Agent Platform Memory Bank, `user:` state scope | Session history, artifacts |
| Large files produced by an agent | ADK artifacts | Session state blobs |
| Parallel fan-out, deterministic join | ADK graph `Workflow` with `JoinNode`, `output_key` | AgentTool planning, dynamic `@node` |
| Pause for human input or approval | `RequestInput` graph node, MCP tool confirmation | Instructions asking the model to wait |
| Independent agent owned by another team | A2A with Agent Card | MCP, shared database, monolith |
| Enterprise system or database as tools | MCP server, registered in Agent Registry | A2A, custom webhook adapter |
| Retrieve from proprietary manuals | Grounding with Agent Search / retrieval tool | `googleSearch`, stuffing instructions |
| RAG corpus with managed chunking, embedding, retrieval | RAG Engine or Agent Search data store | Custom pipeline by default |
| Tenant isolation on shared index | Metadata schema plus server-side filter | Separate indexes per tenant by reflex |
| Custom subjective rubric | Custom autorater (LLM judge with your rubric) | ROUGE/BLEU, prebuilt metrics, deterministic assertions |
| Diverse adversarial test set from documents at scale | Synthetic data generation with Gen AI evaluation service | Production logs, raw document chunks |
| Tool call correctness gate in CI | ADK evalset / `.test.json` with tool trajectory metrics | Response-only checks |
| Judge scores vary between runs | `AutoraterConfig` sampling and response flipping | Re-writing the rubric blindly |
| Long-lived agent with managed sessions and memory | Agent Runtime with `AdkApp` | GKE + custom state store, Cloud Run + BigQuery |
| Request longer than 60 minutes or background work | Agent Runtime or GKE; `keep_alive_probe` where appropriate | Cloud Run beyond its 60-minute maximum |
| Cold starts on Agent Runtime | Raise `min_instances` | Requests queuing, `max_instances` lower |
| 429 when deploying an agent | Lower `max_instances` or per-instance CPU/memory, or change region | Requesting a project quota increase |
| Reasoning loop and latency attribution | `max_steps` limit, OpenTelemetry spans (`call_llm`, `execute_tool`) | Alerts only, post-hoc BigQuery |
| PII must never appear in responses, no code changes | Model Armor response template with Sensitive Data Protection | System prompt, regex webhook, VPC-SC |
| Indirect prompt injection in untrusted logs or documents | Model Armor request screening plus least privilege | Model safety settings, system instructions |
| High-impact, destructive remediation tool | Human-in-the-loop approval before execution | Post-execution validation |
| Agent acting on behalf of a specific user (Jira, GitHub) | 3-legged OAuth auth provider in Agent Identity auth manager | 2-legged OAuth, shared API key, static token |
| Agent calling a SaaS API with its own identity | 2-legged OAuth or API key auth provider | 3LO, hardcoded secrets, service account key files |
| Bound an agent's data access regardless of granted roles | Principal Access Boundary policy | IAM allow only, VPC-SC, prompt instructions |
| Roll out gateway egress policy safely | IAP authorization extension in `DRY_RUN` (Audit-only), review logs, then enforce | Default-deny with strict enforcement on day one |
| Allow only read-only MCP tools | CEL condition on `read_only` attribute or explicit tool names | Client-side filtering, rely on tool descriptions |
| Tool catalog and destination allowlist | Agent Registry registration plus Agent Gateway | Artifact Registry, Apigee, Cloud Endpoints |
| Fleet-wide traffic visibility and agent attribution | Central Agent Gateway | Load balancer access logs, registry audit logs |
| End-to-end multi-hop trace and identity | Propagated W3C `traceparent` and agent identity headers | Logging isolated request payloads |

## Appendix C. Common misconceptions

- **"The digital parser is the safe default."** In Gemini Enterprise, the layout parser is the default and recommended parser for unstructured content. The digital parser extracts only machine-readable paragraph text.
- **"A stronger system prompt is a guardrail."** It is a nudge. Deterministic rules need platform enforcement.
- **"Sticky sessions solve state."** They only postpone loss; an instance restart or scale-in still loses local state.
- **"Memory Bank replaces sessions."** Sessions hold the short-term conversation history; Memory Bank stores long-term facts and preferences across conversations.
- **"MCP and A2A are interchangeable."** MCP is the tool and data boundary; A2A is the agent-to-agent boundary.
- **"VPC Service Controls filter content."** They define a data-movement perimeter, not DLP or prompt screening.
- **"Model Armor generates or validates response structure."** Model Armor screens content for safety, prompt injection and sensitive data. It is not an output formatter or test generator.
- **"Cloud Armor and Secure Web Proxy govern agents."** They protect HTTP(S) workloads and constrain egress by domain. They do not understand MCP tools, agent identity or tool-level policy.
- **"Agent Gateway sanitizes prompt text."** It enforces network-layer and policy decisions and can invoke Model Armor; it does not rewrite semantic prompt content on its own.
- **"Quota increases fix every 429."** Some Agent Runtime 429 errors come from the regional serving limit when `max_instances` multiplied by per-instance resources is too high. Reducing the deployment size or changing region is the fix.

## Appendix D. Official documentation index

**Certification**
- [Professional Agentic Architect exam guide (PDF)](https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf)
- [Professional Agentic Architect certification page](https://cloud.google.com/learn/certification/agentic-architect)
- [Professional Agentic Architect learning path](https://www.skills.google/paths/4525)

**Low-code and enterprise data**
- [Workflow Builder overview](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder)
- [Workflow triggers and steps](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/workflows)
- [Flow control steps](https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder/flow-control-steps)
- [CX Agent Studio](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio)
- [CX Agent Studio handoff rules](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/handoff)
- [Parse and chunk documents](https://docs.cloud.google.com/gemini/enterprise/docs/parse-chunk-documents)
- [Prepare data for custom data sources](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/prepare-data)
- [Prompt templates](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-templates)

**Coding agents**
- [Antigravity documentation](https://antigravity.google/docs)
- [Antigravity MCP](https://antigravity.google/docs/mcp)
- [Antigravity permissions](https://antigravity.google/docs/permissions)
- [Antigravity terminal sandbox](https://antigravity.google/docs/sandbox/)
- [Antigravity CLI headless mode](https://antigravity.google/docs/cli/headless)
- [Cloud Workstations for coding agents](https://docs.cloud.google.com/workstations/docs/agent-optimized-development)
- [Agent Sandbox on GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/machine-learning/agent-sandbox)
- [Agents CLI](https://google.github.io/agents-cli/)
- [Agent Registry skills architecture](https://docs.cloud.google.com/agent-registry/skills-architecture)

**Custom agents, data and orchestration**
- [Agent Development Kit](https://adk.dev/)
- [ADK workflows](https://adk.dev/workflows/)
- [ADK graph routes](https://adk.dev/graphs/routes)
- [ADK human input](https://adk.dev/graphs/human-input/)
- [ADK callbacks](https://adk.dev/callbacks/types-of-callbacks)
- [ADK MCP tools](https://adk.dev/tools-custom/mcp-tools)
- [ADK plugins](https://adk.dev/plugins)
- [ADK artifacts](https://adk.dev/artifacts)
- [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime)
- [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions)
- [Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank)
- [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)
- [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview)
- [Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/grounding)
- [Agent2Agent protocol](https://a2a-protocol.org/latest/)
- [Multi-agent AI system architecture](https://docs.cloud.google.com/architecture/multiagent-ai-system)
- [Apigee MCP overview](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-mcp/apigee-mcp-overview)

**Evaluation and deployment**
- [Agent evaluation on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation)
- [Gen AI evaluation service: dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset)
- [Judge model configuration](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model)
- [ADK evaluation](https://adk.dev/evaluate/)
- [Agents CLI evaluation](https://google.github.io/agents-cli/guide/evaluation/)
- [Agent Runtime runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)
- [Optimize and scale Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale)
- [Cloud Run request timeout](https://docs.cloud.google.com/run/docs/configuring/request-timeout)
- [Cloud Trace overview](https://docs.cloud.google.com/trace/docs/overview)

**Security and governance**
- [Agent Gateway overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)
- [Agent Gateway for Runtime and Gemini Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-managed-overview)
- [Set up Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)
- [Agent Registry overview](https://docs.cloud.google.com/agent-registry/overview)
- [Agent Identity overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview)
- [Identity delegation architecture](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/identity-delegation-architecture)
- [IAM Unified Access Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)
- [Dry-run and enforcement modes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)
- [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)
- [Agent Identity auth manager](https://docs.cloud.google.com/iam/docs/auth-manager-overview)
- [Principal access boundary policies](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)
- [Choosing an agentic AI design pattern](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system)

---

*Spotted an error or an outdated fact? Open an issue using the "Wrong answer" template in the repository, or send a pull request. This guide is maintained under CC BY-NC 4.0.*
