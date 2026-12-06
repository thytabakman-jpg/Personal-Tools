# Local AI Specification

Version: 1 | Status: candidate; live desktop qualification OPEN.

## 1. Identity and intentional architecture

Local AI provides bounded, attributed model-generated proposals for a declared task and admitted evidence, using a model running on the user's own computer. It is independently callable and optional. Its standing job is local inference provision, not another tool's governing judgment. The user's objective is reducing unnecessary remote reasoning and idle time while preserving evidence, protections and verification.

## 2. Success and governing conditions

A call succeeds at the transport/shape level when an explicitly selected local provider returns a complete structured candidate with admitted decision and evidence identities. Actual correctness, relevance and sufficient evidence are independently assessed. OPEN is a valid result; it never means work is complete. No model output authorizes mutation, commands, further delegation, history integration or factual certification. No cloud fallback or automatic model downloads.

## 3. Inputs, outputs and state

Explicit loopback TCP port, provider-reported model alias, optional API key, task text, finite mapping from evidence IDs to text, finite allowed decision labels, input-byte budget, generation-token budget and network timeout. Output: PROPOSED or OPEN, basis SHA-256, requested model, reported model when available, elapsed time, and an unverified proposal or typed failure. No persistent state or implicit filesystem input. The host owns the actual model file and runtime identity.

## 4. Mathematical foundations

Let E be the admitted finite evidence inventory, D the admitted decision set, and x the frozen invocation frame. A candidate is (d,r,S), where d belongs to D or OPEN, r is a nonempty explanation and S is a subset of the IDs of E. Shape-validity is not a truth predicate.

## 5. Mathematical model

The provider maps x to a stochastic candidate or failure. The admission predicate checks output structure, completion, allowed labels, unique evidence IDs and model alias. Non-OPEN proposals require at least one admitted citation. Independent evaluation is a separate operation. The SHA-256 covers canonical serialized task, evidence and choices; it is not a signature, a model hash or a complete reproducibility receipt.

## 6. Mathematical justification

Membership validation proves only that returned IDs and labels belong to the admitted sets. It cannot prove their semantic support, the model's accuracy or that the process actually loaded particular weights. Malformed, truncated, unavailable or unsupported results remain OPEN. Zero temperature does not establish determinism.

## 7. Algorithms and complexity

Bound request bytes, generation tokens and response bytes; serialize explicit input; issue one non-streaming HTTP request; validate exact JSON keys and completion reason. Work outside inference is linear in admitted input/output size apart from sorting evidence keys. Network timeout applies to socket operations, not a hard total inference deadline; the host must supervise wall-clock and memory budgets. Token fit depends on the actual model tokenizer and context; a byte limit is not a context guarantee.

## 8. Execution architecture

Python standard library and an explicitly started local OpenAI-compatible llama.cpp server. Connect directly to IPv4 loopback; no proxies, redirects or external host selection. Caller supplies the server port and authentication if configured. The separately authorized desktop host owns starting/stopping a trusted executable, model inventory, verified weights, context limits, resource scheduling, prompt sensitivity and real model qualification. No network request on import. No dependency on File Sorter application state; its existing engine and model files may be reused if admitted.

## 9. Composition, dependencies and responsibility boundaries

Local AI is an optional proposal provider to Architect, Observe, Search, Repair and other tools, and an optional host capability for ICC. Those tools retain their distinct jobs. Verify owns verification judgments on admitted evidence. Local AI does not plan or schedule work, run returned commands, open files, own semantic search, replace deterministic methods, or act as a mandatory intermediary. Host supplies policy, real evidence, validation, authorization and execution. Loopback alone does not establish a trusted endpoint; the host must admit the process and authentication. Prompt injection is possible even with instructions to treat evidence as data; independent checks are mandatory before consequential use.

## 10. Implementation correspondence

[Tools/local_ai.py](../../Tools/local_ai.py): LocalModel, consult, input validation, bounded local transport, JSON admission and OPEN dispositions. No Core imports or portable runtime dependency on an installed model. Real server launch and model selection are host-side responsibilities not implemented by this candidate.

## 11. Verification and evidence

[Tests/test_local_ai.py](../../Tests/test_local_ai.py) contains controlled loopback transport and failure tests. Qualification on actual installed models remains OPEN. Desktop qualification targets: (1) detect exact installed engine and model files without reading personal documents; (2) compare 3B/4B/9B models using fixed, independently labelled historical-lineage, test-error and file-classification tasks; (3) record accuracy, abstention, malformed outputs, latency and peak memory against deterministic and ChatGPT baselines; (4) retain only demonstrably useful models. No new weights until reuse is evaluated. Do not infer a gain from mock tests.

## 12. Limitations, alternatives and open questions

Model weights, availability, CPU speed, memory contention, real JSON compatibility and accuracy are unverified. The first implementation is text-only; embedding/vision, model selection, server process supervision, batch queue integration and actual workload qualification remain separate open development targets. Compare direct llama.cpp invocation, reuse of the File Sorter engine, and a standalone service on the same test frame before selecting a long-running host design.

## 13. Sources and provenance

[Tool Documentation Standard](../Tool%20Documentation%20Standard.md); [File Sorter local model lifecycle](https://github.com/thytabakman-jpg/Local-File-Renamer/blob/main/app/model.go); [model resources](https://github.com/thytabakman-jpg/Local-File-Renamer/blob/main/app/model_resources.go). User-authorized development of an independently callable Personal Tools local model capability.
