# Job 1: Educational Cards and Compositions

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md) · [Pedagogy specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md)

This is an authorised workstream definition, not automatic permission to execute changes. Follow [CLAUDE.md](CLAUDE.md). Do not use GitHub-hosted Actions runner minutes, publish, deploy, delete assets or make unrelated changes without specific authorisation.

**Mission:** Establish and maintain accurate, complete, properly labelled, visually coherent and pedagogically effective educational cards **and compositions** across My Drawing Library v2 and the Study Guide.

**Scope:** The complete applicable canonical inventory and its educational destinations. Historical question cohorts, experiments and repair queues are references, not limits, acceptance criteria or evidence of current defects.

## Relevant links

- **Component-level SVG repair:** [SVG Repair (private ChatGPT plugin)](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) supports inspecting and grouping editable visual components for People, Feedback, Theory & Concepts and combined compositions. Claude may not have access to this plugin; use the equivalent source-editing and rendered-review practices in [Library instructions](docs/AGENTS.md). Preserve linked source slots and each layout's meaning.
- **Library:** [live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/), [library instructions](docs/AGENTS.md) and [card-making guide](.claude/skills/make-cards/Guide.md).
- **People:** [People catalogue](docs/People%20Catalogue%20v1.js), [drawings and individual cards](docs/Drawings/) and [thinker template](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg).
- **Feedback:** [Feedback cards](docs/Feedback/), [authored catalogue](docs/Feedback%20Catalogue%20v1.js), [blank catalogue](docs/Blank%20Feedback%20Catalogue%20v1.js) and [stop-sign template](docs/Feedback%20Templates/Stop%20Sign%20Template%20v1.svg).
- **Theory and question mapping:** [Library catalogue](docs/Library%20Catalogue%20v1.js), [question card map](docs/Question%20Card%20Map%20v1.json), [private original question data](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json) and [question/People mappings](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/bookMappings.json).
- **Design and quality:** [Pedagogy specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md), [card colours](Study%20Guide%20Card%20Colour%20System%20v1.1.md), [Library app](docs/Library%20App%20v1.js) and [Job 2 technical infrastructure](CLAUDE%20Job%202.md).

## 1A. Individual Educational Cards

Each family audit independently includes inventory and coverage, factual and educational quality, standardized template and variants, **all labels and metadata**, visual/rendered checks, Pedagogy assessment, verified repairs and revision-pinned evidence.

| Subjob | Work | Completion evidence |
|---|---|---|
| **1A.1 People** | All canonical People cards: identities, portrait fidelity, history, defining contributions, concepts, names/dates/titles/labels, mappings, template compliance and teaching value. | Scoped inventory; identity/coverage and factual checks; actual rendering; defects repaired or explicitly dispositioned. |
| **1A.2 Feedback** | All canonical Feedback cards: question/answer identity, explanations, instructional artwork, labels, approved template/variants, coverage and pedagogy. | Answer and variation mappings, educational and rendered review, verified fixes and exceptions. |
| **1A.3 Theory & Concepts** | All canonical concept cards: accuracy, distinctions, conceptual coverage, diagrams, titles/axes/annotations, approved template/variants and pedagogy. | Concept/source checks, rendered and educational review, verified fixes and exceptions. |
| **1A.4 Evaluation** | Apply existing Pedagogy tools and independent expert/visual review across the individual card system; identify systemic weaknesses and measure changes where evidence permits. | Reproducible revision-pinned findings, prioritised remedies and re-evaluation. |
| **1A.5 GitHub Alignment** | Reconcile individual-card canonical assets, labels, identities, catalogues, mappings and active references between Personal-Tools and ICC-System. | Exact cross-repository discrepancies, resolutions, tested revisions and remaining technical owners. |

## 1B. Educational Compositions

