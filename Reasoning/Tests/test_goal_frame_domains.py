"""Source-backed GoalFrame qualification across six independent domains.

The fixtures freeze short excerpts from pinned repository sources or one public
employer-authored job posting. Host-admitted facts/rules are explicit inputs.
EvidenceRuleProvider validates their spans and computes finite relation closure;
it does not interpret prose or certify that the host's semantic rule choices are
true. The tests preserve that boundary.
"""
import copy
import unittest
from dataclasses import replace

from Tools.goal import (
    GoalCandidate,
    GoalFrame,
    GoalFrameCandidate,
    GoalFrameObject,
    GoalObject,
    GoalRelationClaim,
    GoalRelationshipReceipt,
    GoalSlot,
    GoalSpineNode,
    recover_goal,
    recover_goal_frame,
    to_multiobject_frozen_objects,
)
from Tools.multiobject import (
    EvidenceRuleProvider,
    SemanticFact,
    SemanticLiteral,
    SemanticRule,
    SemanticSource,
    SemanticSpan,
    run_multiobject,
)
from Tools.architect import HierarchyReview, audit_hierarchy
from Tools import show_me_the_math as sm
from Tools.raise_the_ceiling import ComparisonBasis, run_raise_the_ceiling
from ICC.icc import (
    Action,
    ActionReview,
    Capability,
    CompletionReview,
    Delta,
    run as run_icc,
)


RESEARCH_SHA = "bba6f45666e4c513cdaddb60be0f2e4a6982ec34"
PERSONAL_TOOLS_SHA = "a75238f6dfa1c988444e72191fa0b7f02ca1b3a4"
CAIS_POSTING = (
    "https://careers.cais.ca/jobs/834554339-middle-school-principal-head-of-prep-school"
)


def _candidate(candidate_id, x, t, i, sigma, evidence):
    return GoalCandidate(
        candidate_id,
        GoalObject(x, t, i, sigma),
        (),
        tuple(evidence),
        True,
        True,
        True,
    )


def _slot(
    slot_id,
    question,
    authority,
    *,
    required=True,
    focal=False,
    partition="INDEPENDENT_SLOT",
    separation=(),
    alternatives=(),
):
    return GoalSlot(
        slot_id,
        question,
        authority,
        required,
        focal,
        partition,
        tuple(separation),
        tuple(alternatives),
        None,
    )


def _object(object_id, semantic_type, scope, target, source_ref, role):
    return GoalFrameObject(
        object_id,
        semantic_type,
        scope,
        target,
        primitives=(source_ref,),
        dependencies=(),
        role=role,
        outputs=(),
        open_coordinates=(),
    )


def _frame(frame_id, slots, candidates, objects, relations, spines=()):
    return GoalFrame(
        slots=tuple(slots),
        candidates=tuple(candidates),
        spine_nodes=tuple(spines),
        objects=tuple(objects),
        relation_claims=tuple(relations),
        relationship_required=True,
        frame_id=frame_id,
        version="1.0",
    )


def employment_case():
    refs = {
        "school": f"source:web:{CAIS_POSTING}#L8;accessed=2026-12-07",
        "role": f"source:web:{CAIS_POSTING}#L10;accessed=2026-12-07",
        "division": f"source:web:{CAIS_POSTING}#L10-L12;accessed=2026-12-07",
        "strategy": f"source:web:{CAIS_POSTING}#L14;accessed=2026-12-07",
    }
    objects = (
        _object("school", "employer", "school-wide mission", "Bayview Glen", refs["school"], "employer"),
        _object("role", "leadership-role", "Prep School Grades 6 to 8", "Head of the Prep School", refs["role"], "role"),
        _object("division", "school-division", "middle-school division", "Grades 6 to 8", refs["division"], "division"),
        _object("strategy", "strategic-direction", "school-wide priorities", "Bayview Glen strategic plan", refs["strategy"], "strategy"),
    )
    root = _candidate(
        "employment-root",
        "Bayview Glen Prep School division",
        "Lead the Prep School (Grades 6 to 8)",
        "Translate the school's strategic direction into divisional leadership",
        "Effective operations, teaching and learning, student life, and staff development",
        (refs["school"], refs["role"], refs["division"], refs["strategy"]),
    )
    spines = (
        GoalSpineNode(
            "employer_role",
            "employer_role",
            _candidate(
                "employment-operations",
                "Prep School division",
                "Manage daily operations",
                "Oversee staff, resources, records, timetables and the Study Hall Programme",
                "The division operates safely, effectively and accountably",
                (f"source:web:{CAIS_POSTING}#L12;accessed=2026-12-07",),
            ),
            (f"source:web:{CAIS_POSTING}#L12;accessed=2026-12-07",),
        ),
        GoalSpineNode(
            "employer_role",
            "employer_role",
            _candidate(
                "employment-instruction",
                "Prep School students and faculty",
                "Advance teaching and learning",
                "Develop and refine curriculum, teaching and assessment",
                "The programme is engaging, developmentally appropriate and evidence-informed",
                (f"source:web:{CAIS_POSTING}#L22-L23;accessed=2026-12-07",),
            ),
            (f"source:web:{CAIS_POSTING}#L22-L23;accessed=2026-12-07",),
        ),
        GoalSpineNode(
            "employer_role",
            "employer_role",
            _candidate(
                "employment-team",
                "Prep School faculty and staff",
                "Build and develop a high-performing team",
                "Recruit, coach, mentor and provide constructive feedback",
                "Trust, shared accountability, professional learning and continuous improvement",
                (f"source:web:{CAIS_POSTING}#L14-L15;L25-L26;accessed=2026-12-07",),
            ),
            (f"source:web:{CAIS_POSTING}#L14-L15;L25-L26;accessed=2026-12-07",),
        ),
    )
    frame = _frame(
        "employment-bayview-glen",
        (
            _slot(
                "employer_role",
                "What outcome does the employer assign to the Prep School leadership role?",
                f"CAIS Careers employer posting: {CAIS_POSTING}",
                separation=("The employer defines a divisional role mandate, not the applicant's personal career outcome.",),
            ),
            _slot(
                "applicant_goal",
                "What does the applicant personally want to accomplish by applying?",
                "Applicant-authored statement required; the employer posting is not applicant authority.",
                required=False,
                partition="PARTITION_OPEN",
                alternatives=("No applicant-authored goal is present in this employer-authored posting.",),
            ),
        ),
        (GoalFrameCandidate("employer_role", root),),
        objects,
        (
            GoalRelationClaim("role-leads-division", "LEADS", ("role", "division"), (refs["role"], refs["division"]), True),
            GoalRelationClaim("role-advances-strategy", "ADVANCES", ("role", "strategy"), (refs["division"], refs["strategy"]), True),
        ),
        spines,
    )
    quotes = {
        "school": "Whole Child, Purposeful Life, Better World",
        "role": "Head of the Prep School",
        "division": "Grades 6 to 8",
        "strategy": "strategic priorities",
    }
    return frame, quotes


