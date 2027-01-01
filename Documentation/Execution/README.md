# Root execution files

**For agents entering through this document:**

## Navigation

**Choose by caller and input contract, not by version number.** Confirm the invoking workflow or local command before replacing an entry point; this index does not authorize a migration.

The files below are retained at the root as **active execution paths**, not documentation clutter. Moving them without a complete consumer audit can break pinned scripts, command examples and GitHub workflows.

| File | Role |
|---|---|
| [Batch Execution v1.py](../../Batch%20Execution%20v1.py) | Versioned batch adapter. |
| [Batch Execution v1.1.py](../../Batch%20Execution%20v1.1.py) | Versioned batch implementation used by documented execution routes. |
| [Private Batch v1.py](../../Private%20Batch%20v1.py) | Private local batch entry point. |
| [Public Batch v1.json](../../Public%20Batch%20v1.json) | Public batch request input watched by the [workflow](../../.github/workflows/Public%20Batch%20v1.yml). |

**Entry-point status:** All three Python files remain supported, distinct routes; `v1.1` is the documented versioned batch implementation, `v1` is a versioned adapter, and `Private Batch v1.py` is for private local input. The version number alone does not establish obsolescence. For the current ICC local entry point and exact operating constraints, follow the root README. Do not substitute one batch route for another without checking its input contract and consumers.

Read [repository instructions](../../README.md) before execution. No workflow dispatch is implied by opening this index. Avoid moving these files solely to achieve a numerical root-file target.
