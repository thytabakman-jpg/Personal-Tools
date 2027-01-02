/* ===== education/curriculum-data-2.js ===== */
const curriculumPart2={
  "Want": {
    "title": "Self-determination and self-concordance",
    "refs": [
      "sdt-2000",
      "self-concordance-1999"
    ],
    "claim": "Self-determination theory distinguishes autonomous and controlled motivation and identifies autonomy, competence and relatedness as basic psychological needs. The self-concordance model studies the alignment of goals with personally endorsed interests and values.",
    "boundary": "A desire, value and chosen goal are our distinct roles, not three SDT needs. The same goal may have several motives and external constraints.",
    "scenario": "Two trainees choose the same continuing-education course.",
    "labels": [
      "Goal",
      "Reason",
      "Motivation"
    ],
    "cases": [
      [
        "Endorsed goal",
        [
          "Take the course",
          "Personally meaningful",
          "More autonomous"
        ],
        "A person may choose a goal because it expresses personally endorsed interests or values."
      ],
      [
        "Pressure-driven goal",
        [
          "Take the course",
          "Avoid disapproval",
          "More controlled"
        ],
        "The same action may be pursued largely to satisfy pressure."
      ]
    ],
    "contrast": [
      "Goal content",
      "What a person is pursuing.",
      "Regulation or reason",
      "Why the person is pursuing it.",
      "The same goal can be more autonomously or more controllingly motivated; the goal alone does not identify the motive."
    ],
    "questions": [
      [
        "Which three needs are identified in self-determination theory?",
        "Autonomy, competence, relatedness",
        "Desire, goal, value",
        "Pleasure, arousal, dominance",
        "SDT identifies those needs; Desire, Goal and Value are separate project teaching roles.",
        "These are our teaching lenses, not the three basic psychological needs named in SDT.",
        "PAD dimensions describe affect rather than needs in SDT."
      ],
      [
        "Two people pursue the same course for different reasons. Which construct distinguishes the motives?",
        "Autonomous versus controlled regulation",
        "Actual versus necessary truth",
        "Valence versus arousal",
        "Motivational regulation addresses why a goal is pursued.",
        "Modal truth concerns propositions, not the reasons people pursue the same goal.",
        "Affect dimensions do not specify whether motivation is autonomous or controlled."
      ],
      [
        "A goal that reflects personally endorsed interests and values illustrates what?",
        "Self-concordance",
        "Automaticity necessarily",
        "Reactive defence",
        "Self-concordance concerns alignment of goals with personally endorsed motivations.",
        "Alignment with personal values does not establish an automatic cue-response process.",
        "Self-concordance is not a threat-elicited response."
      ]
    ],
    "visual": "motives",
    "transfer": {
      "title": "Separate goal from regulation",
      "prompt": "Two students pursue the same degree. One values the work; the other fears disapproval. What differs?",
      "answer": "Goal content matches, but motivational regulation may differ. Both can have multiple reasons.",
      "boundary": "Ask about personal value and felt pressure rather than inferring motive from the goal."
    }
  },
  "Valence": {
    "title": "Mixed affect and bipolar valence",
    "refs": [
      "russell-1980",
      "larsen-2001"
    ],
    "claim": "A bipolar valence continuum locates an experience between pleasant and unpleasant. Larsen, McGraw and Cacioppo demonstrated that happiness and sadness can co-occur in some circumstances, motivating separately rated positive and negative affect in those contexts.",
    "boundary": "Separate axes are an alternative representation; they do not imply universal statistical independence. The examples are qualitative, not measurements. Mixed affect is not the same as neutrality.",
    "scenario": "A student describes leaving a beloved school.",
    "labels": [
      "Pleasant affect",
      "Unpleasant affect"
    ],
    "cases": [
      [
        "Mixed experience",
        [
          "Present",
          "Present"
        ],
        "Excitement about the future and sadness about leaving can coexist."
      ],
      [
        "Little of either",
        [
          "Low",
          "Low"
        ],
        "Little reported pleasure or displeasure differs from reporting both at once."
      ]
    ],
    "contrast": [
      "Bipolar valence",
      "One pleasant–unpleasant continuum.",
      "Bivariate affect",
      "Separate ratings of positive and negative affect.",
      "A single midpoint cannot distinguish little of either from some forms of mixed affect."
    ],
    "questions": [
      [
        "A graduate reports happiness and sadness together. Which representation can explicitly show both?",
        "Separate positive and negative affect ratings",
        "A single bipolar midpoint alone",
        "A dominance scale",
        "A bivariate display can distinguish co-occurrence from little of either.",
        "A midpoint cannot distinguish low positive and low negative affect from high levels of both.",
        "Dominance concerns felt control and does not represent coexisting positive and negative affect."
      ],
      [
        "Does separate measurement prove statistical independence?",
        "No",
        "Yes, always",
        "Only if both values are high",
        "Separate ratings permit different combinations; observed statistical association is an empirical question.",
        "Separate scales can remain statistically related.",
        "High ratings do not by themselves establish independence; independence concerns the distribution of scores."
      ],
      [
        "Is unpleasantness synonymous with high activation?",
        "No",
        "Yes",
        "Only for sadness",
        "Unpleasant affect can occur at low or high activation.",
        "An unpleasant state can have either high or low activation.",
        "Sadness can be low activation; unpleasantness alone does not define activation."
      ]
    ],
    "visual": "quadrant",
    "transfer": {
      "title": "Separate neutral from mixed affect",
      "prompt": "A person is proud of leaving home and sad about separation. Why might a single midpoint rating mislead?",
      "answer": "A bipolar midpoint may obscure coexisting positive and negative feelings. Separate ratings can represent both, though not every affect model treats them as independent.",
      "boundary": "Use the representation matching the question; avoid treating a midpoint as proof of no emotion."
    }
  },
  "Arousal": {
    "title": "Energetic and tense arousal",
    "refs": [
      "thayer-test-2002",
      "relaxation-2024",
      "arousal-domains-2025",
      "arousal-critique-2025"
    ],
    "claim": "Thayer distinguishes energetic arousal (alert–tired) from tense arousal (tense–calm). Schimmack and Reisenzein examined the distinction empirically. Subjective reports and physiological or behavioural measures are also not interchangeable.",
    "boundary": "Energy and tension are illustrative categories here, not scores. No single bodily signal necessarily establishes conscious arousal or a specific emotion.",
    "scenario": "A person prepares for an important conversation.",
    "labels": [
      "Energy",
      "Tension"
    ],
    "cases": [
      [
        "Calm alertness",
        [
          "High",
          "Low"
        ],
        "Alertness need not mean tension."
      ],
      [
        "Tense fatigue",
        [
          "Low",
          "High"
        ],
        "A tired person can still feel tense."
      ]
    ],
    "contrast": [
      "Energetic arousal",
      "Reported alertness versus fatigue.",
      "Tense arousal",
      "Reported tension versus calmness.",
      "The two can vary differently. A low-energy state does not necessarily mean relaxation."
    ],
    "questions": [
      [
        "A tired person is worried and tense. Which combination best represents Thayer’s distinction?",
        "Low energy, high tension",
        "High energy, low tension",
        "Low energy necessarily means calm",
        "Energy and tension describe different aspects of activation.",
        "The description is tired and tense, the opposite pattern on both dimensions.",
        "Low energy can coexist with tension; calm is not a logical consequence of fatigue."
      ],
      [
        "Can a heart-rate reading alone establish someone’s subjective arousal?",
        "No",
        "Yes, for every person",
        "Only if the person is seated",
        "Physiological and subjective measures can diverge.",
        "Physiology and subjective activation vary across people and contexts.",
        "Sitting does not make a physiological measure equivalent to subjective experience."
      ],
      [
        "Is arousal simply emotional unpleasantness?",
        "No, activation and valence differ",
        "Yes, all arousal is unpleasant",
        "Only energetic arousal is unpleasant",
        "Pleasant excitement and unpleasant tension can both involve activation.",
        "High activation may be experienced as pleasant, for example excitement.",
        "Energetic arousal can be pleasant or unpleasant."
      ]
    ],
    "visual": "quadrant",
    "transfer": {
      "title": "Separate alertness from tension",
      "prompt": "A client is exhausted but unable to relax before an exam. How could two arousal dimensions differ?",
      "answer": "Reported energetic arousal may be low while tension is high. Fatigue does not establish calmness.",
      "boundary": "Ask about activation and tension; physiological measures do not uniquely identify subjective experience."
    }
  },
  "Dominance": {
    "title": "Perceived control versus actual control",
    "refs": [
      "skinner-1996",
      "pad-mehrabian-1995",
      "appraisal-2019"
    ],
    "claim": "Skinner differentiates perceived control from objective control conditions and related constructs. PAD dominance is felt control. Appraisal models further differentiate controllability, available power/resources and adjustment.",
    "boundary": "A qualitative matrix is a teaching synthesis, not an assessment. Actual control is outcome- and context-specific; perceived control is not identical to self-efficacy, locus of control or entitlement to control others.",
    "scenario": "A passenger considers whether an already cancelled flight can be restored.",
    "labels": [
      "Actual control",
      "Perceived control"
    ],
    "cases": [
      [
        "Accurate low control",
        [
          "Low",
          "Low"
        ],
        "The passenger recognizes they cannot reverse the cancellation."
      ],
      [
        "Overestimated control",
        [
          "Low",
          "High"
        ],
        "Feeling in control does not create the missing opportunity to reverse the cancellation."
      ]
    ],
    "contrast": [
      "Perceived control",
      "Belief or experience of being able to influence a specified outcome.",
      "Actual control",
      "Real opportunity or capacity to influence that outcome under the specified conditions.",
      "One may alter the next travel plan without controlling the already cancelled flight. Define the outcome first."
    ],
    "questions": [
      [
        "A client feels able to change a policy they cannot influence. Which distinction applies?",
        "Perceived versus actual control",
        "Valence versus activation",
        "Ideal versus actual world truth",
        "The experience of influence differs from the objective opportunity to influence the specified outcome.",
        "The mismatch concerns controllability rather than pleasantness or activation.",
        "The mismatch is between belief and real opportunity, not a modal truth classification."
      ],
      [
        "What does PAD dominance describe?",
        "Felt control",
        "Objective social rank",
        "Moral worth",
        "Dominance in PAD is a dimension of subjective affective experience.",
        "Objective rank can differ from a person’s felt control.",
        "A rating of felt control is not a moral evaluation."
      ],
      [
        "A person cannot change a cancellation but can make another plan. Which appraisal is still relevant?",
        "Resources for coping and adjustment",
        "Proof the original event can be reversed",
        "Necessarily high objective control of the original event",
        "Adaptation and influence over a different outcome are not the same as reversing the original event.",
        "Coping with a cancellation does not make the original event reversible.",
        "Control of one’s response differs from control over the original cancellation."
      ]
    ],
    "visual": "quadrant",
    "transfer": {
      "title": "Specify the outcome under control",
      "prompt": "A train is cancelled. A passenger can choose another route but cannot reverse the cancellation. What is controllable?",
      "answer": "The cancelled service is outside their control; the next travel decision may be controllable. Perceived and actual control may differ for either outcome.",
      "boundary": "Define the target outcome before comparing control."
    }
  },
  "Intentional": {
    "title": "Implementation intentions",
    "refs": [
      "implementation-intentions",
      "sheeran-webb-2016"
    ],
    "claim": "Gollwitzer distinguishes a goal intention from an implementation intention, an if–then plan linking a situational cue to a specified response. Research examines its contribution to goal attainment.",
    "boundary": "An if–then plan can support enactment but does not guarantee success. The action process can be revised through feedback; it is not a universal fixed sequence.",
    "scenario": "A student wants to practise counselling skills regularly.",
    "labels": [
      "Goal intention",
      "Cue (if)",
      "Response (then)"
    ],
    "cases": [
      [
        "General goal",
        [
          "Practise skills",
          "Not specified",
          "Not specified"
        ],
        "The outcome is selected but the enactment cue and response have not been planned."
      ],
      [
        "Implementation plan",
        [
          "Practise skills",
          "After class",
          "Review one case"
        ],
        "The cue and response specify how the intended action can be initiated."
      ]
    ],
    "contrast": [
      "Goal intention",
      "The outcome or action a person intends to accomplish.",
      "Implementation intention",
      "A conditional plan identifying a cue and response.",
      "“I intend to study” differs from “If class ends, I will review one case.”"
    ],
    "questions": [
      [
        "Which is an implementation intention?",
        "If I finish lunch, I will review one case",
        "I value studying",
        "I hope to study more",
        "The conditional plan specifies a cue and a response.",
        "Valuing an activity gives a reason but does not specify a cue-linked response.",
        "A general goal lacks the concrete if–then link."
      ],
      [
        "Does an implementation intention guarantee goal attainment?",
        "No",
        "Yes, if written down",
        "Yes, if the goal matters",
        "Plans support enactment but resources, opportunities and changing circumstances still matter.",
        "Writing a plan may help execution but cannot guarantee the cue, opportunity or response.",
        "Importance of a goal does not guarantee successful execution."
      ],
      [
        "A plan fails when a cue changes. What is a reasonable next action?",
        "Revise the cue or response in light of feedback",
        "Conclude the goal is impossible",
        "Assume motivation was absent",
        "Goal-directed action can use feedback to adjust plans.",
        "A failed cue is evidence to revise the plan, not proof the goal is impossible.",
        "A changed cue does not establish that motivation was absent."
      ]
    ],
    "visual": "ifthen",
    "transfer": {
      "title": "Translate a goal into a cue-linked plan",
      "prompt": "A learner intends to practise counselling skills. Make the intention more actionable.",
      "answer": "If the Wednesday class ends, I will rehearse one reflection with my study partner for five minutes. The plan links a cue and an action.",
      "boundary": "A cue-linked plan supports but does not guarantee enactment; adapt if barriers arise."
    }
  },
  "Habitual": {
    "title": "Context-dependent habit learning",
    "refs": [
      "wood-runger-2016",
      "wood-neal-2007",
      "bouton-2021"
    ],
    "claim": "Wood and Rünger describe habits as learned context–response associations that can develop while pursuing goals through repeated performance in recurring contexts. Habitual responses and deliberate goal pursuit can interact.",
    "boundary": "Repetition alone does not prove automaticity; habit strength and outcome sensitivity require appropriate measurement. The illustration is not a learning curve or a timetable for habit formation.",
    "scenario": "A person checks their phone after sitting at their usual desk.",
    "labels": [
      "Context cue",
      "Learned response",
      "Current goal"
    ],
    "cases": [
      [
        "Familiar context",
        [
          "Sits at usual desk",
          "Checks phone",
          "Focus on reading"
        ],
        "A recurring context may elicit a practiced response even when it competes with the current goal."
      ],
      [
        "Changed context",
        [
          "Works at library",
          "Response less cued",
          "Focus on reading"
        ],
        "Changing the context can reduce familiar cues, but does not guarantee that the habit disappears."
      ]
    ],
    "contrast": [
      "Repetition",
      "Repeated performance, a possible learning condition.",
      "Automaticity",
      "A response tendency with reduced deliberate effort in context.",
      "Repetition can promote habit formation; observing repetition alone is not proof of automaticity."
    ],
    "questions": [
      [
        "Which pairing best captures context–response habit learning?",
        "A familiar cue and a repeatedly performed response",
        "An emotion and an unrelated moral judgment",
        "A necessary proposition and its negation",
        "Habit research emphasizes context-linked responding developed through repetition.",
        "An unrelated moral judgment and emotion do not form the relevant repeated context–response pairing.",
        "A logical relation is not a learning history."
      ],
      [
        "Can changing a familiar setting affect habit expression?",
        "Yes, by altering cues",
        "No, habits are entirely independent of context",
        "Only after a fixed number of days",
        "Context can influence the expression of learned responses.",
        "Contextual cues are central to many habits.",
        "There is no universal fixed-day threshold for context effects."
      ],
      [
        "Does doing an action many times prove it is habitual?",
        "No, repetition alone is insufficient",
        "Yes, any repetition is automaticity",
        "Yes, if done on consecutive days",
        "Repeated deliberate behaviour can remain goal-directed; automaticity needs appropriate evidence.",
        "Repetition provides opportunities for learning, but automatic cue-dependent responding needs separate evidence.",
        "Consecutive-day repetition is not by itself a measure of automaticity."
      ]
    ],
    "visual": "habit",
    "transfer": {
      "title": "Separate repetition from automaticity",
      "prompt": "Someone has read a book at 9 p.m. for five nights, using an alarm. Is the action necessarily habitual?",
      "answer": "No. Repetition and a stable cue can support learning, but deliberate alarm-following does not establish automaticity.",
      "boundary": "Assess whether the cue elicits action with reduced deliberate effort rather than counting repetitions alone."
    }
  },
  "Reactive": {
    "title": "Defensive responding and conscious fear",
    "refs": [
      "ledoux-2014",
      "appraisal-2019"
    ],
    "claim": "LeDoux distinguishes defensive responses to threats from the processes that produce conscious fear. Appraisal accounts also examine how meaning relates to emotional response components.",
    "boundary": "Orienting, approach and defence are overlapping teaching lenses, not a fixed sequence or complete taxonomy. Defensive responding does not by itself establish that conscious fear is present.",
    "scenario": "A sudden loud noise occurs in a classroom.",
    "labels": [
      "Cue",
      "Observable response",
      "Reported experience"
    ],
    "cases": [
      [
        "Startle with fear",
        [
          "Sudden sound",
          "Flinches",
          "Reports fear"
        ],
        "A protective response and reported fear can co-occur."
      ],
      [
        "Startle without fear",
        [
          "Sudden sound",
          "Flinches",
          "Reports surprise"
        ],
        "The same visible response need not establish the same conscious experience."
      ]
    ],
    "contrast": [
      "Defensive responding",
      "Protective behaviour or bodily response to threat-related cues.",
      "Conscious fear",
      "Subjective experience of being afraid.",
      "An observable defensive response alone does not establish conscious fear. Ask about the experience instead of inferring it from movement alone."
    ],
    "questions": [
      [
        "A person flinches after a loud noise. What can that observation alone establish?",
        "An observable response occurred",
        "The person definitely experienced fear",
        "The person intentionally chose every movement",
        "Behaviour is observable; subjective fear requires additional evidence.",
        "A flinch does not establish the person’s conscious feeling.",
        "The observable response does not demonstrate deliberate choice of every movement."
      ],
      [
        "Can orienting and defensive responding occur in the same episode?",
        "Yes, they are not exclusive categories",
        "No, only one mode is possible",
        "Only if every response is deliberate",
        "The project’s lenses can overlap and do not define a rigid sequence.",
        "The two processes can occur together or in sequence.",
        "Orienting or defensive responses need not be deliberate."
      ],
      [
        "Which distinction is central to LeDoux’s account?",
        "Threat-elicited defence versus conscious fear",
        "Pleasantness versus moral value",
        "Desire versus necessary truth",
        "LeDoux separates defensive survival responses from the processes generating conscious fear.",
        "This distinction concerns conscious experience and defensive responding, not moral evaluation.",
        "Desire and modal truth are unrelated to this distinction."
      ]
    ],
    "visual": "reactive",
    "transfer": {
      "title": "Separate defensive response from felt fear",
      "prompt": "A person startles at a door slam but reports annoyance rather than fear. What does the startle establish?",
      "answer": "A reactive bodily or behavioural response occurred. It does not establish a particular conscious emotion; the report provides separate evidence.",
      "boundary": "Do not infer fear solely from observable defence; distinguish subjective report and physiology."
    }
  }
};


