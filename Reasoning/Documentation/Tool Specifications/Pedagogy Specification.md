# Pedagogy Specification

Version: 1.10 | Operational review entry point added; Explicit output-format preservation; optional declared-population coverage and evidence freshness; autonomous semantic, rendered and empirical qualification OPEN.

## AI research audience

Pedagogy distinguishes human learning, AI retrieval and reasoning, and joint human–AI research. For AI-first repositories, select task-specific objectives and protect canonical ownership, provenance, exact scope, uncertainty and argument validity. The 106 visual/instructional dimensions remain available, not compulsory. Do not optimize visual polish for an agent that reads text, or conflate navigation edges with logical entailment.

Use stable source/section identities, typed dependency routes, scoped claim status, reproducible derivations, context-efficient retrieval and explicit counterexamples where useful. A derived index routes to an owner; it does not replace it. Retain frozen evidence and avoid duplicate authority. Test alternative representations on the same revision, task, system and evaluation protocol before declaring improvement.

`review_ai_research(basis=..., tasks=..., trials=...)` reports task-local required evidence recall, host-judged retrieval precision, missing sources, five reasoning verdicts (fidelity, inference, scope, uncertainty, provenance), and optional measured context tokens with a tokenizer/counting basis. Trial IDs are unique; stale trials remain visible but do not count as current evidence or receive a recall estimate against a different revision's required evidence set. Missing verdicts remain OPEN. A complete retrieval can still fail reasoning. Required source sets and relevant-source labels are host judgments; unknown relevant sources are not automatically discovered. Compare token costs only on comparable systems, tasks and counting bases; use the existing outcome-vector comparison rather than inventing a scalar. No task benchmark or repository-wide certificate follows from a navigation audit.

Example: test whether an agent can reconstruct a theorem from its owning proof and retain its scope guard, then test an adversarial near-match from an archive. Record actual retrieved sections and independent verdicts. Without a trial, no AI performance claim is supported.

### Research discovery: discriminating observations and countermodels

An AI may propose alternative hypotheses, identify the target distinction, reconstruct their predicted observations, seek a countermodel and determine which new observations could resolve the question. These are optional operations; research ownership, source admission and scientific proof remain outside the discovery aid. Reuse current Multi-Object, Architect and Show Me The Math routes when they contribute a distinct operation.

`review_discriminating_probes(models=..., probes=..., erasures=0, errors=0)` evaluates finite complete prediction tables (up to 64 models and 16 probes). A model ID maps to its target label; a probe ID maps to an integer nonnegative cost and a complete model-to-observation map. Only pairs with different target labels require separation. For arbitrary coordinate errors e and identified erasures s, exact target discrimination in the stipulated model is possible iff every cross-target pair differs at least 2e+s+1 times. If distance is at most 2e+s, erase up to s differing positions and divide the remainder into two groups of at most e; their corrupted observation sets intersect. Conversely, a common observation would imply distance at most 2e+s. The function enumerates probe subsets, minimizes declared total cost then count, and returns all tied optima or obstructing pairs. Those priorities are local to this optional optimization, not universal research preferences.

A probe is a proposed observation coordinate, not necessarily an available experiment or independent historical witness. Correlated failures, probabilistic inference, adaptive experiments, uncertain predictions, source authentication, unbounded model spaces and native theorem transfer require separate analysis. Do not count copies of one source as independently fault-bounded observations. A failure is relative to the declared candidate set and probes, not a proof of general impossibility. Compare against prior work before claiming novelty; semantic discovery and the actual source-grounded prediction table are supplied by the host.

The optional cross-tool composition `ICC.icc.run_research_discovery` combines these probe results with exact inference, higher-order relations, source ownership and a same-basis improvement comparison. See [AI Research Discovery v1](../AI%20Research%20Discovery%20v1.md).

## Start here

**Pedagogy helps you choose, explain, improve and evaluate an instructional experience.** It does not automatically teach a learner, generate an SVG, or certify that learning has occurred. Its native functions give the host mathematical and evidence-relative reports; the host supplies the interpretation, candidate designs and actual teaching.

### Choose by the question, not by the number of functions

| Question | Optional entry point | What you receive |
|---|---|---|
| What does the learner need to understand? | `review_learning_object` | Concepts, relationships, objective and evidence gaps |
| Does the activity teach or test the intended skill? | `review_instructional_alignment` | Declared objective-to-explanation/practice/assessment links and reported results |
| What diagram structure fits this information? | `representation_candidates` | Candidate visual grammars, not mandatory templates |
| How can the colour system improve? | `review_palette_roles`, `oklch_candidate` | Role-specific measurements and colour candidates |
| Is a diagram legible and structurally sound? | `inspect_svg`, `review_svg_layout` | Source findings and measured geometry |
| Do the diagrams work together? | `review_learning_collection`, `review_representation_bridges` | Concept carriers, connections and witness gaps |
| What improved, and how certain is it? | `recommend_design`, `compare_outcome_intervals` | Relative gains, trade-offs and uncertainty |
| What needs another review? | `affected_learning_objects`, `review_population` | Declared change impact and review freshness |

