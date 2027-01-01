/* ===== model/references.js ===== */
// Evidence references and scope notes.
const modelReferences = [
  {
    "id": "russell-1980",
    "authors": "James A. Russell",
    "year": 1980,
    "title": "A circumplex model of affect",
    "url": "https://doi.org/10.1037/h0077714",
    "supports": "Bipolar pleasantness and arousal dimensions.",
    "caution": "Model A is an illustration, not a validated instrument."
  },
  {
    "id": "larsen-2001",
    "authors": "Jeff T. Larsen, A. Peter McGraw and John T. Cacioppo",
    "year": 2001,
    "title": "Can people feel happy and sad at the same time?",
    "url": "https://pubmed.ncbi.nlm.nih.gov/11642354/",
    "supports": "Evidence that positive and negative feelings can co-occur; separable ratings can represent mixed experiences.",
    "caution": "Separate rating axes do not imply statistical independence."
  },
  {
    "id": "pad-mehrabian-1995",
    "authors": "Albert Mehrabian",
    "year": 1995,
    "title": "Framework for a comprehensive description and measurement of emotional states",
    "url": "https://pubmed.ncbi.nlm.nih.gov/7557355/",
    "supports": "The PAD model treats Pleasure, Arousal and Dominance as three distinct dimensions of emotional state; the paper reports scale development and validation evidence.",
    "caution": "This source supports the three PAD dimensions, not the custom child subdivisions in this application."
  },
  {
    "id": "wood-neal-2007",
    "authors": "Wendy Wood and David T. Neal",
    "year": 2007,
    "title": "A New Look at Habits and the Habit–Goal Interface",
    "url": "https://doi.org/10.1037/0033-295X.114.4.843",
    "supports": "Habit formation through context-response associations and the interaction between habits and goals.",
    "caution": "The Habitual triangle is a teaching synthesis, not a reproduction of the article's full model."
  },
  {
    "id": "bouton-2021",
    "authors": "Mark E. Bouton",
    "year": 2021,
    "title": "Context, attention, and the switch between habit and goal-direction in behavior",
    "url": "https://doi.org/10.3758/s13420-021-00488-z",
    "supports": "The distinction and interaction between goal-directed action and cue-evoked habitual responding.",
    "caution": "The Intentional/Habitual distinction is useful but not a complete classification of all behaviour."
  },
  {
    "id": "greenwood-garfinkel-2025",
    "authors": "Benedict M. Greenwood and Sarah N. Garfinkel",
    "year": 2025,
    "title": "Interoceptive Mechanisms and Emotional Processing",
    "url": "https://doi.org/10.1146/annurev-psych-020924-125202",
    "supports": "Interoception, neural processing, bodily signals and higher-order interpretation in emotional experience.",
    "caution": "The Neural/Bodily/Felt subdivision is a proposed educational lens, not a validated three-part scale."
  },
  {
    "id": "sam-1994",
    "authors": "M. M. Bradley and P. J. Lang",
    "year": 1994,
    "title": "Measuring emotion: the Self-Assessment Manikin and the Semantic Differential",
    "url": "https://pubmed.ncbi.nlm.nih.gov/7962581/",
    "supports": "Pictorial self-report of pleasure, arousal and dominance.",
    "caution": "App sliders are not SAM scores."
  },
  {
    "id": "thayer-test-2002",
    "authors": "U. Schimmack and R. Reisenzein",
    "year": 2002,
    "title": "Experiencing activation: energetic arousal and tense arousal are not mixtures of valence and activation",
    "url": "https://pubmed.ncbi.nlm.nih.gov/12899373/",
    "supports": "Supports distinguishing energetic and tense activation.",
    "caution": "Does not establish universal independence."
  },
  {
    "id": "relaxation-2024",
    "authors": "S. Steghaus and C. H. Poth",
    "year": 2024,
    "title": "Feeling tired versus feeling relaxed: Two faces of low physiological arousal",
    "url": "https://doi.org/10.1371/journal.pone.0310034",
    "supports": "Distinguishes relaxation and sleepiness.",
    "caution": "Quadrants are illustrative."
  },
  {
    "id": "arousal-domains-2025",
    "authors": "T. Reid, C. Nielson and J. B. Wormwood",
    "year": 2025,
    "title": "Measuring Arousal: Promises and Pitfalls",
    "url": "https://doi.org/10.1007/s42761-024-00288-4",
    "supports": "Distinguishes subjective, behavioural, peripheral physiological and central nervous system measures.",
    "caution": "Domains are not independent factors or comparable scores."
  },
  {
    "id": "arousal-critique-2025",
    "authors": "K. E. Smith, K. Woodard and S. D. Pollak",
    "year": 2025,
    "title": "Arousal May Not Be Anything to Get Excited About",
    "url": "https://doi.org/10.1177/17540739241303499",
    "supports": "Challenges unitary arousal as an organizing construct.",
    "caution": "Critical review, not unanimous consensus."
  },
  {
    "id": "fontaine-2007",
    "authors": "J. R. J. Fontaine et al.",
    "year": 2007,
    "title": "The world of emotions is not two-dimensional",
    "url": "https://pubmed.ncbi.nlm.nih.gov/18031411/",
    "supports": "Potency/control and unpredictability contribute to emotion-word profiles.",
    "caution": "Semantic profiles are not direct measurement of momentary experience."
  },
  {
    "id": "appraisal-2019",
    "authors": "K. R. Scherer and A. Moors",
    "year": 2019,
    "title": "The Emotion Process: Event Appraisal and Component Differentiation",
    "url": "https://doi.org/10.1146/annurev-psych-122216-011854",
    "supports": "Reviews appraisal and emotion differentiation, including control and power.",
    "caution": "Not a decomposition of PAD dominance."
  },
  {
    "id": "coping-2021",
    "authors": "Appraisal approach review",
    "year": 2021,
    "title": "The Appraisal Approach to Aging and Emotion: An Integrative Theoretical Framework",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7963263/",
    "supports": "CPM coping checks: control, power, adjustment.",
    "caution": "Appraisal checks, not PAD subscales."
  },
  {
    "id": "skinner-1996",
    "authors": "E. A. Skinner",
    "year": 1996,
    "title": "A guide to constructs of control",
    "url": "https://pubmed.ncbi.nlm.nih.gov/8831161/",
    "supports": "Distinguishes objective, subjective and experienced control.",
    "caution": "Matrix is a teaching synthesis, not a published instrument."
  },
  {
    "id": "modal-logic",
    "authors": "Stanford Encyclopedia of Philosophy",
    "year": 2023,
    "title": "Modal Logic",
    "url": "https://plato.stanford.edu/entries/logic-modal/",
    "supports": "Reflexivity validates necessity implying actuality; possibility is existential accessibility.",
    "caution": "The toy frame demonstrates the logic, not empirical certainty."
  },
  {
    "id": "reasons-action",
    "authors": "Stanford Encyclopedia of Philosophy",
    "year": 2024,
    "title": "Reasons for Action: Justification, Motivation, Explanation",
    "url": "https://plato.stanford.edu/entries/reasons-just-vs-expl/",
    "supports": "Distinguishes normative, motivating and explanatory reasons.",
    "caution": "Philosophical distinction; not a psychological factor structure."
  },
  {
    "id": "dolan-dayan-2013",
    "authors": "Ray J. Dolan and Peter Dayan",
    "year": 2013,
    "title": "Goals and Habits in the Brain",
    "url": "https://pubmed.ncbi.nlm.nih.gov/24139036/",
    "supports": "Reviews flexible goal-directed and habitual control, including their interactions.",
    "caution": "Does not establish the custom three-part behaviour taxonomy."
  },
  {
    "id": "implementation-intentions",
    "authors": "National Cancer Institute",
    "year": "n.d.",
    "title": "Implementation Intentions",
    "url": "https://cancercontrol.cancer.gov/brp/research/constructs/implementation-intentions",
    "supports": "If–then planning supports action initiation and cue-based execution.",
    "caution": "Implementation intentions are not necessary for every intentional act."
  },
  {
    "id": "circumplex-2005",
    "authors": "Jonathan Posner, James A. Russell and Bradley S. Peterson",
    "year": 2005,
    "title": "The circumplex model of affect",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2367156/",
    "supports": "Contrasts valence and arousal dimensions in a two-dimensional framework.",
    "caution": "Two-dimensional representation does not settle all emotion structure questions."
  },
  {
    "id": "breckler-1984",
    "authors": "Steven J. Breckler",
    "year": 1984,
    "title": "Empirical validation of affect, behavior, and cognition as distinct components of attitude",
    "url": "https://pubmed.ncbi.nlm.nih.gov/6527214/",
    "supports": "Attitude research distinguishes evaluative affect, behaviour and cognition.",
    "caution": "Attitude components are not an exhaustive model of psychology."
  },
  {
    "id": "self-concordance-1999",
    "authors": "Kennon M. Sheldon and Andrew J. Elliot",
    "year": 1999,
    "title": "Goal striving, need satisfaction, and longitudinal well-being: the self-concordance model",
    "url": "https://pubmed.ncbi.nlm.nih.gov/10101878/",
    "supports": "Distinguishes goal pursuit from personally endorsed reasons and values.",
    "caution": "Does not establish an exhaustive desire–goal–value taxonomy."
  },
  {
    "id": "root-dissonance",
    "authors": "Leon Festinger and James M. Carlsmith",
    "year": 1959,
    "title": "Cognitive consequences of forced compliance",
    "url": "https://doi.org/10.1037/h0041593",
    "supports": "Relevant inconsistent cognitions, including awareness of one’s own behaviour, can produce an aversive motivational state. The responses shown are examples, not exhaustive or inevitable.",
    "caution": "Published source; companion diagram is an instructional adaptation, not a validated measurement."
  },
  {
    "id": "root-reciprocal",
    "authors": "Albert Bandura",
    "year": 1999,
    "title": "Social cognitive theory: An agentic perspective",
    "url": "https://doi.org/10.1111/1467-839X.00024",
    "supports": "Personal factors, behaviour and environment can influence one another bidirectionally. The influences need not be equally strong or simultaneous.",
    "caution": "Published source; companion diagram is an instructional adaptation, not a validated measurement."
  },
  {
    "id": "root-rebt",
    "authors": "Daniel David et al.",
    "year": 2018,
    "title": "50 years of rational-emotive and cognitive-behavioral therapy: A systematic review and meta-analysis",
    "url": "https://doi.org/10.1002/jclp.22514",
    "supports": "REBT distinguishes activating events (A), evaluative beliefs (B) and emotional and behavioural consequences (C). This example illustrates a possible ABC formulation, not a universal causal sequence or clinical prediction.",
    "caution": "Published source; companion diagram is an instructional adaptation, not a validated measurement."
  },
  {
    "id": "root-congruence",
    "authors": "Carl Rogers",
    "year": 1957,
    "title": "The necessary and sufficient conditions of therapeutic personality change",
    "url": "https://doi.org/10.1037/h0045357",
    "supports": "Congruence concerns the correspondence of experience and awareness. In the therapeutic relationship it also concerns the therapist’s genuineness. The overlap is a teaching metaphor, not a quantitative measure.",
    "caution": "Published source; companion diagram is an instructional adaptation, not a validated measurement."
  },
  {
    "id": "root-engagement",
    "authors": "Jennifer A. Fredricks, Phyllis C. Blumenfeld and Alison H. Paris",
    "year": 2004,
    "title": "School Engagement: Potential of the Concept, State of the Evidence",
    "url": "https://doi.org/10.3102/00346543074001059",
    "supports": "Behavioural participation is only one dimension of school engagement. Cognitive investment and emotional involvement can differ even when students participate similarly.",
    "caution": "Published source; companion diagram is an instructional adaptation, not a validated measurement."
  },
  {
    "id": "beck-haigh-2014",
    "authors": "Aaron T. Beck and Emily A. P. Haigh",
    "year": 2014,
    "title": "Advances in cognitive theory and therapy: the generic cognitive model",
    "url": "https://pubmed.ncbi.nlm.nih.gov/24387236/",
    "supports": "Beliefs and cognitive interpretations in cognitive therapy.",
    "caution": "Does not establish the project’s Is/Ought/Want classification."
  },
  {
    "id": "self-discrepancy-1987",
    "authors": "E. Tory Higgins",
    "year": 1987,
    "title": "Self-discrepancy: A theory relating self and affect",
    "url": "https://doi.org/10.1037/0033-295X.94.3.319",
    "supports": "Actual, ideal and ought self-representations and self-discrepancy.",
    "caution": "Theoretical predictions are not diagnostic rules or normative justification."
  },
  {
    "id": "ajzen-1991",
    "authors": "Icek Ajzen",
    "year": 1991,
    "title": "The theory of planned behavior",
    "url": "https://www.sciencedirect.com/science/article/pii/074959789190020T",
    "supports": "Attitude, subjective norm, perceived behavioural control, intention and behaviour.",
    "caution": "A predictive theoretical framework, not deterministic."
  },
  {
    "id": "sheeran-webb-2016",
    "authors": "Paschal Sheeran and Thomas L. Webb",
    "year": 2016,
    "title": "The intention–behavior gap",
    "url": "https://doi.org/10.1111/spc3.12265",
    "supports": "Review of intention–behaviour relations and barriers to enactment.",
    "caution": "Intentions do not guarantee action."
  },
  {
    "id": "sdt-2000",
    "authors": "Richard M. Ryan and Edward L. Deci",
    "year": 2000,
    "title": "Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being",
    "url": "https://pubmed.ncbi.nlm.nih.gov/11392867/",
    "supports": "Autonomy, competence and relatedness; motivational regulation.",
    "caution": "The project’s desire, goal and value lenses are not the three SDT needs."
  },
  {
    "id": "wood-runger-2016",
    "authors": "Wendy Wood and Dennis Rünger",
    "year": 2016,
    "title": "Psychology of habit",
    "url": "https://pubmed.ncbi.nlm.nih.gov/26361052/",
    "supports": "Context-dependent repetition, habit learning and interaction with goals.",
    "caution": "No universal fixed habit formation time or automaticity score."
  },
  {
    "id": "ledoux-2014",
    "authors": "Joseph E. LeDoux",
    "year": 2014,
    "title": "Coming to terms with fear",
    "url": "https://pubmed.ncbi.nlm.nih.gov/24501122/",
    "supports": "Distinguishes defensive survival responses and conscious fear.",
    "caution": "Not a comprehensive taxonomy of reactive behaviour."
  }
];


