# Tool Documentation Standard

Version: 1.1 | Status: adopted initial organizational standard.

## Purpose and ownership
Each tool family has one substantive documentation home, one implementation module where practical, and corresponding executable tests. The specification establishes the intended behaviour independently of current code. Previous repositories are research evidence, not a constraint on design. Preserve unique substantive information and source provenance; organize by conceptual responsibility, not audit history. Core has its own nine-section standard.

## Standard nine-section outline

### 1. Identity, purpose and scope

Stable identity, problem, goal, intended scope and non-goals.

### 2. Success contract and protected behaviour

Success predicates, invariants and protected capabilities; distinguish relative success from full goal achievement.

### 3. Definitions and mathematical foundations

Objects, definitions, types, formal relations, assumptions, derivations and proofs.

### 4. Inputs, outputs and execution contract

Required inputs, admission, outputs and result schema; distinguish semantic host work from Python computation.

### 5. Methodology and algorithm

Operational sequence, decision rules, coverage, termination and reentry.

### 6. Implementation and dependencies

Code structure, ownership, interfaces and actual dependencies; distinguish candidate implementation from proven functionality.

### 7. Verification, counterexamples and benchmarks

Tests, counterexamples, benchmarks, real execution witnesses and coverage limits.

### 8. Alternative designs, limitations and open questions

Compare candidate designs against the same goal and constraints; record unresolved limitations and discriminators.

### 9. Research and references

Relevant predecessor and external knowledge, exact source provenance, and relationships to other tool families.

## Core outline

1. Purpose, boundaries and admission rules
2. Shared definitions and data contracts
3. Shared mathematical foundations
4. Shared computational primitives
5. Shared execution and composition contracts
6. Shared validation and failure semantics
7. Implementation and dependency ownership
8. Verification and performance
9. Open design questions and references

## Heading and information rules
Use fixed numbered H2 sections in the specifications, with meaningful H3/H4 subdivisions as needed. Empty research categories are not evidence of a defect; mark material unknowns explicitly. Assign each claim or operation one authoritative owner and link rather than duplicate. Separate mathematics from algorithm, algorithm from implementation, and intended behaviour from verified behaviour. Preserve unique facts, qualifications, evidence and counterexamples during reorganization. Git history retains earlier drafts; avoid process-log accumulation in current specifications.

## Repository filenames and version control

Each maintained document, implementation and test has one stable repository path. Do not include revision numbers, dates, or draft/final labels in active filenames. Record document versions in the document metadata and advance them for substantive revisions: whole numbers for major revisions, decimal increments for minor revisions. A path-only rename or correction to a reference does not require a substantive specification version change. Update the authoritative file in place; do not retain redundant active copies of earlier versions. Git commits preserve prior content and provenance. References to current repository files use their stable paths; references to specific historical revisions use commit-pinned links and retain the historical path. When a path genuinely changes, update all affected current references in the same commit and verify that no redundant files or broken local links remain. Distributable releases or standalone exported artifacts may include version numbers in their filenames; these are distinct from the maintained repository source.

## Python and testing structure
Use module docstrings, imports, types/definitions, input validation, mathematical operations, execution logic, output validation and public entry points as appropriate. This is a responsibility standard, not a requirement for empty sections or fixed execution order. Use standard-library functionality when sufficient. Shared operations belong in Core only after admission; a tool-specific operation stays with that tool. Tests independently witness the specification, including negative cases. Never equate import success or declared Boolean flags with verified behaviour.

## Development order
1. Recover the ideal specification from research evidence and alternatives.
2. Identify genuinely common operations and interface contracts.
3. Design or rewrite the smallest adequate implementation.
4. Test mathematical behaviour, missing-input and counterexample boundaries, then ordinary ChatGPT execution.
5. Release to Library only after verified qualification. No automatic GitHub workflows.
