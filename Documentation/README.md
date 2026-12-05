# Tool documentation

The [Tool Documentation Standard](Tool%20Documentation%20Standard.md) governs the aligned thirteen-section tool and Core specification outlines and ten executable responsibilities. Each tool document owns its purpose, contract, dependency map, provenance, limitations and verification status. Keep implementation and tests in their corresponding folders.


The [Knowledge Web](Knowledge%20Web.md) maps every maintained file, typed relationships, runtime dependencies and change impacts across the repository.

| Component | Status |
|---|---|
| [Core](Core.md) | Candidate shared execution constants |
| [GOAL](Tool%20Specifications/Goal%20Specification.md) | Native core port; configured MT and semantic provider integration pending |
| [Architect](Tool%20Specifications/Architect%20Specification.md) | Native core port; semantic analyzer and configured wrapper integration pending |
| [MultiObject](Tool%20Specifications/Multi-Object%20Specification.md) | Native core port; semantic provider and configured wrapper integration pending |
| [PD/PDAudit](Tool%20Specifications/PD%20Specification.md) | Combined native reference candidate; audit integrity and full configured qualification pending |
| [Show Me The Math](Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md) | Bounded exact discovery implemented; five focused discovery tests passed separately; full qualification pending |
| [Raise the Ceiling](Tool%20Specifications/Raise%20the%20Ceiling%20Specification.md) | Bounded exact strict-successor frontier candidate; full qualification OPEN |
| [Root Cause](Tool%20Specifications/Root%20Cause%20Specification.md) | Bounded evidence-relative diagnostic candidate; causal evidence and qualification OPEN |
| [Integrity](Tool%20Specifications/Integrity%20Specification.md) | Bounded directional support-certificate candidate; full qualification OPEN |

Develop incrementally from the ideal specification, not the old implementation. Compare each tool against its actual source specifications and protected behavior. A smoke test or a successful import does not establish full tool equivalence. No automatic Actions workflows; qualification occurs in ordinary ChatGPT. No verified Library release yet.