def product_design_case():
    base = (
        "source:github://thytabakman-jpg/Research-System@"
        + RESEARCH_SHA
        + "/artifacts/sharoni-pottery/Sharoni Pottery - Website Plan.md"
    )
    refs = {
        "business": base + "#L11",
        "workshops": base + "#L13",
        "audience": base + "#L11",
        "website": base + "#L13",
    }
    objects = (
        _object("business", "business", "mobile educational service", "Sharoni's Pottery", refs["business"], "service-owner"),
        _object("workshops", "service", "travelling pottery education", "Jewish pottery workshops", refs["workshops"], "service"),
        _object("audience", "audience", "educational and community organizations", "Hebrew schools", refs["audience"], "beneficiary"),
        _object("website", "communication-artifact", "service presentation", "Website for the mobile workshops", refs["website"], "means"),
    )
    root = _candidate(
        "product-workshop-root",
        "Sharoni's Pottery",
        "Deliver travelling Jewish pottery education workshops",
        "Combine hands-on pottery with Jewish history, holiday traditions and experiential learning",
        "Provide a mobile educational workshop service to Hebrew schools and Jewish educational/community organizations",
        (refs["business"], refs["workshops"], refs["audience"], refs["website"]),
    )
    frame = _frame(
        "product-design-sharoni-pottery",
        (
            _slot(
                "workshop_service",
                "What is the governing outcome of Sharoni's Pottery's workshop service?",
                "Sharoni Pottery Website Plan, §2",
                focal=True,
                separation=("The plan identifies the workshop service and audience; the website is described as its presentation artifact.",),
            ),
        ),
        (GoalFrameCandidate("workshop_service", root),),
        objects,
        (
            GoalRelationClaim("website-presents-service", "PRESENTS", ("website", "workshops"), (refs["website"],), True),
            GoalRelationClaim("service-targets-audience", "TARGETS", ("workshops", "audience"), (refs["workshops"], refs["audience"]), True),
        ),
    )
    quotes = {
        "business": "travelling Jewish pottery education workshops",
        "workshops": "hands-on pottery",
        "audience": "primary audience is Hebrew schools",
        "website": "mobile workshop service",
    }
    return frame, quotes


def software_system_case():
    readme = f"source:github://thytabakman-jpg/Personal-Tools@{PERSONAL_TOOLS_SHA}/README.md"
    goal_spec = (
        f"source:github://thytabakman-jpg/Personal-Tools@{PERSONAL_TOOLS_SHA}/"
        "Documentation/Tool Specifications/Goal Specification.md"
    )
    refs = {
        "repository": readme + "#L5",
        "tool_family": readme + "#L10",
        "goal_tool": goal_spec + "#L26",
        "runtime": readme + "#L5",
    }
    objects = (
        _object("repository", "software-system", "repository-wide", "Personal Tools", refs["repository"], "system"),
        _object("tool_family", "architecture-rule", "per-tool semantic ownership", "One distinct governing job per tool family", refs["tool_family"], "architecture"),
        _object("goal_tool", "reasoning-tool", "governing-goal recovery", "GOAL", refs["goal_tool"], "tool"),
        _object("runtime", "execution-environment", "bounded Python runtime", "Ordinary ChatGPT Python", refs["runtime"], "runtime"),
    )
    system = _candidate(
        "personal-tools-root",
        "Personal Tools system",
        "Develop and maintain mathematically rigorous, independently usable reasoning and analysis tools",
        "Execute admitted tasks in ordinary ChatGPT Python and select tools according to the task",
        "Preserve each tool's governing job, evidence qualifications and protected behaviour; evidence success independently",
        (refs["repository"], refs["tool_family"], refs["runtime"]),
    )
    goal = _candidate(
        "goal-tool-root",
        "GOAL tool",
        "Recover the actual governing target",
        "Produce a typed, evidence-grounded contract for the declared task and authority basis",
        "Return justified recovery or a faithful OPEN/CONFLICT result when recovery is indeterminate",
        (refs["goal_tool"], refs["tool_family"]),
    )
    frame = _frame(
        "software-personal-tools",
        (
            _slot(
                "personal_tools_system",
                "What is the governing objective of the Personal Tools system?",
                "Personal-Tools README, Goal and Architecture sections",
                separation=("The repository-level objective governs the collection and quality of tools.",),
            ),
            _slot(
                "goal_tool",
                "What is GOAL's own governing job?",
                "Goal Specification, §§1.1-1.5",
                focal=True,
                separation=("The README assigns one distinct governing job per tool family; Goal has its own identity and result contract.",),
            ),
        ),
        (
            GoalFrameCandidate("personal_tools_system", system),
            GoalFrameCandidate("goal_tool", goal),
        ),
        objects,
        (
            GoalRelationClaim("goal-tool-part-of-system", "PART_OF", ("goal_tool", "repository"), (refs["repository"], refs["goal_tool"]), True),
            GoalRelationClaim("goal-tool-executes-in-runtime", "EXECUTES_IN", ("goal_tool", "runtime"), (refs["goal_tool"], refs["runtime"]), True),
        ),
    )
    quotes = {
        "repository": "Develop and maintain",
        "tool_family": "distinct governing job per tool family",
        "goal_tool": "governing-goal recovery and formalization tool",
        "runtime": "ordinary ChatGPT Python",
    }
    return frame, quotes


