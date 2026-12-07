# Goal Frame Source-Backed Domain Fixtures

Version: 1.0 | Status: six pinned domain frames; native Goal, Multi-Object, Architect, Show Me the Math, Raise the Ceiling and read-only ICC qualification passed on Python 3.12 and 3.13; broader semantic completeness OPEN.

## 1. Purpose

This catalogue freezes six real source-backed GoalFrame cases to test whether the multi-root architecture generalizes beyond the original applicant/employer example.

The cases cover:

1. Employment
2. Product design
3. Software systems
4. Research
5. Education
6. Service processes

Each case contains four GoalFrameObjects, short source excerpts, source locators, typed goal slots, and supplied relation claims. The fixtures are deliberately different in the number and kind of governing roots. They include negative controls where a role, artifact, workflow trigger, project, or shared methodology must not be promoted to an invented goal.

This catalogue is a finite qualification set, not an exhaustive ontology or a universal natural-language benchmark.

## 2. Source pins and provenance

| Source | Pinned identity |
|---|---|
| Research-System | bba6f45666e4c513cdaddb60be0f2e4a6982ec34 |
| Personal-Tools | a75238f6dfa1c988444e72191fa0b7f02ca1b3a4 |
| Employment posting | [Bayview Glen: Middle School Principal / Head of Prep School](https://careers.cais.ca/jobs/834554339-middle-school-principal-head-of-prep-school), accessed 2026-12-07 |

The employment page is a CAIS Careers reproduction of an employer posting. The page states that CAIS does not review postings for accuracy. The fixture uses the posting only as evidence of the employer's stated role mandate. It does not infer the applicant's personal goal, verify the employer's claims independently, or make a hiring recommendation.

Repository excerpts are pinned to the source commits above. The tests retain source paths and line locators in each GoalFrameObject's primitives. The external posting is pinned by URL and access date.

## 3. Domain dispositions

### 3.1 Employment

**Source:** Bayview Glen employer posting, reproduced on CAIS Careers.

Short excerpts frozen by the test:

- "Whole Child, Purposeful Life, Better World"
- "Head of the Prep School"
- "Grades 6 to 8"
- "strategic priorities"

**Root:** the employer-defined Prep School leadership mandate.

**Spine:** daily operations, teaching and learning, and faculty/staff development are decomposed responsibilities under the role's root mandate.

**Open distinction:** the applicant's personal goal for applying remains an optional PARTITION_OPEN slot. An employer-authored vacancy does not establish the applicant's personal objective.

**Four objects:** employer, role, division, strategic direction.

### 3.2 Product design

**Source:** Research-System/artifacts/sharoni-pottery/Sharoni Pottery - Website Plan.md.

Short excerpts frozen by the test:

- "travelling Jewish pottery education workshops"
- "hands-on pottery"
- "primary audience is Hebrew schools"
- "mobile workshop service"

**Root:** deliver the travelling Jewish pottery education workshop service.

**Object disposition:** the website is a presentation artifact for the service. The plan does not establish a separate measurable website outcome, so the fixture does not invent a second website-goal slot.

**Four objects:** business, workshop service, audience, website.

### 3.3 Software systems

**Sources:** Personal-Tools/README.md and Personal-Tools/Documentation/Tool Specifications/Goal Specification.md.

Short excerpts frozen by the test:

- "Develop and maintain"
- "distinct governing job per tool family"
- "governing-goal recovery and formalization tool"
- "ordinary ChatGPT Python"

**Roots:** the Personal Tools system objective and GOAL's own tool-family job are distinct governing questions. The tool remains part of the system, but its distinct tool-family responsibility is not collapsed into the repository-level objective.

**Four objects:** repository, tool-family architecture rule, GOAL tool, execution runtime.

### 3.4 Research

**Sources:**

- Research-System/projects/canonical-authority/research/manuscripts/Canonical Authority Manuscript.md
- Research-System/projects/canonical-authority/research/manuscripts/Truth Apt Manuscript.md
- Research-System/projects/canonical-authority/research/research-support/Canonical Authority and Truth Apt Research Methodologies.md

Short excerpts frozen by the test:

- "what justifies preferring one claim as true over the other"
- "philosophical commitments"
- "received Jewish interpretive record"
- "methodological boundaries"

**Roots:** Canonical Authority and Truth Apt remain separate standalone research goals. They share a methodology and terminology object, not one merged research goal and not a third goal for the methodology.

**Four objects:** CA research question, CA contribution, TA source corpus, shared methodology.

### 3.5 Education

**Source:** Research-System/projects/kita-noar/Program Guide Kita Noar.md.

Short excerpts frozen by the test:

- "fifteen lessons"
- "projects of their own choosing"
- "three interconnected components"
- "community tzedakah fair"

**Root:** the Kita Noar programme-level learning and responsible-action goal.

**Spine:** the community fair is a programme culmination under the programme root.

**Open distinction:** each student's chosen project may have an independently governed goal, but no specific student's project is supplied. The student-project slot therefore remains optional and PARTITION_OPEN.

**Four objects:** programme, student project set, project framework, community fair.

### 3.6 Service process

**Source:** Research-System/.github/workflows/foundation-integrity.yml.

Short excerpts frozen by the test:

- "Foundation integrity"
- "Verify approved foundational structure"
- "all Markdown references"
- "git ls-files"

**Root:** verify the repository's approved foundational structure and Markdown references.

**Object disposition:** workflow triggers, tracked inventory and validation targets are process conditions or objects. They are not promoted to separate goals.

**Four objects:** workflow, structure target, reference target, tracked-file inventory.

## 4. Native qualification method

The tests live in Tests/test_goal_frame_domains.py.

For each domain:

1. GOAL recovers the required root slots independently and preserves optional unknown goals as OPEN.
2. Four declared GoalFrameObjects are mapped field-for-field to native Multi-Object FrozenObjects.
3. One SemanticSource is supplied per object. Its text is the frozen excerpt, and the SemanticSpan covers that exact excerpt.
4. Four signed facts and three rules form an explicit finite host-admitted ledger.
5. EvidenceRuleProvider runs the independent joint route, all six unordered pair routes, pair synthesis, reducibility challenge and reconciliation.
6. The tests verify returned findings against the provider and confirm that the union of joint-route support includes all four objects.
7. A GoalRelationshipReceipt is constructed from the native result and supplied back to GoalFrame. Relationship status then closes relative to the finite fixture basis.

**Critical limit:** the facts and rules are explicit host inputs. EvidenceRuleProvider validates span identity, proof provenance, support and route closure. It does not interpret source prose, establish canonical atom identity, certify rule truth, or prove global source completeness. The provider's complete flag is a caller attestation scoped to each four-object fixture. The tests validate source spans against their frozen excerpts; they do not fetch and re-authenticate remote sources at runtime.

## 5. Independent tool qualification

| Tool | Executed operation | Result and limit |
|---|---|---|
| GOAL | Six frame recoveries | All six required frames close relative to declared candidates; optional applicant/student goals remain OPEN |
| Multi-Object | Six four-object provider runs | Each executes six pair routes, joint route, synthesis, reducibility and reconciliation; finite host-admitted ledger only |
| Architect | Employment and education spine audits | REVIEWED_IN_DECLARATIONS; semantic adequacy remains OPEN |
| Show Me the Math | GoalFrame structural package and hidden-dependency negative control | STRUCTURAL_PASS for declared package; STRUCTURAL_FAIL for undeclared dependency; full mathematical completion remains false |
| Raise the Ceiling | Same finite six-frame comparison | GAIN from 4/6 legacy single-goal frame closures to 6/6 GoalFrame closures; legacy contract and fail-closed plurality protected; global maximality OPEN; unlicensed continuation OPEN |
| ICC | Five explicit read-only adapters | COMPLETE_RELATIVE for five declared obligations; test-only composition, not a universal prerequisite or production adapter registry |

Architect's review covers declared topology and review declarations, not full semantic hierarchy sufficiency. Show Me the Math checks structural declarations, not a complete proof. Raise the Ceiling's GAIN applies only to the declared finite fixture population and objective vector. ICC consumes host-admitted receipts and does not make any adapter self-validating.

## 6. Repository execution receipt

[GitHub Actions run 47885110263](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/47885110263) passed on both Python 3.12 and Python 3.13.

| Test suite | Python 3.12 | Python 3.13 |
|---|---:|---:|
| Goal and GoalFrame, including six-domain and native-tool composition tests | 70 passed | 70 passed |
| Existing Multi-Object regression suite | 22 passed | 22 passed |

The run uses standard GitHub-hosted runners on the public Personal-Tools repository. No private, self-hosted or paid runner minutes were used.

## 7. Remaining open questions

The fixtures do not establish:

- autonomous natural-language candidate generation or split/merge adjudication;
- exhaustive discovery of every goal or authority in a real-world situation;
- source-authority truth or independent verification of every source assertion;
- semantic adequacy of every supplied relation rule;
- full hierarchy sufficiency, contribution, inheritance or actual achievement;
- alignment truth across independently governed goals;
- global maximality of the GoalFrame design;
- universal suitability of EvidenceRuleProvider for every domain.

The host/provider boundary remains explicit. Where the evidence does not determine a goal, partition, relationship or alignment, the corresponding status remains OPEN or CONFLICT rather than being inferred.
