# Capability Knowledge Base

Version: 1.0 | Status: active initial baseline; cross-system evidence is incomplete and claim-relative.

## 1. Purpose, authority and ownership

This document is the maintained home for knowledge about the capabilities, strengths, limitations, preconditions, costs, risks and demonstrated performance of the systems available to the user's work.

It is a living knowledge base, not a sequence of audit reports or a second copy of every tool specification. Maintain the current understanding in the relevant system and capability records. Git history preserves prior states and the evidence behind changes. Do not append a new report when an existing claim can be updated with better evidence.

**This document owns:**
- cross-system capability claims and comparisons;
- the distinction between platforms, reasoning systems, controllers, execution hosts, tools and execution routes;
- conditions under which a capability is available or useful;
- evidence quality, qualification, limitations and currentness;
- comparative routing guidance and known failure modes.

**Other sources retain their own authority:**
- individual Personal-Tools specifications own their tool's exact mathematics, inputs, outputs, limits and verification obligations;
- the ICC specification owns controller semantics and execution accounting;
- the Knowledge Web owns repository relationships and navigation;
- the root README owns repository purpose and distribution policy;
- host and connector receipts establish what was actually available or executed in a particular session.

Plan consumes this knowledge when developing and comparing strategies. ICC remains repertoire-independent: its host supplies the capabilities actually available for a particular invocation. This document is not a mandatory runtime import, a controller, an authorization grant or proof that a system is currently online.

## 2. Core distinctions

### 2.1 System, capability, route and current state

A **system** is an identifiable platform, model, controller, host or tool family.

A **capability** is a bounded operation the system can perform under stated conditions.

An **execution route** is the actual path through which a capability is invoked. For example, GitHub can store a workflow definition, while a GitHub Actions hosted runner executes its job. A self-hosted runner can execute an Actions job on the user's computer. Direct PowerShell or Python execution on that same computer is a different route.

A **tool** owns a defined semantic job. Personal-Tools contains independently callable tools; ICC coordinates admitted capabilities but does not inherit their semantic jobs.

**Current availability** is a time-specific fact: connected, authenticated, installed, online, awake, authorized, sufficiently resourced and callable now. It is not established merely because a capability appears in this document.

### 2.2 Layer separation

The following layers are distinct and can cooperate:

1. **Reasoning and semantic interpretation:** understand the goal, evidence, ambiguity, alternatives and trade-offs.
2. **Specialized judgment:** apply a tool's defined mathematical or domain-specific operation.
3. **Coordination:** select capabilities, sequence work, consume results and continue or close.
4. **Compute and local execution:** process files, run programs, test code and use operating-system facilities.
5. **Repository and service platform:** store canonical sources, preserve history, expose APIs and optionally dispatch workflows.
6. **Evidence and verification:** establish what actually happened and whether the required outcome was achieved.

One system can participate in more than one layer, but a role in one layer does not establish the others.

### 2.3 Evidence classes

Use the strongest applicable evidence class and state its exact scope:

- **DIRECT_OBSERVATION:** an operation was observed in the current session or environment.
- **CONTROLLED_TEST:** a bounded test ran against an explicit fixture. Record whether it was synthetic or representative.
- **REPRESENTATIVE_WORKLOAD_TEST:** an actual workload completed with recorded inputs, outputs, resource conditions and independent checks.
- **OFFICIAL_DOCUMENTATION:** a current primary-source contract or product document supports the claim.
- **USER_SESSION_RECORD:** a user-provided terminal result, screenshot, receipt or prior-session record.
- **INFERENCE:** a reasoned expectation not yet demonstrated.
- **UNKNOWN:** no adequate evidence is available.

Evidence class and claim disposition are separate. A test can pass relative to a synthetic fixture while the real-world capability remains OPEN.

### 2.4 Claim dispositions

- **VERIFIED_RELATIVE:** demonstrated on the exact recorded basis and scope; not a universal guarantee.
- **DOCUMENTED:** supported by an identified current specification or official source, but not necessarily tested in this environment.
- **REPORTED:** present in a user-session record but not independently reproduced in the current environment.
- **INFERRED:** plausible from architecture or hardware, but not directly demonstrated.
- **OPEN:** material evidence or interpretation is missing.
- **STALE:** prior evidence no longer matches the current version or environment.
- **CONFLICT:** admitted evidence materially disagrees.

