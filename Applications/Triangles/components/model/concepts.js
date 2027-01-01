/* ===== model/concepts.js ===== */
// Authoritative concept and space lesson records.
const conceptLessons = {
  "root": {
    "definition": "Three perspectives on the same psychological experience: interpretation, feeling and action. Each can affect the others.",
    "example": "After a difficult conversation, you may think you were misunderstood, feel hurt, and choose to ask for clarification."
  },
  "Thoughts": {
    "definition": "Mental representations and evaluations: what is the case, what matters or is desired, and what is judged to be required.",
    "example": "I think the meeting is tomorrow (Is), want to succeed (Want), and believe I need to prepare (Ought)."
  },
  "Feelings": {
    "definition": "Subjective affective experience. Valence describes pleasantness, arousal describes activation, and dominance describes perceived control.",
    "example": "You can be pleasantly excited and feel in control, or equally excited but afraid and powerless."
  },
  "Behaviours": {
    "definition": "Actions and responses that can be deliberate, learned through repetition, or elicited by immediate circumstances. These categories can overlap.",
    "example": "You intentionally plan a route, habitually check your keys, and react to a sudden noise."
  },
  "Ought": {
    "definition": "Normative judgments concern what one takes to be appropriate, required or justified. A personal judgment is not automatically an objective obligation.",
    "example": "I think I need to keep a promise, and can examine the reasons for that judgment."
  },
  "Is": {
    "definition": "Descriptive and modal thinking concerns what is actual, possible or necessary, rather than what one wishes were true.",
    "example": "It is raining; it could stop; a triangle necessarily has three sides."
  },
  "Want": {
    "definition": "Motivational thinking concerns desired outcomes, chosen goals and the values that give them significance.",
    "example": "Wanting a meaningful career can become a goal of completing training, grounded in valuing service."
  },
  "Valence": {
    "definition": "The pleasant–unpleasant quality of an experience. Neutral is the midpoint of a simple bipolar illustration; mixed feelings can contain both pleasant and unpleasant aspects.",
    "example": "A good meal may feel pleasant, a painful injury unpleasant, and a routine sensation relatively neutral."
  },
  "Arousal": {
    "definition": "In PAD, low to high reported activation. Alternative models distinguish energetic and tense arousal; neural, physiological, behavioural and subjective measures can diverge. Activation is not emotional intensity.",
    "example": "A racing heart, heightened alertness and a felt surge of energy can accompany anticipation."
  },
  "Dominance": {
    "definition": "Perceived control or agency in an emotional situation, ranging from feeling controlled or powerless to feeling in control. Self, situation and others are contextual lenses, not PAD axes. Felt control can differ from objective control, and coping appraisal distinguishes controllability, power and adjustment.",
    "example": "A difficult meeting may involve regulating yourself, limited influence over the situation, and negotiating with other people."
  },
  "Intentional": {
    "definition": "Goal-directed action involving choice, planning and execution; an intention may change during action.",
    "example": "Choosing to make dinner, deciding how to prepare it, and actually cooking."
  },
  "Habitual": {
    "definition": "Learned responding that becomes more readily triggered by a recurring context through practice. Habits may operate with varying awareness.",
    "example": "After repeatedly putting keys in the same place, you begin doing it automatically."
  },
  "Reactive": {
    "definition": "Responses elicited by salient events or cues, including orienting, approaching and defending. They can interact rather than forming a fixed sequence.",
    "example": "You turn toward a sound, move toward an opportunity, or withdraw from a threat."
  },
  "Be": {
    "definition": "A normative judgment about a quality, identity or way of being.",
    "example": "I want to be reliable; I examine whether I treat that ideal as an absolute demand."
  },
  "Do": {
    "definition": "A normative judgment about a particular action.",
    "example": "I judge that returning a borrowed item is appropriate."
  },
  "Reason": {
    "definition": "The grounds offered for a normative judgment, not merely the fact that someone holds it.",
    "example": "I value honesty because it supports trust and informed decisions."
  },
  "Actuality": {
    "definition": "Truth at the designated actual world. Evidence for truth and truth itself are distinct.",
    "example": "The appointment was cancelled."
  },
  "Possibility": {
    "definition": "Truth in at least one accessible world under a specified modality or frame.",
    "example": "The appointment could be rescheduled."
  },
  "Necessity": {
    "definition": "Truth in every accessible world under a specified modality or frame.",
    "example": "A valid definition of an equilateral triangle requires equal sides."
  },
  "Desire": {
    "definition": "A motivational attraction toward an outcome, object or experience.",
    "example": "I want to learn to play piano."
  },
  "Goal": {
    "definition": "A desired outcome represented as something to accomplish.",
    "example": "I aim to play one piece fluently."
  },
  "Value": {
    "definition": "Something taken to be important or worthwhile.",
    "example": "I value creativity and learning."
  },
  "Pleasant": {
    "definition": "Positive felt quality, not necessarily high activation.",
    "example": "Contentment can be pleasant and calm."
  },
  "Unpleasant": {
    "definition": "Negative felt quality, not necessarily high activation.",
    "example": "Sadness can be unpleasant with relatively low activation."
  },
  "Neutral": {
    "definition": "Little positive or negative felt quality in this simplified illustration; not the same as mixed affect.",
    "example": "Noticing a familiar background sound without much feeling about it."
  },
  "Neural": {
    "definition": "Nervous-system activity associated with activation and regulation. This is a biological process, not itself the conscious experience of feeling aroused; it overlaps with physiological responses.",
    "example": "Increased alertness while anticipating a response."
  },
  "Bodily": {
    "definition": "Physiological expressions of activation, including changes in heart rate, breathing and muscle tension. These responses are shaped by neural processes and can overlap with them.",
    "example": "Your heart beats faster before speaking."
  },
  "Felt": {
    "definition": "Subjective awareness of activation or energy. This experience can relate to bodily signals, but it is not identical to a direct measure of neural or physiological activity.",
    "example": "You notice feeling keyed up before a presentation."
  },
  "Self": {
    "definition": "Perceived agency concerning your own responses, choices or regulation.",
    "example": "You can choose how to respond even when you cannot change the event."
  },
  "Situation": {
    "definition": "Perceived influence over circumstances or environmental demands.",
    "example": "You may be able to change the meeting time, but not another person’s schedule."
  },
  "Others": {
    "definition": "Perceived influence and agency in interpersonal contexts, not an entitlement to control other people.",
    "example": "You can make a request and negotiate without controlling another person’s response."
  },
  "Choice": {
    "definition": "Selecting among possible courses of action.",
    "example": "Choosing to walk rather than take transit."
  },
  "Planning": {
    "definition": "Organising steps or means toward an intended outcome.",
    "example": "Choosing a route and departure time."
  },
  "Execution": {
    "definition": "Putting an intention or plan into action.",
    "example": "Leaving home and walking the route."
  },
  "Context": {
    "definition": "Circumstances or cues associated with a learned response.",
    "example": "Finishing breakfast cues brushing your teeth."
  },
  "Repetition": {
    "definition": "Repeated performance of an action, which can strengthen cue–response associations.",
    "example": "Brushing your teeth after breakfast each day."
  },
  "Automaticity": {
    "definition": "A tendency for a response to occur with less deliberate effort in a familiar context.",
    "example": "Reaching for the toothbrush without consciously deciding every step."
  },
  "Orienting": {
    "definition": "Directing attention toward a salient event or cue.",
    "example": "Turning toward a sudden sound."
  },
  "Approach": {
    "definition": "Movement or engagement toward a perceived opportunity, desired object or cue.",
    "example": "Stepping toward a friend who waves."
  },
  "Defence": {
    "definition": "Protective responding to a perceived threat; it can include avoidance, withdrawal or confrontation.",
    "example": "Stepping away from a moving bicycle."
  }
};

// Cross-model teaching note; does not add a vertex or change the graph.
const attitudeLesson=Object.freeze({title:'Attitude: evaluation across the triangle',definition:'An attitude is a relatively lasting overall evaluation of a target, such as a person, activity or issue. Beliefs, affect and actions or intentions can contribute to that evaluation; they need not agree.',example:'About public speaking: I believe preparation helps (Thoughts), feel nervous (Feelings), and practise or avoid speaking (Behaviours). My overall evaluation of public speaking may be mixed.',note:'Attitude is presented as a cross-space lens, not a fourth vertex, a synonym for feeling, or a validated mathematical combination of the three spaces.',sources:[['APA Dictionary: attitude','https://dictionary.apa.org/attitude'],['APA Dictionary: bases of an attitude','https://dictionary.apa.org/bases-of-an-attitude']]});


