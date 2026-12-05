# Tool documentation

Each tool document owns its purpose, contract, dependency map, provenance, limitations and verification status. Keep implementation and tests in their corresponding folders.

| Component | Status |
|---|---|
| [Core](Core.md) | Candidate shared execution constants |
| [GOAL](Goal%20Specification%20v1.md) | Native core port; configured MT and semantic provider integration pending |
| [Architect](Architect%20Specification%20v1.md) | Native core port; semantic analyzer and configured wrapper integration pending |
| [MultiObject](Multi-Object%20Specification%20v1.md) | Native core port; semantic provider and configured wrapper integration pending |

Migrate incrementally. Compare each tool against its actual source specifications and protected behavior. A smoke test or a successful import does not establish full tool equivalence. No automatic Actions workflows; qualification occurs in ordinary ChatGPT. No verified Library release yet.