def research_case():
    ca = (
        f"source:github://thytabakman-jpg/Research-System@{RESEARCH_SHA}/"
        "projects/canonical-authority/research/manuscripts/Canonical Authority Manuscript.md"
    )
    ta = (
        f"source:github://thytabakman-jpg/Research-System@{RESEARCH_SHA}/"
        "projects/canonical-authority/research/manuscripts/Truth Apt Manuscript.md"
    )
    shared = (
        f"source:github://thytabakman-jpg/Research-System@{RESEARCH_SHA}/"
        "projects/canonical-authority/research/research-support/"
        "Canonical Authority and Truth Apt Research Methodologies.md"
    )
    refs = {
        "ca_question": ca + "#L89",
        "ca_contribution": ca + "#L91",
        "ta_cases": ta + "#L80",
        "shared_methodology": shared + "#L5",
    }
    objects = (
        _object("ca_question", "research-question", "justified preference", "Canonical Authority", refs["ca_question"], "research-object"),
        _object("ca_contribution", "research-contribution", "philosophical implications", "Canonical Authority", refs["ca_contribution"], "research-output"),
        _object("ta_cases", "research-corpus", "received source record", "Truth Apt", refs["ta_cases"], "research-object"),
        _object("shared_methodology", "shared-methodology", "common terminology and boundaries", "CA and TA research interface", refs["shared_methodology"], "shared-support"),
    )
    ca_goal = _candidate(
        "canonical-authority-root",
        "Canonical Authority manuscript",
        "Evaluate whether traditional responses justify preferring one claim as true and what philosophical commitments follow",
        "Compare source-grounded responses across their adjudicative and philosophical dimensions",
        "Keep justification, conditional commitments and independent truth determination distinct",
        (refs["ca_question"], refs["ca_contribution"], refs["shared_methodology"]),
    )
    ta_goal = _candidate(
        "truth-apt-root",
        "Truth Apt manuscript",
        "Verify received-source exact contradictions and their recurrence across historical periods and claim groups",
        "Identify, classify and analyze source-attributed claims with textual and logical evidence",
        "Separate received attribution, original-historical authentication and determination of truth",
        (refs["ta_cases"], refs["shared_methodology"]),
    )
    frame = _frame(
        "research-canonical-authority-truth-apt",
        (
            _slot(
                "canonical_authority",
                "What philosophical question and contribution govern Canonical Authority?",
                "Canonical Authority Manuscript, §1",
                separation=("The shared methodology assigns CA the evaluation of justified preference and philosophical commitments.",),
            ),
            _slot(
                "truth_apt",
                "What research object and findings govern Truth Apt?",
                "Truth Apt Manuscript and shared methodology",
                separation=("Truth Apt owns case identities, received attribution, classification and case/type existence verdicts; the manuscripts are standalone works.",),
            ),
        ),
        (
            GoalFrameCandidate("canonical_authority", ca_goal),
            GoalFrameCandidate("truth_apt", ta_goal),
        ),
        objects,
        (
            GoalRelationClaim("manuscripts-share-methodology", "SHARES_METHODOLOGY", ("ca_question", "ta_cases", "shared_methodology"), (refs["shared_methodology"],), False),
            GoalRelationClaim("ca-has-distinct-contribution", "HAS_CONTRIBUTION", ("ca_question", "ca_contribution"), (refs["ca_question"], refs["ca_contribution"]), True),
        ),
    )
    quotes = {
        "ca_question": "what justifies preferring one claim as true over the other",
        "ca_contribution": "philosophical commitments",
        "ta_cases": "received Jewish interpretive record",
        "shared_methodology": "methodological boundaries",
    }
    return frame, quotes


