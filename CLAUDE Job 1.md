# Job 1: Educational Card Quality and Consistency

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md) · [Pedagogy specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md)

This is a workstream plan, not an automatic startup instruction. Execute only work authorised by the owner. Follow [CLAUDE.md](CLAUDE.md). No GitHub-hosted runner minutes, deployment, deletion of useful assets, or unrelated changes without specific authorisation.

**Identity:** End-to-end educational content quality and consistency of the three standardized canonical card families: People, Feedback, and Theory & Concepts, in My Drawing Library v2 and the Study Guide.

**Mission:** Make every applicable card accurate, complete, appropriately labelled, pedagogically effective, visually clear, and compliant with its family's approved standardized template, with matching canonical identities and content across both repositories.

**Scope:** The complete current card inventory and its required educational coverage, not any historical batch, production quota, question subset, or old defect queue. Audit actual repository state before declaring missing work. Existing artwork is an asset to improve, not a reason to regenerate.

| Subjob | Assignment | Acceptance evidence |
|---|---|---|
| **1A People Cards** | Inventory and coverage; factual/historical accuracy; portrait and defining contributions; visual QA; standardized People template; titles, names, identifiers, catalogue labels and question links; Pedagogy review; repair and recheck. | Scoped inventory and source revision; mapped coverage; per-card findings and resolved defects; rendered checks and reviewed exceptions. |
| **1B Feedback Cards** | Inventory and coverage; answer and question associations; correctness of explanations; meaningful teaching artwork; standardized Feedback template and approved variants; all displayed labels and metadata; Pedagogy review; repair and recheck. | Scoped inventory and source revision; answer/variation mapping checks; per-card findings and resolved defects; rendered checks and reviewed exceptions. |
| **1C Theory & Concepts Cards** | Inventory and coverage; conceptual accuracy, distinctions, completeness, visual explanation, standardized Theory & Concepts template; all labels, concept names, cross-references and metadata; Pedagogy review; repair and recheck. | Scoped inventory and source revision; concept coverage and source validation; per-card findings and resolved defects; rendered checks and reviewed exceptions. |
| **1D Evaluation** | Evaluate the complete educational card system using the existing Pedagogy tool plus independent subject-matter and rendered visual assessment; compare patterns across families, diagnose systemic issues and measure improvements where evidence allows. | Reproducible evaluation method, tested revision and scope, documented findings, prioritised systemic fixes and post-fix evaluation. |
| **1E GitHub Alignment** | Compare canonical card identities, content, templates, labels, catalogue entries, versions, question/answer/concept/person mappings and active references between Personal-Tools (Library) and ICC-System (Study Guide); resolve verified mismatches through established Job 2 mechanisms. | Revision-pinned cross-repository reconciliation, exact discrepancies and resolutions, checked active references, and clear distinction between Git source, published Library and live Study Guide state. |

## Common requirements for 1A–1C

Each card-family assignment independently includes: **inventory and coverage; content/factual QA; visual and template QA; pedagogy; label and classification QA; defect repair; and verification.** Do not split these into separate prerequisites that block work on the family. Check actual rendered appearance, not only SVG existence or source structure.

**Labels are explicit acceptance criteria:** Verify card title and subtitle, person/concept name, question and answer identifiers, filenames, catalogue names, headings, diagram annotations, displayed text, taxonomy/category, and cross-references where applicable. Correct wording, spelling, consistency, semantics and placement. Do not assume every family has identical label fields.

**Template discipline:** Identify the approved family-specific template and authorised variants from existing specifications and actual canonical exemplars. Check dimensions, layout, typography, linework, colour roles, SVG editability, clipping, readability and consistency. Preserve intentional educational differences; avoid homogenising the three families.

**Pedagogy:** Use [Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md), including learning-object, instructional-alignment, representation, SVG/layout and collection reviews where applicable. Tool output is diagnostic evidence, not proof of factual correctness, rendered quality or learner mastery. Supplement with independent subject-matter and visual checks.

**Coverage:** Discover current canonical catalogues, assets, mappings and required destinations from both repositories. Distinguish required, not applicable, duplicate, intentionally pending, uncertain and genuinely missing. Avoid inferring educational completion from counts, filenames or nonempty SVGs.

## Execution and evidence

1. Establish the current repository revisions and relevant published/live versions; enumerate the assigned family's actual inventory and canonical mappings. Historical notes are reference material only.
2. Review each applicable card against its family's approved template, educational source, labels and teaching objective. Record per-card status and exact reproducible defects; preserve good work.
3. Repair confirmed problems in bounded, traceable batches, respecting existing editing and source-link mechanisms. Recheck changed cards visually, factually and pedagogically.
4. Run 1D for system-level comparison and evaluation, and 1E for cross-repository reconciliation. These can inform 1A–1C without becoming a universal prerequisite for starting them.
5. Record tested source SHA, scope, counts, evidence links, open exceptions, responsible subjob, and next action in the extended context. Mark a subjob complete only for its explicitly recorded audit scope and revision; later new cards or changes are new work or documented regressions, not an infinite completion gate.

## Responsibility boundaries

**Job 1:** Canonical educational card content, family templates, labels, pedagogy, card QA, and evidence of alignment. **Job 2:** Technical asset identity, reference mechanics, integration and synchronisation. **Job 3:** Multi-card teaching compositions. **Job 5:** Drawing Library editing and authoring features. **Job 6:** Deployment and live publication. Escalate technical faults to the owning job; do not duplicate infrastructure or claim that a Git commit proves a live deployment.

## Legacy documentation policy

Old priority lists, previous missing-art classifications, obsolete counts, former execution sequences and completed repair campaigns are **historical provenance only**. They do not define the active scope, establish missing cards, or authorise recreation. Preserve useful identity mappings, educational instructions, specifications and recorded defects in the extended context, clearly separated from current tasks. Current status requires fresh evidence.

## Definition of done

For each assigned, revision-pinned scope: all applicable cards and labels are inventoried and assessed; confirmed defects are repaired or explicitly dispositioned with evidence; template and pedagogical checks are documented; relevant rendered behaviour is verified; and cross-repository discrepancies are resolved or precisely assigned to the technical owner. A later audit or new card does not invalidate a correctly closed earlier scope.