Never promote an inference to a verified capability because it sounds technically plausible. A missing test is OPEN, not proof of inability. A synthetic test is not a representative workload test.

## 3. Capability record contract

Each material capability claim records:

| Field | Meaning |
|---|---|
| Claim ID | Stable identity for the capability claim |
| System and route | The system and exact execution route |
| Operation | The bounded operation being assessed |
| Strength | What it is demonstrably good at |
| Limitations | What it cannot establish, does poorly, or cannot do under the stated conditions |
| Preconditions | Software, access, authentication, network, power, permissions and inputs |
| Resource and cost | Compute, memory, storage, elapsed time, quota and financial implications where known |
| Security boundary | Trust assumptions, exposure and authorization requirements |
| Evidence class | Direct observation, test, official documentation, user record, inference or unknown |
| Disposition | Verified-relative, documented, reported, inferred, open, stale or conflict |
| Evidence basis | Exact source, version, date, test, receipt or commit |
| Applicability | Workload, environment and conditions covered |
| Recheck trigger | What change makes the claim stale or worth retesting |

A system profile is a current synthesis of these claims. Do not turn a system's general reputation, hardware specifications or a single successful run into an unconditional rating.

## 4. System profiles

### 4.1 ChatGPT

**Role:** semantic reasoning and interaction with capabilities exposed by the current ChatGPT host.

**Strengths:**
- interpret goals and ambiguous requests;
- decompose problems and identify distinctions, assumptions and missing information;
- research, compare alternatives, synthesize evidence and design strategies;
- write specifications, code, explanations and structured artifacts;
- select and invoke connected tools when those tools are exposed and authorized in the current session;
- use an available Python environment for bounded computation, file generation and tests.

**Limitations and boundaries:**
- the language model does not gain a capability merely because a document names it;
- tool access, connector permissions, schemas and available execution modes vary by session and host;
- ordinary ChatGPT Python is a hosted execution environment, not the user's Windows desktop;
- the available Python tools in this environment do not have internet access; external retrieval uses separate admitted tools;
- ordinary text chat does not imply direct access to local files, PowerShell, the desktop, installed software or local authentication;
- reasoning or a proposed action is not evidence that an external operation occurred;
- persistent state and reliable re-entry require an actual stored source, connector, host mechanism or other durable record;
- model output can be mistaken or unsupported; consequential claims require evidence and independent checks.

**Routes must remain distinct:** model reasoning, hosted Python, web search, connected applications, Work mode, Computer Use and any desktop-hosted interaction are separate routes. Do not assume that access to one implies access to another.

**Current-session evidence, 2026-12-07:** the current host exposed GitHub connector read operations and Python-based file creation/inspection. The GitHub branch and file contents were read successfully. This does not demonstrate direct local-computer access or a completed external workload. No GitHub Actions workflow was invoked in this work.

**Current disposition:** reasoning and current connector/Python operations are directly observed in this session; broad correctness, background autonomy, fresh-session availability and local-desktop access remain claim-specific and OPEN unless separately witnessed.

### 4.2 User's local computer

**Role:** local compute and operating-system environment, including access to local files and installed programs when an authorized local execution route is active.

**Recorded hardware profile:** Windows 10 desktop; Intel i7-6700 at 3.4 GHz; 16 GB RAM; approximately 466 GB SSD. This is a recorded machine profile, not a current health check or workload benchmark.

**Potential strengths, conditional on actual access and installed dependencies:**
- large local file scans and transformations;
- direct filesystem operations and bulk repository work;
- native Windows and PowerShell testing;
- local Python and Git operations;
- processing data already stored on the machine without first transferring it to a remote service;
- builds and tests that require Windows-specific behaviour.

**Limitations and preconditions:**
- the machine must be powered, awake and sufficiently resourced;
- software, dependencies, repository state and authentication must be checked;
- local execution needs an actual authorized control path; ordinary ChatGPT text chat does not provide it automatically;
- memory, disk, CPU contention, operating-system differences and process failures affect feasibility;
- local execution can be more appropriate for private files, but access and privacy still require explicit boundaries;
- a local script and a GitHub Actions self-hosted runner are different execution routes.