def education_case():
    guide = (
        f"source:github://thytabakman-jpg/Research-System@{RESEARCH_SHA}/"
        "projects/kita-noar/Program Guide Kita Noar.md"
    )
    refs = {
        "programme": guide + "#L61",
        "student_projects": guide + "#L63",
        "components": guide + "#L64",
        "fair": guide + "#L72",
    }
    objects = (
        _object("programme", "educational-programme", "Grades 8 to 11, 2026-2027", "Kita Noar", refs["programme"], "programme"),
        _object("student_projects", "student-project-set", "student-selected causes and projects", "Individual tzedakah projects", refs["student_projects"], "learner-work"),
        _object("components", "project-framework", "education, fundraising and action", "Three interconnected project components", refs["components"], "framework"),
        _object("fair", "culminating-event", "community presentation and reflection", "Community tzedakah fair", refs["fair"], "milestone"),
    )
    programme_goal = _candidate(
        "kita-noar-root",
        "Kita Noar programme",
        "Develop students' critical inquiry, informed judgment and responsibility through Jewish learning and feasible tzedakah projects",
        "Integrate a fifteen-lesson learning journey with student project development, education, fundraising, action and reflection",
        "Students demonstrate understanding, reasoning, decisions, actions, collaboration and reflection",
        (refs["programme"], refs["student_projects"], refs["components"], refs["fair"]),
    )
    fair_node = GoalSpineNode(
        "programme_goal",
        "programme_goal",
        _candidate(
            "kita-noar-community-fair",
            "Kita Noar student project work",
            "Culminate student project work in a community tzedakah fair",
            "Students present their projects, learning, experiences and outcomes",
            "Individual contributions and the connections built across projects are shared",
            (refs["fair"],),
        ),
        (refs["fair"],),
    )
    frame = _frame(
        "education-kita-noar",
        (
            _slot(
                "programme_goal",
                "What programme-level learning and action outcome governs Kita Noar?",
                "Kita Noar Programme Guide, §§1.1 and 1.4",
                focal=True,
                separation=("The programme goal governs the shared fifteen-lesson educational framework.",),
            ),
            _slot(
                "student_project_goal",
                "What goal governs a particular student's chosen project?",
                "Student-authored project foundation document required; no individual student project is supplied.",
                required=False,
                partition="PARTITION_OPEN",
                alternatives=("Each student chooses an individual project, but no specific student's goal is present in the programme guide.",),
            ),
        ),
        (GoalFrameCandidate("programme_goal", programme_goal),),
        objects,
        (
            GoalRelationClaim("projects-use-three-components", "COMPRISES", ("student_projects", "components"), (refs["student_projects"], refs["components"]), True),
            GoalRelationClaim("projects-culminate-in-fair", "CULMINATE_IN", ("student_projects", "fair"), (refs["student_projects"], refs["fair"]), True),
        ),
        (fair_node,),
    )
    quotes = {
        "programme": "fifteen lessons",
        "student_projects": "projects of their own choosing",
        "components": "three interconnected components",
        "fair": "community tzedakah fair",
    }
    return frame, quotes


def service_process_case():
    workflow = (
        f"source:github://thytabakman-jpg/Research-System@{RESEARCH_SHA}/"
        ".github/workflows/foundation-integrity.yml"
    )
    refs = {
        "workflow": workflow + "#L1",
        "structure": workflow + "#L17",
        "references": workflow + "#L17",
        "tracked_inventory": workflow + "#L74",
    }
    objects = (
        _object("workflow", "automation-workflow", "main push or manual dispatch", "Foundation integrity", refs["workflow"], "process"),
        _object("structure", "validation-target", "approved foundational directories and files", "Repository structure", refs["structure"], "control"),
        _object("references", "validation-target", "Markdown link destinations", "Markdown references", refs["references"], "control"),
        _object("tracked_inventory", "inventory-source", "Git-tracked file set", "git ls-files", refs["tracked_inventory"], "input"),
    )
    root = _candidate(
        "foundation-integrity-root",
        "Research-System repository",
        "Verify approved foundational structure and all Markdown references",
        "Run the Foundation integrity workflow on pushes to main or manual dispatch",
        "The tracked file set, admitted structure and Markdown destinations are checked",
        (refs["workflow"], refs["structure"], refs["references"], refs["tracked_inventory"]),
    )
    frame = _frame(
        "service-process-foundation-integrity",
        (
            _slot(
                "foundation_integrity",
                "What outcome governs the Foundation integrity process?",
                "Research-System .github/workflows/foundation-integrity.yml",
                focal=True,
                separation=("The workflow defines one integrity outcome; push and manual-dispatch triggers are invocation conditions, not separate goals.",),
            ),
        ),
        (GoalFrameCandidate("foundation_integrity", root),),
        objects,
        (
            GoalRelationClaim("workflow-checks-structure", "CHECKS", ("workflow", "structure"), (refs["workflow"], refs["structure"]), True),
            GoalRelationClaim("workflow-checks-references", "CHECKS", ("workflow", "references"), (refs["workflow"], refs["references"]), True),
            GoalRelationClaim("workflow-uses-tracked-inventory", "USES", ("workflow", "tracked_inventory"), (refs["workflow"], refs["tracked_inventory"]), True),
        ),
    )
    quotes = {
        "workflow": "Foundation integrity",
        "structure": "Verify approved foundational structure",
        "references": "all Markdown references",
        "tracked_inventory": "git ls-files",
    }
    return frame, quotes


def source_backed_domain_cases():
    return {
        "employment": employment_case(),
        "product_design": product_design_case(),
        "software_system": software_system_case(),
        "research": research_case(),
        "education": education_case(),
        "service_process": service_process_case(),
    }


