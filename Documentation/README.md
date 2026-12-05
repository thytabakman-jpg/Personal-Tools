# Tool documentation

The [Tool Documentation Standard](Tool%20Documentation%20Standard%20v1.md) governs the fixed nine-section outlines. Each tool document owns its purpose, contract, dependency map, provenance, limitations and verification status. Keep implementation and tests in their corresponding folders.

| Component | Status |
|---|---|
| [Core](Core.md) | Candidate shared execution constants |
| [GOAL](Goal%20Specification%20v1.md) | Native core port; configured MT and semantic provider integration pending |
| [Architect](Architect%20Specification%20v1.md) | Native core port; semantic analyzer and configured wrapper integration pending |
| [MultiObject](Multi-Object%20Specification%20v1.md) | Native core port; semantic provider and configured wrapper integration pending |
| [PD/PDAudit](PD%20Specification%20v1.md) | Combined native reference candidate; audit integrity and full configured qualification pending |
| [Show Me The Math](Show%20Me%20The%20Math%20Specification%20v3.md) | Consolidated specification with bounded discovery mathematics and transient experiment; structural reference candidate; dedicated tests and qualification pending |

Develop incrementally from the ideal specification, not the old implementation. Compare each tool against its actual source specifications and protected behavior. A smoke test or a successful import does not establish full tool equivalence. No automatic Actions workflows; qualification occurs in ordinary ChatGPT. No verified Library release yet.
