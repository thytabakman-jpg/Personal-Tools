# Tool Documentation Standard

Version: 2.1 | Status: adopted integrated organizational standard.

## Purpose and ownership
Each tool family has one substantive documentation home, one implementation module where practical, and corresponding executable tests. The specification establishes the intended behaviour independently of current code. Previous repositories are research evidence, not a constraint on design. Preserve unique substantive information and source provenance; organize by conceptual responsibility, not audit history. Tool specifications and Core use aligned thirteen-section outlines; Python uses ten functional responsibilities.

## Tool specification outline

### 1. Identity, purpose and scope

Stable identity, problem, goal, applicability and non-goals.

### 2. Success conditions and invariants

Success predicates, invariants, protected capabilities and claim-relative closure.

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

### 9. Composition and dependencies

Semantic interfaces, tool and Core dependencies, provider contracts and ownership.

### 10. Implementation correspondence

Map mathematical or operational obligations to actual functions or explicitly unrealized capabilities; distinguish candidate code from intended behaviour.

### 11. Verification and evidence

Observed execution, scoped verification, examples, benchmarks and remaining qualification requirements.

### 12. Alternatives and open questions

Competing designs, limitations, research questions and material discriminators.

### 13. Sources and provenance

Exact source authority, lineage and historical research; link to authoritative owners.

## Executable tool outline

### 1. Module identity

Module docstring and governing specification reference.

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

### 1. Identity, purpose and scope

Purpose, scope and boundaries of shared functionality.

### 2. Admission and ownership criteria

Require at least two actual consumers with equivalent semantics, independent ownership, verifiable contracts and demonstrable benefit; record rejected or provisional candidates.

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

### 12. Alternatives and open questions

Unresolved commonality, candidate abstractions, limitations and alternatives.

### 13. Sources and provenance

Exact research sources, authority and lineage.

## Cross-outline correspondence

One mathematical authority, corresponding executable realizations. Trace each executable obligation to the governing specification or admitted Core contract and each intended executable operation to its implementation or explicit OPEN/unrealized status. Definitions, mathematical models, justification, algorithms, execution requirements and observed evidence are distinct. Core owns only admitted shared contracts; tool specifications link to them and state local specialization rather than duplicate their authoritative definitions. Preserve the distinction between host semantic work and computation; do not infer impossibility from missing formalization. Use numbered Markdown sections with matching contents; use subsections where appropriate. Unknown material obligations are explicitly OPEN, and genuinely inapplicable categories may be identified as such without filler. Keep source references and section cross-references current when reorganizing.

## Heading and information rules
Use fixed numbered H2 sections in the specifications, with meaningful H3/H4 subdivisions as needed. Empty research categories are not evidence of a defect; mark material unknowns explicitly. Assign each claim or operation one authoritative owner and link rather than duplicate. Separate mathematics from algorithm, algorithm from implementation, and intended behaviour from verified behaviour. Preserve unique facts, qualifications, evidence and counterexamples during reorganization. Git history retains earlier drafts; avoid process-log accumulation in current specifications.

## Repository filenames and version control

Each maintained document, implementation and test has one stable repository path. Do not include revision numbers, dates, or draft/final labels in active filenames. Record document versions in the document metadata and advance them for substantive revisions: whole numbers for major revisions, decimal increments for minor revisions. A path-only rename or correction to a reference does not require a substantive specification version change. Update the authoritative file in place; do not retain redundant active copies of earlier versions. Git commits preserve prior content and provenance. References to current repository files use their stable paths; references to specific historical revisions use commit-pinned links and retain the historical path. When a path genuinely changes, update all affected current references in the same commit and verify that no redundant files or broken local links remain. Distributable releases or standalone exported artifacts may include version numbers in their filenames; these are distinct from the maintained repository source.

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

## Development order
1. Recover the ideal specification from research evidence and alternatives.
2. Identify genuinely common operations and interface contracts.
3. Design or rewrite the smallest adequate implementation.
4. Test mathematical behaviour, missing-input and counterexample boundaries, then ordinary ChatGPT execution.
5. Release to Library only after verified qualification. No automatic GitHub workflows.