def _native_multiobject(frame, quotes):
    frozen = to_multiobject_frozen_objects(frame)
    object_ids = tuple(obj.object_id for obj in frozen)
    if len(object_ids) != 4 or set(object_ids) != set(quotes):
        raise AssertionError("Each source-backed domain fixture requires four matching objects and excerpts.")

    sources = tuple(SemanticSource(object_id, quotes[object_id]) for object_id in object_ids)

    def span(object_id):
        quote = quotes[object_id]
        return SemanticSpan(object_id, 0, len(quote), quote)

    prefix = frame.frame_id
    a = SemanticLiteral(prefix + ":PRIMARY_PURPOSE")
    b = SemanticLiteral(prefix + ":OPERATIVE_OBJECT")
    c = SemanticLiteral(prefix + ":SCOPE")
    ab = SemanticLiteral(prefix + ":PURPOSE_OBJECT_LINK")
    abc = SemanticLiteral(prefix + ":INTEGRATED_SCOPE")
    joint = SemanticLiteral(prefix + ":JOINT_DOMAIN_CLAIM")
    facts = (
        SemanticFact(prefix + ":F0", a, (span(object_ids[0]),)),
        SemanticFact(prefix + ":F1", b, (span(object_ids[1]),)),
        SemanticFact(prefix + ":F2", c, (span(object_ids[2]),)),
        SemanticFact(prefix + ":F3", c, (span(object_ids[3]),)),
    )
    rules = (
        SemanticRule(prefix + ":R0", (a, b), ab, (span(object_ids[0]), span(object_ids[1]))),
        SemanticRule(prefix + ":R1", (ab, c), abc, (span(object_ids[2]),)),
        SemanticRule(prefix + ":R2", (a, b, c), joint, (span(object_ids[0]), span(object_ids[1]), span(object_ids[2]))),
    )
    provider = EvidenceRuleProvider(frozen, sources, facts, rules, complete=True)
    result = run_multiobject(frozen, provider)
    return result, provider


def _relationship_receipt(frame, native):
    refs = tuple(
        f"{obj.object_id}:{primitive}"
        for obj in frame.objects
        for primitive in obj.primitives
    )
    finding_ids = tuple(f.finding_id for f in native.state.joint_route.findings)
    return GoalRelationshipReceipt(
        receipt_id=frame.frame_id + ":multiobject-receipt",
        provider_id="EvidenceRuleProvider/source-backed-domain-fixture-v1",
        status="CLOSED_RELATIVE",
        evidence=tuple(native.evidence) + refs,
        coverage_basis=(
            "The finite four-object packet is declared complete for this fixture only.",
            "All six unordered pair routes and the independent joint route executed.",
            "Pair synthesis, reducibility challenge, triggered views and reconciliation executed.",
            "Every fact and rule span matched its frozen source excerpt.",
            "The host-admitted fact and rule ledger remains a semantic input, not an engine-generated interpretation.",
        ),
        complete=True,
        finding_ids=finding_ids,
    )


def _architect_reviews(frame):
    results = []
    for slot in frame.slots:
        nodes = tuple(node for node in frame.spine_nodes if node.slot_id == slot.slot_id)
        if not nodes:
            continue
        roots = tuple(row.candidate for row in frame.candidates if row.slot_id == slot.slot_id)
        if len(roots) != 1:
            raise AssertionError("Architect fixture requires one recovered root per declared spine.")
        root = roots[0]
        basis = frame.frame_id + ":" + slot.slot_id + ":declared-hierarchy-v1"
        parents = {root.candidate_id: None}
        for node in nodes:
            parent = root.candidate_id if node.parent_id == slot.slot_id else node.parent_id
            parents[node.node_id] = parent
        reviews = {
            root.candidate_id: HierarchyReview(
                basis,
                root.goal.T,
                "RETAIN",
                ";".join(root.evidence),
                None,
            )
        }
        for node in nodes:
            reviews[node.node_id] = HierarchyReview(
                basis,
                node.candidate.goal.T,
                "RETAIN",
                ";".join(node.parent_evidence),
                True,
            )
        results.append(
            audit_hierarchy(
                basis=basis,
                parents=parents,
                reviews=reviews,
                inventory_complete=True,
            )
        )
    return tuple(results)