**Self-hosted runner distinction:** a GitHub Actions self-hosted runner receives and executes a GitHub-dispatched workflow on the local machine. It is still an Actions workflow, with workflow configuration, runner registration, network and trust requirements. It is not equivalent to directly launching a local PowerShell or Python script. Public-repository fork or untrusted workflow exposure is a material security concern and requires a separate review.

**Historical evidence:** a Windows runner-maintenance task returned success in a user-session terminal on 2026-12-07. Prior records also describe runner setup and maintenance. These records do not, by themselves, prove that every repository has a connected, correctly targeted runner or that a representative workload completed successfully. Current runner registration, labels, workflow routing, security posture and workload acceptance remain OPEN until checked live.

### 4.3 GitHub

**Role:** canonical repository platform and version-control service, with APIs and optional workflow orchestration.

**Strengths:**
- canonical storage of source files and version history;
- branches, commits, trees, pull requests, issues, releases and review history;
- API access to repository data and supported mutations;
- workflow definitions, job orchestration and execution records through GitHub Actions;
- collaboration, change traceability and reproducible source references.

**Important route distinction:**
- a GitHub API or connector operation can read or write repository data without running GitHub Actions;
- GitHub Actions hosted runners execute jobs on GitHub-hosted compute;
- self-hosted runners execute dispatched Actions jobs on an external machine such as the user's desktop;
- direct local Git operations use the user's local environment and do not require an Actions job.

**Limitations and boundaries:**
- GitHub is not a general semantic reasoning engine;
- a stored script or workflow is not proof that it ran;
- a commit is not proof that tests passed or that a real-world objective was achieved;
- workflows must be enabled, correctly triggered, correctly targeted and supplied with required permissions and secrets;
- required checks and branch protections are repository-specific; a successful push or auto-merge setting does not prove that all required validation occurred;
- hosted runner quotas and billing depend on repository/account configuration and the selected runner;
- self-hosted runners introduce machine and workflow trust risks.

**User authorization rule:** never consume GitHub Actions runner minutes without explicit, task-specific permission. Do not assume that public-repository availability, a nominally free runner or an existing workflow grants permission. Direct GitHub API/connector operations are a separate route and do not consume Actions runner minutes.

**Current-session evidence, 2026-12-07:** the GitHub connector successfully read the Personal-Tools main branch, the plan-mathematical-model-v1 branch, commit metadata, repository trees and specification files. The Plan mathematical model commit is present on the feature branch. This is direct read verification, not evidence of Actions execution. No Actions jobs or runner minutes were used for this review.

### 4.4 ICC

**Role:** repertoire-independent controller that coordinates capabilities admitted by its host toward a governing goal.

**Strengths:**
- accept a host-supplied capability repertoire and callable bindings;
- select and invoke admitted operations through host callbacks;
- maintain bounded obligation and execution state within an invocation;
- consume actual callback receipts and record failures;
- support result-sensitive continuation, bounded call budgets and completion challenges;
- preserve unresolved obligations rather than treating a budget boundary as success.

**Limitations and boundaries:**
- ICC is a controller implementation, not a model, computer, GitHub service or independent execution environment;
- the host supplies discovery, proposal/selection and invocation callbacks; ICC cannot call an external system that the host has not exposed;
- semantic capability discovery is not established merely by repertoire independence;
- a callback receipt proves that the callback returned, not that its semantic result is true or adequate;
- durable persistence and cross-invocation recovery require a host-owned storage and re-entry mechanism;
- ICC cannot compel ChatGPT to invoke an unavailable tool or authenticate external evidence by itself;
- its call budget limits one controller invocation; larger jobs require host-managed checkpoints and actual receipt aggregation.

**Bounded test evidence:** the current Plan model investigation exercised ICC continuation using synthetic callbacks: 12 obligations in one invocation and eight in a second, with 20 callback receipts aggregated by the host. This tests batching and receipt accounting only. It did not perform 20 real candidate analyses or prove autonomous capability discovery, durable persistence or end-to-end task completion.

**Current disposition:** bounded controller behaviour is supported by the ICC specification and tests; independent semantic discovery, automatic host adaptation, durable persistence and representative heterogeneous workload performance remain OPEN or host-dependent.

### 4.5 Personal-Tools

**Role:** repository of independently callable, specialized reasoning and analysis tools, each with its own governing job, mathematical contract, implementation, tests and limitations.

