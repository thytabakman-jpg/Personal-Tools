# MultiObject

Purpose: analyze at least three distinct frozen objects, separate full-joint findings from pairwise relations, challenge reducibility and preserve unresolved relationships.

Entry point: `run_multiobject(objects, provider, previous_signature=None)`. It enforces object validation, full-joint and required pair routes, synthesis, reducibility challenges, gated view expansion and reconciliation. Domain relation generation and route-isolation receipts come from a real semantic provider. Absent provider evidence cannot be presented as success.

Inputs: FrozenObject records and a provider implementing the source contract. Output: MultiObjectResult with structured route findings, reconciliation and typed non-closure. Depends on Tools.architect for graph-cycle detection and the Python standard library.

Source: [multiobject.py](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/multiobject.py), Git blob `42cb7658dd1b3f48b2d0331bd41184b759c3bd18`.

Status: candidate native-core port with import path adapted. Semantic provider, full configured wrapper and real-task verification remain pending. Initial test checks entrypoint availability; full route and negative tests are required before qualification.