def _goal_math_package():
    leaves = (
        "AUTHORITY_REFERENCE",
        "SEPARATION_BASIS",
        "CANDIDATE_ADMISSION",
        "PLURALITY_OPEN",
        "PARENT_EDGE_EVIDENCE",
        "ACYCLICITY",
        "PAIR_COVERAGE",
        "JOINT_ROUTE",
        "RECONCILIATION",
        "COMMON_OUTCOME_DOMAIN",
        "INDEPENDENT_ALIGNMENT_EVIDENCE",
    )
    definitions = {
        "GOAL_FRAME_RECOVERY": {
            "dependencies": (
                "SLOT_PARTITION",
                "ROOT_RECOVERY",
                "SPINE_TOPOLOGY",
                "RELATIONSHIP_ANALYSIS",
                "ALIGNMENT_GATE",
            )
        },
        "SLOT_PARTITION": {"dependencies": ("AUTHORITY_REFERENCE", "SEPARATION_BASIS")},
        "ROOT_RECOVERY": {"dependencies": ("CANDIDATE_ADMISSION", "PLURALITY_OPEN")},
        "SPINE_TOPOLOGY": {"dependencies": ("PARENT_EDGE_EVIDENCE", "ACYCLICITY")},
        "RELATIONSHIP_ANALYSIS": {"dependencies": ("PAIR_COVERAGE", "JOINT_ROUTE", "RECONCILIATION")},
        "ALIGNMENT_GATE": {"dependencies": ("COMMON_OUTCOME_DOMAIN", "INDEPENDENT_ALIGNMENT_EVIDENCE")},
    }
    definitions.update({leaf: {"dependencies": ()} for leaf in leaves})
    return {
        "object_id": "GOAL_FRAME:SOURCE_BACKED_DOMAIN_QUALIFICATION",
        "kind": sm.REQUEST_CONTRACT,
        "signature": "GoalFrame recovery and bounded qualification contract",
        "definitions": definitions,
        "load_bearing_symbols": ("GOAL_FRAME_RECOVERY",),
        "runtime_primitives": {},
        "obligations": {
            "recognition": {"status": sm.SATISFIED, "witness": "Explicit GoalFrame and source-backed domain packet admission."},
            "evaluation": {"status": sm.SATISFIED, "witness": "Native GoalFrame, Architect and Multi-Object bounded evaluators are invoked."},
            "projection": {"status": sm.SATISFIED, "witness": "Separate root, hierarchy, relationship and alignment statuses are retained."},
        },
        "protected_behavior": (
            "legacy_single_goal_api_preserved",
            "plurality_and_unknown_partition_remain_open",
            "spine_parent_edges_require_evidence",
            "website_and_workflow_artifacts_are_not_promoted_to_goals",
            "relationship_and_alignment_statuses_remain_independent",
        ),
        "equivalence_tests": (
            "legacy_single_goal_regression",
            "six_source_backed_domain_fixtures",
            "unknown_applicant_and_student_goals_remain_open",
            "research_goals_remain_separate",
            "native_multiobject_pair_joint_and_reconciliation_routes",
            "structural_math_never_claims_full_completion",
        ),
        "realizer": {
            "kind": "PYTHON_STDLIB_MODULE",
            "entrypoint": "Tools.goal.recover_goal_frame",
            "embedded": True,
            "min_python": (3, 12),
        },
        "environment_contract": {
            "required_provider": "CPYTHON_STDLIB_3_12",
            "repository_required": True,
            "conversation_history_required": False,
        },
    }


def _raise_ceiling_result(cases):
    baseline_closed = 0
    candidate_closed = 0
    for frame, _quotes in cases.values():
        required_ids = {slot.slot_id for slot in frame.slots if slot.required}
        legacy_rows = tuple(row.candidate for row in frame.candidates if row.slot_id in required_ids)
        if recover_goal(legacy_rows).status == "CLOSED_RELATIVE":
            baseline_closed += 1
        if recover_goal_frame(frame).goal_recovery_status == "CLOSED_RELATIVE":
            candidate_closed += 1

    legacy_api = recover_goal(
        (_candidate("rtc-legacy-single", "fixture", "one target", "one means", "one condition", ("legacy source",)),)
    ).status == "CLOSED_RELATIVE"
    conflict = recover_goal(
        (
            _candidate("rtc-conflict-a", "same bearer", "target A", "means", "condition", ("source A",)),
            _candidate("rtc-conflict-b", "same bearer", "target B", "means", "condition", ("source B",)),
        )
    ).status == "OPEN"
    protections_pass = legacy_api and conflict

    basis = ComparisonBasis(
        "Goal Specification 2.17",
        "six pinned source-backed domain fixtures",
        "recover one declared composite GoalFrame",
        "employment, product design, software, research, education and service process",
        "GoalFrame source-backed qualification v1",
        "legacy single-goal API and fail-closed plurality behaviour",
    )
    result = run_raise_the_ceiling(
        frame=basis,
        baseline=(baseline_closed, 1),
        protections=("legacy_single_goal_api", "plurality_fails_closed"),
        candidates=(
            {
                "id": "goalframe-source-backed-domains-v1",
                "frame": basis,
                "objectives": (candidate_closed, 1),
                "protection": {
                    "legacy_single_goal_api": legacy_api,
                    "plurality_fails_closed": conflict,
                },
            },
        ),
        continuation_admission={"goalframe-source-backed-domains-v1": True},
    )
    unlicensed = run_raise_the_ceiling(
        frame=basis,
        baseline=(baseline_closed, 1),
        protections=("legacy_single_goal_api", "plurality_fails_closed"),
        candidates=(
            {
                "id": "goalframe-source-backed-domains-v1",
                "frame": basis,
                "objectives": (candidate_closed, 1),
                "protection": {
                    "legacy_single_goal_api": legacy_api,
                    "plurality_fails_closed": conflict,
                },
            },
        ),
    )
    return {
        "baseline_closed": baseline_closed,
        "candidate_closed": candidate_closed,
        "protections_pass": protections_pass,
        "result": result,
        "unlicensed": unlicensed,
    }