For an unqualified request to run Pedagogy, begin with `review_task` and the operational contract below, not a single convenient check. Use `capability_guide()` for a machine-readable map of the native surfaces. These entries are alternative starting points, not required stages. Read [the governing model](#1-identity-and-intentional-architecture) for formal definitions, [the atlas](#4-mathematical-foundations-and-design-dimension-atlas) for a deeper review, and [implementation correspondence](#10-implementation-correspondence) for the function reference.

### Worked example — teaching valence and arousal

Suppose a learner confuses feeling pleasant with feeling highly activated. The objective is to distinguish valence from arousal and classify an unfamiliar example.

1. Begin with the difference in meaning. Both are continuous dimensions; a triangle of three categories can falsely imply a discrete structure.
2. A two-axis plot is a candidate: horizontal valence, vertical arousal. Use a few labelled examples (calm, excited, distressed, dejected) without treating these as exhaustive emotional categories.
3. Add an exercise: ask the learner to locate a new example and explain each coordinate independently. A correct label alone may hide a misconception.
4. Review the actual SVG for relevant visual properties, then compare the learner's explanation and later transfer task. Retain aesthetic choices that support the intended reading.
5. If only an attractive diagram exists, the rendered appearance may be reviewed; independent performance and retention remain OPEN.

```python
from Tools.pedagogy import representation_candidates, review_instructional_alignment

print(representation_candidates(["multi_axis"]))
# {"multi_axis": ("coordinate_plot", "small_multiples", "matrix")}

report = review_instructional_alignment(
    basis="valence-lesson-v1",
    objectives={"distinguish": "Explain valence and arousal independently"},
    activities={
        "plot": {"role": "explanation", "objectives": ["distinguish"]},
        "new-example": {"role": "practice", "objectives": ["distinguish"]},
        "transfer": {"role": "assessment", "objectives": ["distinguish"]},
    },
)
assert report["objectives"]["distinguish"]["reported_result"] == "OPEN"
```

All three activity roles are represented in the declaration, but nobody has supplied a learner result. An actual assessment witness can be added later; validity of the assessment remains a separate judgment. For a short factual explanation, a subset of these activities may be sufficient.

### Interpret the result before acting

| Result family | Meaning | Not implied |
|---|---|---|
| OPEN | Relevant evidence or comparison remains unresolved | Failure or permission to fabricate evidence |
| COVERED_RELATIVE | Selected review inventory has dispositions | Successful learning or all dimensions reviewed |
| IMPROVED_RELATIVE / ROBUST_GAIN_RELATIVE | Declared outcomes favour the candidate on the admitted basis | Universal superiority or authority to publish |
| INCOMPARABLE / ROBUST_TRADEOFF | Different outcomes favour different alternatives | A forced weighted ranking |
| NUMERIC_BOUND_PASS | Conditional numerical contrast estimate meets the selected threshold | Actual renderer or whole-interface conformance |
| MET_REPORTED | A current assessment witness reports the intended result | Independently verified mastery |

Practice prompt: A colour-coded tree looks excellent but omits an important prerequisite relation. Which finding is aesthetic, which is semantic, and what evidence could establish that a learner can explain the relation? A useful answer distinguishes the rendering, the missing relationship and an independent explanation or transfer task.

---

## 1. Identity and intentional architecture

Pedagogy owns the evidence-relative fitness of instructional communication: how accurately and effectively a particular learner acquires, retains, navigates and applies target knowledge through an instructional experience. Its distinct object is the relationship among knowledge, learner, objective, experience and evidence. Aesthetic, communicative, usability and learning success are distinct and may reinforce or conflict with one another. Preserve the approved theme and beauty rather than replacing a beautiful design with generic minimalism.

For a particular invocation, the bearer is the instructional experience; the target is its declared learning/communication performance; interpretation is learner, domain, objective, context and measurement basis; satisfaction is demonstrated by appropriate independent witnesses, not by delivery or a pleasant rendering alone. Scope includes prose, diagrams, lesson materials, applications, interactive knowledge spaces, audio, animation and clinical education. Tool development is a separate capability target. No universal learner profile, learning-style classification, arbitrary scalar pedagogical score, or authorization to rewrite, deploy or mutate an object follows from evaluation.

## 2. Success and governing conditions

Recover and freeze the target's knowledge, audience, objective, approved design identity and protected behaviour. Select relevant dimensions; mark examined, reasoned non-applicability, or OPEN with evidence and alternative or rationale for retention. The atlas is a recommendation inventory, not a mandatory checklist. Do not change a dimension merely because it is available. Compare candidate treatments individually and jointly. Treat meaning, accessibility, theme, beauty, clarity, clutter and functionality as advisory considerations unless explicitly protected by the applicable context or independent obligations. Explicitly selected protections are noncompensatory; an unknown protection is not a pass. Advisory concerns remain visible without blocking benefit comparison or authorizing a change. Consider aesthetics (simplicity, diversity, colourfulness, craftsmanship), visual atmosphere and semantic legibility separately. Preserve trade-offs and unknowns instead of inventing weights. Require rendered, interaction and learner witnesses for corresponding claims. Reopen on new evidence, changed learner/objective or theme, or unexplored meaningful alternatives.

## 3. Inputs, outputs and state

Host admits knowledge structure and sources, intended learning outcomes and test conditions, learner prior knowledge and context, the user's explicit output format when supplied, baseline rendering/functionality, design identity (palette roles, typography, geometry, atmosphere, motion, layout), protected requirements, candidate designs, evidence provenance, actual observations and applicable standards. Missing information remains OPEN. Return localized defects/opportunities, alternative treatments including retention, evidence and uncertainty, dimensional coverage, gate dispositions, comparable outcome vector/frontier and verification obligations. Record whether each claim is a theory, measurement, expert prediction, simulation or actual learning outcome. Native checks consume explicit mappings; they cannot infer semantic witnesses.

## 4. Mathematical foundations and design dimension atlas

The initial atlas contains 106 named dimensions across 13 families. This is an extensible starting inventory, not an exhaustive ontology or list of universally independent variables. The independently callable module records the exact identifiers. Inspect each property in relation to the learner, objective, surrounding design and other dimensions.

| Family | Candidate variables and operational consideration |
|---|---|
| Chromatic | Hue, saturation, chroma, temperature, harmony, palette geometry, gamut, semantic colour. Vary separately when possible; test category identity, mood and visual separation. |
| Photometric | Lightness, luminance, brightness, contrast, adaptation, simultaneous contrast. Assess perceived and physical distinctions; background and illumination matter. |
| Geometric | Shape, curvature, corner radius, angle, symmetry, proportion, orientation, dimensionality, topology. Match information structure rather than forcing preferred geometry. |
| Optical | Glow, halo, blur, edge softness/sharpness, opacity, diffusion, focus. Compare glow versus none, soft versus sharp boundaries, and attention versus clutter. |
| Material | Texture, gradient, shading, reflection, highlight, shadow, elevation. Distinguish meaningful depth from atmosphere; avoid misleading occlusion. |
| Spatial | Position, alignment, proximity, scale, spacing, negative space, overlap, depth, layering. Test grouping, hierarchy and navigation. |
| Typographic | Typeface, size, weight, line length, line height, letter spacing, case, hierarchy. Test legibility and visual integration. |
| Temporal | Speed, rhythm, acceleration, duration, transition, timing, direction, animation control, reduced motion. Compare static and dynamic forms and whether movement carries real meaning. |
| Compositional | Balance, repetition, unity, variety, density, visual weight, focal point, consistency. Protect visual identity and avoid competing focal signals. |
| Semantic | Identity, magnitude, midpoint, category order, association, symbolism, state encoding, redundancy. Distinguish semantic, functional and aesthetic palettes; preserve mapping across views. |
| Interaction | Affordance, navigation, feedback, discoverability, control, error recovery, responsiveness. Assess mental-model navigation and meaningful cognitive engagement rather than clicks. |
| Instructional | Fidelity, prior knowledge, objective, scaffolding, sequencing, explanation, examples, representation, retrieval, retention, transfer, accessibility. Account for contextual language, pragmatics, knowledge prerequisites and misconceptions. |
| Aesthetic | Theme, palette identity, atmosphere, craftsmanship, beauty, coherence, clutter. Preserve user-approved design language; do not maximize each dimension independently. |

Additional research axes include multimodal coordination (text, audio, visuals, movement, interaction), accessibility and sensory context, group and individual differences, common ground, ambiguity, affect, attention, cognitive load and assessment design. Admit new dimensions when they change a result or evidence obligation; do not confuse synonyms with independent variables. Coverage of the initial atlas is not proof that all relevant dimensions have been discovered.

## 5. Mathematical model

For knowledge K, learner/context L, objective O, design D and evidence E, Pedagogy returns evidence-relative assessments and preserving candidate alternatives. Analyze interactions of these objects; no assumption of separable effects. Let Y(D) be the vector of target-specific comprehension, retention, transfer, independent performance, usability/burden and aesthetic judgments (with explicit directions and comparable basis). Explicitly selected hard protections F(D) must hold before declaring a candidate admissible. An advisory comparison does not establish admissibility, authorization or universal fitness. Use Pareto comparisons without unlicensed aggregation; missing outcomes remain unknown. The implemented comparison is finite and uses host-admitted evidence, not a learning-effect estimator.

Colour is multidimensional. HSL hue/saturation/lightness supports illustrative generation; saturation, chroma, perceptual lightness, luminance and brightness are not interchangeable. Use OKLCH/OKLab for candidate perceptual comparisons. The native `srgb_to_oklch` converts already in-gamut sRGB inputs; it does not generate or gamut-map new colours. Near-neutral chroma is treated as having undefined hue within a small numerical tolerance. Actual rendered contrast and appearance depend on background, opacity, area, adjacency and adaptation. Palette hue geometry on a chosen circle: h_i = (rotation + 360*i/n) mod 360. Compare n=2 (complementary, 180 degrees), n=3 (triadic, 120), n=4 (square, 90), n=5 (regular pentad, 72), n=6 (60) and more where relevant. Also compare monochromatic, analogous, split complementary, rectangular/double complementary, asymmetric and theme-derived patterns using custom offsets. Equal angular spacing is not perceptual equidistance or guaranteed harmony. Explore lightness/chroma variations, warm/cool relations, colour roles, foreground/background, gradients, colour area and visual weight jointly. Support qualitative, sequential, diverging and cyclic palettes without false ordering or spurious boundaries. Seven proposed colour functions: identity, magnitude, direction, attention, association, atmosphere and legibility.

WCAG opaque sRGB contrast uses (Lmax+0.05)/(Lmin+0.05), with linearized channels and weights (0.2126,0.7152,0.0722). `contrast_assessment` applies the 4.5:1 normal-text and 3:1 large-text or non-text pairwise thresholds to supplied, precomposited sRGB values. This is a pair-level check, not whole-interface conformance. Also check non-colour cues and motion accommodations. Handle actual compositing, exceptions, modes and gamut externally before claiming any conformance. Check light/dark, grayscale, colour-vision differences and reduced motion where relevant.

## 6. Mathematical justification

Regular hue offsets partition the chosen angular circle evenly; this says nothing about visual distances or preference. Contrast ratio is a defined technical measure, not evidence of learning. An increase in one oriented outcome and decrease in another is an incomparable result absent an authorized trade-off; no gain offsets a failed explicitly selected protection. Host-supplied measurements and witness strings do not certify authenticity, causality or empirical adequacy. Inspect local versus global effects: glow, shadows, high saturation, typography and motion can each help but together produce visual congestion. Treat soft boundaries, rounded shapes, sharp edges, lighting and colours as conditional communication possibilities, not universal emotional rules.

## 7. Algorithms and complexity

Recover baseline identity; inventory knowledge relations (continuous, discrete, set, hierarchy, network, temporal, causal, cyclic, multi-axis); inspect dimensions with evidence; generate preserving alternatives, including no change, different geometry or medium; examine joint interactions; compare outcomes; verify render, interaction, learning and aesthetic preservation; iterate only while meaningful candidate improvements remain. No fixed pipeline or obligatory tool composition. Coverage check scans the declared atlas; regular hue generation is O(n), bounded at 360 per native call; contrast O(1); pairwise outcome comparison O(m). Joint candidate search can be combinatorial; use scoped alternatives and report unresolved combinations. Never force every concept into a triangle, a graphic or a particular aesthetic.

**Explicit output-format preservation.** A user-selected output format is part of the invocation's target contract. The recommendation against forcing every concept into a triangle, graphic or particular aesthetic applies only when the medium or visual grammar is unspecified; it is not a presumption against graphics and never overrides an explicit request for a diagram, table, chart, inline SVG, prose or another format. When inline SVG is requested, the host returns actual SVG rendered directly in the response where supported. Do not silently substitute prose, Markdown, a raster/image-generation result, a code block, an HTML attachment or a download link. Choose a visual grammar that fits the information (for example, a compact aligned table for comparisons, a sequence for temporal order, or a graph for relationships), preserve legibility and meaning, and use multiple focused SVGs when distinct questions need distinct answers. If the requested format cannot be rendered, state the limitation and offer the closest supported alternative. See [Visual Output Specification v1.0](../Visual%20Output%20Specification%20v1.0.md).

## 8. Execution architecture

Independent ordinary Python functions accept explicit host evidence. The AI host owns semantic recovery, research retrieval/applicability, rendering and candidate generation. Numerical operations can be delegated to compatible ordinary Python or authorized local computing; no external network or runner needed. Do not claim automated rendering, empirical testing, deployment or exhaustive candidate search. Existing tools may contribute independent evidence or coordinate optional cycles.

## 9. Composition, dependencies and responsibility boundaries

Goal owns governing-target recovery; Architect structural judgment; Prose reader-facing prose constraints; Raise the Ceiling general improvement comparison; Repair evidenced correction; Multi-Object joint relations; PD/PDAudit result distinctions and coverage on admitted domains (deferred release); Show Me the Math mathematical structure; Verify independent evidence evaluation; ICC optional orchestration. Pedagogy owns domain-specific instructional/communication/design fitness, not their general jobs. No required runtime imports beyond the standard library; no Core or ICC changes. User or another valid provider may supply any required evidence.

## 10. Implementation correspondence

`review_task` — task-sensitive native dispatch, full-atlas disposition accounting, evidence requests and collaboration needs. `review_svg_revision` — source-bound white-fill role review, protected subtree comparison, rendered geometry and computed paint checks, including actual Show Me the Math trace assessment.

`review_discriminating_probes` — exact bounded target-discrimination and probe-set optimization; see Research discovery above.

`review_ai_research` — optional AI-first, revision-bound retrieval and reasoning review; see AI research audience above.

[Native module](../../Tools/pedagogy.py): ATLAS/DIMENSIONS/GATES define the initial declared inventory and protection names; review_population composes dimension coverage on declared units, evidence bases and optional groups; review_dimensions accounts for a selected inventory with optional additional dimension IDs and reports outside-scope dimensions; regular_hues and offset_hues normalize rotations before generating angular candidates; contrast_ratio evaluates opaque precomposited sRGB; contrast_assessment applies the selected WCAG pairwise thresholds; srgb_to_oklab and srgb_to_oklch expose Cartesian and cylindrical perceptual coordinates; perceptual_distance and palette_report compute OKLab pairwise separation, OKLCH coordinates and optional background contrast. recommend_design is the preferred advisory interface; compare_design retains legacy strict behaviour when no protection selection is passed. Explicit protection selection is optional; exact rational deltas determine outcome comparisons, with exact_changes preserving the mathematical result. Semantic quality of evidence, alternative generation, actual render inspection, aesthetic/communication inference, learner validation and independent witness validation remain host responsibilities or OPEN.

### Optional executable extensions (v1.5–v1.7)

`review_learning_object` records concept IDs, typed knowledge relations, learner and objective, relevant representation candidates, and evidence claims with kind, source and revision. `representation_candidates` maps declared relation structures to optional visual grammars. `review_population` supports optional `unit_bases` for selective freshness; callers bind these identities to the relevant actual content and governing context. `review_dimensions` distinguishes examined from reasoned non-applicability. `oklch_candidate` generates sRGB from OKLCH with explicit out-of-gamut handling; `composite_srgb` performs normal sRGB alpha composition over an opaque background; `review_palette_roles` checks declared contrast and perceptual distances per mode. `inspect_svg` inspects bounded SVG XML structure and declared concept-element bindings without rendering it. `review_palette_collection` compares role swatches across related objects on a shared mode; `sample_gradient_contrast` samples explicit encoded-sRGB gradients over an opaque background; `review_svg_layout` checks host-measured bounding boxes and nominated pairs. `bound_gradient_contrast` encloses a declared gradient minimum numerically; `compare_outcome_intervals` compares explicit uncertainty intervals; `review_learning_collection` examines cross-object concept relations and first-presentation order; `affected_learning_objects` computes declared reverse dependency closure; `review_representation_bridges` separates relation co-occurrence from current declared presentation witnesses. `capability_guide` provides task-oriented discovery; `review_instructional_alignment` records declared objective-to-activity and assessment-evidence relations. These are separate responsibilities, not a mandatory chain.

## 11. Verification and evidence

[Focused tests](../../Tests/test_pedagogy.py): 14 focused tests passed in ordinary Python. [Package integration tests](../../Tests/test_pedagogy_package.py): four checks bind the documented API, 106-by-13 inventory, local links and focused-test count to the implementation. Architect examined the four-artifact package and found five resolved local references with no dependency cycles; standard-library imports remained outside the selected repository basis. Show Me the Math returned STRUCTURAL_PASS for the declared TOOL package; its own completion flag remains false by design because declaration checks are not full mathematical proof. Raise the Ceiling found the integrated package successor on the supplied finite criteria; global maximality remains OPEN. Multi-Object examined four artifacts with six independent pair routes: 12 pairwise-recoverable facts and three higher-order implementation/test/specification/package-test relations, reconciled as JOINT_ONLY. It returned CLOSED_RELATIVE for this finite, source-span-verified ledger; this does not establish semantic correctness or global completeness. The portable toolkit baseline has 274 tests; Pedagogy adds 14 focused tests and four package integration tests. Historical full local regression at the earlier baseline: 292 tests passed. This is not a result for v1.5. No Actions dispatched. Fixtures are synthetic, not evidence of actual learning.

Future representative qualification: continuous valence versus misleading triangle; arousal/dominance model and model-specific axes; purposeful gyroscope motion, pause and reduced-motion fallback; Purple Book classroom age/Z/T score correspondence, terminology and meaningful diagrams; Knowledge Universe navigation, hierarchy/prerequisites and lateral relations; exposure workshop conceptual fidelity, three-client continuity and novel-case application; false ordering, contrast, theme-destroying contrast repair, unknown learner, and preference/transfer conflict. Add actual before/after render comparisons, user preference checks, comprehension demonstrations, delayed recall, novel transfer, accessibility and usability checks. Require actual measured evidence for learning-effect claims.

## 12. Limitations, alternatives and open questions

The atlas is a provisional, extensible synthesis. Compare competing pedagogical, communicative and aesthetic designs; preserve the existing approved visual theme without treating every element as immutable. Prioritize meaningful gain rather than indiscriminate decoration or deletion. Distinguish resource-bounded completion from full research closure. Native source is bounded and not autonomously semantically qualified; portable refresh and empirical evidence remain separate obligations. No application change or external mutation is authorized by evaluation.

## 13. Sources and provenance

Initial research leads and normative resources, carried from the Pedagogy research conversations and research foundation; targeted narrative review rather than exhaustive systematic appraisal. Check actual source quality and applicability before deriving effects.

- [National Academies, How People Learn II](https://www.nationalacademies.org/read/24783/chapter/2); [Mayer, multimedia learning](https://doi.org/10.1111/jcal.12197); [Noetel et al., multimedia design review](https://doi.org/10.3102/00346543211052329); [Mayer research meta-analysis](https://doi.org/10.1016/j.edurev.2025.100730).
- [Chi and Wylie, ICAP](https://doi.org/10.1080/00461520.2014.965823); [Ainsworth, DeFT](https://www.sciencedirect.com/science/article/pii/S0959475206000259); [retrieval and spacing](https://www.nature.com/articles/s44159-022-00089-1); [Bloom taxonomy](https://cee.ucdavis.edu/bloom).
- [Clark and Brennan, grounding](https://www.cs.cmu.edu/~illah/CLASSDOCS/Clark91.pdf); [pragmatics](https://plato.stanford.edu/entries/pragmatics/); [CDC clear communication](https://www.cdc.gov/ccindex/); [AHRQ teach-back](https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/teachback.html).
- [Perceptual and cognitive foundations of information visualization](https://doi.org/10.1146/annurev-vision-110323-110009); Bertin visual variables, later visual-variable extensions, Gestalt grouping, visual attention and feature congestion as further research directions; [signalling meta-analysis](https://www.sciencedirect.com/science/article/abs/pii/S1747938X17300581).
- [ColorBrewer](https://colorbrewer2.org/learnmore/schemes.html); [Crameri et al., misuse of colour](https://www.nature.com/articles/s41467-020-19160-7); [Schloss, colour semantics](https://doi.org/10.1177/09637214231208189); [semantic discriminability](https://pubmed.ncbi.nlm.nih.gov/33104512/); [Schloss and Palmer, colour combinations](https://doi.org/10.3758/s13414-010-0027-0); [Elliot and Maier, colour psychology](https://doi.org/10.1146/annurev-psych-010213-115035).
- [CSS Color 4](https://www.w3.org/TR/css-color-4/); [WCAG 2.2](https://www.w3.org/TR/WCAG22/); [CAST UDL](https://udlguidelines.cast.org/); [usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/).

Historical v1.4 source basis: 5838af295753b00437b7155c8af6a904c343b833. v1.5 extends the Pedagogy Python implementation and specification only; Core, ICC and external apps unchanged. The portable-source-export workflow now includes Visual Output Specification v1.0 in its support inventory. Unknown dynamic consumers and current portable release refresh remain OPEN.


## 14. Additional usage details (historical v1.2 onward)

Use `recommend_design(gates, observations, protections=())` for flexible guidance; explicit protection names are optional. A reported benefit is relative to supplied measurements, not an overall pedagogical verdict. `review_dimensions(..., extra_dimensions=(), scope=None)` permits targeted review and custom dimensions. Use `srgb_to_oklch` when lightness/chroma/hue coordinates are useful, and `contrast_assessment` for pairwise WCAG thresholds. Preserve unknowns and alternative treatments; retain the existing design when evidence favours it. Colour distance is not accessibility certification or harmony; palette reports support judgment rather than prescribing colour choices. No additional dependencies or mandatory tool composition.

## Optional population-level review

`review_population` composes existing dimension review over declared units, groups and current evidence. Missing and stale observations remain open. No new mandatory protections or semantic certification.

## Optional preference-informed learning-object transfer review

When a learner explicitly values a particular explanatory artifact or interaction, recover the **educational function** and relevant evidence rather than treating a preferred medium as a universal learning style. Use learner-approved exemplars, concise reasons, scope and revision; avoid copying unrelated personal material or raw conversation history. A positive preference is not evidence of retention, semantic correctness, or permission to modify content.

When reusing an explanation, visual, exercise or correction across a collection, preserve stable learning-object identity and the governing instructional objective. Existing content indexes can generate candidate targets; topical proximity does not establish applicability. Review each target's actual concept, role, prerequisite knowledge, assessment visibility, representation fit and exceptions. Keep an approved reusable object in the existing canonical content store and reference it where licensed; do not silently multiply or rewrite original assessments. Content mutation, approval and publication remain external responsibilities.

This application uses existing native `review_dimensions` and `review_population`, with optional job-relative `extra_dimensions`: `instructional.preference_evidence`, `instructional.reusable_object`, `instructional.transfer_scope`, and `instructional.approval_boundary`. Pair these with relevant existing dimensions such as instructional fidelity, representation, transfer, accessibility, semantic identity and retention. For a declared population, bind observations to the actual revision and group by target role (e.g. original item, variant, transfer case). Missing or stale witnesses remain OPEN; mark inapplicability with reasons, not by dropping the target. Distinguish candidate recall, local rendering, reviewed applicability and demonstrated learner outcomes. The atlas remains flexible; no universal new checklist or mandatory tool chain is introduced.

The existing runtime already supports these optional dimensions without changing Python or creating a separate Pedagogy implementation. This is an additive application contract; it is not independent semantic or empirical qualification.


## 15. Educational reasoning, colour and SVG development (v1.5)

### Learning-object and collection reasoning

Start from the learning objective and the existing experience, not from the available decoration. A concept may participate in prerequisite, part-whole, contrast, causal, example, misconception, application and other relations. Distinguish concept identity from its presentation and from its assessment. Offer alternative representations for the declared structure; combine them when they answer different questions. For example, a continuous valence variable fits an axis rather than discrete triangle vertices; a theory family tree can coexist with a compact comparison of mechanisms. For each proposed change, identify the exact concept, cognitive work (recognition, discrimination, explanation, retrieval or transfer), plausible mechanism, alternative and evidence needed. Use examples and counterexamples, near and far transfer, and purposeful variations without conflating factual questions and clinical judgment.

The optional native learning-object record reports declared relations, unconnected concepts, context omissions and current/stale source claims. A learner outcome record does not establish causality, independence or success merely by being present. The host examines actual evidence, including whether the outcome corresponds to the objective, the learner and the revision. Population coverage can reuse unchanged observations when caller-provided unit basis identities include the relevant content and context; a changed shared objective or representation dependency invalidates every affected unit. Grouped coverage helps find repeated opportunities, not certify cross-object applicability. Non-applicability is distinguishable from actual examination. The host retains responsibility for candidate generation, cross-object semantic inference and publication.

### Colour as a coordinated visual language

Distinguish semantic identity (stable role), relational encoding (category, ordering, magnitude, association), functional state (focus, correct/incorrect, warning), perceptual hierarchy (attention, contrast, salience), and aesthetic atmosphere. Establish a role map across related learning objects before changing individual fills. The same concept can retain its semantic role while lightness, chroma or surface treatment varies between modes; different concepts need not be globally unique colours. Avoid using one hue to encode incompatible meanings on the same learning path. Use labels, line types, position, shape or patterns as redundant signals; test the combined design instead of assigning universal meanings to hues.

Compare hue geometry, OKLCH lightness/chroma and adjacency jointly. Candidate generation now includes forward and inverse perceptual coordinates and optional constant-lightness/hue chroma reduction into the sRGB gamut. The radial search is bounded and does not prove maximal chroma or CSS gamut mapping equivalence. Normal source-over composition is provided for opaque-background sRGB inputs; layered gradients, blending modes and renderer-specific compositing require additional evidence. Compare foreground/background role pairs, pairwise role distance, light/dark modes, and missing roles. Neither distance nor contrast alone establishes colour vision accessibility, harmony, emotional effect or teaching effectiveness. Use rendered screenshots and appropriate colour-vision/grayscale checks for those questions. Where colour is explicitly selected as an aesthetic preference, retain the identity unless an evidenced alternative improves the actual target.

### SVG as a knowledge representation

Choose SVG grammar by instructional purpose: axes or curves for continuous dimensions, trees for genuine hierarchies, networks for nonhierarchical relations, matrices or aligned tables for comparison, set diagrams for overlap, timelines for chronology, and feedback loops for reciprocal processes. A triangle is valuable for three mutually related objects, not for an arbitrary three-point discretization of a continuum. Separate semantic marks, labels, guides, decorative layers and interactive controls. Evaluate reading order, alignment, typographic hierarchy, meaningful geometry, scale, negative space, edge routing, label association, occlusion, clipping, responsive viewBox, theme, actual contrast, accessibility alternatives and movement. Motion needs a purpose; compare against a useful static state and preserve pause/reduced-motion controls where relevant.

Inspect actual markup and render separately. Native source inspection can identify malformed XML, invalid viewBox, duplicate IDs, missing local references, explicit external references, active/style features, title/description presence and missing concept-element IDs. It is deliberately not a sanitizer, full CSS/URL analyzer, renderer, layout engine, accessibility auditor or semantic verifier. A structural report cannot prove text extents, visibility, safety or knowledge fidelity. Host review includes narrow/wide viewport and theme variants, text association and legibility, actual interaction and explicit format preservation. Do not impose a visual style or require every optional feature for every SVG. If the learner requested inline SVG, deliver the actual inline rendering.

### Review and comparison repairs

Explicit-mode advisory concerns remain visible even when a selected protection fails or is open. Outcome input validation inspects the complete supplied vector before returning missing-outcome status, so ordering cannot conceal invalid entries. Legacy strict-mode behaviour and the 106-dimension inventory remain intact. Use [extension tests](../../Tests/test_pedagogy_extensions.py) for the new native surfaces and targeted regression fixtures. Tests of declared or synthetic inputs do not establish learner outcomes. The optional package collaboration regression exercises the native Architect static relationship audit, Pedagogy numerical checks and Raise the Ceiling callable-inventory comparison under a scoped three-tool ICC run. This is not full semantic collaboration or empirical qualification. The first published v1.5 commit bec96164ba07c56749836fcc88741b8db0a636e3 passed 615 tests in public portable source export run 48483640349; the collaboration regression is an additional test after that baseline.

### Remaining ceiling

Promising host-side improvements include acquiring actual rendered SVG bounds, verifying continuous contrast across gradients and renderer-specific composited layers, validated colour-vision simulation, semantic palette-role consistency across learning-object collections, and comparative learner tests. These require independent evidence and appropriate render support; do not claim them from the native structural checks. Preserve user-selected format and aesthetic identity, and treat all new review routes as optional.


### Second-pass operational improvements

A shared role palette is a collection-level candidate, not a requirement for every object. `review_palette_collection` reports perceptual drift, missing reference roles and additional roles for each supplied object in one mode; an absent role may be appropriate. Compare distinct modes separately and preserve role meaning, not identical RGB at all costs.

`sample_gradient_contrast` checks both endpoints, every supplied stop and a regular grid (default 33 positions, plus stops). It uses premultiplied encoded-sRGB interpolation with normal alpha composition and optionally translucent foregrounds. A failing sample is a local contrast concern; all samples passing is not a guarantee that the continuous gradient or actual rendering passes. Hard stops, other interpolation modes, gradients with unknown geometry, overlapping filters and renderer output remain host-reviewed.

`review_svg_layout` accepts host-measured axis-aligned boxes and a viewport under a named measurement basis, reporting left/top/right/bottom overflow and intersections for caller-selected element pairs. Do not flag all intersections: containment and layering can be intentional. Missing measured pairs remain unknown. Actual text glyphs, transforms, clip paths, occlusion, meaning, focus and responsive layout remain independent review responsibilities. Compare narrow and wide layouts using separate evidence bases.


## 16. Mathematical expansion and collection reasoning (v1.6)

### Continuous gradient contrast

On each stop interval, premultiplied encoded-sRGB interpolation and composition on a fixed opaque background yield affine background channels B(t); a fixed translucent foreground yields F(t)=alpha*F+(1-alpha)*B(t). The sRGB-to-linear channel map is monotone, so per-channel endpoint minima and maxima give lower and upper luminance estimates L_B^- and L_B^+ (and L_F^- and L_F^+). The contrast ratio everywhere in that interval is bounded in exact arithmetic below by max(1,(L_B^-+.05)/(L_F^++ .05),(L_F^-+.05)/(L_B^++ .05)). Evaluating an actual position supplies an upper witness for the global minimum. Priority subdivision refines the interval with lowest bound until the gap is within tolerance or budget is exhausted. Floating-point implementation uses a small numerical margin, not formal directed rounding. A numerical pass is conditional on the supplied interpolation/compositing model; renderer, continuous colour management, spatial gradients, clipping and accessibility remain independently reviewed. No proof is claimed from a finite grid alone.

### Uncertainty and robust comparisons

For a higher-is-better outcome with baseline interval [a,b] and candidate interval [c,d], the oriented difference lies in [c-b,d-a]; negate and reverse for lower-is-better objectives. Robust Pareto gain requires every lower difference bound nonnegative and at least one strictly positive. Opposing guaranteed signs across objectives imply robust trade-off. Overlapping uncertainty stays OPEN; no forced weighted score. Intervals come from the host and are not automatically confidence intervals. Different objectives may have different measurement units; each baseline/candidate pair must share its own basis. Correlations may permit tighter bounds, but are not invented. Exact rational arithmetic preserves the admitted numbers.

### Cross-SVG knowledge graph

Treat the learning experience as a graph of concept identities, typed relations, presentation objects and declared dependencies. A set of strong diagrams can still fail to expose an important relation between them. Map concepts across artifacts, flag target concepts without a carrier, locate cross-object relations and first-presentation order for prerequisites, and retain cycles as review flags rather than proof of faulty sequencing. A relation spanning two visuals can motivate a bridge, shared legend, progressive reveal, comparison panel or transfer exercise; do not force those outputs. An appearance is not evidence of comprehension or mastery. `review_representation_bridges` explicitly records the connecting mechanism, source and target objects, evidence and revision. A co-located concept pair is not automatically a represented relation; a cross-object relation can be witnessed by a shared legend, explicit connective explanation or a transfer task. Missing carriers, missing witnesses and stale witnesses remain distinguishable. No bridge is universally mandatory: the relation inventory is caller-selected.

For selective re-review, represent shared objectives, palette roles, reusable visuals and evidence dependencies as nodes. Reverse reachability from changed nodes identifies all potentially affected objects in the declared graph, including indirect dependents and cycles. Unchanged-in-graph is not a proof of real-world independence. Use affected IDs to refresh the population review basis rather than re-running all unchanged artifacts blindly. Graph traversal is O(V+E); collection prerequisite-cycle inspection is bounded by O(V(V+E)) and may be replaced by a linear SCC traversal for large admitted graphs. Contrast refinement uses a heap, with O((S+K) log(S+K)) work and storage O(S+K) for S stop intervals and K splits. The mathematical model does not prescribe beauty or learning effectiveness.

### Independent qualification

The v1.6 package passed 625 tests at commit 68296332696e942883158740dabdd594c2327190 (public portable export 48484630039). The v1.5 package passed 616 tests at commit 45889868ea0efd8fa97c8eb65ca9cb917a62222b (public portable export 48483890349). v1.6 adds a separate extension test suite for continuous contrast estimates, robust comparisons, collection relations, selective invalidation and the native Show Me the Math / Raise the Ceiling package review. Earlier pass counts are historical, not v1.6 verification. All new functions are optional; existing atlas, APIs, protections and output-format authority are retained.


## 17. Whole-tool pedagogical self-review (v1.7)

Source reviewed: v1.6 at 68296332696e942883158740dabdd594c2327190. Audience is both a human learning to operate the tool and an AI host using the native interfaces. Objective: select a relevant method, interpret its result correctly, and use it on a new instructional case without confusing structural evidence with learning outcomes.

The review considered the complete module and specification, not just recently added colour functions. The actual code/test package provides strong bounded numerical methods, explicit limitations, stable identifiers, reusable scope and output-format preservation. The largest remaining pedagogical gaps concern orientation, cognitive burden, discoverability, worked examples, assessment alignment and transfer. The atlas was introduced before a concrete use case; later functions were distributed by release chronology. The new opening provides a problem-oriented learning path, worked example, result semantics and a retrieval/transfer prompt; the native capability map provides equivalent discovery for Python callers. The existing detailed specification and 106-dimensional atlas remain available for deeper work.

The optional instructional-alignment report distinguishes intended performance, explanation, practice, assessment and current learner evidence. It reports absent activity roles, stale evidence, and mixed current results; no role is automatically required. A current met report is not proof of assessment validity or mastery. The same distinction is useful when designing clinical cases, studying terminology or developing a sequence of SVGs. Do not treat a practice task as assessment evidence merely because the learner interacted with it.

The [whole-tool self-review tests](../../Tests/test_pedagogy_self_review.py) exercise native population review against a declared package-wide review inventory, native capability discovery, a worked-example alignment report and actual result boundaries. The inventory contains selected source-referenced observations, not invented learner measurements. The review remains OPEN for unobserved rendered and empirical outcomes. It is not a claim that all 106 dimensions are relevant to every part of this package, or that every relevant dimension has been found. No external tool runtime, application change or new mandatory review gate is introduced.


## 18. Operational review and preservation

An unqualified instruction to run Pedagogy on an artifact means a full task-relative review, not merely a convenient numerical calculation. Targeted requests retain the independent native APIs. Do not make the user enumerate the atlas, identify obvious rendering defects, or request relevant collaborators individually. Start with the actual artifact, its approved baseline, purpose, intended audience, target media and established preferences. Recover them from available sources before asking for missing consequential information.

1. Invoke `review_task(basis=..., kind=..., full=True, ...)` using the current artifact and relevant inputs. It exposes all 106 dimensions through coverage; disposition each using actual evidence or reasoned non-applicability. A scoped calculation remains available using `full=False` or any independent operation. Full review does not mean indiscriminately executing every function.
2. Supply revision-bound evidence via the direct arguments or `evidence_provider(needs, basis)`. The provider obtains available source, rendered modes, geometry, paint, roles, learning context, actual labels and grounded naming candidates; it must return the same basis. It must not invent measurements. Inspect and disposition the returned missing evidence, native findings and unresolved dimensions; obtain available missing evidence and rerun with it. No user interaction is needed to measure existing layout, calculate colour, or retain approved unrelated elements.
3. For SVG, use actual source and an approved baseline where available. Provide stable IDs for elements whose visual or semantic identity is protected. Explicit white is not automatically a defect: separate background-only white intended to be transparent from meaningful white content. Declare roles as `transparent_background` or `white_content`. Preserve strokes, labels, outlines, object size and geometry outside the authorized change. If role identity is uncertain, inspect the source and visual context first; never silently remove meaningful marks.
4. Acquire actual rendered measurements at the relevant narrow/wide sizes, themes and intended print backgrounds using the available browser or renderer. Supply `expected_frames`, per-frame `basis`, exact UTF-8 source SHA-256, common-coordinate `viewport` and `boxes`, intentionally disallowed intersection pairs, and computed `paints` for declared role elements. Use explicit semantic alignment groups (left/centre_x/right/top/centre_y/bottom) and a justified tolerance. Actual Show Me the Math trace assessment checks measured overflow, alignment and unwanted intersections. Source-only structural review is not a render pass.
5. Use the existing strategy adapter and collaboration session for full specialist analysis. Bind genuine needs from `collaboration_needs` and current results: Prose for explanatory clarity and meaning, Name for concept identity and labels, Show Me the Math for quantitative visual relationships, Architect for structure, Repair for evidenced and localized changes, Raise the Ceiling for alternatives, Verify for independent evidence. The native task entry point directly invokes Prose and Name when their admitted inputs are present, and SVG review invokes Show Me the Math on rendered traces. These direct calls are not registered collaboration-session receipts; do not double-count them or bypass the existing full-analysis policy. Where registered assistance is needed, use actual scoped specialist results and integrate them.
6. For an authorized design change, generate a narrowly scoped candidate; render and measure it again on its own revision. Compare to the approved baseline and protect unrelated strengths. Repeat useful corrections until supported findings are resolved or the remaining limits are explicit. Independently inspect the resulting artifact before returning it; never confuse a returned report with completed repair or demonstrated learning. If asked only to review, return findings without mutating the artifact.

### Browser evidence acquisition

A host with actual rendered DOM access can collect CSS-pixel bounds using `getBoundingClientRect()` on the SVG root and identified elements, and computed fill via `getComputedStyle(element).fill`. Inspect CSS cascade, fill opacity, overall opacity, ancestor transforms and clipping separately. Bind measurements to the exact source revision actually rendered; measure each declared mode independently. A browser that cannot access the actual rendered source, or a static XML parser, cannot supply this witness. For SVG text without an explicit reader-text argument, the native task entry point extracts textual element content for scoped Prose assessment. Semantic clarity and naming candidates remain grounded host judgments.

This is additive. Native checks are bounded and do not autonomously control browsers, rewrite an artifact, publish a deployment, or certify empirical learning. Full fresh-conversation activation and real-artifact render qualification remain OPEN until witnessed. Do not force a new global controller.

## Learning journeys and visual distinctions (v1.10)

A learning object can serve recognition (symbol), relational understanding (model), explanation, practice or assessment. These are different instructional jobs, not mandatory layers. Use a familiar situation, a revealing contrast or prediction, a faithful representation, exploration and a return to the initial question where the objective benefits. In a narrative, let evidence reveal a distinction before resolving it; in a lesson sequence, connect mechanism to application and test transfer with a different situation. Do not assume every learner needs a story or interaction.

For a hierarchical learning space, evaluate entry and return separately. On entry, preserve concept identity, parent context and the reason for the change in level; on return, make the newly understood part recognizable in the whole. Inspect first-time and repeat visits, normal and reduced motion, short viewports, and interruption where applicable. A visual transition is not proof of comprehension. A linear narrative, freely connected graph or noninteractive page may require other review methods.

`review_learning_journey(basis=..., parents=..., witnesses=...)` inventories both directed transitions for each declared parent-child edge in an acyclic forest. A witness has source, target, basis, mechanism and evidence strings. Missing or stale directional witnesses leave that edge OPEN. It does not enumerate all possible navigation traces, infer prerequisite relations, verify timing, certify rendering or establish learner outcomes. Compose with Architect for ownership, Show Me The Math for numerical render traces and Verify for actual outcome witnesses.

`review_visual_distinctions(basis=..., encodings=..., distinctions=...)` takes object IDs mapped to channel-name/descriptor dictionaries (None for unknown), and explicitly selected unordered concept pairs. It reports shared, different and unknown channels. A pair with comparable but identical declared channels is DECLARED_COLLISION; a pair with some known differences is DECLARED_DIFFERENCE; insufficient comparison remains OPEN. A collision flags review, not necessarily error: shared visual grammar can be intentional and external labels or context may carry the distinction. Supply comparable normalized descriptors; a string difference is not evidence that the difference is perceptible, meaningful or sufficient. Compare siblings jointly with Multi-Object and check actual visible frames separately.

Both operations are optional in `review_task` via journey and distinctions mappings, including provider-supplied inputs, and discoverable in capability_guide('connect'). They preserve OPEN for missing transition and visual-distinction evidence. Synthetic fixtures cover reverse travel, stale evidence, invalid hierarchy, shared encodings, unknown channels and integration. No independent rendered or empirical qualification is implied.

### Transfer examples (synthetic)

- One event, several lenses: a delayed train can be described as an observed delay, evaluated against a commitment, or considered in relation to a wish. Hold the situation constant, distinguish the roles, and make clear that roles can coexist.
- An engineering activity: predict which material retains warmth, compare controlled conditions, explain energy transfer, choose a design, then test it fairly. Use an apparent contradiction as a question, not a trick or unsupported claim.
- A visual family: two related icons share an outline; one has an invariant centre and another branches. Identify the shared meaning and the discriminating feature, then test whether the learner can recognize a new case without a label.
- A nested explanation: descend from a familiar system into a part; return with that part briefly identifiable in its original context. Compare return recognition and transfer, not merely animation smoothness.

These are anonymized constructed examples, not original user artifacts or measured learner results. Use the relevant [Visual Output Specification](../Visual%20Output%20Specification%20v1.0.md) for delivery. Other tool owners retain their contracts.


## Current JavaScript and scene intake status (2027-01-02)

Native Architect now consumes bounded lexical JavaScript references from Core/source_intake.py. Native Pedagogy review_task accepts kind rendered_scene with externally supplied frame metrics, evaluated through Show Me The Math assess_render_trace. Neither capability captures a browser scene or certifies instructional quality. Multi-Object provider auto-selection and JavaScript mathematical extraction remain pending. See [integration details](../Integration/Source%20Intake%20and%20Render%20Evidence.md).