**Owner-led design sequence:** Start with Combined People for each of the first six questions. Compare the existing options, refine them with the owner and reach one preferred composition per question. Record what the owner likes, dislikes and wants changed before extending the approach to the first 120 and eventually the full 1,100-question bank. Repeat the same owner-led design and documentation process for All Answers. Preserve useful question-specific differences and do not treat candidates or technical completion as owner approval. See [design decision context](CLAUDE%20Job%201%20Extended%20Context.md#owner-led-composition-design-sequence).

**This is the active educational composition scope.** Compositions reuse canonical cards and related visuals to teach meaningful relationships; they are not merely collections of cards. **There is not yet an approved universal example of what good looks like.** Existing compositions are candidates to inspect, critique and improve, not templates automatically approved for replication.

| Subjob | Work | Completion evidence |
|---|---|---|
| **1B.1 All Answers** | Inventory and coverage; develop, compare and refine question- and variation-relevant conceptual compositions using existing Feedback and Theory & Concepts assets; evaluate labels, teaching objectives, layout, rendering and pedagogy. | Documented educational design, accurate source selection and answer associations, reviewed examples, verified repairs and coverage for the assigned scope. |
| **1B.2 Combined People** | Inventory and coverage; develop, compare and refine People-by-question compositions with accurate chronology, influence/contrast/relationships, context, labels and reusable canonical People cards. | Evidence-based relationships, legible reviewed compositions, intact source cards, rendered checks and recorded decisions. |
| **1B.3 Composition Standards** | Establish and validate what good looks like for each composition family, including intentional variants, reusable visual grammars, space, hierarchy, labels, readability, source reuse and pedagogical goals. | Explicit design criteria supported by representative rendered comparisons and owner review; standards refined from evidence rather than assumed from legacy examples. |
| **1B.4 Evaluation** | Apply Pedagogy tools plus factual and visual assessment to compositions and cross-composition patterns: distinctions, cognitive load, chronology, meaningful relationships, learning-object alignment and actual improvement. | Revision-pinned findings, comparisons, prioritised fixes and re-evaluation; do not claim measured learning without learner evidence. |
| **1B.5 GitHub Alignment** | Reconcile composition identities, manifests/source slots, labels, question and variation mappings, referenced canonical assets and intended destinations across both repositories. | Verified revisions and mappings, exact mismatches and resolutions; separate source correctness from live deployment. |

## Shared standards and operating rules

- **Labels:** Independently audit all applicable titles, subtitles, person and concept names, dates, question IDs, answer identities, filenames, catalogue entries, diagram annotations, relationship labels, category tags and displayed wording. Verify semantics and placement, not only spelling.
- **Templates:** Individual People, Feedback and Theory & Concepts cards each follow their own approved standardized template and permitted variants. Compositions need **design standards**, not an arbitrary rigid one-size-fits-all arrangement. Preserve meaningful differences.
- **Educational design:** State what the learner needs to understand before selecting visuals. All Answers need not show every Feedback card or one box per option. Combined People is not a gallery or an arbitrary timeline. Show supported connections, comparisons and distinctions, not invented historical influence.
- **Canonical reuse:** Do not alter individual source cards merely to make a composition fit. Preserve their internal content, geometry, colours and proportions; change surrounding arrangement, whole-card scale, connectors, composition labels and context. Route actual card defects to 1A.
- **Pedagogy:** Follow [Pedagogy Specification](Documentation/Tool%20Specifications/Pedagogy%20Specification.md) and `Tools/pedagogy.py`. Automated checks do not establish factual truth, good browser rendering, owner approval or measured learning.
- **Evidence:** Record scope, canonical IDs/paths, source and destination revisions, learning objective, relevant question/variation, chosen sources, template/standard, labels, rendered evidence, pedagogy result, defects, repair and owner-review status. Distinguish not reviewed, blocked, needs repair, verified and approved.
- **Completion:** Close each bounded, revision-pinned audit/design scope when its checks, repairs and evidence are complete. Future additions or regressions are new work, not an infinite completion condition. Do not block family audits while waiting for system-wide evaluation.
- **Legacy:** Earlier queues, example compositions, named flagship questions, historical completion counts and former composition execution orders are provenance, not current mandates. Preserve useful examples and specifications in the extended context without letting them govern scope.

## Ownership boundaries

**Job 1** owns educational content, individual card quality, composition design, teaching standards, labels, pedagogy and educational alignment evidence. **Job 2** owns technical source slots, reference/synchronisation infrastructure, automatic variation selection/rendering and adaptive Study Guide panel width. **Job 5** owns Library editing tools. **Job 6** owns deployment and live publication. The separate educational composition workstream is retired; its substantive design work is in **Job 1B**. Do not mistake a working reference slot or Git commit for educational approval or a live release.

## Definition of done

For each recorded scope and revision, relevant cards or compositions are inventoried; their labels, sources, accuracy, teaching purpose, template or design standard, actual rendering and pedagogy are evaluated; confirmed defects are repaired or explicitly dispositioned; and cross-repository differences are resolved or precisely assigned. Record design approval separately from technical verification.