class GoalFrameSourceBackedDomainTests(unittest.TestCase):
    def setUp(self):
        self.cases = source_backed_domain_cases()

    def test_six_source_backed_domains_recover_and_execute_native_multiobject(self):
        expected = {
            "employment": (1, 0),
            "product_design": (1, 1),
            "software_system": (2, 1),
            "research": (2, 0),
            "education": (1, 1),
            "service_process": (1, 1),
        }
        for name, (frame, quotes) in self.cases.items():
            with self.subTest(domain=name):
                initial = recover_goal_frame(frame)
                self.assertEqual(initial.goal_recovery_status, "CLOSED_RELATIVE")
                self.assertEqual(len(initial.active_goals), expected[name][0])
                self.assertEqual(len(initial.focal_goals), expected[name][1])
                self.assertEqual(initial.relationship_status, "OPEN")
                self.assertEqual(len(frame.objects), 4)
                self.assertEqual(len(to_multiobject_frozen_objects(frame)), 4)

                native, provider = _native_multiobject(frame, quotes)
                self.assertEqual(native.status, "CLOSED_RELATIVE", native.blocker)
                self.assertEqual(len(native.state.pair_routes), 6)
                self.assertIsNotNone(native.state.joint_route)
                self.assertIsNotNone(native.state.pair_synthesis)
                self.assertTrue(any(x.status == "HIGHER_ORDER_RESIDUAL" for x in native.state.residuals))
                self.assertTrue(
                    all(provider.verify_finding(f)
                        for route in (native.state.joint_route, *native.state.pair_routes, native.state.pair_synthesis)
                        for f in route.findings)
                )
                joint_support = {
                    object_id
                    for finding in native.state.joint_route.findings
                    for object_id in finding.support
                }
                self.assertEqual(joint_support, {obj.object_id for obj in frame.objects})

                receipt = _relationship_receipt(frame, native)
                final = recover_goal_frame(replace(frame, relationship_receipt=receipt))
                self.assertEqual(final.goal_recovery_status, "CLOSED_RELATIVE")
                self.assertEqual(final.relationship_status, "CLOSED_RELATIVE")
                self.assertEqual(final.relation_claims, frame.relation_claims)

    def test_employment_posting_does_not_supply_the_applicants_goal(self):
        frame, _quotes = self.cases["employment"]
        result = recover_goal_frame(frame)
        applicant = next(row for row in result.slots if row.slot_id == "applicant_goal")
        self.assertEqual(applicant.status, "OPEN")
        self.assertEqual(applicant.blocker, "GOAL_SLOT_PARTITION_OPEN")
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(len(result.active_goals), 1)
        self.assertEqual(result.focal_goals, ())

    def test_product_website_remains_a_presentation_artifact(self):
        frame, _quotes = self.cases["product_design"]
        result = recover_goal_frame(frame)
        self.assertEqual(tuple(slot.slot_id for slot in frame.slots), ("workshop_service",))
        self.assertIn("website", {obj.object_id for obj in result.relation_objects})
        self.assertEqual(len(result.active_goals), 1)
        self.assertEqual(result.active_goal, result.active_goals[0])

    def test_software_and_research_keep_distinct_goals_and_shared_context(self):
        software, _ = self.cases["software_system"]
        software_result = recover_goal_frame(software)
        self.assertEqual(len(software_result.active_goals), 2)
        self.assertEqual(software_result.active_goal, software_result.focal_goals[0])
        self.assertEqual(
            next(slot.slot_id for slot in software_result.slots if slot.focal),
            "goal_tool",
        )

        research, _ = self.cases["research"]
        research_result = recover_goal_frame(research)
        self.assertEqual(len(research_result.active_goals), 2)
        self.assertEqual(research_result.focal_goals, ())
        self.assertIsNone(research_result.active_goal)
        self.assertIn("shared_methodology", {obj.object_id for obj in research_result.relation_objects})
        self.assertEqual({slot.slot_id for slot in research.slots}, {"canonical_authority", "truth_apt"})

    def test_education_keeps_individual_project_goal_open_and_fair_in_spine(self):
        frame, _quotes = self.cases["education"]
        result = recover_goal_frame(frame)
        student = next(row for row in result.slots if row.slot_id == "student_project_goal")
        self.assertEqual(student.status, "OPEN")
        self.assertEqual(student.partition_status, "PARTITION_OPEN")
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(result.hierarchy_status, "TOPOLOGY_CLOSED_RELATIVE")
        self.assertEqual(tuple(node.node_id for node in result.spine_nodes), ("kita-noar-community-fair",))

    def test_architect_reviews_declared_spines_but_keeps_semantic_adequacy_open(self):
        for name in ("employment", "education"):
            frame, _quotes = self.cases[name]
            with self.subTest(domain=name):
                reviews = _architect_reviews(frame)
                self.assertTrue(reviews)
                self.assertTrue(all(item["status"] == "REVIEWED_IN_DECLARATIONS" for item in reviews))
                self.assertTrue(all(item["semantic_adequacy"] == "OPEN" for item in reviews))
                self.assertTrue(all(item["coverage"]["review_complete_on_declared_basis"] for item in reviews))

    def test_show_me_the_math_checks_structure_without_claiming_full_proof(self):
        package = _goal_math_package()
        environment = {"self_file_present": True}
        output = sm.show_me_the_math(package, environment)
        self.assertEqual(output["status"], "STRUCTURAL_PASS")
        self.assertTrue(output["structural_complete"])
        self.assertFalse(output["complete"])
        self.assertEqual(output["verification_scope"], "STRUCTURAL_DECLARATIONS_ONLY")
        self.assertIn("GOAL_FRAME_RECOVERY", sm.load_bearing_closure(package))

        broken = copy.deepcopy(package)
        broken["definitions"]["GOAL_FRAME_RECOVERY"]["dependencies"] += ("UNDECLARED_SEMANTIC_PRIMITIVE",)
        negative = sm.assess(broken, environment)
        self.assertEqual(negative.status, "STRUCTURAL_FAIL")
        self.assertIn("UNDECLARED_SEMANTIC_PRIMITIVE", negative.unresolved_symbols)

    def test_raise_the_ceiling_records_only_finite_source_backed_gain(self):
        comparison = _raise_ceiling_result(self.cases)
        self.assertEqual(comparison["baseline_closed"], 4)
        self.assertEqual(comparison["candidate_closed"], 6)
        self.assertTrue(comparison["protections_pass"])
        self.assertEqual(comparison["result"]["status"], "GAIN")
        self.assertEqual(comparison["result"]["frontier"], ("goalframe-source-backed-domains-v1",))
        self.assertEqual(comparison["result"]["global_maximality"], "OPEN")
        self.assertEqual(comparison["unlicensed"]["status"], "OPEN")
        self.assertIn("goalframe-source-backed-domains-v1", comparison["unlicensed"]["unresolved"])

    def test_icc_optional_read_only_composition_runs_native_tools(self):
        research_frame, _research_quotes = self.cases["research"]
        employment_frame, employment_quotes = self.cases["employment"]
        capabilities = (
            Capability(
                "GOAL", "2.17", "Recover typed GoalFrame roots",
                lambda **_kwargs: recover_goal_frame(research_frame), True,
            ),
            Capability(
                "MULTI_OBJECT", "1", "Analyze frozen source-backed objects",
                lambda **_kwargs: _native_multiobject(employment_frame, employment_quotes)[0], True,
            ),
            Capability(
                "ARCHITECT", "1", "Review declared goal spines",
                lambda **_kwargs: _architect_reviews(employment_frame), True,
            ),
            Capability(
                "SHOW_ME_THE_MATH", "1", "Check GoalFrame structural declarations",
                lambda **_kwargs: sm.show_me_the_math(_goal_math_package(), {"self_file_present": True}), True,
            ),
            Capability(
                "RAISE_THE_CEILING", "1", "Compare finite same-job successor evidence",
                lambda **_kwargs: _raise_ceiling_result(self.cases)["result"], True,
            ),
        )
        obligations = {
            "goal_recovery": "GOAL",
            "relationship_analysis": "MULTI_OBJECT",
            "hierarchy_review": "ARCHITECT",
            "mathematical_structure": "SHOW_ME_THE_MATH",
            "finite_successor_comparison": "RAISE_THE_CEILING",
        }
        inverse = {value: key for key, value in obligations.items()}

        def outcome_ok(name, outcome):
            if name == "GOAL":
                return outcome.goal_recovery_status == "CLOSED_RELATIVE"
            if name == "MULTI_OBJECT":
                return outcome.status == "CLOSED_RELATIVE"
            if name == "ARCHITECT":
                return bool(outcome) and all(
                    item["status"] == "REVIEWED_IN_DECLARATIONS"
                    and item["semantic_adequacy"] == "OPEN"
                    for item in outcome
                )
            if name == "SHOW_ME_THE_MATH":
                return outcome["status"] == "STRUCTURAL_PASS" and outcome["complete"] is False
            if name == "RAISE_THE_CEILING":
                return outcome["status"] == "GAIN" and outcome["global_maximality"] == "OPEN"
            return False

        def discover(_state):
            return capabilities

        def propose(state, _capabilities, _receipts):
            obligation = state.remaining[0]
            return (Action(obligations[obligation], {"fixture": "source-backed-domains-v1"}),)

        def consume(_state, receipt):
            obligation = inverse[receipt.name]
            if not receipt.error and outcome_ok(receipt.name, receipt.outcome):
                return Delta(proved=((obligation, f"{receipt.name} bounded read-only result verified"),))
            return Delta(findings=(f"{receipt.name} did not satisfy {obligation}",))

        def challenge(state, _receipts):
            if state.remaining:
                return CompletionReview("OPEN", "Declared tool obligations remain.")
            return CompletionReview(
                "PASS_RELATIVE",
                "All five bounded tool results are present; semantic completeness and global maximality remain separate.",
            )

        def review_action(_state, capability, _action, _receipts):
            return ActionReview("ADMIT", f"{capability.name} is a read-only finite-fixture adapter.")

        def verify(state, receipts):
            return (
                not state.remaining
                and len(receipts) == len(obligations)
                and all(receipt.executed and not receipt.error and outcome_ok(receipt.name, receipt.outcome)
                        for receipt in receipts)
            )

        result = run_icc(
            "Qualify GoalFrame against six source-backed domains with bounded native tools.",
            tuple(obligations),
            discover=discover,
            propose=propose,
            consume=consume,
            verify=verify,
            max_calls=len(obligations),
            min_distinct_tools=4,  # bounded legacy fixture; not full ICC
            challenge=challenge,
            review_action=review_action,
            guarded=True,
            evidence_basis=lambda _state, _cap, _action, _receipts: "source-backed-domain-fixture-set-v1",
        )
        self.assertEqual(result.status, "COMPLETE_RELATIVE", result.reason)
        self.assertEqual(result.state.remaining, ())
        self.assertEqual(len(result.receipts), 5)
        self.assertTrue(all(receipt.admitted_change for receipt in result.receipts))
        self.assertEqual({receipt.name for receipt in result.receipts}, set(obligations.values()))
        self.assertTrue(all(receipt.executed and not receipt.error for receipt in result.receipts))


if __name__ == "__main__":
    unittest.main()
