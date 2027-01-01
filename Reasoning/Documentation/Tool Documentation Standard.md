# Tool Documentation Standard

Version: 3.4 | Status: adopted integrated organizational standard.

## Purpose and ownership
Each tool family has one substantive documentation home, one implementation module where practical, and corresponding executable tests. The specification establishes the intended behaviour independently of current code. Previous repositories are research evidence, not a constraint on design. Preserve unique substantive information and source provenance; organize by conceptual responsibility, not audit history. Tool specifications and Core use aligned thirteen-section outlines; Python uses ten functional responsibilities.

## Runtime continuity and host responsibility

Where a tool or controller participates in ongoing automation, distinguish semantic reasoning, bounded invocation, persistent storage and persistent execution. ChatGPT acts as semantic manager, supervisor, designer and bounded worker when invoked; a separately qualified persistent host owns continuous queue/dispatch/recovery and receipts. Document the actual host contract and distinguish proposed, implemented and independently demonstrated handoffs. Do not turn every reasoning tool into a scheduler, require a persistent host for ordinary bounded use, or infer execution from a scheduled prompt. Link the [Capability Knowledge Base](Capability%20Knowledge%20Base.md#persistent-engine-and-semantic-supervision) rather than duplicate route facts.

## Intentional and cross-object design contract

The standard is a continuing governance responsibility, not a tool or an achievement goal. Its purpose is to make independently usable, mathematically rigorous and verifiable tools possible without duplicated authority or unnecessary architecture. The bounded success target for a documentation revision is a coherent, source-preserving and traceable set of specifications, implementation maps and verification obligations on the declared repository basis; document conformance does not certify implementation.

Apply the distinctions in [Goal §4–5](Tool%20Specifications/Goal%20Specification.md#4-mathematical-foundations), [Architect §5–9](Tool%20Specifications/Architect%20Specification.md#5-mathematical-model), [Multi-Object §5](Tool%20Specifications/Multi-Object%20Specification.md#5-mathematical-model) and [PD §5](Tool%20Specifications/PD%20Specification.md#5-mathematical-model) as design principles, not mandatory runtime imports. These references identify the source contracts and their qualification boundaries; this standard does not independently adopt historical configured wrappers.

- Identity is what the object is; purpose is why it exists; a goal is an indexed target with a satisfaction relation; a role is its contribution to another object; a responsibility is an owned or assigned obligation. Scope delimits applicability. Non-goals mark intentional exclusions; limitations record actual or established conditional capability bounds; an unqualified or unformalized operation is not a demonstrated impossibility.
- For each material goal record the bearer X, target T, scope/interpretation I and satisfaction relation Sigma (explicitly or in equivalent clear prose). Distinguish standing function, bounded invocation target and capability-development target. Classify intentional/control objects before inferring hierarchy, lifecycle or priority. Record the user's goal, the examined object's intrinsic job and the assigned task separately where they differ; reconcile only on a licensed basis. Do not impose a joint goal simply because a tool is available.
- Distinguish target satisfaction, evidence of satisfaction, administrative completion, reopening, constraints, invariants, optimization objectives and authority/gates. A constraint limits admissible conduct; an invariant is preserved across the specified changes; an optimization objective orders admissible alternatives. Identity-constitutive requirements remain within the goal, not external constraints. Distinguish evidence, method, resource/environment, delivery and governance constraints where material.
- A fixed section heading does not establish a causal dependency, goal hierarchy or ownership. Specify actual typed relationships; separate goal fit, contribution, coverage, sufficiency/composition and interactions when decomposing a parent obligation. A child's success alone is not sufficient evidence of parent success.
- Apply a result-sensitivity test: retain a distinction if varying it can change meaning, admissibility, evaluation, ownership, implementation or evidence requirements. Use concise subsections for material distinctions; merge prose or cross-reference where equivalent, and identify material unknowns as OPEN. Do not introduce placeholders, duplicated authoritative definitions, or required fields merely to fill a template.

For a declared set R of specification obligations, maintain a coverage map from every obligation to local tool realization L, admitted Core realization C, declared host responsibility H, or explicit unresolved disposition U. For the sets of obligations accounted for by each disposition, require R = L ∪ C ∪ H ∪ U. These sets may overlap where joint responsibility or partial realization is recorded; U includes unresolved residuals. The equation is a proposed accounting invariant, not proof of coverage or correctness. Identify a unique semantic owner and the contributing realizations, evidence and interfaces per material obligation. Full qualification additionally requires no unresolved claim-relevant residuals and independently verified sufficiency of the combined realizations for the requested claim.

Compare the three outlines together: the tool specification owns its local semantic obligations; the Core specification owns only admitted common contracts; the executable file realizes obligations without becoming a second semantic authority. Check actual cross-object interactions, missing realizations, competing ownership and whether the combined outputs satisfy the governing job. A local improvement or passing checklist does not establish system-wide improvement.

## Collective tool boundaries and optional composition

A tool family owns one primary semantic job, not every operation that might contribute to that job. Define its input frame, distinctive judgment, output contract, authority boundary, non-goals and unresolved cases in §§1–3 and 9. Audit these jointly across the tool inventory, not just file-by-file. Distinguish a genuinely competing judgment from shared primitives, overlapping applicability, local specialization and evidence provision.

For each material obligation identify one accountable semantic owner on the declared basis; other actors may supply evidence, implement admitted reusable primitives or independently review the result. Ownership is claim-relative: a domain-specific comparison may belong to the tool governing that domain, while a general comparison operation can have a separate owner. The general operation is not automatically a mandatory provider for the specialized tool. Maintain the current tool inventory and concise boundary summaries in the [selection map](README.md#tool-selection-and-boundaries); detailed contracts remain in the individual specifications. This standard does not enumerate a closed set of tools or prescribe particular combinations. An overlap is OPEN if equivalent duties or conflicting authority cannot be resolved from the contracts.

Choose independently callable tools from task needs. A valid frozen goal, observation, mathematical structure, candidate, or certificate may come directly from the host or user or from any admissible provider. No tool-to-tool relationship is a mandatory workflow merely because it is documented. A necessary prerequisite must name the affected operation, required input or invariant, why it is necessary, and the accepted evidence or alternative provider paths. Preserve existing explicitly configured gates; do not silently substitute a bounded invocation for full configured execution. Distinguish semantic interoperability from actual runtime imports. Do not introduce a controller or a fixed sequence as a default.

Test independent invocation on admitted inputs and failure paths, and selected composition separately. Verify that optional collaborators are not required when sufficient alternative inputs are provided. Keep an actual import, including conditional imports, documented and justified; evaluate any proposed Core move against the existing admission rule. Do not equate single-owner declarations or absence of cycles with proof of semantic separation.

## Tool specification outline

### 1. Identity and intentional architecture

1.1 Identity and definition; 1.2 purpose and problem; 1.3 governing goal and goal type (X, T, I, Sigma); 1.4 user and task goal alignment; 1.5 roles and responsibilities; 1.6 scope and applicability; 1.7 non-goals and ownership boundaries. Distinguish tool function from invocation and capability-development targets. Use concise subsections and cross-references to detailed contracts.

### 2. Success and governing conditions

2.1 Success criteria; 2.2 completion and reopening criteria; 2.3 constraints; 2.4 invariants and protected capabilities; 2.5 optimization objectives; 2.6 authority and gates. Preserve claim-relative closure and separate success evidence from the success predicate.

### 3. Inputs, outputs and state

Admitted inputs, domains, codomains, outputs, state and failure dispositions.

### 4. Mathematical foundations

Definitions, notation, assumptions, types and axioms.

### 5. Mathematical model

Equations, operators, relations, transformations and their semantic interpretation.

### 6. Mathematical justification

Derivations, theorems, proofs, counterexamples and limits of formal claims.

### 7. Algorithms and complexity

Computational methods, decision rules, complexity, resource bounds and efficiency.

### 8. Execution architecture

Control flow, geometry, coverage, recurrence, termination, host boundaries and execution profiles.

### 9. Composition, dependencies and responsibility boundaries

Typed semantic interfaces, actual runtime versus intended tool/Core dependencies, provider contracts, shared contributions and unique authoritative ownership. Record handoff prerequisites, failure semantics and material interactions.

### 10. Implementation correspondence

Map mathematical or operational obligations to actual functions or explicitly unrealized capabilities; distinguish candidate code from intended behaviour.

### 11. Verification and evidence

Observed execution, scoped verification, examples, benchmarks and remaining qualification requirements.

### 12. Limitations, alternatives and open questions

Distinguish established limitations, present realization gaps, unresolved research questions, competing designs and material discriminators. Link evidence and scope; do not claim impossibility from absent implementation.

### 13. Sources and provenance

Exact source authority, lineage and historical research; link to authoritative owners.

## Executable tool outline

### 1. Module identity and governing contract

Module docstring, governing specification reference and concise responsibility map. Trace actual obligations; do not duplicate specification prose.

### 2. Imports and dependencies

Actual internal and external imports.

### 3. Constants and configuration

Constants, parameters and configuration.

### 4. Types and data structures

Types, records and provider protocols.

### 5. Input admission and normalization

Validation and normalization of inputs.

### 6. Mathematical primitives

Fundamental tool-specific operations.

### 7. Derived operations and algorithms

Composition of primitives and computational methods.

### 8. Execution and orchestration

Control flow, iteration, providers, budget and termination.

### 9. Result construction and validation

Output construction, validation, status and failure reporting.

### 10. Public interfaces

Independently callable functions and optional command-line entry points.

## Core specification outline

### 1. Identity and intentional architecture

Apply 1.1–1.7 from the tool specification to Core's distinct standing mandate and bounded admission/realization targets, consumer alignment, roles, ownership, scope and non-goals.

### 2. Success, admission and governing conditions

Apply 2.1–2.6 to Core. Require at least two actual consumers with equivalent semantics, independent ownership, verifiable contracts and demonstrable benefit; record rejected or provisional candidates. Admission is a gate, not evidence of implementation or consumer integration.

### 3. Shared data contracts

Common inputs, outputs, types, state and status/failure semantics where reconciled.

### 4. Shared mathematical foundations

Shared definitions, assumptions and notation.

### 5. Shared mathematical model

Admitted common mathematical operators, equations and relations.

### 6. Shared mathematical justification

Shared proofs, derivations, validity conditions and counterexamples.

### 7. Shared algorithms and complexity

Reusable methods, complexity and resource bounds.

### 8. Shared execution architecture

Common execution mechanisms, profiles, controls and runtime boundaries.

### 9. Composition and interoperability

Composition interfaces, semantic dependencies and interoperability; direct tool-to-tool calls remain valid.

### 10. Implementation and consumer mapping

Map shared contracts to actual Core functions and named consumers; separate admitted and provisional functionality.

### 11. Verification and evidence

Scoped evidence of correctness, integration and performance; distinguish existing evidence from obligations.

### 12. Limitations, alternatives and open questions

Unresolved commonality, candidate abstractions, evidenced limitations and alternatives; keep non-goals and current implementation gaps distinct.

### 13. Sources and provenance

Exact research sources, authority and lineage.

## Role-specific obligation profiles

Retain the thirteen numbered specification sections, ten executable responsibilities, thirteen Core sections and thirteen ICC sections. Profiles add mandatory information coordinates inside their existing authoritative sections; they neither compress the outlines nor replace a governing tool job. A profile is a cumulative coverage obligation, not a new tool family, dependency, invocation order or exclusive taxonomy. Apply every profile whose job or protected operation requires it. All reasoning tools in the current repertoire consume or produce evidence-bearing information, including those evaluating transformation candidates. The formal profile identifies additional load-bearing formal obligations, not an exemption from mathematical rigor for other tools. Section numbers below refer to the existing specification outline, including the corresponding Core and ICC sections.

| Profile | Stable obligation suffix | Required home and information |
|---|---|---|
| Information | I01 | §3: Evidence admission, provenance and adequacy criteria |
| Information | I02 | §5: Inference rules, result attribution and warranted strength |
| Information | I03 | §9: Uncertainty/conflict handoff and provider responsibility |
| Information | I04 | §11: Evidence coverage, missing evidence and negative cases |
| Transformation candidate | T01 | §7: Candidate generation, admission and rejection |
| Transformation candidate | T02 | §5: Preservation, protected effects and exclusion of goal drift |
| Transformation candidate | T03 | §2: Gain, correction or other job-specific acceptance criterion |
| Transformation candidate | T04 | §9: External mutation authority, reversibility or justified non-applicability |
| Formal mathematics | F01 | §4: Definitions, assumptions, types and admissible domain |
| Formal mathematics | F02 | §5: Exact formal relation, interpretation and domain of validity |
| Formal mathematics | F03 | §6: Derivation, proof, counterexamples and conditional claims |
| Formal mathematics | F04 | §12: Generalization bounds and unresolved mathematical alternatives |
| Verification | V01 | §3: Witness admission, independence requirements and claim basis |
| Verification | V02 | §11: Falsification, negative cases and independent verification evidence |
| Verification | V03 | §2: Coverage and closure predicates, distinct from evidence of closure |
| Verification | V04 | §5: Stale, missing and contradictory evidence semantics |
| Control | C01 | §3: State representation and transition contract |
| Control | C02 | §7: Selection policy and decision criteria |
| Control | C03 | §8: Continuation, termination and resource accounting |
| Control | C04 | §2: Authority, execution gates and protected resource limits |
| Control | C05 | §11: Independent completion review and reopening evidence |
| Shared infrastructure | S01 | §2: Consumer equivalence, admission and demonstrable benefit |
| Shared infrastructure | S02 | §10: Named actual consumers, mapping and compatibility evidence |
| Shared infrastructure | S03 | §9: Version migration, divergence and interoperability |
| Shared infrastructure | S04 | §11: Independent operation and reuse verification |

### Current applicability register

This is the initial governing applicability register for all 23 maintained tool families, ICC and Core. It assigns documentation obligations, not claims of implementation, mathematical completion or external authority. Reopen an assignment when the actual contract changes or further profiles become evidenced. Formal, verification and transformation profiles may also be relevant to a particular operation within a tool; record such additions in its specification. PD/PDAudit's deferred runtime status is unchanged.

| Object | Required profiles |
|---|---|
| Goal | Information, Formal mathematics |
| Architect | Information, Transformation candidate, Formal mathematics |
| Raise the Ceiling | Information, Formal mathematics |
| Root Cause | Information, Formal mathematics |
| Repair | Information, Transformation candidate, Verification |
| Consolidate | Information, Transformation candidate |
| Integrity | Information, Formal mathematics, Verification |
| Show Me The Math | Information, Formal mathematics |
| Multi-Object | Information, Formal mathematics |
| Name | Information, Transformation candidate |
| PD/PDAudit | Information, Formal mathematics (deferred runtime) |
| Question | Information |
| Observe | Information |
| Requirements | Information |
| Currentness | Information, Verification |
| Search | Information |
| Solve | Information |
| Prose | Information |
| Project Manager | Information, Control (observer-only; execution authority is not admitted) |
| Reconcile | Information, Transformation candidate |
| Verify | Information, Formal mathematics, Verification |
| Knowledge Web Explorer | Information, Verification; add Transformation candidate for its explicitly mapped link-repair operation |
| Local AI | Information (advisory provider; independent verification and host execution remain external) |
| Transfer | Information, Transformation candidate |
| ICC | Control, Formal mathematics |
| Core | Shared infrastructure, Formal mathematics |

### Controller-specific specification outline

ICC retains all thirteen existing specification sections and their existing anchors. The common outline remains the structural carrier; the control and formal profiles make controller-specific obligations mandatory within it. In particular §1 owns the standing controller job and non-goals; §2 owns goal-relative success, authority and resource gates; §3 owns capability, state, receipt and obligation admission; §§4–6 own control mathematics, transition/selection semantics and their justification; §7 owns selection algorithms; §8 owns invocation, continuation, termination and resource handling; §9 owns provider/host boundaries and independent tool interoperability; §10 owns implementation correspondence; §11 owns completion-challenge and reopening evidence; §12 owns limitations, open alternatives and policy-development questions; §13 owns provenance. An observer-only project frontier does not acquire execution authority from this profile.

### Obligation-to-realization completeness matrix

Each specification maintains its own matrix under §10 (Implementation correspondence or Implementation and consumer mapping). The matrix indexes authoritative content rather than duplicating it. Start with all existing section obligations, the profile IDs applicable to the object, and further tool-specific protected requirements discovered from its governing sources. Use stable IDs scoped to the object. A named heading or a passing suite alone is not a witness.

| Obligation ID | Authoritative section/anchor | Python file and function/type, or explicit unrealized disposition | Test/witness path and exact test or evidence ID | Disposition and evidence basis |
|---|---|---|---|---|
| Object/I01 | §3, actual evidence admission subsection | Actual admission function or OPEN | Exact positive and negative witnesses, or OPEN | VERIFIED_RELATIVE / OPEN / justified NOT_APPLICABLE |

Record every applicable obligation; do not silently omit inconvenient rows. A row may share a section or witness only when its distinct job is still traceable. Use VERIFIED_RELATIVE only on an admitted evidence basis; distinguish documented intent, realized behaviour and demonstrated behaviour. OPEN records the missing evidence, implementation or unresolved interpretation and next discriminator. NOT_APPLICABLE requires an explicit scope-based reason, never missing code alone. Candidate historical mathematics remains attributed and distinct from adopted contracts; do not promote it merely to fill a row. Cross-file links and old anchors remain valid. Under §11, retain the test evidence and negative cases; under §12, retain unresolved substantive work.

For Python, retain the ten responsibilities. In responsibility 2 record actual imports and host/provider boundaries; in 5 record invalid, unknown and conflicting input paths; in 8 record execution failures and applicable termination; in 9 record result validation and typed failure dispositions. Trace these from the matrix to actual functions and tests, without requiring source reordering or invented functions. For Core, explicitly record each actual consumer and equivalence/admission evidence before moving a common operation there; provisional candidates stay separate. For ICC, trace capability admission, obligation lifecycle, selection policy, independent challenge and continuation; do not assume an automated proof of semantic completeness.

### Review and closure gate

For every material specification or implementation change, freeze the applicable profile and existing obligation inventory; compare prior and proposed homes, preserve unique content and anchor compatibility, and record each required obligation's disposition. Check the matrix independently against the owning specification, actual code and actual test or evidence; a missing row or unsupported disposition prevents a claim of full coverage. Use the existing change-triggered refresh for affected consumers and references. Use Architect to account for the declared organization and Raise the Ceiling to compare preserving alternatives when appropriate; use Verify for independently supplied closure witnesses and ICC when coordinating a multi-step review. These are applicable review aids, not mandatory runtime prerequisites. Do not certify semantic completeness from declared coverage. Existing specifications enter the new review as OPEN until their inventories and witnesses are individually reconciled. Bounded partial matrices may be useful when explicitly marked partial. No new code, shared Core primitive, or execution authority is implied by this documentation standard.

## Cross-outline correspondence

One mathematical authority, corresponding executable realizations. Trace each executable obligation to the governing specification or admitted Core contract and each intended executable operation to its implementation or explicit OPEN/unrealized status. Definitions, mathematical models, justification, algorithms, execution requirements and observed evidence are distinct. Core owns only admitted shared contracts; tool specifications link to them and state local specialization rather than duplicate their authoritative definitions. Preserve the distinction between host semantic work and computation; do not infer impossibility from missing formalization. Use numbered Markdown sections with matching contents; use subsections where appropriate. Unknown material obligations are explicitly OPEN, and genuinely inapplicable categories may be identified as such without filler. Keep source references and section cross-references current when reorganizing; preserve old heading anchors where external links may exist. Trace executable responsibilities without changing code merely to conform to a documentation heading.

## Heading and information rules
Use fixed numbered H2 sections in the specifications, with the intentional and governing subsections in §§1–2 and meaningful H3/H4 subdivisions as needed. Existing detailed research can remain under supporting headings; cross-reference rather than copy authoritative definitions. Empty research categories are not evidence of a defect; mark material unknowns explicitly. Assign each claim or operation one authoritative owner and link rather than duplicate. Separate mathematics from algorithm, algorithm from implementation, and intended behaviour from verified behaviour. Preserve unique facts, qualifications, evidence and counterexamples during reorganization. Git history retains earlier drafts; avoid process-log accumulation in current specifications.

## Repository filenames and version control

Each maintained document, implementation and test has one stable repository path. Do not include revision numbers, dates, or draft/final labels in active filenames. Record document versions in the document metadata and advance them for substantive revisions: whole numbers for major revisions, decimal increments for minor revisions. A path-only rename or correction to a reference does not require a substantive specification version change. Update the authoritative file in place; do not retain redundant active copies of earlier versions. Git commits preserve prior content and provenance. References to current repository files use their stable paths; references to specific historical revisions use commit-pinned links and retain the historical path. When a path genuinely changes, update all affected current references in the same commit and verify that no redundant files or broken local links remain. Distributable releases or standalone exported artifacts may include version numbers in their filenames; these are distinct from the maintained repository source.

<a id="recovered-clean-artifact-identity"></a>

### Artifact identity and presentation boundaries

Keep artifact body, explanatory commentary, provenance and operational commentary in their assigned surfaces. A requested clean mathematical or layout output must not be contaminated by unrelated execution commentary; keep required source identity and evidence accessible without confusing them with the mathematical object. Verify agreement between artifact identity, internal version and references, or an explicit valid alias. Stable source paths and versioned distribution filenames retain their existing distinct conventions. Historical failure evidence: [F04, commentary mixed into artifact](https://github.com/thytabakman-jpg/Reaserch/blob/c78c3ce0db4bf479c599f895fa3aa094d9fff47a/Shared%20Tool%20System/Mathematics%20and%20Capabilities/Mathematical%20Interface%20Architecture/FRICTION_GAP_LEDGER.md#L54-L66) and [F08, mismatched identity and references](https://github.com/thytabakman-jpg/Reaserch/blob/c78c3ce0db4bf479c599f895fa3aa094d9fff47a/Shared%20Tool%20System/Mathematics%20and%20Capabilities/Mathematical%20Interface%20Architecture/FRICTION_GAP_LEDGER.md#L110-L122).

## Python and testing structure
Use the ten executable responsibilities above as applicable. Maintain a short module-level responsibility map and meaningful section comments where useful. The map may identify non-contiguous regions or a function fulfilling multiple responsibilities; Python definition and dependency order takes precedence. Do not introduce empty blocks or change runtime behaviour merely to fit the outline. Integrate failure handling where it arises. Use standard-library functionality when sufficient. Shared operations belong in Core only after admission; a tool-specific operation stays with that tool. Tests independently witness the specification, including negative cases. Never equate import success or declared Boolean flags with verified behaviour.

## Cross-repository information ownership and migration

Personal-Tools is the sole maintained home for the general-purpose specifications, mathematics, implementation and independent qualification of its tool families. Legacy Reaserch and Take-2 through Take-5 are discovery sources, not parallel homes for this same information. Project-specific applications, independent historical evidence and old-system-specific integration requirements may remain in their appropriate repositories.

Migration is transfer, not indefinite duplication:

1. Identify the semantic owner of each source claim, equation, proof, counterexample, algorithm, or implementation obligation. Separate general tool knowledge from source-system-specific material.
2. Integrate unique general knowledge into the appropriate existing specification sections, preserving assumptions, variants, evidence and precise commit-pinned provenance. Treat competing models as alternatives until equivalence, superiority or scope-dependent applicability is established. Do not manufacture a winner or erase a distinct valid alternative.
3. Verify destination coverage and fidelity before removing migrated content from the source. Preserve the prior source commit as historical evidence; no history rewriting is necessary.
4. Check inbound references, executable dependencies, registries, manifests and verification gates. Delete a source file when its remaining purpose is exhausted; otherwise remove only the migrated material and use a concise canonical reference where a consumer needs it. Update affected references and consumers. Preserve unrelated material and explicitly record any temporary dependency blockers.
5. Re-read the destination and source after the commits; confirm that the transferred knowledge has one maintained owner and the source repositories retain their necessary independent functionality. A copied or linked item without source retirement is not a completed migration.

A prior source document may be cited at its historical commit without retaining a duplicate on its current branch. Respect repository visibility and access boundaries; do not publish private material to a public destination without explicit authorization. No project-specific content or unrelated tool family is retired merely because a filename mentions one of these tools.

## Change-triggered system refresh

This section governs repository maintenance after a material change, not runtime invocation. It extends the [Knowledge Web change-impact guide](Knowledge%20Web.md#7-change-impact-guide) and hands off to the [portable release synchronization protocol](../../README.md#portable-release-synchronization) only when distribution inputs change. It is applicable to additions, edits, removals, renames, changed authority, mathematical revisions, interface changes, tests and external integration contracts. No new mandatory runtime module, registry, controller or workflow is introduced.

1. **Freeze and classify.** Identify the source revision, proposed change and affected object/job. Classify the change as new/removed/renamed tool, semantic contract, mathematics, internal implementation, public interface, shared Core operation, controller contract, test/evidence, documentation/navigation or distribution. Multiple classifications may apply. Preserve original evidence and obtain authority for changes to protected jobs or destructive operations.
2. **Find the affected cone.** Start with the changed file, its semantic owner and obligations. Compare old and new public contracts, imports (including conditional imports), declared consumers, path references and distribution membership. Use the Knowledge Web and actual source as complementary evidence, not the map alone. Follow only material dependency edges, in the affected direction, until no further affected obligation or consumer is found. For a rename or removal, locate inbound references and consumers, including externally maintained consumers where known. Record unknown/dynamic dependencies as OPEN; do not assume absence from the map proves absence of a consumer.
3. **Refresh the minimum sufficient set.** For each candidate file or obligation record UPDATE, VERIFY-UNCHANGED, NOT-AFFECTED or OPEN with a reason. Refresh the owning specification, implementation, local tests, affected consumer contracts/tests, Knowledge Web rows/edges and responsibility projection, documentation index and root navigation only where their claims or links changed. A tool addition does not require editing other tool implementations. A local internal change does not require changing an unaffected specification or interface. Add a Core operation only under its existing admission rule. ICC changes only when its actual contract or discovery interface is affected; it does not maintain a fixed named repertoire.
4. **Verify and integrate.** Verify the changed contract against protected obligations, inspect links and import edges affected by the change, run the changed tool's focused tests plus affected consumer/integration tests when runtime behavior changes, and validate independent invocation when applicable. For documentation-only changes, verify references, ownership consistency and unchanged runtime inputs; do not claim execution tests were run if they were not. Before publishing a changed runtime, run the full scoped suite under the existing distribution protocol. Prefer one coherent commit for mutually dependent changes; retain explicit unresolved dispositions if closure is unavailable.
5. **Refresh downstream distribution.** Independently of whether a new ZIP is needed, verify the stable Library discovery route and remove stale active-version or tool-specific default pointers according to the live root README synchronization contract. Historical release receipts remain evidence. Compare the scoped runtime path/blob map and runtime instructions/scope against the verified Library release. If unchanged, record source equivalence or unchanged distribution inputs; no new ZIP is necessary. Otherwise execute the existing portable synchronization procedure under its authorization and verify persistent retrieval. External consumers such as File Sorter require refresh only for actually reused, changed canonical algorithms or changed contracts, subject to their own packaging/authorization and verification requirements. Do not silently modify external repositories.
6. **Record and stop.** Record the source basis, changed paths, materially affected consumers, dispositions, verification evidence and unresolved obligations; link durable evidence from the appropriate owner or existing documentation index when relevant. Stop when the declared affected cone is accounted for; reopen it on newly discovered material evidence. A repository-wide inventory comparison may be cheap and useful, but neither a full semantic re-audit nor rewriting all documents is a default prerequisite for every local change.

A refresh is successful relative to its declared scope when changed obligations have a justified realization/disposition, affected consumers and references are addressed, evidence claims are current, and the distribution disposition is explicit. A local passing test, updated diagram or successful commit alone is not proof of system-wide correctness.

## Cross-repository consumer contracts

This extends the existing change-triggered system refresh; it is not a mandatory runtime dependency. Personal-Tools and Local-File-Renamer remain independently executable. Personal-Tools owns general reasoning contracts and their canonical mathematical test cases when admitted; Local-File-Renamer owns its local evidence preparation, Windows naming policy, filesystem and journal transactions, installed release and connection authority.

For each proposed shared operation, compare actual implementation and semantics before declaring equivalence. Record an admitted operation's canonical specification path and pinned commit/blob, producer and consumer, mapping of inputs and outputs, protected differences, failure cases, shared fixture identity and consumer-specific qualification. Keep the record with the governing tool specification or its existing dependency documentation; no separate mandatory controller, runtime registry or duplication of semantic authority is introduced. A Go implementation may consume the same contract as a Python implementation without importing Python or retrieving source during execution. Copying an algorithm without verifying its mathematics, policies and tests does not establish equivalence.

Start with Name's admitted candidate selection, not the entire filename pipeline. Name receives host-grounded candidates and fit values, returns selected/open/blocked/conflict, and has no authority to infer evidence or mutate files. File Sorter retains its title rendering, extension, Windows reserved-name/path and collision validation, journal and apply gates. Unicode normalization/case-fold versions, code-point lengths and platform path semantics must be tested explicitly. Until an actual cross-language fixture and an application integration witness pass, classify this relationship as PROPOSED, not active.

On a changed canonical contract, identify the affected consumer by its pinned source basis. Update only its affected adapter or implementation, synchronize the shared fixtures by verified identity and execute both focused suites. Keep language-specific regression tests in their owning repositories. A mismatch, unknown dependency, unqualified product build or incompatible contract blocks promotion of that consumer, not independent use of an unchanged tool. Apply the portable ZIP procedure only when its scoped runtime inputs change; apply File Sorter's Windows release qualification independently only when its product inputs change. A documentation-only update is not a new runtime release.

Reference: [Local-File-Renamer](https://github.com/thytabakman-jpg/Local-File-Renamer) owns the local installation, updater and connection implementation. The existing application is not a Personal-Tools runtime service and the portable tools are not a filesystem mutation service.

## Development order
1. Establish a bounded contract from existing specifications, research and protected obligations; permit recursive development before full research recovery, while preserving explicit unresolved obligations.
2. Identify genuinely common operations and interface contracts from actual consumers; retain independent tool ownership and direct calls.
3. Design or rewrite the smallest adequate bounded implementation; execute, test, apply it to subsequent recovery and synthesis, and repeat. Expand the claim only after corresponding mathematical and empirical verification.
4. Test mathematical behaviour, missing-input and counterexample boundaries, then ordinary ChatGPT execution.
5. Release to Library only after verified qualification. No automatic GitHub workflows.


## Native invocation and release evidence

For an explicit request to run a Personal-Tools tool, invoke its actual admitted Python function in ordinary ChatGPT Python; preserve the source basis, supplied inputs, returned result, and unresolved evidence. A semantic application, repository inspection, or hypothetical invocation is not a native execution receipt. Distinguish those activities and do not claim invocation if the source, runtime or inputs are unavailable. The root README owns the release synchronization procedure; the documentation index owns release evidence. Versioned distribution must remain separate from authoritative source, and replacement and retirement require confirmed preservation and successor availability. No additional runtime controller or Core publishing function is admitted by this rule.