**Strengths:**
- reusable, bounded domain-specific judgments;
- explicit input/output contracts and protected behaviour;
- deterministic mathematical operations where their specifications and implementations support them;
- independent invocation without requiring ICC;
- focused regression tests and portable Python distribution for admitted modules.

**Limitations and boundaries:**
- a tool can only perform the operation its actual implementation and admitted inputs support;
- tool specifications, implementations, tests and semantic qualification are different evidence layers;
- not every maintained tool is fully qualified or included in every portable release;
- native tools do not automatically have internet access, GitHub credentials, local filesystem access or authority to mutate external systems;
- the host must supply the evidence, provider and execution route where the tool contract requires them.

The [tool selection map](README.md#tool-selection-and-boundaries) and each individual specification remain authoritative for exact tool-level semantics. This knowledge base records cross-system fit and limitations without copying every tool contract.

### 4.6 Plan

**Role:** strategy development, candidate comparison, synthesis assessment, capability-fit evaluation, Missing Information Audit and actionable-plan construction.

**Strengths demonstrated in the working implementation candidate:**
- exact-rational MAX/MIN candidate comparison and relative frontier calculation;
- evidence- and workload-scoped capability-fit checks;
- retrieval-before-test and test-before-user-escalation logic;
- preservation of historical, stale, conflicting and non-blocking information states;
- evidence-preserving capability update proposals with explicit host persistence confirmation;
- work-package graph and final-plan completeness checks.

**Limitations and current qualification:**
- semantic goal recovery and candidate generation remain host responsibilities;
- current availability, retrieval and safe-test operations require real host callbacks and receipts;
- ordinal, interval, qualitative and probabilistic criteria remain OPEN;
- full synthesis generation, durable checkpoints, automatic knowledge-base commits and ICC continuation remain OPEN;
- the implementation candidate and its 50 focused tests passed in a working artifact workspace as part of a 324-test combined run on CPython 3.13.5, but the source and tests are not yet committed to this repository or included in a portable release.

The [Plan Specification](Tool%20Specifications/Plan%20Specification.md) owns exact Plan semantics and implementation correspondence. The capability knowledge base records Plan's cross-system fit and evidence status without duplicating its governing specification.

## 5. Execution-route comparison

| Route | Strong fit | Material limitations and gates |
|---|---|---|
| ChatGPT reasoning | Goal interpretation, research synthesis, strategy design, ambiguity and question discovery | Model output is not execution evidence; current tool access varies |
| ChatGPT hosted Python | Bounded computation, parsing, testing and generated artifacts in its own runtime | Not the user's PC; environment and network are restricted |
| GitHub connector/API | Repository reads and supported branch/file/commit operations | Connector permissions and schemas apply; no Actions execution implied |
| Direct local execution | Large local files, native Windows operations, local Git/Python/PowerShell | Requires an authorized desktop execution path and live machine access |
| GitHub-hosted Actions runner | Configured repeatable workflow jobs on hosted compute | Explicit user permission required before any runner-minute use |
| GitHub self-hosted Actions runner | GitHub-dispatched workflow using local machine compute | Still an Actions job; registration, targeting, uptime and security gates apply |
| ICC | Coordination and result-sensitive continuation across exposed capabilities | Host must supply real bindings, semantic proposals, evidence and persistence |
| Personal-Tools native module | Specialized contract-specific analysis or verification | Only the module's implemented and tested scope is available |

No universal ranking follows from this table. The best route depends on the operation, data location, workload size, security, access, dependencies, resource cost, latency, reliability, evidence requirements and recovery needs.

A hybrid route is often appropriate. For example, ChatGPT can interpret and design a task, Personal-Tools can supply a specialized judgment, ICC can coordinate admitted calls, the local computer can process local data, and GitHub can preserve source and history. This is a possible composition, not a mandatory sequence.

## 6. Route-selection factors

For every material work unit, assess:

- **Task fit:** does the route actually perform the required operation?
- **Evidence fit:** can it produce the witness needed for the claim?
- **Data locality:** where does the data live, and what transfer is necessary?
- **Availability:** is the route connected, installed, authenticated, online and callable now?
- **Authority:** is this operation permitted, including writes, external actions and spending?
- **Security:** what code, repository, data or credentials are exposed?
- **Resource fit:** CPU, memory, disk, network, context, token, call and time budgets.
- **Cost:** money, quotas, runner minutes and opportunity cost.
- **Reliability:** observed failure rate, determinism, reproducibility and service dependencies.
- **Observability:** can the host see what ran and inspect its actual result?
- **Recovery:** can work resume from a verified checkpoint without losing or inventing progress?
- **Coordination overhead:** does splitting work across systems cost more than it saves?
- **User burden:** what decisions or manual steps remain, and can the system retrieve or perform them with existing authority?

A route is not admitted solely because it is powerful or available. If a required factor is unknown and could change the decision, preserve the route as OPEN and identify the next probe or question.

## 7. Current availability is a separate preflight

This document records conditional capability knowledge. Before assigning work, Plan or its host checks the current state of each selected route.

A current availability snapshot can include:
- connector presence and actual permission;
- repository and branch access;
- installed software and version;
- local machine power, network and runner status;
- available memory, disk and compute capacity;
- required credentials and their scope, without exposing secret values;
- workflow triggers, labels and runner targeting;
- current quota, cost or explicit permission;
- host callback availability and checkpoint persistence.

Do not infer current availability from an old success, an installed program name, a repository file or a prior conversation. If the current state cannot be probed, record it as OPEN and plan around that uncertainty.

## 8. Update and learning protocol

Update this knowledge base when a material event changes the evidence about a capability, including:
- a successful or failed representative workload;
- a controlled test that changes a known limitation;
- a new system, connector, tool, runner or execution route;
- an installation, removal, authentication or permission change;
- a software, model, API, workflow or repository version change;
- a new cost, quota, security or reliability constraint;
- a failure that reveals a previously unrecorded boundary;
- evidence that contradicts an existing claim.

For each event:

1. Identify the exact capability claim and affected system/route.
2. Capture the actual input, environment/version, operation, result, receipt and limitations.
3. Classify the evidence as synthetic, representative, direct observation, official documentation, user-session record or inference.
4. Decide whether the claim is strengthened, narrowed, contradicted, stale or still OPEN.
5. Update the existing profile and its evidence reference. Do not create a new report as a substitute for updating the knowledge.
6. Preserve negative results and failed routes; they are useful knowledge.
7. Reopen affected Plan route evaluations when the changed claim could alter suitability, cost, authority, feasibility or risk.
8. Preserve the prior state through Git history and link the new source commit.

One successful test does not establish universal reliability. A synthetic callback test cannot establish the performance of a real workload. A hardware estimate cannot establish that a particular script is compatible. A current connector read cannot establish a future session's access.

## 9. Plan integration: capability fit and missing information

### 9.1 Mandatory use by Plan

Before generating or comparing strategies, Plan consults this knowledge base and records the exact version/commit and capability claims used.

Each candidate plan identifies:
- work units and their required operations;
- proposed system and execution route for each unit;
- capability claims supporting each assignment;
- live availability and permission checks;
- resource, cost, security and coordination assumptions;
- dependencies between routes and data transfers;
- fallback routes and failure handling;
- unresolved capability or evidence gaps.

Plan evaluates whole-route compositions as well as individual route suitability. A route assignment remains OPEN when its critical preconditions or evidence are missing. Plan does not hard-code a fixed order of ChatGPT, computer, GitHub or ICC.

### 9.2 Autonomous missing-information audit

Plan owns a recurring Missing Information Audit. It is not a request for the user to remember all the details.

For every material decision, Plan identifies the information needed to decide, then checks available sources before asking the user. The search order is adapted to the task but includes:

1. current conversation and already admitted facts;
2. this Capability Knowledge Base and prior verified receipts;
3. relevant repository specifications, source, tests, issues and history;
4. available Library files and connected applications;
5. current public documentation and web sources where freshness matters;
6. live availability probes through authorized connectors or host callbacks;
7. safe controlled tests where a test can resolve a material uncertainty;
8. a user question only when the missing item is genuinely a user decision, private fact unavailable to the system, or authorization.

A question is not the default response to missing information. Retrieval and safe testing are preferred when the system has the necessary access and authority.

### 9.3 Missing-information dispositions

Each material gap receives one disposition:

- **KNOWN_CURRENT:** supported by current admitted evidence.
- **KNOWN_HISTORICAL:** supported by prior evidence, but currentness is not established.
- **RETRIEVABLE:** a source or connector can obtain the information.
- **TESTABLE:** a safe, authorized test can resolve it.
- **USER_DECISION_REQUIRED:** preference, priority, trade-off or personal choice belongs to the user.
- **AUTHORIZATION_REQUIRED:** an action or access needs explicit permission.
- **INACCESSIBLE:** the system lacks a necessary source, credential or execution path.
- **CONFLICT:** available sources disagree.
- **NOT_NEEDED:** the information cannot materially affect the current decision.

A gap record identifies the missing fact, why it matters, which decisions it affects, sources already checked, retrieval/test route, responsible capability, next action and closure evidence.

### 9.4 Question threshold and user burden

Ask the user only when the missing information is material and cannot be responsibly retrieved, tested or resolved through an authorized alternative.

Examples of legitimate user questions include:
- choosing between personal priorities that have no externally correct answer;
- resolving a trade-off reserved to the user;
- supplying private information that no connected source exposes;
- granting task-specific permission for an external action;
- clarifying an ambiguity that materially changes the governing goal and cannot be resolved from existing evidence.

Do not ask the user to repeat information already available in the conversation, connected sources, repository, Library or this knowledge base. Do not ask for every unknown; continue with unaffected work and preserve non-blocking unknowns. If only one essential detail blocks progress, ask one direct question. Batch independent questions only when that materially reduces user burden.

### 9.5 Repeated audit

Run the audit:
- at initial planning intake;
- after goal and requirement recovery;
- before candidate generation when capability choice affects the candidate space;
- after candidate comparison exposes a material unknown;
- before synthesis where interface or resource facts matter;
- before final route assignment and execution handoff;
- after new evidence, failures or environment changes.

The audit is complete relative to a declared decision frame when every material information need is resolved, assigned a retrieval/test action, escalated for user decision/authorization, or explicitly retained as a non-blocking OPEN item.

## 10. Initial unresolved capability questions

These are live gaps in the initial baseline, not a permanent checklist:

- What is the current live status, registration, label configuration and trusted workflow scope of each desktop self-hosted runner?
- Which local workloads have actually completed end-to-end on the user's desktop, with logs and representative inputs?
- Which repositories and workflows are safe to target with a self-hosted runner, especially public repositories and fork-originated contributions?
- Which direct local execution routes are currently available to ordinary ChatGPT, Work mode or the desktop app in the actual session?
- What are the measured performance and failure characteristics of the main routes on representative workloads?
- Which current ChatGPT connector permissions and host capabilities are available in a fresh session?
- What durable checkpoint store is available to ICC, and what exact re-entry guarantees does it provide?
- What evidence would establish that ICC autonomously discovers a missing capability rather than merely selecting from a host-supplied list?
- Which tool-level capabilities have been demonstrated on real tasks, rather than only synthetic fixtures?

Resolve these questions when they materially affect a plan. Do not treat this list as a reason to block unrelated work.

## 11. Initial source basis

- Personal-Tools root [README](../README.md): system purpose, execution assumptions and distribution boundaries.
- [Tool Documentation Standard](Tool%20Documentation%20Standard.md): information ownership, host/provider separation, evidence and change-triggered refresh.
- [Knowledge Web](Knowledge%20Web.md): repository file relationships and change impacts; not the owner of cross-system capability semantics.
- [ICC Specification](../ICC/ICC%20Specification.md): repertoire-independent controller, host callbacks, receipts, continuation and limitations.
- [Local AI Specification](Tool%20Specifications/Local%20AI%20Specification.md): example of a bounded local-model adapter with explicit host boundaries and OPEN live-inference qualification.
- [Tool selection and boundaries](README.md#tool-selection-and-boundaries): current Personal-Tools job and limitation summaries.
- User-session source: Library file “GitHub runner options.md”, exported 2026-12-06, containing the prior runner discussion and its explicit caveat that hardware suitability estimates were not compatibility tests.
- User-session source: Windows runner-maintenance terminal output dated 2026-12-07; maintenance task result 0. This is not a representative workflow execution receipt.
- Current branch evidence: Personal-Tools branch plan-mathematical-model-v1, commit ce2a3fca63ad2caa330347bfdb5965a575e16341, read and inspected on 2026-12-07. Main branch source basis: e7d60f43dcb43d69bfdaf25b36a4887a1791d747.

This is an initial evidence-bounded baseline. It is not an exhaustive capability inventory or a claim that every route is currently available.
