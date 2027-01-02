# Triangles model agent instructions

## Entry and authority
Read the [model README](README.md) and [component owner map](../README.md). This file is an explicit agent entry, not a guarantee of automatic loading.

## Scope
Model owns concept identity, graph, registry, semantic relationships and definitions. Native 3D artwork, camera projection and object drawing belong to [runtime](../runtime/README.md). Learner activities belong to [education](../education/README.md).

## Safe workflow
1. Identify the concept or identity key and all direct consumers.
2. Distinguish semantic defects from renderer defects before changing definitions.
3. Preserve stable identifiers and references; coordinate intentional contract changes with consumers.
4. Run the existing relevant checks and inspect actual standalone and Gallery consumers.
5. Follow the [Triangles release guide](../../../README.md); do not equate source commit with live publication.

If a requested change crosses ownership, follow the canonical owner rather than duplicating code or definitions.
