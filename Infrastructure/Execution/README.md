# Batch execution files

**For agents entering through this document:** Identify the caller and its input contract before choosing a batch entry point. This folder indexes existing execution routes; it does not authorize migration, workflow dispatch or publication.

## Ownership and Authority

This directory owns versioned batch entry points and the public request input. [Repository instructions](../../README.md) govern broader execution constraints. A version suffix alone is not evidence that an entry point is obsolete.

## Navigation

| Caller or input | Existing entry point | Boundary |
|---|---|---|
| Versioned adapter caller | [Batch Execution v1.py](Batch%20Execution%20v1.py) | Retain its adapter contract; do not substitute the implementation based on filename. |
| Versioned implementation caller | [Batch Execution v1.1.py](Batch%20Execution%20v1.1.py) | Use when the invoking contract selects v1.1. |
| Private local input | [Private Batch v1.py](Private%20Batch%20v1.py) | Keep private inputs out of public requests and logs. |
| Public workflow request | [Public Batch v1.json](Public%20Batch%20v1.json) | Consumed by the [existing workflow](../../.github/workflows/Public%20Batch%20v1.yml); a file edit alone is not proof of a successful run. |

## Operating Instructions

1. Find the actual invoking workflow, command or caller.
2. Inspect its input contract and the selected entry point before editing or executing it.
3. Run checkout-based entry points from repository root; portable adapters use their separately pinned runtime contract.
4. Use the existing focused verification for the affected caller. Report source edits, execution and outcomes separately.

All three Python entry points remain distinct supported routes unless actual consumers establish otherwise. Do not move or replace them merely to reduce root-file counts.

## Verification and Completion

Verify the selected caller still resolves the expected path and accepts its intended input. For workflow requests, inspect the resulting run and conclusion rather than inferring success from a committed JSON file. No workflow dispatch is implied by opening this index.
