/* ===== model/graph.js ===== */
// === Canonical ordered spaces and semantic relationships ===
// Authoritative graph, space metadata and explicit within-space relationships.
// nodes gives each space's ordered child IDs (layout order), not a fixed arity.
// relationships are authored semantic edges between those IDs; they are not
// inferred from the child count or assumed to include every possible pair.
// For each space s, V(s) is the ordered list nodes; E(s) is the authored
// list of relationships with both endpoints in V(s). Containment (s, child)
// and semantic relationships (a, b) are distinct relations.
// cross is a separately authored list of semantic edges between spaces.
const data = {
  "root": {
    "name": "Psychology",
    "nodes": [
      "Thoughts",
      "Feelings",
      "Behaviours"
    ],
    "relationships": [
      {"label": "Appraisal","a": "Thoughts","b": "Feelings","explanation": "Interpretations of situations can shape feelings, and feelings can influence subsequent interpretation.","example": "After a colleague gives brief feedback, interpreting it as useful guidance rather than rejection can change the feeling that follows."},
      {"label": "Affective feedback","a": "Feelings","b": "Behaviours","explanation": "Actions can alter feelings; feelings can in turn influence action.","example": "Feeling anxious may lead someone to avoid a conversation; the short-term relief can then make avoidance more likely next time."},
      {"label": "Direction","a": "Behaviours","b": "Thoughts","explanation": "Thoughts, goals and judgments can guide action; action provides new evidence for thought.","example": "A goal to improve sleep can guide a bedtime routine, while the results of that routine provide new information about the goal."}
    ],
    "structureType": "Reciprocal conceptual perspectives",
    "modelNote": "Thought, feeling and action are useful interacting perspectives in CBT, not mutually exclusive components of every mental event. Attitude models describe evaluative responses rather than an alternative partition of the whole psyche."
  },
  "Thoughts": {
    "nodes": [
      "Ought",
      "Is",
      "Want"
    ],
    "relationships": [
      {"label": "Discrepancy","a": "Ought","b": "Is","explanation": "A difference between a normative judgment and what appears to be the case.","example": "Someone believes they ought to prepare carefully but notices they have not yet begun preparing."},
      {"label": "Unfulfilled desire","a": "Is","b": "Want","explanation": "A desired state differs from actual or perceived circumstances.","example": "A person wants to complete a course, while their current circumstances or progress do not yet match that desired outcome."},
      {"label": "Tension","a": "Want","b": "Ought","explanation": "Normative commitments and desires may support or conflict with one another.","example": "A person wants to rest but also believes they ought to finish an important task."}
    ],
    "structureType": "Descriptive, normative and motivational roles",
    "modelNote": "Is, Ought and Want are project-specific prompts for distinguishing belief, evaluation and motivation. They can coexist in one utterance and are not a validated exhaustive taxonomy."
  },
  "Feelings": {
    "nodes": [
      "Valence",
      "Dominance",
      "Arousal"
    ],
    "relationships": [
      {"label": "Affective agency","a": "Valence","b": "Dominance","explanation": "The pleasantness of an experience can interact with perceived control.","example": "The same pleasant outcome can feel more manageable when someone experiences choice than when it feels imposed."},
      {"label": "Activated agency","a": "Dominance","b": "Arousal","explanation": "Activation and perceived control can combine in different emotional experiences.","example": "High activation can accompany confident readiness in one situation and feeling overwhelmed in another, depending partly on perceived control."},
      {"label": "Affective activation","a": "Arousal","b": "Valence","explanation": "Pleasantness and activation are separately rated in PAD; empirical associations can vary by context, measure and population.","example": "Contentment can be pleasant and low in activation, while excitement can be pleasant and highly activated."}
    ],
    "structureType": "Three PAD dimensions with model-specific child lenses",
    "modelNote": "The three top-level concepts are PAD dimensions. Valence has alternative dimensional models; Arousal has a conventional continuum, an energy–tension model, and measurement domains (neural, physiological and subjective perspectives plus behaviour); Dominance is perceived control with contexts of perceived agency, plus distinct coping appraisals and actual control. These are not interchangeable taxonomies or validated subscales."
  },
  "Behaviours": {
    "nodes": [
      "Intentional",
      "Habitual",
      "Reactive"
    ],
    "relationships": [
      {"label": "Readjustment","a": "Intentional","b": "Habitual","explanation": "Deliberate action can modify established habits, and habits can shape deliberate action.","example": "A person deliberately changes a routine, while an established habit can also make the intended change easier or harder."},
      {"label": "Automatic responding","a": "Habitual","b": "Reactive","explanation": "Learned and immediately elicited responses can interact.","example": "A familiar cue may trigger a habitual action, while an unexpected event can prompt an immediate reactive response."},
      {"label": "Modulation","a": "Reactive","b": "Intentional","explanation": "Deliberate action can influence immediate reactions, while reactions may interrupt intention.","example": "Pausing to choose a response can modify an immediate defensive reaction, while a strong reaction can also interrupt a plan."}
    ],
    "structureType": "Overlapping modes of action and response",
    "modelNote": "Intentional, Habitual and Reactive are overlapping explanatory modes, not mutually exclusive categories or a validated taxonomy. Habitual responding can support goals; salient events can prompt reactive responses; deliberate action can regulate or redirect either. A single episode can involve all three."
  },
  "Ought": {
    "nodes": [
      "Be",
      "Do",
      "Reason"
    ],
    "relationships": [
      {"label": "Normative agency","a": "Be","b": "Do","explanation": "A view of how one ought to be can inform the actions one regards as appropriate.","example": "A person's view that they ought to be reliable can guide the choices they make when others depend on them."},
      {"label": "Justification","a": "Do","b": "Reason","explanation": "Reasons offered in support of a particular normative action judgment.","example": "Someone returns a borrowed item and explains that doing so respects the agreement and supports trust."},
      {"label": "Grounding","a": "Reason","b": "Be","explanation": "The basis offered for a judgment about what one ought to be.","example": "A judgment about the kind of person one ought to be is grounded in reasons such as honesty, care or reliability."}
    ],
    "structureType": "Judgments and their justification",
    "modelNote": "Be and Do describe targets of normative judgment; Reason describes a supporting role, not a third parallel target. Normative, motivating and explanatory reasons may diverge. A person can sincerely endorse an obligation without establishing its justification."
  },
  "Is": {
    "nodes": [
      "Actuality",
      "Possibility",
      "Necessity"
    ],
    "relationships": [
      {"label": "Contingency","a": "Actuality","b": "Possibility","explanation": "A proposition is contingent when it is both possibly true and possibly false. An actual contingent truth is true here but false in at least one accessible alternative.","example": "An appointment is scheduled for today, although it could have been scheduled for another day."},
      {"label": "Constraint","a": "Possibility","b": "Necessity","explanation": "Necessity means truth in every accessible world; possibility means truth in at least one. In a reflexive frame necessity implies possibility.","example": "Within the definition of an equilateral triangle, the requirement for equal sides rules out unequal-side possibilities."},
      {"label": "Necessary truth","a": "Necessity","b": "Actuality","explanation": "In a reflexive frame every necessary truth is actual; not every actual truth is necessary.","example": "If a figure is an equilateral triangle under the standard definition, its sides are equal; that follows necessarily within the defined frame."}
    ],
    "structureType": "Overlapping modal properties",
    "modelNote": "For a fixed proposition and a reflexive accessibility relation, necessity implies actuality, and actuality implies possibility. Contingency means possible and possibly false; an actual contingent truth is only one kind of contingent proposition. Different modalities require an explicit frame. This is a logic teaching aid, not a taxonomy of thoughts."
  },
  "Want": {
    "nodes": [
      "Desire",
      "Goal",
      "Value"
    ],
    "relationships": [
      {"label": "Goal formation","a": "Desire","b": "Goal","explanation": "A desire can be represented as a more specific intended outcome.","example": "A desire to learn piano becomes a more specific goal when the person decides to practise a particular piece fluently."},
      {"label": "Self-concordance","a": "Goal","b": "Value","explanation": "A goal can align with personally endorsed values.","example": "A goal to learn piano is more self-concordant when it expresses a personally endorsed value such as creativity."},
      {"label": "Preference","a": "Value","b": "Desire","explanation": "Values can organise which outcomes are desired or prioritised.","example": "A person who values health and convenience may prefer an outcome that supports both, even when other outcomes are available."}
    ],
    "structureType": "Motivational roles and alignment",
    "modelNote": "Desire, goal and value are related but distinct roles. A desire need not become a goal, a goal need not be self-concordant, and a value need not be a current desire. This is a teaching synthesis, not a universal motivation taxonomy."
  },
  "Valence": {
    "nodes": [
      "Pleasant",
      "Unpleasant",
      "Neutral"
    ],
    "relationships": [
      {"label": "Ambivalence","a": "Pleasant","b": "Unpleasant","explanation": "Pleasantness and unpleasantness may coexist in a mixed experience under a separable-ratings account; this is not a causal edge or a third component.","example": "Someone can feel affection for a friend while also feeling hurt or frustrated about a particular interaction."},
      {"label": "Negative contrast","a": "Unpleasant","b": "Neutral","explanation": "Unpleasant experience contrasted with a relatively neutral reference.","example": "A mildly uncomfortable experience can feel more unpleasant when compared with a familiar, relatively neutral baseline."},
      {"label": "Positive contrast","a": "Neutral","b": "Pleasant","explanation": "Pleasant experience contrasted with a relatively neutral reference.","example": "An ordinary pleasant experience can feel especially positive when contrasted with a neutral or less rewarding baseline."}
    ],
    "structureType": "Alternative dimensional models",
    "modelNote": "Model A represents valence as one bipolar pleasantness continuum. Model B represents pleasantness and unpleasantness as separately varying ratings, allowing mixed and low-both experiences. The legacy concept labels are illustrative qualities, not three components; their relationships are interpretive teaching lenses, not geometric edges or validated causal mechanisms."
  },
  "Dominance": {
    "nodes": [
      "Self",
      "Situation",
      "Others"
    ],
    "relationships": [
      {"label": "Mastery","a": "Self","b": "Situation","explanation": "Self-regulation can contribute to a sense of agency in a situation.","example": "Practising how to regulate one's own response can increase a sense of agency even when the external situation remains difficult."},
      {"label": "Influence","a": "Situation","b": "Others","explanation": "Perceived influence over circumstances can interact with interpersonal influence.","example": "A person may be able to change a meeting time but have limited influence over the other participants' decisions."},
      {"label": "Interpersonal agency","a": "Others","b": "Self","explanation": "Agency over one’s own responses in relation to other people.","example": "Someone can make a clear request and negotiate with another person while recognizing that the other person's response remains their own."}
    ],
    "structureType": "Contexts of perceived agency",
    "modelNote": "Self, Situation and Others are contexts in which perceived agency may be considered. They are not three additional PAD axes, and interpersonal agency does not mean control over other people. Perceived control varies along a dimension; coping appraisal distinguishes controllability, power and adjustment, while perceived and actual control can differ. The three legacy contexts are overlapping lenses, not components."
  },
  "Arousal": {
    "nodes": [
      "Neural",
      "Bodily",
      "Felt"
    ],
    "relationships": [
      {"label": "Autonomic regulation","a": "Neural","b": "Bodily","explanation": "Nervous-system processes can influence physiological activation and vice versa.","example": "Changes in autonomic activity can accompany increased heart rate during anticipation and a return toward baseline afterward."},
      {"label": "Interoception","a": "Bodily","b": "Felt","explanation": "Perception of internal bodily signals can contribute to subjective activation.","example": "Noticing a faster heartbeat or changes in breathing provides bodily information that can contribute to the felt experience of activation."},
      {"label": "Conscious activation","a": "Felt","b": "Neural","explanation": "Neural processes and experienced activation are related without being identical.","example": "Neural processes are associated with alertness, while the person may consciously notice feeling more awake or keyed up."}
    ],
    "structureType": "Proposed neural, physiological and subjective perspectives",
    "modelNote": "PAD rates reported activation; Thayer distinguishes energy and tension, and recent research identifies four measurement domains. Neural, Bodily and Felt are retained overlapping lenses, not validated subscales or a complete taxonomy."
  },
  "Intentional": {
    "nodes": [
      "Choice",
      "Planning",
      "Execution"
    ],
    "relationships": [
      {"label": "Strategizing","a": "Choice","b": "Planning","explanation": "Choice of an action and planning of its means can inform one another.","example": "After choosing to prepare for an interview, a person compares possible approaches and plans the steps that fit the goal."},
      {"label": "Implementation","a": "Planning","b": "Execution","explanation": "Putting a plan into practice, adapting it as circumstances change.","example": "A person begins a planned task, encounters a delay, and adapts the steps while continuing toward the intended outcome."},
      {"label": "Volition","a": "Execution","b": "Choice","explanation": "The exercise of intentional agency in choosing and carrying out action.","example": "Someone chooses to begin a task and carries it through despite distractions or competing impulses."}
    ],
    "structureType": "Flexible action process",
    "modelNote": "Choice, planning and execution are interacting processes, not fixed or obligatory stages. Feedback can revise earlier decisions; implementation intentions can cue intentional actions automatically."
  },
  "Habitual": {
    "nodes": [
      "Context",
      "Repetition",
      "Automaticity"
    ],
    "relationships": [
      {"label": "Consistent practice","a": "Context","b": "Repetition","explanation": "Repetition within familiar contexts can strengthen learned responding.","example": "Repeating a familiar action in a stable context, such as brushing teeth after breakfast, can strengthen the learned response."},
      {"label": "Habit formation","a": "Repetition","b": "Automaticity","explanation": "Repeated responding can increase automaticity over time.","example": "Repeatedly pairing a context with an action can make that action more readily triggered by the context."},
      {"label": "Triggering","a": "Automaticity","b": "Context","explanation": "A familiar context can cue an increasingly automatic response.","example": "After the association is established, finishing breakfast can cue someone to reach for a toothbrush with little deliberate thought."}
    ],
    "structureType": "Learning conditions and response mechanism",
    "modelNote": "Stable context and repetition can support cue–response learning; automaticity is a characteristic, not a third parallel cause. Habitual and goal-directed control can coexist. Automaticity alone does not demonstrate outcome-insensitivity."
  },
  "Reactive": {
    "nodes": [
      "Orienting",
      "Approach",
      "Defence"
    ],
    "relationships": [
      {"label": "Opportunity recognition","a": "Orienting","b": "Approach","explanation": "Attention to salient cues can prompt engagement or approach.","example": "Noticing that a friend has waved can orient attention and prompt someone to approach."},
      {"label": "Competition","a": "Approach","b": "Defence","explanation": "Approach and defensive tendencies can pull behaviour in different directions.","example": "A person may feel drawn toward an opportunity while also experiencing a protective tendency to hold back."},
      {"label": "Threat detection","a": "Defence","b": "Orienting","explanation": "Orienting to possible danger can prompt a protective response.","example": "A sudden sound can orient attention; if it is interpreted as a possible threat, a protective response may follow."}
    ],
    "structureType": "Attention and action tendencies",
    "modelNote": "Orienting is primarily attentional; approach and defence are action tendencies, not exhaustive or exclusive alternatives. Pavlovian, reflexive and intentional regulation are different explanatory levels. One event can involve attention, approach and defence."
  }
};

