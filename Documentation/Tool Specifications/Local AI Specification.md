# Local AI Specification

Version: 1.2 | Status: candidate; live desktop qualification OPEN.

## Contents

1. [Identity and intentional architecture](#1-identity-and-intentional-architecture)
2. [Success and governing conditions](#2-success-and-governing-conditions)
3. [Inputs, outputs and state](#3-inputs-outputs-and-state)
4. [Mathematical foundations](#4-mathematical-foundations)
5. [Mathematical model](#5-mathematical-model)
6. [Mathematical justification](#6-mathematical-justification)
7. [Algorithms and complexity](#7-algorithms-and-complexity)
8. [Execution architecture](#8-execution-architecture)
9. [Composition, dependencies and responsibility boundaries](#9-composition-dependencies-and-responsibility-boundaries)
10. [Implementation correspondence](#10-implementation-correspondence)
11. [Verification and evidence](#11-verification-and-evidence)
12. [Limitations, alternatives and open questions](#12-limitations-alternatives-and-open-questions)
13. [Sources and provenance](#13-sources-and-provenance)

## 1. Identity and intentional architecture

### 1.1 Identity and definition

Local AI provides bounded, attributed model-generated proposals for a declared task and admitted evidence, using a model running on the user's own computer. It is independently callable and optional.

### 1.2 Purpose and problem

Reduce unnecessary remote reasoning and idle time while preserving evidence, protections and verification.

### 1.3 Governing goal and goal type

Standing function: local inference provision. Invocation target: an admitted proposal or explicit OPEN. Capability-development target: demonstrated useful and resource-bounded local assistance on independently labelled tasks.

### 1.4 User and task goal alignment

The host supplies the actual task and determines whether local inference advances it; availability alone does not establish usefulness.

### 1.5 Roles and responsibilities

Local AI owns transport and structural admission; the host owns model admission and resource allocation; Verify and relevant consumers retain independent judgement.

### 1.6 Scope and applicability

Explicitly admitted text-only classification or choice tasks with finite evidence and decision inventories.

### 1.7 Non-goals and ownership boundaries

Not another tool's governing judgment, a scheduler, autonomous executor or verifier (§9).

## 2. Success and governing conditions

### 2.1 Success criteria

A call succeeds at the transport/shape level when an explicitly selected local provider returns a complete structured candidate with admitted decision and evidence identities. Actual correctness, relevance and sufficient evidence are independently assessed.

### 2.2 Completion and reopening criteria

OPEN is a valid result; it never means work is complete. Reopen qualification when the engine, weights, prompt contract, task distribution or resource conditions change.

### 2.3 Constraints

No cloud fallback or automatic model downloads. Explicit input and bounded output only.

### 2.4 Invariants and protected capabilities

Preserve loopback-only transport, explicit model choice, fail-closed admission and independence of verification.

### 2.5 Optimization objectives

Compare correct decisions, abstentions, invalid responses, latency and peak memory on the same labelled tasks. No gain is established from a mock provider.

### 2.6 Authority and gates

No model output authorizes mutation, commands, further delegation, history integration or factual certification.

## 3. Inputs, outputs and state

Explicit loopback TCP port, provider-reported model alias, optional API key, task text, finite mapping from evidence IDs to text, finite allowed decision labels, input-byte budget, generation-token budget and network timeout. Output: PROPOSED or OPEN, basis SHA-256, request-body SHA-256, requested model, reported model when available, elapsed time, and an unverified proposal or typed failure. No persistent state or implicit filesystem input. The host owns the actual model file and runtime identity.

## 4. Mathematical foundations

Let E be the admitted finite evidence inventory, D the admitted decision set, and x the frozen invocation frame. A candidate is (d,r,S), where d belongs to D or OPEN, r is a nonempty explanation and S is a subset of the IDs of E. Shape-validity is not a truth predicate.

## 5. Mathematical model

The provider maps x to a stochastic candidate or failure. The admission predicate checks output structure, completion, allowed labels, unique evidence IDs and model alias. Non-OPEN proposals require at least one admitted citation. Independent evaluation is a separate operation. The SHA-256 covers canonical serialized task, evidence and choices; it is not a signature, a model hash or a complete reproducibility receipt. A separate request_sha256 covers the serialized HTTP body including generation settings and model alias, excluding credentials and endpoint; neither hash certifies weights.

## 6. Mathematical justification

Membership validation proves only that returned IDs and labels belong to the admitted sets. It cannot prove their semantic support, the model's accuracy or that the process actually loaded particular weights. Malformed, truncated, unavailable or unsupported results remain OPEN. Zero temperature does not establish determinism.

## 7. Algorithms and complexity

Bound request bytes, generation tokens and response bytes; serialize explicit input; issue one non-streaming HTTP request; validate exact JSON keys and completion reason. Work outside inference is linear in admitted input/output size apart from sorting evidence keys. Network timeout applies to socket operations, not a hard total inference deadline; the host must supervise wall-clock and memory budgets. Token fit depends on the actual model tokenizer and context; a byte limit is not a context guarantee.

## 8. Execution architecture

Python standard library and an explicitly started local OpenAI-compatible llama.cpp server. Connect directly to IPv4 loopback; no proxies, redirects or external host selection. Caller supplies the server port and authentication if configured. Credentials are restricted to visible ASCII without spaces and omitted from the model object's repr. Invalid UTF-8 inputs are rejected before transport. The separately authorized desktop host owns starting/stopping a trusted executable, model inventory, verified weights, context limits, resource scheduling, prompt sensitivity and real model qualification. No network request on import. No dependency on File Sorter application state; its existing engine and model files may be reused if admitted.

## 9. Composition, dependencies and responsibility boundaries

Local AI is an optional proposal provider to Architect, Observe, Search, Repair and other tools, and an optional host capability for ICC. Those tools retain their distinct jobs. Verify owns verification judgments on admitted evidence. Local AI does not plan or schedule work, run returned commands, open files, own semantic search, replace deterministic methods, or act as a mandatory intermediary. Host supplies policy, real evidence, validation, authorization and execution. Loopback alone does not establish a trusted endpoint; the host must admit the process and authentication. Prompt injection is possible even with instructions to treat evidence as data; independent checks are mandatory before consequential use.

### 9.1 Ecosystem integration

The same host-bound callable is available to every independently callable tool; this is a proposal-generation seam, not a mandatory dependency or a second copy of the tool's semantics. Admit the provider and evidence explicitly. Do not insert model output into a trusted witness or discharge an ICC obligation solely because it was structurally admitted.

| Consumer | Candidate contribution | Independent gate remains with |
|---|---|---|
| Goal, Requirements, Question, Name, Prose | Suggest candidate labels, constraints, questions or reader-facing alternatives | Consumer's admitted semantic evidence and criteria |
| Architect, Multi-Object, PD, Knowledge Web Explorer | Suggest possible ownership, relation or navigation alternatives | Declared relationships, independent review, exact graph/coverage operations; PD remains deferred |
| Observe, Search, Currentness, Reconcile | Suggest relevant evidence or conflicting interpretations | Actual source inventory, provenance and consumer-specific admission |
| Root Cause, Solve, Repair, Consolidate, Transfer | Suggest which independently supplied candidate merits inspection | Causal evidence, predicate execution, preservation accounting and authority |
| Show Me The Math, Raise the Ceiling, Integrity, Verify | Suggest candidate proof steps, frontier alternatives or possible missing witnesses | Exact mathematical operations and independent certificates; no model certification |
| Project Manager, ICC | Suggest an existing candidate task or action | Host-admitted repertoire, resource constraints and verification |

Use deterministic computation directly when sufficient. No automatic call from any tool, no implicit discovery of a model, no change to existing return contracts. These are candidate contribution routes, not measured improvements.

### 9.2 Native composition

```python
from Tools.local_ai import LocalModel, bind_consult
from ICC.icc import Capability

advisor = bind_consult(LocalModel(port=8080, model="admitted-alias"), timeout=180)
# Ordinary call: advisor(task=..., evidence=..., choices=...)
capability = Capability("local_ai", "1.2", "unverified advice", advisor)
# Host may offer capability to ICC.discover. The host independently checks
# each proposal before producing any Delta that discharges an obligation.
```

Provider and budgets are captured outside serialized action arguments; credentials are not emitted by the adapter. ICC remains repertoire-independent and neither imports nor requires Local AI.

## 10. Implementation correspondence

[Tools/local_ai.py](../../Tools/local_ai.py): LocalModel, consult, input validation, bounded local transport, JSON admission and OPEN dispositions. No Core imports or portable runtime dependency on an installed model. Real server launch and model selection are host-side responsibilities not implemented by this candidate. The optional CLI uses an explicit fixed, non-sensitive fixture with an independently known answer and requires both evidence IDs. Exit 0 means that fixture passed, 1 means failure or OPEN, and 2 means invalid CLI input. It never establishes workload accuracy.

### 10.1 Desktop smoke test

From the repository root, with the admitted server already running (substitute its actual port and alias):

```powershell
python -m Tools.local_ai --smoke-test --port 8080 --model YOUR_MODEL_ALIAS
```

If configured, supply authentication through the existing LOCAL_AI_API_KEY environment variable, not a command-line secret. Python uses only its standard library. Reuse the existing verified File Sorter engine and text GGUF model if installed and compatible; inventory actual files before any acquisition. A text-only test does not need a vision projector. Run a single model initially to limit desktop contention. The CLI neither installs nor starts a server.

### 10.2 Synthetic benchmark

```powershell
python -m Tools.local_ai --benchmark --port 8080 --model YOUR_MODEL_ALIAS
```

Five independently labelled synthetic cases exercise lineage abstention, semantic retrieval, candidate repair, goal selection and unverified-claim abstention. Reports retain per-case answers, receipts and latency. Explicit correct OPEN requires a valid proposal; transport failure never counts as correct abstention. A five-case result cannot qualify historical integration or real workload performance. Peak RAM and end-to-end process deadlines remain host responsibilities.

### 10.3 Bounded obligation-to-realization matrix

| Obligation | Implementation | Witness/disposition |
|---|---|---|
| Explicit loopback and proposal status (§§2, 8) | consult | test_proposal_and_explicit_loopback_protocol |
| Finite admitted input and credentials (§3) | LocalModel, consult | test_bad_inputs; test_invalid_utf8_and_credentials |
| Evidence membership and choices (§§4–6) | consult | test_unadmitted_evidence; test_unknown_choice_and_empty_evidence |
| Request and basis identity (§5) | consult | test_open_and_stable_basis; test_request_identity_separates_generation_settings |
| Malformed, oversized or incomplete provider output (§7) | _load, consult | test_duplicate_json_and_http_failure; test_oversize_response; test_model_mismatch_and_truncation; test_invalid_unicode_response |
| Fixed known-answer desktop fixture (§10.1) | main | test_smoke_cli_success_and_failure (controlled server only) |
| Fixed host configuration and optional native composition (§9) | bind_consult | test_bound_provider_cannot_be_overridden_by_action; test_native_search_repair_and_icc_keep_independent_authority |
| Synthetic independently labelled scoring (§10.2) | benchmark | test_benchmark_never_counts_transport_failure_as_correct_abstention; test_benchmark_independent_expected_decisions |
| Live engine, weights, resource limits and workload accuracy (§§8, 11–12) | External host | OPEN; no live receipt |
| Independent semantic verification (§9) | Consumer/Verify | Outside Local AI; OPEN for each consequential proposal |

This bounded matrix traces present obligations; it does not assert complete semantic coverage.

## 11. Verification and evidence

[Tests/test_local_ai.py](../../Tests/test_local_ai.py) contains controlled loopback transport and failure tests, including the CLI fixture, encoding and request-identity cases. The prior 12-test suite and full 256-test suite passed on the self-hosted Windows desktop at [a70b63d qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47710062984). The inventory found zero accessible engines or model files, two inaccessible locations and 1,491,853,312 free physical RAM bytes. This is not proof of absence. New integration and synthetic benchmark tests await execution on the revised source. No desktop engine was contacted. Qualification on actual installed models remains OPEN. Desktop qualification targets: (1) detect exact installed engine and model files without reading personal documents; (2) compare 3B/4B/9B models using fixed, independently labelled historical-lineage, test-error and file-classification tasks; (3) record accuracy, abstention, malformed outputs, latency and peak memory against deterministic and ChatGPT baselines; (4) retain only demonstrably useful models. No new weights until reuse is evaluated. The File Sorter source declares Qwen3.5-4B, Qwen3.5-9B and Qwen2.5-VL-3B profiles; declarations are not evidence that weights are installed. Do not infer a gain from mock tests.

## 12. Limitations, alternatives and open questions

Model weights, availability, CPU speed, memory contention, real JSON compatibility and accuracy are unverified. The first implementation is text-only; embedding/vision, model selection, server process supervision, batch queue integration and actual workload qualification remain separate open development targets. Compare direct llama.cpp invocation, reuse of the File Sorter engine, and a standalone service on the same test frame before selecting a long-running host design.

## 13. Sources and provenance

[Tool Documentation Standard](../Tool%20Documentation%20Standard.md); [File Sorter local model lifecycle](https://github.com/thytabakman-jpg/Local-File-Renamer/blob/main/app/model.go); [model resources](https://github.com/thytabakman-jpg/Local-File-Renamer/blob/main/app/model_resources.go). User-authorized development of an independently callable Personal Tools local model capability.