// Explicit cross-space relationships, including their teaching content.
const cross = [
  {
    "a": "Want",
    "b": "Intentional",
    "label": "Striving",
    "explanation": "Desired outcomes can motivate intentional action toward them.",
    "example": "Wanting meaningful work can become a goal of completing training, which then motivates deliberate steps toward that outcome."
  },
  {
    "a": "Intentional",
    "b": "Dominance",
    "label": "Self-determination",
    "explanation": "Perceived agency and intentional action can reinforce or constrain one another.",
    "example": "A person who experiences meaningful choice and agency may be more able to direct and sustain intentional action."
  },
  {
    "a": "Dominance",
    "b": "Want",
    "label": "Commitment",
    "explanation": "Perceived control can interact with the persistence of desired goals.",
    "example": "Feeling some control over how to proceed can support persistence toward a valued goal, even when circumstances are difficult."
  },
  {
    "a": "Is",
    "b": "Intentional",
    "label": "Monitoring",
    "explanation": "Information about actual circumstances and outcomes can inform deliberate action.",
    "example": "A person compares an actual outcome with the intended result and uses the difference to adjust the next action."
  },
  {
    "a": "Valence",
    "b": "Want",
    "label": "Valuation",
    "explanation": "Affective qualities can influence what is desired or valued.",
    "example": "A pleasant or unpleasant experience can influence what a person later wants, values or prioritizes."
  },
  {
    "a": "Dominance",
    "b": "Reactive",
    "label": "Impulse management",
    "explanation": "Perceived agency and regulation can interact with reactive responding.",
    "example": "A person who notices a strong immediate reaction can use perceived agency to pause and choose a response."
  }
];

// Derived containment topology belongs with the authoritative graph.
// Reject duplicate parents, cycles and paths that cannot reach the root.
function buildContainmentParent(graph) {
    const result = {};
    for (const [owner, space] of Object.entries(graph)) {
        for (const child of space.nodes) {
            if (child === "root" || Object.hasOwn(result, child)) {
                throw new Error("Invalid containment parent: " + child);
            }
            Object.defineProperty(result, child, {
                value: owner,
                writable: true,
                enumerable: true,
                configurable: true
            });
        }
    }

    for (const key of Object.keys(result)) {
        const seen = new Set();
        let cursor = key;
        while (cursor !== "root") {
            if (seen.has(cursor) || !Object.hasOwn(result, cursor)) {
                throw new Error("Invalid containment path: " + key);
            }
            seen.add(cursor);
            cursor = result[cursor];
        }
    }
    return result;
}

const parent = buildContainmentParent(data);

function pathTo(k) {
    const path = [k];
    while (k !== 'root' && parent[k]) {
        k = parent[k];
        path.push(k);
    }
    return path.reverse();
}
