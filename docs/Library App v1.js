

const QUESTION_BY_SG={1046:1,169:2,361:3,679:4,1051:5,1095:6};
const LIBRARY_DRAWINGS = [...LIBRARY_OTHER_DRAWINGS, ...LIBRARY_PEOPLE_DRAWINGS, ...LIBRARY_FEEDBACK_DRAWINGS]
  .sort((a, b) => a[0] - b[0]).map(([, item]) => item);
const ITEMS = LIBRARY_DRAWINGS.map(item => ({...item, migrated: true}));
// Show authored Feedback only. Generated blank Option A-D frames are unfinished scaffolds,
// not teaching cards; keeping them out of the visible catalogue prevents duplicate outlines.
// The blank SVG source files remain on disk until a separate, verified cleanup is authorised.
ITEMS.push(...LIBRARY_FEEDBACK);
// Generated, revision-tracked Triangle exports are read-only mirrors of ICC-System.
// Identity is stable across export revisions and across multiple category tabs.
if(typeof TRIANGLE_COMPONENT_EXPORTS!=='undefined')ITEMS.push(...TRIANGLE_COMPONENT_EXPORTS.map(record=>({...record,migrated:true})));
// Keep Combined People layouts together by their question, preserving their order within each question.
const combinedPositions=[];
ITEMS.forEach((item,index)=>{if(/combined-people|people-by-question/i.test(item.file))combinedPositions.push(index)});
const combinedByQuestion=combinedPositions.map(index=>ITEMS[index]).sort((a,b)=>{
  const number=item=>{const value=Array.isArray(item.questions)&&item.questions.length===1?Number(item.questions[0]):Number(item.file.match(/q(\d+)(?:[-_.]|$)/i)?.[1]);return Number.isFinite(value)&&value>0?value:Infinity};
  return number(a)-number(b) || (a.file==='combined-people-q2-front-runner.svg'?-1:b.file==='combined-people-q2-front-runner.svg'?1:0);
});
combinedPositions.forEach((index,i)=>{ITEMS[index]=combinedByQuestion[i]});
// Load the current titled-card revision instead of a stale browser-cached SVG.
for(const item of ITEMS)if(item.bookQuestion&&item.sourceUrl)item.sourceUrl+=(item.sourceUrl.includes('?')?'&':'?')+'v=707-concepts-1';
const TABS=[
  ...[1,2,3,4,5,6].map(n=>({id:'q'+n,label:'Question '+n})),
  {id:'feedback',label:'Feedback'},
  {id:'answers',label:'All Answers'},
  {id:'etymology',label:'Etymology'},
  {id:'theory',label:'Theory and Concepts'},
  {id:'knowledge-sources',label:'Original Knowledge Sources'},
  {id:'people',label:'People'},
  {id:'combined-people',label:'Combined People'},
  {id:'triangle-learn',label:'Triangle Learn'},
  {id:'triangle-explore',label:'Triangle Explore'},
  {id:'triangle-etymology',label:'Triangle Etymology'},
  {id:'triangle-people',label:'Triangle People'},
  {id:'triangle-terminal',label:'Triangle · Terminal Objects'},
  {id:'triangle-lines',label:'Triangle · Lines & Artwork'},
  {id:'triangle-ends',label:'Triangle · Ends'},
  {id:'triangle-transitions',label:'Triangle · Transitions'},
  {id:'triangle-layers',label:'Triangle · Shapes & Layers'},
  {id:'triangle-labels',label:'Triangle · Labels & Colours'}
];
// 3D objects have their own navigation namespace. SVG exports remain in Drawing views.
const OBJECT3D_TABS=[
  {id:'3d-terminal',label:'Terminal Objects'},
  {id:'3d-lines',label:'Lines & Artwork'},
  {id:'3d-ends',label:'Ends'},
  {id:'3d-transitions',label:'Transitions'},
  {id:'3d-layers',label:'Shapes & Layers'},
  {id:'3d-labels',label:'Labels & Colours'}
];
let active='combined-people';
const SOURCE_ID_RENAMES= {
  "001_ref-first-six-questions-feedback-v1-q1-feedback-a.svg": "crisis-intervention-feedback-q1.svg",
  "002_ref-first-six-questions-feedback-v1-q1-feedback-b.svg": "role-conversion-feedback-q1.svg",
  "003_ref-first-six-questions-feedback-v1-q1-feedback-c.svg": "direct-referral-feedback-q1.svg",
  "004_ref-first-six-questions-feedback-v1-q1-feedback-d.svg": "written-consent-feedback-q1.svg",
  "005_ref-first-six-questions-feedback-v1-q4-feedback-a.svg": "sem-feedback-q4.svg",
  "006_ref-first-six-questions-feedback-v1-q4-feedback-b.svg": "population-fit-feedback-q4.svg",
  "007_ref-first-six-questions-feedback-v1-q4-feedback-c.svg": "social-loafing-feedback-q4.svg",
  "008_ref-first-six-questions-feedback-v1-q4-feedback-d.svg": "norm-sample-feedback-q4.svg",
  "009_ref-first-six-questions-feedback-v1-q5-feedback-a.svg": "authoritative-feedback-q5.svg",
  "010_ref-first-six-questions-feedback-v1-q5-feedback-b.svg": "authoritarian-feedback-q5.svg",
  "011_ref-first-six-questions-feedback-v1-q5-feedback-c.svg": "permissive-feedback-q5.svg",
  "012_ref-first-six-questions-feedback-v1-q5-feedback-d.svg": "nonpunitive-feedback-q5.svg",
  "013_ref-first-six-questions-feedback-v1-q3-feedback-a.svg": "empty-chair-technique-feedback-q3.svg",
  "014_ref-first-six-questions-feedback-v1-q3-feedback-b.svg": "ego-state-analysis-feedback-q3.svg",
  "015_ref-first-six-questions-feedback-v1-q3-feedback-c.svg": "contracting-feedback-q3.svg",
  "016_ref-first-six-questions-feedback-v1-q3-feedback-d.svg": "assertiveness-training-feedback-q3.svg",
  "017_ref-first-six-questions-feedback-v1-q6-feedback-a.svg": "reality-therapy-feedback-q6.svg",
  "018_ref-first-six-questions-feedback-v1-q6-feedback-b.svg": "rebt-feedback-q6.svg",
  "019_ref-first-six-questions-feedback-v1-q6-feedback-c.svg": "dbt-feedback-q6.svg",
  "020_ref-first-six-questions-feedback-v1-q6-feedback-d.svg": "systematic-desensitisation-feedback-q6.svg",
  "021_ref-first-six-questions-feedback-v1-q2-feedback-a.svg": "a-legal-history-feedback-q2.svg",
  "022_ref-first-six-questions-feedback-v1-q2-feedback-b.svg": "b-etic-comparison-feedback-q2.svg",
  "023_ref-first-six-questions-feedback-v1-q2-feedback-c.svg": "c-rational-behaviour-therapy-feedback-q2.svg",
  "024_ref-first-six-questions-feedback-v1-q2-feedback-d.svg": "d-emic-perspective-feedback-q2.svg",
  "025_ref-first-six-questions-all-answers-v1-q1-all-answers.svg": "supervisory-boundaries-and-independent-counselling-all-answers-q1.svg",
  "026_ref-first-six-questions-all-answers-v1-q4-all-answers.svg": "kinds-of-information-all-answers-q4.svg",
  "027_ref-first-six-questions-all-answers-v1-q5-all-answers.svg": "parenting-styles-all-answers-q5.svg",
  "028_ref-first-six-questions-all-answers-v1-q3-all-answers.svg": "find-common-therapeutic-ground-all-answers-q3.svg",
  "029_ref-first-six-questions-all-answers-v1-q6-all-answers.svg": "therapeutic-approaches-and-a-distinct-technique-all-answers-q6.svg",
  "030_ref-first-six-questions-all-answers-v1-q2-all-answers.svg": "emic-vs-etic-all-answers-q2.svg",
  "031_ref-first-six-questions-v1-q1-etymology-counselling-svg.svg": "counselling-etymology-q1.svg",
  "032_ref-first-six-questions-v1-q1-etymology-supervisor-svg.svg": "supervisor-etymology-q1.svg",
  "033_ref-first-six-questions-v1-q4-2-term-0.svg": "error-etymology-q4.svg",
  "034_ref-first-six-questions-v1-q4-2-term-1.svg": "measurement-etymology-q4.svg",
  "035_ref-study-guide-additional-visuals-v1-sg-679-etymology-1.svg": "standard-error-of-measurement-etymology-q4.svg",
  "036_ref-study-guide-additional-visuals-v1-sg-679-etymology-3.svg": "score-etymology-q4.svg",
  "037_ref-study-guide-additional-visuals-v1-sg-679-etymology-4.svg": "norming-etymology-q4.svg",
  "038_ref-study-guide-additional-visuals-v1-sg-679-etymology-5.svg": "loafing-etymology-q4.svg",
  "039_ref-first-six-questions-v1-q5-2-term-0.svg": "authority-etymology-q5.svg",
  "040_ref-first-six-questions-v1-q5-2-term-1.svg": "permission-etymology-q5.svg",
  "041_ref-study-guide-additional-visuals-v1-sg-1051-etymology-1.svg": "parenting-etymology-q5.svg",
  "042_ref-study-guide-additional-visuals-v1-sg-1051-etymology-2.svg": "typology-etymology-q5.svg",
  "043_ref-study-guide-additional-visuals-v1-sg-1051-etymology-3.svg": "parent-etymology-q5.svg",
  "044_ref-study-guide-additional-visuals-v1-sg-1051-etymology-4.svg": "authoritative-etymology-q5.svg",
  "045_ref-study-guide-additional-visuals-v1-sg-1051-etymology-5.svg": "authoritarian-etymology-q5.svg",
  "046_ref-study-guide-additional-visuals-v1-sg-1051-etymology-7.svg": "nonpunitive-etymology-q5.svg",
  "047_ref-first-six-questions-v1-q3-2-term-0.svg": "transaction-etymology-q3.svg",
  "048_ref-first-six-questions-v1-q3-2-term-1.svg": "contract-etymology-q3.svg",
  "049_ref-study-guide-additional-visuals-v1-sg-361-etymology-1.svg": "behaviorist-etymology-q3.svg",
  "050_ref-study-guide-additional-visuals-v1-sg-361-etymology-2.svg": "conference-etymology-q3.svg",
  "051_ref-study-guide-additional-visuals-v1-sg-361-etymology-3.svg": "technique-etymology-q3.svg",
  "052_ref-study-guide-additional-visuals-v1-sg-361-etymology-4.svg": "ego-state-analysis-etymology-q3.svg",
  "053_ref-study-guide-additional-visuals-v1-sg-361-etymology-5.svg": "contracting-etymology-q3.svg",
  "054_ref-study-guide-additional-visuals-v1-sg-361-etymology-6.svg": "formal-etymology-q3.svg",
  "055_ref-study-guide-additional-visuals-v1-sg-361-etymology-7.svg": "assertiveness-etymology-q3.svg",
  "056_ref-study-guide-additional-visuals-v1-sg-361-etymology-8.svg": "training-etymology-q3.svg",
  "057_ref-first-six-questions-v1-q6-2-term-0.svg": "dialectic-etymology-q6.svg",
  "058_ref-first-six-questions-v1-q6-2-term-1.svg": "desensitisation-etymology-q6.svg",
  "059_ref-study-guide-additional-visuals-v1-sg-1095-etymology-1.svg": "dialectical-behavioral-therapy-etymology-q6.svg",
  "060_ref-study-guide-additional-visuals-v1-sg-1095-etymology-2.svg": "rational-emotive-etymology-q6.svg",
  "061_ref-study-guide-additional-visuals-v1-sg-1095-etymology-3.svg": "reality-etymology-q6.svg",
  "062_ref-study-guide-additional-visuals-v1-sg-1095-etymology-4.svg": "choice-etymology-q6.svg",
  "063_ref-study-guide-additional-visuals-v1-sg-1095-etymology-5.svg": "theory-etymology-q6.svg",
  "064_ref-study-guide-additional-visuals-v1-sg-1095-etymology-6.svg": "systemic-etymology-q6.svg",
  "065_ref-first-six-questions-v1-q2-2-term-0.svg": "emic-etymology-q2.svg",
  "066_ref-first-six-questions-v1-q2-2-term-1.svg": "etic-etymology-q2.svg",
  "067_ref-study-guide-additional-visuals-v1-sg-169-etymology-1.svg": "multicultural-etymology-q2.svg",
  "068_ref-first-six-questions-knowledge-v1-q1-primary-svg.svg": "clinical-supervision-knowledge-q1.svg",
  "069_ref-first-six-questions-knowledge-v1-q4-primary-svg.svg": "standard-error-of-measurement-sem-knowledge-q4.svg",
  "070_ref-study-guide-additional-visuals-v1-sg-679-knowledge-sem-f.svg": "the-family-tree-of-sem-knowledge-q4.svg",
  "071_ref-first-six-questions-knowledge-v1-q5-primary-svg.svg": "demandingness-knowledge-q5.svg",
  "072_ref-first-six-questions-knowledge-v1-q3-primary-svg.svg": "contracting-knowledge-q3.svg",
  "073_ref-first-six-questions-knowledge-v1-q6-primary-svg.svg": "dbt-knowledge-q6.svg",
  "074_ref-first-six-questions-knowledge-v1-q2-primary-svg.svg": "pike-1954-knowledge-q2.svg",
  "075_ref-first-six-questions-v1-q1-people-family-tree.svg": "professional-boundaries-people-q1.svg",
  "076_ref-first-six-questions-v1-q4-5-people.svg": "psychological-measurement-people-q4.svg",
  "077_ref-first-six-questions-v1-q5-5-people.svg": "diana-baumrind-19272018-people-q5.svg",
  "078_ref-first-six-questions-v1-q3-5-people.svg": "therapeutic-approaches-people-q3.svg",
  "079_ref-first-six-questions-v1-q6-5-people.svg": "behavioural-cognitive-therapies-people-q6.svg",
  "080_ref-first-six-questions-v1-q2-5-people.svg": "emic-etic-distinction-people-q2.svg",
  "081_ref-triangle-visuals-root-svg.svg": "thoughts-feelings-and-behaviours-triangle.svg",
  "082_ref-triangle-visuals-thoughts-svg.svg": "is-ought-and-want-one-situation-three-kinds-of-thoughts-triangle.svg",
  "083_ref-triangle-visuals-ought-svg.svg": "be-do-and-reason-triangle.svg",
  "084_ref-ought-learning-visuals-v1-ought-1-svg.svg": "ought-the-four-and-the-twelve-triangle.svg",
  "085_ref-ought-learning-visuals-v1-ought-2-svg.svg": "the-four-four-questions-triangle.svg",
  "086_ref-ought-learning-visuals-v1-ought-4-svg.svg": "root-normative-grammar-triangle.svg",
  "087_ref-ought-learning-visuals-v1-ought-5-svg.svg": "equivalence-closure-triangle.svg",
  "088_ref-ought-learning-visuals-v1-ought-6-svg.svg": "fresh-root-invariance-triangle.svg",
  "089_ref-ought-learning-visuals-v1-ought-7-svg.svg": "quotient-image-triangle.svg",
  "090_ref-ought-learning-visuals-v1-ought-3-svg.svg": "the-twelve-four-frameworks-three-targets-triangle.svg",
  "091_ref-ought-learning-visuals-v1-ought-group-be-svg.svg": "the-twelve-ought-to-be-triangle.svg",
  "092_ref-ought-learning-visuals-v1-ought-8-svg.svg": "sdl-ought-to-be-triangle.svg",
  "093_ref-ought-learning-visuals-v1-ought-11-svg.svg": "g3sdl-ought-to-be-triangle.svg",
  "094_ref-ought-learning-visuals-v1-ought-14-svg.svg": "hortystit-ought-to-be-triangle.svg",
  "095_ref-ought-learning-visuals-v1-ought-17-svg.svg": "watkins-ought-to-be-triangle.svg",
  "096_ref-ought-learning-visuals-v1-ought-group-do-svg.svg": "the-twelve-ought-to-do-triangle.svg",
  "097_ref-ought-learning-visuals-v1-ought-9-svg.svg": "sdl-ought-to-do-triangle.svg",
  "098_ref-ought-learning-visuals-v1-ought-12-svg.svg": "g3sdl-ought-to-do-triangle.svg",
  "099_ref-ought-learning-visuals-v1-ought-15-svg.svg": "hortystit-ought-to-do-triangle.svg",
  "100_ref-ought-learning-visuals-v1-ought-18-svg.svg": "watkins-ought-to-do-triangle.svg",
  "101_ref-ought-learning-visuals-v1-ought-group-reason-svg.svg": "the-twelve-reason-sensitive-triangle.svg",
  "102_ref-ought-learning-visuals-v1-ought-10-svg.svg": "sdl-reason-sensitive-triangle.svg",
  "103_ref-ought-learning-visuals-v1-ought-13-svg.svg": "g3sdl-reason-sensitive-triangle.svg",
  "104_ref-ought-learning-visuals-v1-ought-16-svg.svg": "hortystit-reason-sensitive-triangle.svg",
  "105_ref-ought-learning-visuals-v1-ought-19-svg.svg": "watkins-reason-sensitive-triangle.svg",
  "106_ref-triangle-visuals-is-svg.svg": "actuality-possibility-and-necessity-triangle.svg",
  "107_ref-triangle-visuals-want-svg.svg": "desire-goal-and-value-triangle.svg",
  "108_ref-triangle-visuals-feelings-svg.svg": "valence-arousal-and-dominance-triangle.svg",
  "109_ref-triangle-visuals-valence-svg.svg": "valence-two-dimensional-models-comparison-candidate-triangle.svg",
  "110_ref-triangle-visuals-dominance-svg.svg": "dominance-contexts-of-perceived-agency-triangle.svg",
  "111_ref-triangle-visuals-arousal-svg.svg": "arousal-activation-and-measurement-review-candidate-2-triangle.svg",
  "112_ref-triangle-visuals-behaviours-svg.svg": "intentional-habitual-and-reactive-triangle.svg",
  "113_ref-triangle-visuals-intentional-svg.svg": "choice-planning-and-execution-triangle.svg",
  "114_ref-triangle-visuals-habitual-svg.svg": "context-repetition-and-automaticity-triangle.svg",
  "115_ref-triangle-visuals-reactive-svg.svg": "orienting-approach-and-defence-triangle.svg",
  "116_ref-study-guide-additional-visuals-v1-sg-1051-compare-parent.svg": "demandingness-structure-compare-q5.svg"
};
const CANONICAL_NAMES= {
  "crisis-intervention-feedback-q1.svg": "Purple Book 1046 - Crisis Intervention - Feedback.svg",
  "role-conversion-feedback-q1.svg": "Purple Book 1046 - Role Conversion - Feedback.svg",
  "direct-referral-feedback-q1.svg": "Purple Book 1046 - Direct Referral - Feedback.svg",
  "written-consent-feedback-q1.svg": "Purple Book 1046 - Written Consent - Feedback.svg",
  "sem-feedback-q4.svg": "Purple Book 679 - Standard Error of Measurement (SEM) - Feedback.svg",
  "population-fit-feedback-q4.svg": "Purple Book 679 - Population Fit - Feedback.svg",
  "social-loafing-feedback-q4.svg": "Purple Book 679 - Social Loafing - Feedback.svg",
  "norm-sample-feedback-q4.svg": "Purple Book 679 - Norm Sample - Feedback.svg",
  "authoritative-feedback-q5.svg": "Purple Book 1051 - Authoritative - Feedback.svg",
  "authoritarian-feedback-q5.svg": "Purple Book 1051 - Authoritarian - Feedback.svg",
  "permissive-feedback-q5.svg": "Purple Book 1051 - Permissive - Feedback.svg",
  "nonpunitive-feedback-q5.svg": "Purple Book 1051 - Nonpunitive - Feedback.svg",
  "empty-chair-technique-feedback-q3.svg": "Purple Book 361 - Empty-Chair Technique - Feedback.svg",
  "ego-state-analysis-feedback-q3.svg": "Purple Book 361 - Ego-State Analysis - Feedback.svg",
  "contracting-feedback-q3.svg": "Purple Book 361 - Contracting - Feedback.svg",
  "assertiveness-training-feedback-q3.svg": "Purple Book 361 - Assertiveness Training - Feedback.svg",
  "reality-therapy-feedback-q6.svg": "Purple Book 1095 - Reality Therapy - Feedback.svg",
  "rebt-feedback-q6.svg": "Purple Book 1095 - REBT - Feedback.svg",
  "dbt-feedback-q6.svg": "Purple Book 1095 - DBT - Feedback.svg",
  "systematic-desensitisation-feedback-q6.svg": "Purple Book 1095 - Systematic Desensitisation - Feedback.svg",
  "a-legal-history-feedback-q2.svg": "Purple Book 169 - Legal History - Feedback.svg",
  "b-etic-comparison-feedback-q2.svg": "Purple Book 169 - Etic Comparison - Feedback.svg",
  "c-rational-behaviour-therapy-feedback-q2.svg": "Purple Book 169 - Rational Behaviour Therapy - Feedback.svg",
  "d-emic-perspective-feedback-q2.svg": "Purple Book 169 - Emic Perspective - Feedback.svg",
  "supervisory-boundaries-and-independent-counselling-all-answers-q1.svg": "all-answers-q1-supervisory-boundaries-and-independent-counselling.svg",
  "kinds-of-information-all-answers-q4.svg": "all-answers-q4-kinds-of-information.svg",
  "parenting-styles-all-answers-q5.svg": "all-answers-q5-parenting-styles.svg",
  "find-common-therapeutic-ground-all-answers-q3.svg": "all-answers-q3-find-common-therapeutic-ground.svg",
  "therapeutic-approaches-and-a-distinct-technique-all-answers-q6.svg": "all-answers-q6-therapeutic-approaches-and-a-distinct-technique.svg",
  "emic-vs-etic-all-answers-q2.svg": "all-answers-q2-emic-vs-etic.svg",
  "counselling-etymology-q1.svg": "counselling-etymology.svg",
  "supervisor-etymology-q1.svg": "supervisor-etymology.svg",
  "error-etymology-q4.svg": "error-etymology.svg",
  "measurement-etymology-q4.svg": "measurement-etymology.svg",
  "standard-error-of-measurement-etymology-q4.svg": "standard-error-of-measurement-etymology.svg",
  "score-etymology-q4.svg": "score-etymology.svg",
  "norming-etymology-q4.svg": "norming-etymology.svg",
  "loafing-etymology-q4.svg": "social-loafing-etymology.svg",
  "authority-etymology-q5.svg": "authority-etymology.svg",
  "permission-etymology-q5.svg": "permit-etymology.svg",
  "parenting-etymology-q5.svg": "parenting-etymology.svg",
  "typology-etymology-q5.svg": "typology-etymology.svg",
  "parent-etymology-q5.svg": "parent-etymology.svg",
  "authoritative-etymology-q5.svg": "authoritative-etymology.svg",
  "authoritarian-etymology-q5.svg": "authoritarian-etymology.svg",
  "nonpunitive-etymology-q5.svg": "nonpunitive-etymology.svg",
  "transaction-etymology-q3.svg": "transaction-etymology.svg",
  "contract-etymology-q3.svg": "contract-etymology.svg",
  "behaviorist-etymology-q3.svg": "behaviorist-etymology.svg",
  "conference-etymology-q3.svg": "conference-etymology.svg",
  "technique-etymology-q3.svg": "technique-etymology.svg",
  "ego-state-analysis-etymology-q3.svg": "ego-state-analysis-etymology.svg",
  "contracting-etymology-q3.svg": "contracting-etymology.svg",
  "formal-etymology-q3.svg": "formal-etymology.svg",
  "assertiveness-etymology-q3.svg": "assertiveness-etymology.svg",
  "training-etymology-q3.svg": "training-etymology.svg",
  "dialectic-etymology-q6.svg": "dialectic-etymology.svg",
  "desensitisation-etymology-q6.svg": "sensation-etymology.svg",
  "dialectical-behavioral-therapy-etymology-q6.svg": "dialectical-behavioral-therapy-etymology.svg",
  "rational-emotive-etymology-q6.svg": "rational-emotive-behaviour-therapy-etymology.svg",
  "reality-etymology-q6.svg": "reality-etymology.svg",
  "choice-etymology-q6.svg": "choice-etymology.svg",
  "theory-etymology-q6.svg": "theory-etymology.svg",
  "systemic-etymology-q6.svg": "systemic-etymology.svg",
  "emic-etymology-q2.svg": "emic-etymology.svg",
  "etic-etymology-q2.svg": "etic-etymology.svg",
  "multicultural-etymology-q2.svg": "multicultural-etymology.svg",
  "clinical-supervision-knowledge-q1.svg": "clinical-supervision-knowledge.svg",
  "standard-error-of-measurement-sem-knowledge-q4.svg": "standard-error-of-measurement-knowledge.svg",
  "the-family-tree-of-sem-knowledge-q4.svg": "sem-family-tree-knowledge.svg",
  "demandingness-knowledge-q5.svg": "parenting-styles-matrix-knowledge.svg",
  "contracting-knowledge-q3.svg": "shared-therapeutic-contracting-knowledge.svg",
  "dbt-knowledge-q6.svg": "dialectical-behavior-therapy-knowledge.svg",
  "pike-1954-knowledge-q2.svg": "emic-and-etic-distinction-knowledge.svg",
  "professional-boundaries-people-q1.svg": "professional-boundaries-people.svg",
  "psychological-measurement-people-q4.svg": "psychological-measurement-people.svg",
  "diana-baumrind-19272018-people-q5.svg": "parenting-researchers-people.svg",
  "therapeutic-approaches-people-q3.svg": "therapeutic-approaches-people.svg",
  "behavioural-cognitive-therapies-people-q6.svg": "behavioural-and-cognitive-therapies-people.svg",
  "emic-etic-distinction-people-q2.svg": "emic-and-etic-researchers-people.svg",
  "thoughts-feelings-and-behaviours-triangle.svg": "triangle-explore-thoughts-feelings-behaviours.svg",
  "is-ought-and-want-one-situation-three-kinds-of-thoughts-triangle.svg": "triangle-explore-is-ought-want.svg",
  "be-do-and-reason-triangle.svg": "triangle-explore-be-do-reason.svg",
  "ought-the-four-and-the-twelve-triangle.svg": "triangle-learn-ought-four-and-twelve.svg",
  "the-four-four-questions-triangle.svg": "triangle-learn-four-questions.svg",
  "root-normative-grammar-triangle.svg": "triangle-learn-root-normative-grammar.svg",
  "equivalence-closure-triangle.svg": "triangle-learn-equivalence-closure.svg",
  "fresh-root-invariance-triangle.svg": "triangle-learn-fresh-root-invariance.svg",
  "quotient-image-triangle.svg": "triangle-learn-quotient-image.svg",
  "the-twelve-four-frameworks-three-targets-triangle.svg": "triangle-learn-twelve-frameworks-three-targets.svg",
  "the-twelve-ought-to-be-triangle.svg": "triangle-learn-twelve-ought-to-be.svg",
  "sdl-ought-to-be-triangle.svg": "triangle-learn-sdl-ought-to-be.svg",
  "g3sdl-ought-to-be-triangle.svg": "triangle-learn-g3sdl-ought-to-be.svg",
  "hortystit-ought-to-be-triangle.svg": "triangle-learn-horty-stit-ought-to-be.svg",
  "watkins-ought-to-be-triangle.svg": "triangle-learn-watkins-ought-to-be.svg",
  "the-twelve-ought-to-do-triangle.svg": "triangle-learn-twelve-ought-to-do.svg",
  "sdl-ought-to-do-triangle.svg": "triangle-learn-sdl-ought-to-do.svg",
  "g3sdl-ought-to-do-triangle.svg": "triangle-learn-g3sdl-ought-to-do.svg",
  "hortystit-ought-to-do-triangle.svg": "triangle-learn-horty-stit-ought-to-do.svg",
  "watkins-ought-to-do-triangle.svg": "triangle-learn-watkins-ought-to-do.svg",
  "the-twelve-reason-sensitive-triangle.svg": "triangle-learn-twelve-reason-sensitive.svg",
  "sdl-reason-sensitive-triangle.svg": "triangle-learn-sdl-reason-sensitive.svg",
  "g3sdl-reason-sensitive-triangle.svg": "triangle-learn-g3sdl-reason-sensitive.svg",
  "hortystit-reason-sensitive-triangle.svg": "triangle-learn-horty-stit-reason-sensitive.svg",
  "watkins-reason-sensitive-triangle.svg": "triangle-learn-watkins-reason-sensitive.svg",
  "actuality-possibility-and-necessity-triangle.svg": "triangle-explore-actuality-possibility-and-necessity.svg",
  "desire-goal-and-value-triangle.svg": "triangle-explore-desire-goal-and-value.svg",
  "valence-arousal-and-dominance-triangle.svg": "triangle-explore-valence-arousal-and-dominance.svg",
  "dominance-contexts-of-perceived-agency-triangle.svg": "triangle-explore-dominance-contexts-of-perceived-agency.svg",
  "arousal-activation-and-measurement-review-candidate-2-triangle.svg": "triangle-explore-arousal-activation-and-measurement.svg",
  "intentional-habitual-and-reactive-triangle.svg": "triangle-explore-intentional-habitual-and-reactive.svg",
  "choice-planning-and-execution-triangle.svg": "triangle-explore-choice-planning-and-execution.svg",
  "context-repetition-and-automaticity-triangle.svg": "triangle-explore-context-repetition-and-automaticity.svg",
  "orienting-approach-and-defence-triangle.svg": "triangle-explore-orienting-approach-and-defence.svg",
  "demandingness-structure-compare-q5.svg": "demandingness-structure-comparison.svg"
};
const CURRENT_FILENAME_RENAMES= {
  "feedback-q1-crisis-intervention.svg": "Purple Book 1046 - Crisis Intervention - Feedback.svg",
  "feedback-q1-role-conversion.svg": "Purple Book 1046 - Role Conversion - Feedback.svg",
  "feedback-q1-direct-referral.svg": "Purple Book 1046 - Direct Referral - Feedback.svg",
  "feedback-q1-written-consent.svg": "Purple Book 1046 - Written Consent - Feedback.svg",
  "feedback-q4-sem.svg": "Purple Book 679 - Standard Error of Measurement (SEM) - Feedback.svg",
  "feedback-q4-population-fit.svg": "Purple Book 679 - Population Fit - Feedback.svg",
  "feedback-q4-social-loafing.svg": "Purple Book 679 - Social Loafing - Feedback.svg",
  "feedback-q4-norm-sample.svg": "Purple Book 679 - Norm Sample - Feedback.svg",
  "feedback-q5-authoritative.svg": "Purple Book 1051 - Authoritative - Feedback.svg",
  "feedback-q5-authoritarian.svg": "Purple Book 1051 - Authoritarian - Feedback.svg",
  "feedback-q5-permissive.svg": "Purple Book 1051 - Permissive - Feedback.svg",
  "feedback-q5-nonpunitive.svg": "Purple Book 1051 - Nonpunitive - Feedback.svg",
  "feedback-q3-empty-chair-technique.svg": "Purple Book 361 - Empty-Chair Technique - Feedback.svg",
  "feedback-q3-ego-state-analysis.svg": "Purple Book 361 - Ego-State Analysis - Feedback.svg",
  "feedback-q3-contracting.svg": "Purple Book 361 - Contracting - Feedback.svg",
  "feedback-q3-assertiveness-training.svg": "Purple Book 361 - Assertiveness Training - Feedback.svg",
  "feedback-q6-reality-therapy.svg": "Purple Book 1095 - Reality Therapy - Feedback.svg",
  "feedback-q6-rebt.svg": "Purple Book 1095 - REBT - Feedback.svg",
  "feedback-q6-dbt.svg": "Purple Book 1095 - DBT - Feedback.svg",
  "feedback-q6-systematic-desensitisation.svg": "Purple Book 1095 - Systematic Desensitisation - Feedback.svg",
  "feedback-q2-a-legal-history.svg": "Purple Book 169 - Legal History - Feedback.svg",
  "feedback-q2-b-etic-comparison.svg": "Purple Book 169 - Etic Comparison - Feedback.svg",
  "feedback-q2-c-rational-behaviour-therapy.svg": "Purple Book 169 - Rational Behaviour Therapy - Feedback.svg",
  "feedback-q2-d-emic-perspective.svg": "Purple Book 169 - Emic Perspective - Feedback.svg",
  "counselling-etymology-q1.svg": "counselling-etymology.svg",
  "supervisor-etymology-q1.svg": "supervisor-etymology.svg",
  "error-etymology-q4.svg": "error-etymology.svg",
  "measurement-etymology-q4.svg": "measurement-etymology.svg",
  "standard-error-of-measurement-etymology-q4.svg": "standard-error-of-measurement-etymology.svg",
  "score-etymology-q4.svg": "score-etymology.svg",
  "norming-etymology-q4.svg": "norming-etymology.svg",
  "loafing-etymology-q4.svg": "social-loafing-etymology.svg",
  "authority-etymology-q5.svg": "authority-etymology.svg",
  "permission-etymology-q5.svg": "permit-etymology.svg",
  "parenting-etymology-q5.svg": "parenting-etymology.svg",
  "typology-etymology-q5.svg": "typology-etymology.svg",
  "parent-etymology-q5.svg": "parent-etymology.svg",
  "authoritative-etymology-q5.svg": "authoritative-etymology.svg",
  "authoritarian-etymology-q5.svg": "authoritarian-etymology.svg",
  "nonpunitive-etymology-q5.svg": "nonpunitive-etymology.svg",
  "transaction-etymology-q3.svg": "transaction-etymology.svg",
  "contract-etymology-q3.svg": "contract-etymology.svg",
  "behaviorist-etymology-q3.svg": "behaviorist-etymology.svg",
  "conference-etymology-q3.svg": "conference-etymology.svg",
  "technique-etymology-q3.svg": "technique-etymology.svg",
  "ego-state-analysis-etymology-q3.svg": "ego-state-analysis-etymology.svg",
  "contracting-etymology-q3.svg": "contracting-etymology.svg",
  "formal-etymology-q3.svg": "formal-etymology.svg",
  "assertiveness-etymology-q3.svg": "assertiveness-etymology.svg",
  "training-etymology-q3.svg": "training-etymology.svg",
  "dialectic-etymology-q6.svg": "dialectic-etymology.svg",
  "desensitisation-etymology-q6.svg": "sensation-etymology.svg",
  "dialectical-behavioral-therapy-etymology-q6.svg": "dialectical-behavioral-therapy-etymology.svg",
  "rational-emotive-etymology-q6.svg": "rational-emotive-behaviour-therapy-etymology.svg",
  "reality-etymology-q6.svg": "reality-etymology.svg",
  "choice-etymology-q6.svg": "choice-etymology.svg",
  "theory-etymology-q6.svg": "theory-etymology.svg",
  "systemic-etymology-q6.svg": "systemic-etymology.svg",
  "emic-etymology-q2.svg": "emic-etymology.svg",
  "etic-etymology-q2.svg": "etic-etymology.svg",
  "multicultural-etymology-q2.svg": "multicultural-etymology.svg",
  "knowledge-q1-clinical-supervision.svg": "clinical-supervision-knowledge.svg",
  "knowledge-q4-standard-error-measurement.svg": "standard-error-of-measurement-knowledge.svg",
  "knowledge-q4-sem-family-tree.svg": "sem-family-tree-knowledge.svg",
  "knowledge-q5-demandingness.svg": "parenting-styles-matrix-knowledge.svg",
  "knowledge-q3-contracting.svg": "shared-therapeutic-contracting-knowledge.svg",
  "knowledge-q6-dbt.svg": "dialectical-behavior-therapy-knowledge.svg",
  "knowledge-q2-pike-1954.svg": "emic-and-etic-distinction-knowledge.svg",
  "people-q1-professional-boundaries.svg": "professional-boundaries-people.svg",
  "people-q4-psychological-measurement.svg": "psychological-measurement-people.svg",
  "people-q5-diana-baumrind.svg": "parenting-researchers-people.svg",
  "people-q3-therapeutic-approaches.svg": "therapeutic-approaches-people.svg",
  "people-q6-behavioural-cognitive-therapies.svg": "behavioural-and-cognitive-therapies-people.svg",
  "people-q2-emic-etic-distinction.svg": "emic-and-etic-researchers-people.svg",
  "triangle-explore-arousal-activation-and-measurement-review-candidate-2.svg": "triangle-explore-arousal-activation-and-measurement.svg",
  "compare-q5-demandingness-structure.svg": "demandingness-structure-comparison.svg"
};
const LEGACY_FILENAME_RENAMES=Object.fromEntries(Object.entries(CANONICAL_NAMES).flatMap(([previousId,newId])=>{const match=previousId.match(/^(.+)-etymology-q([1-6])\.svg$/);return match?[[`etymology-q${match[2]}-${match[1]}.svg`,newId]]:[]}));
const ID_RENAMES=Object.fromEntries([...Object.entries(SOURCE_ID_RENAMES).map(([sourceId,previousId])=>[sourceId,CANONICAL_NAMES[previousId]]),...Object.entries(CANONICAL_NAMES),...Object.entries(CURRENT_FILENAME_RENAMES),...Object.entries(LEGACY_FILENAME_RENAMES)]);
const FEEDBACK_FILENAME_RENAMES= {
  "crisis-intervention-feedback.svg": "Purple Book 1046 - Crisis Intervention - Feedback.svg",
  "role-conversion-feedback.svg": "Purple Book 1046 - Role Conversion - Feedback.svg",
  "direct-referral-feedback.svg": "Purple Book 1046 - Direct Referral - Feedback.svg",
  "written-consent-feedback.svg": "Purple Book 1046 - Written Consent - Feedback.svg",
  "sem-feedback.svg": "Purple Book 679 - Standard Error of Measurement (SEM) - Feedback.svg",
  "population-fit-feedback.svg": "Purple Book 679 - Population Fit - Feedback.svg",
  "social-loafing-feedback.svg": "Purple Book 679 - Social Loafing - Feedback.svg",
  "norm-sample-feedback.svg": "Purple Book 679 - Norm Sample - Feedback.svg",
  "authoritative-feedback.svg": "Purple Book 1051 - Authoritative - Feedback.svg",
  "authoritarian-feedback.svg": "Purple Book 1051 - Authoritarian - Feedback.svg",
  "permissive-feedback.svg": "Purple Book 1051 - Permissive - Feedback.svg",
  "nonpunitive-feedback.svg": "Purple Book 1051 - Nonpunitive - Feedback.svg",
  "empty-chair-technique-feedback.svg": "Purple Book 361 - Empty-Chair Technique - Feedback.svg",
  "ego-state-analysis-feedback.svg": "Purple Book 361 - Ego-State Analysis - Feedback.svg",
  "contracting-feedback.svg": "Purple Book 361 - Contracting - Feedback.svg",
  "assertiveness-training-feedback.svg": "Purple Book 361 - Assertiveness Training - Feedback.svg",
  "reality-therapy-feedback.svg": "Purple Book 1095 - Reality Therapy - Feedback.svg",
  "rebt-feedback.svg": "Purple Book 1095 - REBT - Feedback.svg",
  "dbt-feedback.svg": "Purple Book 1095 - DBT - Feedback.svg",
  "systematic-desensitisation-feedback.svg": "Purple Book 1095 - Systematic Desensitisation - Feedback.svg",
  "a-legal-history-feedback.svg": "Purple Book 169 - Legal History - Feedback.svg",
  "b-etic-comparison-feedback.svg": "Purple Book 169 - Etic Comparison - Feedback.svg",
  "c-rational-behaviour-therapy-feedback.svg": "Purple Book 169 - Rational Behaviour Therapy - Feedback.svg",
  "d-emic-perspective-feedback.svg": "Purple Book 169 - Emic Perspective - Feedback.svg"
};
Object.assign(ID_RENAMES,FEEDBACK_FILENAME_RENAMES);
Object.assign(ID_RENAMES,{
  "Purple Book 707 - Untitled 1 - Feedback.svg": "Purple Book 707 - Independent Variable - Feedback.svg",
  "Purple Book 707 - Untitled 2 - Feedback.svg": "Purple Book 707 - Dependent Variable - Feedback.svg",
  "Purple Book 707 - Untitled 3 - Feedback.svg": "Purple Book 707 - Individual Variable - Feedback.svg",
  "Purple Book 707 - Untitled 4 - Feedback.svg": "Purple Book 707 - Designer Variable - Feedback.svg",
  "Purple Book 721 - Untitled 1 - Feedback.svg": "Purple Book 721 - Beta Error - Feedback.svg",
  "Purple Book 721 - Untitled 2 - Feedback.svg": "Purple Book 721 - Significance Levels .01 and .05 - Feedback.svg",
  "Purple Book 721 - Untitled 3 - Feedback.svg": "Purple Book 721 - Both Prior Responses - Feedback.svg",
  "Purple Book 721 - Untitled 4 - Feedback.svg": "Purple Book 721 - Alpha Error - Feedback.svg",
  "Purple Book 845 - Untitled 1 - Feedback.svg": "Purple Book 845 - Mandatory Course Participation - Feedback.svg",
  "Purple Book 845 - Untitled 2 - Feedback.svg": "Purple Book 845 - Mandatory Graduate Research Participation - Feedback.svg",
  "Purple Book 845 - Untitled 3 - Feedback.svg": "Purple Book 845 - Academic Standing Protected - Feedback.svg",
  "Purple Book 845 - Untitled 4 - Feedback.svg": "Purple Book 845 - Enrolment Restriction - Feedback.svg",
  "Purple Book 863 - Untitled 1 - Feedback.svg": "Purple Book 863 - Two Journals at Once - Feedback.svg",
  "Purple Book 863 - Untitled 2 - Feedback.svg": "Purple Book 863 - All Major Journals at Once - Feedback.svg",
  "Purple Book 863 - Untitled 3 - Feedback.svg": "Purple Book 863 - One Journal at a Time - Feedback.svg",
  "Purple Book 863 - Untitled 4 - Feedback.svg": "Purple Book 863 - Licensing Board Permission - Feedback.svg",
  "Purple Book 448 - Untitled 1 - Feedback.svg": "Purple Book 448 - Discuss Risks at Intake - Feedback.svg",
  "Purple Book 448 - Untitled 2 - Feedback.svg": "Purple Book 448 - Never Discuss Risks - Feedback.svg",
  "Purple Book 448 - Untitled 3 - Feedback.svg": "Purple Book 448 - Minimal Risk Discussion - Feedback.svg",
  "Purple Book 448 - Untitled 4 - Feedback.svg": "Purple Book 448 - Discover Risks Without Guidance - Feedback.svg",
  "Purple Book 811 - Untitled 1 - Feedback.svg": "Purple Book 811 - Graduate Course List - Feedback.svg",
  "Purple Book 811 - Untitled 2 - Feedback.svg": "Purple Book 811 - Qualifications Hours and Fees - Feedback.svg",
  "Purple Book 811 - Untitled 3 - Feedback.svg": "Purple Book 811 - Emergency Procedures and Techniques - Feedback.svg",
  "Purple Book 811 - Untitled 4 - Feedback.svg": "Purple Book 811 - Group Confidentiality Limits - Feedback.svg",
  "Purple Book 813 - Untitled 1 - Feedback.svg": "Purple Book 813 - Universal State Privilege - Feedback.svg",
  "Purple Book 813 - Untitled 2 - Feedback.svg": "Purple Book 813 - State Law Variations - Feedback.svg",
  "Purple Book 813 - Untitled 3 - Feedback.svg": "Purple Book 813 - No Governing Laws - Feedback.svg",
  "Purple Book 813 - Untitled 4 - Feedback.svg": "Purple Book 813 - Psychology Laws Apply - Feedback.svg",
  "Purple Book 816 - Untitled 1 - Feedback.svg": "Purple Book 816 - Discuss Feelings - Feedback.svg",
  "Purple Book 816 - Untitled 2 - Feedback.svg": "Purple Book 816 - Drop the Matter - Feedback.svg",
  "Purple Book 816 - Untitled 3 - Feedback.svg": "Purple Book 816 - Medical Referral - Feedback.svg",
  "Purple Book 816 - Untitled 4 - Feedback.svg": "Purple Book 816 - Report Suspected Abuse - Feedback.svg",
  "Purple Book 832 - Untitled 1 - Feedback.svg": "Purple Book 832 - Advise Against Release - Feedback.svg",
  "Purple Book 832 - Untitled 2 - Feedback.svg": "Purple Book 832 - Refuse Release - Feedback.svg",
  "Purple Book 832 - Untitled 3 - Feedback.svg": "Purple Book 832 - Signed Release of Information - Feedback.svg",
  "Purple Book 832 - Untitled 4 - Feedback.svg": "Purple Book 832 - Verbal Contact Without Written Records - Feedback.svg",
  "Purple Book 1034 - Untitled 1 - Feedback.svg": "Purple Book 1034 - No Answering Machines - Feedback.svg",
  "Purple Book 1034 - Untitled 2 - Feedback.svg": "Purple Book 1034 - No Cell Phone Communication - Feedback.svg",
  "Purple Book 1034 - Untitled 3 - Feedback.svg": "Purple Book 1034 - Protect Recorded Messages - Feedback.svg",
  "Purple Book 1034 - Untitled 4 - Feedback.svg": "Purple Book 1034 - Pager Instead of Answering Machine - Feedback.svg",
  "Purple Book 1036 - Untitled 1 - Feedback.svg": "Purple Book 1036 - Access to Records - Feedback.svg",
  "Purple Book 1036 - Untitled 2 - Feedback.svg": "Purple Book 1036 - Alter Records Before Access - Feedback.svg",
  "Purple Book 1036 - Untitled 3 - Feedback.svg": "Purple Book 1036 - Timely Signed Entries - Feedback.svg",
  "Purple Book 1036 - Untitled 4 - Feedback.svg": "Purple Book 1036 - Print Electronic Records - Feedback.svg",
  "Purple Book 825 - Untitled 1 - Feedback.svg": "Purple Book 825 - Revoke State Licence - Feedback.svg",
  "Purple Book 825 - Untitled 2 - Feedback.svg": "Purple Book 825 - Remove From NCC List - Feedback.svg",
  "Purple Book 825 - Untitled 3 - Feedback.svg": "Purple Book 825 - Revoke NCC Certification - Feedback.svg",
  "Purple Book 825 - Untitled 4 - Feedback.svg": "Purple Book 825 - Publish Certification Revocation - Feedback.svg",
  "Purple Book 826 - Untitled 1 - Feedback.svg": "Purple Book 826 - Mesomorph - Feedback.svg",
  "Purple Book 826 - Untitled 2 - Feedback.svg": "Purple Book 826 - Impaired Professional - Feedback.svg",
  "Purple Book 826 - Untitled 3 - Feedback.svg": "Purple Book 826 - Paraprofessional - Feedback.svg",
  "Purple Book 826 - Untitled 4 - Feedback.svg": "Purple Book 826 - Use Personal Experience - Feedback.svg",
  "Purple Book 827 - Untitled 1 - Feedback.svg": "Purple Book 827 - Certification - Feedback.svg",
  "Purple Book 827 - Untitled 2 - Feedback.svg": "Purple Book 827 - Certification - Feedback.svg",
  "Purple Book 827 - Untitled 3 - Feedback.svg": "Purple Book 827 - Certification - Feedback.svg",
  "Purple Book 827 - Untitled 4 - Feedback.svg": "Purple Book 827 - Certification as Legal Process - Feedback.svg",
  "Purple Book 838 - Untitled 1 - Feedback.svg": "Purple Book 838 - Counselling a Cousin as Ethical - Feedback.svg",
  "Purple Book 838 - Untitled 2 - Feedback.svg": "Purple Book 838 - No Ethical Issue - Feedback.svg",
  "Purple Book 838 - Untitled 3 - Feedback.svg": "Purple Book 838 - Counselling With Medication Referral - Feedback.svg",
  "Purple Book 838 - Untitled 4 - Feedback.svg": "Purple Book 838 - Multiple Relationship - Feedback.svg",
  "Purple Book 857 - Untitled 1 - Feedback.svg": "Purple Book 857 - Right to Divert Clients - Feedback.svg",
  "Purple Book 857 - Untitled 2 - Feedback.svg": "Purple Book 857 - Diverting Agency Clients - Feedback.svg",
  "Purple Book 857 - Untitled 3 - Feedback.svg": "Purple Book 857 - No Applicable Guidelines - Feedback.svg",
  "Purple Book 857 - Untitled 4 - Feedback.svg": "Purple Book 857 - Encouraged Client Diversion - Feedback.svg",
  "Purple Book 886 - Untitled 1 - Feedback.svg": "Purple Book 886 - Codes Without Colleagues - Feedback.svg",
  "Purple Book 886 - Untitled 2 - Feedback.svg": "Purple Book 886 - Consult Colleagues and Codes - Feedback.svg",
  "Purple Book 886 - Untitled 3 - Feedback.svg": "Purple Book 886 - Consult ACA Alone - Feedback.svg",
  "Purple Book 886 - Untitled 4 - Feedback.svg": "Purple Book 886 - Consult Licensing Bureau Alone - Feedback.svg",
  "Purple Book 451 - Untitled 1 - Feedback.svg": "Purple Book 451 - Ground Rules - Feedback.svg",
  "Purple Book 451 - Untitled 2 - Feedback.svg": "Purple Book 451 - Ambivalent Transference - Feedback.svg",
  "Purple Book 451 - Untitled 3 - Feedback.svg": "Purple Book 451 - Blocking - Feedback.svg",
  "Purple Book 451 - Untitled 4 - Feedback.svg": "Purple Book 451 - Scapegoating - Feedback.svg",
  "Purple Book 862 - Untitled 1 - Feedback.svg": "Purple Book 862 - Omit Collection Policy - Feedback.svg",
  "Purple Book 862 - Untitled 2 - Feedback.svg": "Purple Book 862 - Collection Agency Restrictions - Feedback.svg",
  "Purple Book 862 - Untitled 3 - Feedback.svg": "Purple Book 862 - Disclose Collection Policy - Feedback.svg",
  "Purple Book 862 - Untitled 4 - Feedback.svg": "Purple Book 862 - Prohibit Collection Agencies - Feedback.svg",
  "Purple Book 140 - Untitled 1 - Feedback.svg": "Purple Book 140 - Diagnosis Without Cultural Context - Feedback.svg",
  "Purple Book 140 - Untitled 2 - Feedback.svg": "Purple Book 140 - Diagnosis in Cultural Context - Feedback.svg",
  "Purple Book 140 - Untitled 3 - Feedback.svg": "Purple Book 140 - Both Prior Responses - Feedback.svg",
  "Purple Book 140 - Untitled 4 - Feedback.svg": "Purple Book 140 - Neither Prior Response - Feedback.svg",
  "Purple Book 408 - Untitled 1 - Feedback.svg": "Purple Book 408 - Less Individual Focus - Feedback.svg",
  "Purple Book 408 - Untitled 2 - Feedback.svg": "Purple Book 408 - Here and Now Focus - Feedback.svg",
  "Purple Book 408 - Untitled 3 - Feedback.svg": "Purple Book 408 - Less Severe Pathology - Feedback.svg",
  "Purple Book 408 - Untitled 4 - Feedback.svg": "Purple Book 408 - More Severe Pathology - Feedback.svg",
  "Purple Book 423 - Untitled 1 - Feedback.svg": "Purple Book 423 - Transference - Feedback.svg",
  "Purple Book 423 - Untitled 2 - Feedback.svg": "Purple Book 423 - Catharsis - Feedback.svg",
  "Purple Book 423 - Untitled 3 - Feedback.svg": "Purple Book 423 - Abreaction - Feedback.svg",
  "Purple Book 423 - Untitled 4 - Feedback.svg": "Purple Book 423 - Counsellor Client Interaction - Feedback.svg",
  "Purple Book 610 - Untitled 1 - Feedback.svg": "Purple Book 610 - No Norm Comparison - Feedback.svg",
  "Purple Book 610 - Untitled 2 - Feedback.svg": "Purple Book 610 - Norm Group Comparison - Feedback.svg",
  "Purple Book 610 - Untitled 3 - Feedback.svg": "Purple Book 610 - IQ Test Exclusion - Feedback.svg",
  "Purple Book 610 - Untitled 4 - Feedback.svg": "Purple Book 610 - Personality Test Exclusion - Feedback.svg",
  "Purple Book 619 - Untitled 1 - Feedback.svg": "Purple Book 619 - Test Length and Norm Size - Feedback.svg",
  "Purple Book 619 - Untitled 2 - Feedback.svg": "Purple Book 619 - Horizontal and Vertical - Feedback.svg",
  "Purple Book 619 - Untitled 3 - Feedback.svg": "Purple Book 619 - Validity - Feedback.svg",
  "Purple Book 619 - Untitled 4 - Feedback.svg": "Purple Book 619 - Spiral and Cyclical - Feedback.svg",
  "Purple Book 621 - Untitled 1 - Feedback.svg": "Purple Book 621 - Validity - Feedback.svg",
  "Purple Book 621 - Untitled 2 - Feedback.svg": "Purple Book 621 - Reliability - Feedback.svg",
  "Purple Book 621 - Untitled 3 - Feedback.svg": "Purple Book 621 - Cultural Bias - Feedback.svg",
  "Purple Book 621 - Untitled 4 - Feedback.svg": "Purple Book 621 - Convergent Measures - Feedback.svg",
  "Purple Book 631 - Untitled 1 - Feedback.svg": "Purple Book 631 - Test Retest Reliability - Feedback.svg",
  "Purple Book 631 - Untitled 2 - Feedback.svg": "Purple Book 631 - Equivalent Forms Reliability - Feedback.svg",
  "Purple Book 631 - Untitled 3 - Feedback.svg": "Purple Book 631 - Alternate Forms Reliability - Feedback.svg",
  "Purple Book 631 - Untitled 4 - Feedback.svg": "Purple Book 631 - Split Half Reliability - Feedback.svg",
  "Purple Book 634 - Untitled 1 - Feedback.svg": "Purple Book 634 - Test Retest - Feedback.svg",
  "Purple Book 634 - Untitled 2 - Feedback.svg": "Purple Book 634 - Alternate Forms - Feedback.svg",
  "Purple Book 634 - Untitled 3 - Feedback.svg": "Purple Book 634 - Split Half - Feedback.svg",
  "Purple Book 634 - Untitled 4 - Feedback.svg": "Purple Book 634 - Inter Rater Reliability - Feedback.svg",
  "Purple Book 660 - Untitled 1 - Feedback.svg": "Purple Book 660 - Intelligence Test - Feedback.svg",
  "Purple Book 660 - Untitled 2 - Feedback.svg": "Purple Book 660 - Neurological Test - Feedback.svg",
  "Purple Book 660 - Untitled 3 - Feedback.svg": "Purple Book 660 - Projective Personality Test - Feedback.svg",
  "Purple Book 660 - Untitled 4 - Feedback.svg": "Purple Book 660 - Standardized Personality Test - Feedback.svg",
  "Purple Book 666 - Untitled 1 - Feedback.svg": "Purple Book 666 - Achievement - Feedback.svg",
  "Purple Book 666 - Untitled 2 - Feedback.svg": "Purple Book 666 - Aptitude - Feedback.svg",
  "Purple Book 666 - Untitled 3 - Feedback.svg": "Purple Book 666 - Aptitude - Feedback.svg",
  "Purple Book 666 - Untitled 4 - Feedback.svg": "Purple Book 666 - Achievement - Feedback.svg",
  "Purple Book 667 - Untitled 1 - Feedback.svg": "Purple Book 667 - Inkblot Cards - Feedback.svg",
  "Purple Book 667 - Untitled 2 - Feedback.svg": "Purple Book 667 - Verbal and Performance Scales - Feedback.svg",
  "Purple Book 667 - Untitled 3 - Feedback.svg": "Purple Book 667 - Picture Cards - Feedback.svg",
  "Purple Book 667 - Untitled 4 - Feedback.svg": "Purple Book 667 - Incomplete Sentences - Feedback.svg",
  "Purple Book 676 - Untitled 1 - Feedback.svg": "Purple Book 676 - Standard Error - Feedback.svg",
  "Purple Book 676 - Untitled 2 - Feedback.svg": "Purple Book 676 - Social Desirability - Feedback.svg",
  "Purple Book 676 - Untitled 3 - Feedback.svg": "Purple Book 676 - Cultural Bias - Feedback.svg",
  "Purple Book 676 - Untitled 4 - Feedback.svg": "Purple Book 676 - Acquiescence - Feedback.svg",
  "Purple Book 687 - Untitled 1 - Feedback.svg": "Purple Book 687 - Consult Graduate Program - Feedback.svg",
  "Purple Book 687 - Untitled 2 - Feedback.svg": "Purple Book 687 - Contact Test Creator - Feedback.svg",
  "Purple Book 687 - Untitled 3 - Feedback.svg": "Purple Book 687 - Read Test Manual - Feedback.svg",
  "Purple Book 687 - Untitled 4 - Feedback.svg": "Purple Book 687 - Test Random Clients - Feedback.svg",
  "Purple Book 692 - Untitled 1 - Feedback.svg": "Purple Book 692 - Intelligence Testing - Feedback.svg",
  "Purple Book 692 - Untitled 2 - Feedback.svg": "Purple Book 692 - Standardized Personality Testing - Feedback.svg",
  "Purple Book 692 - Untitled 3 - Feedback.svg": "Purple Book 692 - GRE Scores - Feedback.svg",
  "Purple Book 692 - Untitled 4 - Feedback.svg": "Purple Book 692 - Checklist - Feedback.svg",
  "Purple Book 498 - Untitled 1 - Feedback.svg": "Purple Book 498 - Final Session Evaluation - Feedback.svg",
  "Purple Book 498 - Untitled 2 - Feedback.svg": "Purple Book 498 - Follow Up Session - Feedback.svg",
  "Purple Book 498 - Untitled 3 - Feedback.svg": "Purple Book 498 - Outside Observer - Feedback.svg",
  "Purple Book 498 - Untitled 4 - Feedback.svg": "Purple Book 498 - Pretest - Feedback.svg",
  "Purple Book 696 - Untitled 1 - Feedback.svg": "Purple Book 696 - Always Test Personally - Feedback.svg",
  "Purple Book 696 - Untitled 2 - Feedback.svg": "Purple Book 696 - Avoid Single Score Generalization - Feedback.svg",
  "Purple Book 696 - Untitled 3 - Feedback.svg": "Purple Book 696 - Avoid Culture Free Tests - Feedback.svg",
  "Purple Book 696 - Untitled 4 - Feedback.svg": "Purple Book 696 - Avoid Scoring Tests - Feedback.svg",
  "Purple Book 985 - Untitled 1 - Feedback.svg": "Purple Book 985 - Between Groups Design - Feedback.svg",
  "Purple Book 985 - Untitled 2 - Feedback.svg": "Purple Book 985 - Correlation Coefficient - Feedback.svg",
  "Purple Book 985 - Untitled 3 - Feedback.svg": "Purple Book 985 - Within Subject Design - Feedback.svg",
  "Purple Book 985 - Untitled 4 - Feedback.svg": "Purple Book 985 - Survey Research - Feedback.svg",
  "Purple Book 866 - Untitled 1 - Feedback.svg": "Purple Book 866 - DSM - Feedback.svg",
  "Purple Book 866 - Untitled 2 - Feedback.svg": "Purple Book 866 - ICD - Feedback.svg",
  "Purple Book 866 - Untitled 3 - Feedback.svg": "Purple Book 866 - DSM - Feedback.svg",
  "Purple Book 866 - Untitled 4 - Feedback.svg": "Purple Book 866 - Rogerian Classification - Feedback.svg",
  "Purple Book 1054 - Untitled 1 - Feedback.svg": "Purple Book 1054 - Bipolar Disorder - Feedback.svg",
  "Purple Book 1054 - Untitled 2 - Feedback.svg": "Purple Book 1054 - Test Anxiety - Feedback.svg",
  "Purple Book 1054 - Untitled 3 - Feedback.svg": "Purple Book 1054 - Autism Spectrum - Feedback.svg",
  "Purple Book 1054 - Untitled 4 - Feedback.svg": "Purple Book 1054 - Suicide Warning Signs - Feedback.svg",
  "Purple Book 12 - Untitled 1 - Feedback.svg": "Purple Book 12 - Egocentrism - Feedback.svg",
  "Purple Book 12 - Untitled 2 - Feedback.svg": "Purple Book 12 - Conservation - Feedback.svg",
  "Purple Book 12 - Untitled 3 - Feedback.svg": "Purple Book 12 - Centration - Feedback.svg",
  "Purple Book 12 - Untitled 4 - Feedback.svg": "Purple Book 12 - Abstract Thought - Feedback.svg",
  "Purple Book 15 - Untitled 1 - Feedback.svg": "Purple Book 15 - Religious and Spiritual Issues - Feedback.svg",
  "Purple Book 15 - Untitled 2 - Feedback.svg": "Purple Book 15 - Erikson - Feedback.svg",
  "Purple Book 15 - Untitled 3 - Feedback.svg": "Purple Book 15 - Adler - Feedback.svg",
  "Purple Book 15 - Untitled 4 - Feedback.svg": "Purple Book 15 - Jung - Feedback.svg",
  "Purple Book 25 - Untitled 1 - Feedback.svg": "Purple Book 25 - Gesell and Maturation - Feedback.svg",
  "Purple Book 25 - Untitled 2 - Feedback.svg": "Purple Book 25 - Developmental Stages - Feedback.svg",
  "Purple Book 25 - Untitled 3 - Feedback.svg": "Purple Book 25 - Bonding and Attachment - Feedback.svg",
  "Purple Book 25 - Untitled 4 - Feedback.svg": "Purple Book 25 - Unconscious Mind - Feedback.svg",
  "Purple Book 70 - Untitled 1 - Feedback.svg": "Purple Book 70 - Freud - Feedback.svg",
  "Purple Book 70 - Untitled 2 - Feedback.svg": "Purple Book 70 - Adler and Birth Order - Feedback.svg",
  "Purple Book 70 - Untitled 3 - Feedback.svg": "Purple Book 70 - Erikson - Feedback.svg",
  "Purple Book 70 - Untitled 4 - Feedback.svg": "Purple Book 70 - Bowlby - Feedback.svg",
  "Purple Book 78 - Untitled 1 - Feedback.svg": "Purple Book 78 - Senile Psychosis - Feedback.svg",
  "Purple Book 78 - Untitled 2 - Feedback.svg": "Purple Book 78 - Ego Integrity - Feedback.svg",
  "Purple Book 78 - Untitled 3 - Feedback.svg": "Purple Book 78 - Despair - Feedback.svg",
  "Purple Book 78 - Untitled 4 - Feedback.svg": "Purple Book 78 - Generalized Anxiety - Feedback.svg",
  "Purple Book 72 - Untitled 1 - Feedback.svg": "Purple Book 72 - Primal Scene - Feedback.svg",
  "Purple Book 72 - Untitled 2 - Feedback.svg": "Purple Book 72 - Preconscious Processes - Feedback.svg",
  "Purple Book 72 - Untitled 3 - Feedback.svg": "Purple Book 72 - Sibling Rivalry - Feedback.svg",
  "Purple Book 72 - Untitled 4 - Feedback.svg": "Purple Book 72 - BASIC ID - Feedback.svg",
  "Purple Book 87 - Untitled 1 - Feedback.svg": "Purple Book 87 - Satisfaction After Children Leave - Feedback.svg",
  "Purple Book 87 - Untitled 2 - Feedback.svg": "Purple Book 87 - Parenthood and Marital Satisfaction - Feedback.svg",
  "Purple Book 87 - Untitled 3 - Feedback.svg": "Purple Book 87 - Performance IQ - Feedback.svg",
  "Purple Book 87 - Untitled 4 - Feedback.svg": "Purple Book 87 - Seven Educated Children - Feedback.svg",
  "Purple Book 108 - Untitled 1 - Feedback.svg": "Purple Book 108 - Instinct Theories - Feedback.svg",
  "Purple Book 108 - Untitled 2 - Feedback.svg": "Purple Book 108 - Innate Aggression - Feedback.svg",
  "Purple Book 108 - Untitled 3 - Feedback.svg": "Purple Book 108 - Social Learning - Feedback.svg",
  "Purple Book 108 - Untitled 4 - Feedback.svg": "Purple Book 108 - Erikson - Feedback.svg",
  "Purple Book 191 - Untitled 1 - Feedback.svg": "Purple Book 191 - Approach Avoidance Conflict - Feedback.svg",
  "Purple Book 191 - Untitled 2 - Feedback.svg": "Purple Book 191 - Avoidance Avoidance Conflict - Feedback.svg",
  "Purple Book 191 - Untitled 3 - Feedback.svg": "Purple Book 191 - Life Space Avoidance - Feedback.svg",
  "Purple Book 191 - Untitled 4 - Feedback.svg": "Purple Book 191 - Approach Affiliation - Feedback.svg",
  "Purple Book 901 - Untitled 1 - Feedback.svg": "Purple Book 901 - Son as Identified Patient - Feedback.svg",
  "Purple Book 901 - Untitled 2 - Feedback.svg": "Purple Book 901 - Daughter as Identified Patient - Feedback.svg",
  "Purple Book 901 - Untitled 3 - Feedback.svg": "Purple Book 901 - Family as Identified Patient - Feedback.svg",
  "Purple Book 901 - Untitled 4 - Feedback.svg": "Purple Book 901 - Both Children as Identified Patients - Feedback.svg",
  "Purple Book 139 - Untitled 1 - Feedback.svg": "Purple Book 139 - Gerontology Specialty Supply - Feedback.svg",
  "Purple Book 139 - Untitled 2 - Feedback.svg": "Purple Book 139 - Older Adults and Crisis Lines - Feedback.svg",
  "Purple Book 139 - Untitled 3 - Feedback.svg": "Purple Book 139 - Attractiveness and Retirement - Feedback.svg",
  "Purple Book 139 - Untitled 4 - Feedback.svg": "Purple Book 139 - Finances and Health in Retirement - Feedback.svg",
  "Purple Book 567 - Untitled 1 - Feedback.svg": "Purple Book 567 - Unemployment - Feedback.svg",
  "Purple Book 567 - Untitled 2 - Feedback.svg": "Purple Book 567 - Underemployment - Feedback.svg",
  "Purple Book 567 - Untitled 3 - Feedback.svg": "Purple Book 567 - Phi Phenomenon - Feedback.svg",
  "Purple Book 567 - Untitled 4 - Feedback.svg": "Purple Book 567 - Risky Shift - Feedback.svg",
  "Purple Book 572 - Untitled 1 - Feedback.svg": "Purple Book 572 - Contrast Effect - Feedback.svg",
  "Purple Book 572 - Untitled 2 - Feedback.svg": "Purple Book 572 - Sublimation - Feedback.svg",
  "Purple Book 572 - Untitled 3 - Feedback.svg": "Purple Book 572 - Compensatory Effect - Feedback.svg",
  "Purple Book 572 - Untitled 4 - Feedback.svg": "Purple Book 572 - Spillover - Feedback.svg",
  "Purple Book 585 - Untitled 1 - Feedback.svg": "Purple Book 585 - Displaced Homemaker - Feedback.svg",
  "Purple Book 585 - Untitled 2 - Feedback.svg": "Purple Book 585 - Underemployment - Feedback.svg",
  "Purple Book 585 - Untitled 3 - Feedback.svg": "Purple Book 585 - Job Analysis - Feedback.svg",
  "Purple Book 585 - Untitled 4 - Feedback.svg": "Purple Book 585 - Hidden Job Market - Feedback.svg",
  "Purple Book 1026 - Untitled 1 - Feedback.svg": "Purple Book 1026 - Situationally Bound Panic - Feedback.svg",
  "Purple Book 1026 - Untitled 2 - Feedback.svg": "Purple Book 1026 - Cued Panic - Feedback.svg",
  "Purple Book 1026 - Untitled 3 - Feedback.svg": "Purple Book 1026 - Situational and Cued Panic - Feedback.svg",
  "Purple Book 1026 - Untitled 4 - Feedback.svg": "Purple Book 1026 - Predisposed Panic - Feedback.svg",
  "Purple Book 1029 - Untitled 1 - Feedback.svg": "Purple Book 1029 - Invalid Diagnosis Claim - Feedback.svg",
  "Purple Book 1029 - Untitled 2 - Feedback.svg": "Purple Book 1029 - Prevalence in Men - Feedback.svg",
  "Purple Book 1029 - Untitled 3 - Feedback.svg": "Purple Book 1029 - Vomiting and Extreme Exercise - Feedback.svg",
  "Purple Book 1029 - Untitled 4 - Feedback.svg": "Purple Book 1029 - Common Eating Disorder - Feedback.svg",
  "Purple Book 1085 - Untitled 1 - Feedback.svg": "Purple Book 1085 - Gambling Is Not a Disorder - Feedback.svg",
  "Purple Book 1085 - Untitled 2 - Feedback.svg": "Purple Book 1085 - Gambling and Obsessive Compulsive Disorders - Feedback.svg",
  "Purple Book 1085 - Untitled 3 - Feedback.svg": "Purple Book 1085 - Gambling and Addictive Disorders - Feedback.svg",
  "Purple Book 1085 - Untitled 4 - Feedback.svg": "Purple Book 1085 - Gambling as Conduct Disorder - Feedback.svg",
  "Purple Book 1094 - Untitled 1 - Feedback.svg": "Purple Book 1094 - Suicidal Ideation Prediction - Feedback.svg",
  "Purple Book 1094 - Untitled 2 - Feedback.svg": "Purple Book 1094 - Blaming the Interviewer - Feedback.svg",
  "Purple Book 1094 - Untitled 3 - Feedback.svg": "Purple Book 1094 - Self Blame - Feedback.svg",
  "Purple Book 1094 - Untitled 4 - Feedback.svg": "Purple Book 1094 - Humour After Rejection - Feedback.svg",
  "Purple Book 1027 - Untitled 1 - Feedback.svg": "Purple Book 1027 - Dissociative Identity Disorder - Feedback.svg",
  "Purple Book 1027 - Untitled 2 - Feedback.svg": "Purple Book 1027 - Mood Disorder - Feedback.svg",
  "Purple Book 1027 - Untitled 3 - Feedback.svg": "Purple Book 1027 - Religious and Spiritual Issues - Feedback.svg",
  "Purple Book 1027 - Untitled 4 - Feedback.svg": "Purple Book 1027 - Personality Disorder - Feedback.svg",
  "Purple Book 115 - Untitled 1 - Feedback.svg": "Purple Book 115 - Prognosis - Feedback.svg",
  "Purple Book 115 - Untitled 2 - Feedback.svg": "Purple Book 115 - Diagnosis - Feedback.svg",
  "Purple Book 115 - Untitled 3 - Feedback.svg": "Purple Book 115 - Intervention - Feedback.svg",
  "Purple Book 115 - Untitled 4 - Feedback.svg": "Purple Book 115 - Attending Behaviour - Feedback.svg",
  "Purple Book 116 - Untitled 1 - Feedback.svg": "Purple Book 116 - Recommendations - Feedback.svg",
  "Purple Book 116 - Untitled 2 - Feedback.svg": "Purple Book 116 - Diagnosis - Feedback.svg",
  "Purple Book 116 - Untitled 3 - Feedback.svg": "Purple Book 116 - Prognosis - Feedback.svg",
  "Purple Book 116 - Untitled 4 - Feedback.svg": "Purple Book 116 - Transference - Feedback.svg",
  "Purple Book 455 - Untitled 1 - Feedback.svg": "Purple Book 455 - Too Many Goals - Feedback.svg",
  "Purple Book 455 - Untitled 2 - Feedback.svg": "Purple Book 455 - Mixed Gender Coleaders - Feedback.svg",
  "Purple Book 455 - Untitled 3 - Feedback.svg": "Purple Book 455 - Democratic Leadership - Feedback.svg",
  "Purple Book 455 - Untitled 4 - Feedback.svg": "Purple Book 455 - Lack of Goal Setting - Feedback.svg",
  "Purple Book 1100 - Untitled 1 - Feedback.svg": "Purple Book 1100 - Discuss Childhood - Feedback.svg",
  "Purple Book 1100 - Untitled 2 - Feedback.svg": "Purple Book 1100 - Childhood Homework - Feedback.svg",
  "Purple Book 1100 - Untitled 3 - Feedback.svg": "Purple Book 1100 - Focus on Present - Feedback.svg",
  "Purple Book 1100 - Untitled 4 - Feedback.svg": "Purple Book 1100 - Focus on Future Goal - Feedback.svg",
  "Purple Book 425 - Untitled 1 - Feedback.svg": "Purple Book 425 - Hospital Based Open Groups - Feedback.svg",
  "Purple Book 425 - Untitled 2 - Feedback.svg": "Purple Book 425 - Socializing Between Meetings - Feedback.svg",
  "Purple Book 425 - Untitled 3 - Feedback.svg": "Purple Book 425 - Coleaders in Closed Groups - Feedback.svg",
  "Purple Book 425 - Untitled 4 - Feedback.svg": "Purple Book 425 - No New Members - Feedback.svg",
  "Purple Book 450 - Untitled 1 - Feedback.svg": "Purple Book 450 - Insist on Staying - Feedback.svg",
  "Purple Book 450 - Untitled 2 - Feedback.svg": "Purple Book 450 - Allow Withdrawal - Feedback.svg",
  "Purple Book 450 - Untitled 3 - Feedback.svg": "Purple Book 450 - Peer Pressure to Stay - Feedback.svg",
  "Purple Book 450 - Untitled 4 - Feedback.svg": "Purple Book 450 - Insistence and Peer Pressure - Feedback.svg",
  "Purple Book 480 - Untitled 1 - Feedback.svg": "Purple Book 480 - Initial Stage Planning - Feedback.svg",
  "Purple Book 480 - Untitled 2 - Feedback.svg": "Purple Book 480 - Post Transition Planning - Feedback.svg",
  "Purple Book 480 - Untitled 3 - Feedback.svg": "Purple Book 480 - Termination Stage Planning - Feedback.svg",
  "Purple Book 480 - Untitled 4 - Feedback.svg": "Purple Book 480 - Continuous Group Planning - Feedback.svg",
  "Purple Book 481 - Untitled 1 - Feedback.svg": "Purple Book 481 - Developing Intimacy - Feedback.svg",
  "Purple Book 481 - Untitled 2 - Feedback.svg": "Purple Book 481 - Power and Control - Feedback.svg",
  "Purple Book 481 - Untitled 3 - Feedback.svg": "Purple Book 481 - Exploration - Feedback.svg",
  "Purple Book 481 - Untitled 4 - Feedback.svg": "Purple Book 481 - Breaking Away - Feedback.svg",
  "Purple Book 499 - Untitled 1 - Feedback.svg": "Purple Book 499 - Involve Parents - Feedback.svg",
  "Purple Book 499 - Untitled 2 - Feedback.svg": "Purple Book 499 - Exclude Parents - Feedback.svg",
  "Purple Book 499 - Untitled 3 - Feedback.svg": "Purple Book 499 - Speak Softly - Feedback.svg",
  "Purple Book 499 - Untitled 4 - Feedback.svg": "Purple Book 499 - Exclude Parents and Speak Softly - Feedback.svg",
  "Purple Book 434 - Untitled 1 - Feedback.svg": "Purple Book 434 - Behavioural Outcome - Feedback.svg",
  "Purple Book 434 - Untitled 2 - Feedback.svg": "Purple Book 434 - Observed Body Language - Feedback.svg",
  "Purple Book 434 - Untitled 3 - Feedback.svg": "Purple Book 434 - Reflecting Hurt - Feedback.svg",
  "Purple Book 434 - Untitled 4 - Feedback.svg": "Purple Book 434 - Describing Closed Posture - Feedback.svg",
  "Purple Book 557 - Untitled 1 - Feedback.svg": "Purple Book 557 - Personal Preferences - Feedback.svg",
  "Purple Book 557 - Untitled 2 - Feedback.svg": "Purple Book 557 - Personal Rules - Feedback.svg",
  "Purple Book 557 - Untitled 3 - Feedback.svg": "Purple Book 557 - Alternatives and Outcomes - Feedback.svg",
  "Purple Book 557 - Untitled 4 - Feedback.svg": "Purple Book 557 - Self Directed Search - Feedback.svg",
  "Purple Book 580 - Untitled 1 - Feedback.svg": "Purple Book 580 - Career Aptitude - Feedback.svg",
  "Purple Book 580 - Untitled 2 - Feedback.svg": "Purple Book 580 - Projective Personality - Feedback.svg",
  "Purple Book 580 - Untitled 3 - Feedback.svg": "Purple Book 580 - Holland Three Letter Code - Feedback.svg",
  "Purple Book 580 - Untitled 4 - Feedback.svg": "Purple Book 580 - Spillover Tendencies - Feedback.svg",
  "Purple Book 1078 - Untitled 1 - Feedback.svg": "Purple Book 1078 - Engage Focus Evoke Plan - Feedback.svg",
  "Purple Book 1078 - Untitled 2 - Feedback.svg": "Purple Book 1078 - Engage Evoke Focus Plan - Feedback.svg",
  "Purple Book 1078 - Untitled 3 - Feedback.svg": "Purple Book 1078 - Evoke Focus Engage Plan - Feedback.svg",
  "Purple Book 1078 - Untitled 4 - Feedback.svg": "Purple Book 1078 - Plan Engage Focus Evoke - Feedback.svg",
  "Purple Book 828 - Untitled 1 - Feedback.svg": "Purple Book 828 - Refer to a Specialist - Feedback.svg",
  "Purple Book 828 - Untitled 2 - Feedback.svg": "Purple Book 828 - Work on Self Esteem - Feedback.svg",
  "Purple Book 828 - Untitled 3 - Feedback.svg": "Purple Book 828 - Internet Search and Treatment - Feedback.svg",
  "Purple Book 828 - Untitled 4 - Feedback.svg": "Purple Book 828 - Dismiss Eating Symptoms - Feedback.svg",
  "Purple Book 835 - Untitled 1 - Feedback.svg": "Purple Book 835 - Certified Rehabilitation Counselor - Feedback.svg",
  "Purple Book 835 - Untitled 2 - Feedback.svg": "Purple Book 835 - Master Addictions Counselor - Feedback.svg",
  "Purple Book 835 - Untitled 3 - Feedback.svg": "Purple Book 835 - Clinical Psychologist - Feedback.svg",
  "Purple Book 835 - Untitled 4 - Feedback.svg": "Purple Book 835 - Social Worker - Feedback.svg",
  "Purple Book 887 - Untitled 1 - Feedback.svg": "Purple Book 887 - Psychiatric Referral - Feedback.svg",
  "Purple Book 887 - Untitled 2 - Feedback.svg": "Purple Book 887 - Terminate and Refer - Feedback.svg",
  "Purple Book 887 - Untitled 3 - Feedback.svg": "Purple Book 887 - Change Modality Six Months - Feedback.svg",
  "Purple Book 887 - Untitled 4 - Feedback.svg": "Purple Book 887 - Change Modality One Year - Feedback.svg",
  "Purple Book 1037 - Untitled 1 - Feedback.svg": "Purple Book 1037 - Refer for Continued Care - Feedback.svg",
  "Purple Book 1037 - Untitled 2 - Feedback.svg": "Purple Book 1037 - REBT for Session Limits - Feedback.svg",
  "Purple Book 1037 - Untitled 3 - Feedback.svg": "Purple Book 1037 - Sue Managed Care - Feedback.svg",
  "Purple Book 1037 - Untitled 4 - Feedback.svg": "Purple Book 1037 - Secret Additional Sessions - Feedback.svg",
  "Purple Book 1043 - Untitled 1 - Feedback.svg": "Purple Book 1043 - Required Physician Contact - Feedback.svg",
  "Purple Book 1043 - Untitled 2 - Feedback.svg": "Purple Book 1043 - Seek Permission for Contact - Feedback.svg",
  "Purple Book 1043 - Untitled 3 - Feedback.svg": "Purple Book 1043 - Mental Health Complaint Exception - Feedback.svg",
  "Purple Book 1043 - Untitled 4 - Feedback.svg": "Purple Book 1043 - Abuse Reporting Exception - Feedback.svg",
  "Purple Book 1049 - Untitled 1 - Feedback.svg": "Purple Book 1049 - Record Custodian Contacts Clients - Feedback.svg",
  "Purple Book 1049 - Untitled 2 - Feedback.svg": "Purple Book 1049 - Departing Counsellor Contacts Clients - Feedback.svg",
  "Purple Book 1049 - Untitled 3 - Feedback.svg": "Purple Book 1049 - Client Responsible for Contact - Feedback.svg",
  "Purple Book 1049 - Untitled 4 - Feedback.svg": "Purple Book 1049 - No Contact Obligation - Feedback.svg",
  "Purple Book 209 - Untitled 1 - Feedback.svg": "Purple Book 209 - Directive Counselling - Feedback.svg",
  "Purple Book 209 - Untitled 2 - Feedback.svg": "Purple Book 209 - Transactional Analysis - Feedback.svg",
  "Purple Book 209 - Untitled 3 - Feedback.svg": "Purple Book 209 - Paraphrasing - Feedback.svg",
  "Purple Book 209 - Untitled 4 - Feedback.svg": "Purple Book 209 - Free Association - Feedback.svg",
  "Purple Book 213 - Untitled 1 - Feedback.svg": "Purple Book 213 - Free Association - Feedback.svg",
  "Purple Book 213 - Untitled 2 - Feedback.svg": "Purple Book 213 - Insight - Feedback.svg",
  "Purple Book 213 - Untitled 3 - Feedback.svg": "Purple Book 213 - Transference - Feedback.svg",
  "Purple Book 213 - Untitled 4 - Feedback.svg": "Purple Book 213 - Resistance - Feedback.svg",
  "Purple Book 223 - Untitled 1 - Feedback.svg": "Purple Book 223 - Strength of Suppression - Feedback.svg",
  "Purple Book 223 - Untitled 2 - Feedback.svg": "Purple Book 223 - Childhood Repression - Feedback.svg",
  "Purple Book 223 - Untitled 3 - Feedback.svg": "Purple Book 223 - Involuntary Repression - Feedback.svg",
  "Purple Book 223 - Untitled 4 - Feedback.svg": "Purple Book 223 - All Prior Responses - Feedback.svg",
  "Purple Book 289 - Untitled 1 - Feedback.svg": "Purple Book 289 - Punishment - Feedback.svg",
  "Purple Book 289 - Untitled 2 - Feedback.svg": "Purple Book 289 - Biofeedback - Feedback.svg",
  "Purple Book 289 - Untitled 3 - Feedback.svg": "Purple Book 289 - Pavlovian Conditioning - Feedback.svg",
  "Purple Book 289 - Untitled 4 - Feedback.svg": "Purple Book 289 - Positive Reinforcement - Feedback.svg",
  "Purple Book 305 - Untitled 1 - Feedback.svg": "Purple Book 305 - Calling for Reservations - Feedback.svg",
  "Purple Book 305 - Untitled 2 - Feedback.svg": "Purple Book 305 - Boarding the Plane - Feedback.svg",
  "Purple Book 305 - Untitled 3 - Feedback.svg": "Purple Book 305 - Imagining a Flight - Feedback.svg",
  "Purple Book 305 - Untitled 4 - Feedback.svg": "Purple Book 305 - Taking a Flight - Feedback.svg",
  "Purple Book 306 - Untitled 1 - Feedback.svg": "Purple Book 306 - Conscious Rehearsal - Feedback.svg",
  "Purple Book 306 - Untitled 2 - Feedback.svg": "Purple Book 306 - Behavioural Rehearsal - Feedback.svg",
  "Purple Book 306 - Untitled 3 - Feedback.svg": "Purple Book 306 - Fixed Role Therapy - Feedback.svg",
  "Purple Book 306 - Untitled 4 - Feedback.svg": "Purple Book 306 - Conscious and Behavioural Rehearsal - Feedback.svg",
  "Purple Book 341 - Untitled 1 - Feedback.svg": "Purple Book 341 - Affect Belief Control - Feedback.svg",
  "Purple Book 341 - Untitled 2 - Feedback.svg": "Purple Book 341 - Event Belief Consequence - Feedback.svg",
  "Purple Book 341 - Untitled 3 - Feedback.svg": "Purple Book 341 - Affect Behaviour Control - Feedback.svg",
  "Purple Book 341 - Untitled 4 - Feedback.svg": "Purple Book 341 - Authenticity Belief Consequence - Feedback.svg",
  "Purple Book 348 - Untitled 1 - Feedback.svg": "Purple Book 348 - Refuting Irrational Beliefs - Feedback.svg",
  "Purple Book 348 - Untitled 2 - Feedback.svg": "Purple Book 348 - Thought Journal - Feedback.svg",
  "Purple Book 348 - Untitled 3 - Feedback.svg": "Purple Book 348 - Emotional Release - Feedback.svg",
  "Purple Book 348 - Untitled 4 - Feedback.svg": "Purple Book 348 - Unconscious Material - Feedback.svg",
  "Purple Book 1097 - Untitled 1 - Feedback.svg": "Purple Book 1097 - Second Wave CBT - Feedback.svg",
  "Purple Book 1097 - Untitled 2 - Feedback.svg": "Purple Book 1097 - Third Wave CBT - Feedback.svg",
  "Purple Book 1097 - Untitled 3 - Feedback.svg": "Purple Book 1097 - First Wave CBT - Feedback.svg",
  "Purple Book 1097 - Untitled 4 - Feedback.svg": "Purple Book 1097 - Operant Conditioning - Feedback.svg",
  "Purple Book 355 - Untitled 1 - Feedback.svg": "Purple Book 355 - Nurturing Parent - Feedback.svg",
  "Purple Book 355 - Untitled 2 - Feedback.svg": "Purple Book 355 - Nurturing Parent - Feedback.svg",
  "Purple Book 355 - Untitled 3 - Feedback.svg": "Purple Book 355 - Nurturing Parent - Feedback.svg",
  "Purple Book 355 - Untitled 4 - Feedback.svg": "Purple Book 355 - Nurturing Parent - Feedback.svg",
  "Purple Book 369 - Untitled 1 - Feedback.svg": "Purple Book 369 - Recount a Dream - Feedback.svg",
  "Purple Book 369 - Untitled 2 - Feedback.svg": "Purple Book 369 - Thought Stopping - Feedback.svg",
  "Purple Book 369 - Untitled 3 - Feedback.svg": "Purple Book 369 - Relaxation Homework - Feedback.svg",
  "Purple Book 369 - Untitled 4 - Feedback.svg": "Purple Book 369 - Stay With the Feeling - Feedback.svg",
  "Purple Book 978 - Untitled 1 - Feedback.svg": "Purple Book 978 - William O'Hanlon - Feedback.svg",
  "Purple Book 978 - Untitled 2 - Feedback.svg": "Purple Book 978 - William Glasser - Feedback.svg",
  "Purple Book 978 - Untitled 3 - Feedback.svg": "Purple Book 978 - Milton Erickson - Feedback.svg",
  "Purple Book 978 - Untitled 4 - Feedback.svg": "Purple Book 978 - Michael White - Feedback.svg",
  "Purple Book 1055 - Untitled 1 - Feedback.svg": "Purple Book 1055 - Virginia Axline - Feedback.svg",
  "Purple Book 1055 - Untitled 2 - Feedback.svg": "Purple Book 1055 - Carl Rogers - Feedback.svg",
  "Purple Book 1055 - Untitled 3 - Feedback.svg": "Purple Book 1055 - Gerard Egan - Feedback.svg",
  "Purple Book 1055 - Untitled 4 - Feedback.svg": "Purple Book 1055 - Anna Freud - Feedback.svg",
  "Purple Book 312 - Untitled 1 - Feedback.svg": "Purple Book 312 - Sympathy - Feedback.svg",
  "Purple Book 312 - Untitled 2 - Feedback.svg": "Purple Book 312 - Closed Ended Questions - Feedback.svg",
  "Purple Book 312 - Untitled 3 - Feedback.svg": "Purple Book 312 - Interpretation Timing - Feedback.svg",
  "Purple Book 312 - Untitled 4 - Feedback.svg": "Purple Book 312 - Early Summarizing - Feedback.svg",
  "Purple Book 483 - Untitled 1 - Feedback.svg": "Purple Book 483 - Summarization - Feedback.svg",
  "Purple Book 483 - Untitled 2 - Feedback.svg": "Purple Book 483 - Clarification - Feedback.svg",
  "Purple Book 483 - Untitled 3 - Feedback.svg": "Purple Book 483 - Blocking - Feedback.svg",
  "Purple Book 483 - Untitled 4 - Feedback.svg": "Purple Book 483 - Linking - Feedback.svg",
  "Purple Book 485 - Untitled 1 - Feedback.svg": "Purple Book 485 - Summarization - Feedback.svg",
  "Purple Book 485 - Untitled 2 - Feedback.svg": "Purple Book 485 - Clarification - Feedback.svg",
  "Purple Book 485 - Untitled 3 - Feedback.svg": "Purple Book 485 - Blocking - Feedback.svg",
  "Purple Book 485 - Untitled 4 - Feedback.svg": "Purple Book 485 - Linking - Feedback.svg",
  "Purple Book 1077 - Untitled 1 - Feedback.svg": "Purple Book 1077 - Psychodynamic Group Therapy - Feedback.svg",
  "Purple Book 1077 - Untitled 2 - Feedback.svg": "Purple Book 1077 - Gestalt Therapy - Feedback.svg",
  "Purple Book 1077 - Untitled 3 - Feedback.svg": "Purple Book 1077 - Motivational Interviewing - Feedback.svg",
  "Purple Book 1077 - Untitled 4 - Feedback.svg": "Purple Book 1077 - Directive Career Counselling - Feedback.svg",
  "Purple Book 920 - Untitled 1 - Feedback.svg": "Purple Book 920 - Negative Reinforcement - Feedback.svg",
  "Purple Book 920 - Untitled 2 - Feedback.svg": "Purple Book 920 - Thought Stopping - Feedback.svg",
  "Purple Book 920 - Untitled 3 - Feedback.svg": "Purple Book 920 - Shaping - Feedback.svg",
  "Purple Book 920 - Untitled 4 - Feedback.svg": "Purple Book 920 - Quid Pro Quo - Feedback.svg",
  "Purple Book 961 - Untitled 1 - Feedback.svg": "Purple Book 961 - Thinking and Emotion - Feedback.svg",
  "Purple Book 961 - Untitled 2 - Feedback.svg": "Purple Book 961 - Difference From Peers - Feedback.svg",
  "Purple Book 961 - Untitled 3 - Feedback.svg": "Purple Book 961 - Difference From Childhood - Feedback.svg",
  "Purple Book 961 - Untitled 4 - Feedback.svg": "Purple Book 961 - Fusion - Feedback.svg",
  "Purple Book 112 - Untitled 1 - Feedback.svg": "Purple Book 112 - Age of Multicultural Counselling - Feedback.svg",
  "Purple Book 112 - Untitled 2 - Feedback.svg": "Purple Book 112 - Behaviour in Cultural Context - Feedback.svg",
  "Purple Book 112 - Untitled 3 - Feedback.svg": "Purple Book 112 - Worldview Accuracy - Feedback.svg",
  "Purple Book 112 - Untitled 4 - Feedback.svg": "Purple Book 112 - Cross Cultural Test Accuracy - Feedback.svg",
  "Purple Book 165 - Untitled 1 - Feedback.svg": "Purple Book 165 - Client of Colour Error - Feedback.svg",
  "Purple Book 165 - Untitled 2 - Feedback.svg": "Purple Book 165 - Cognitive Dissonance - Feedback.svg",
  "Purple Book 165 - Untitled 3 - Feedback.svg": "Purple Book 165 - Connotative Error - Feedback.svg",
  "Purple Book 165 - Untitled 4 - Feedback.svg": "Purple Book 165 - Confounding Variable - Feedback.svg",
  "Purple Book 182 - Untitled 1 - Feedback.svg": "Purple Book 182 - Awareness of Cultural Differences - Feedback.svg",
  "Purple Book 182 - Untitled 2 - Feedback.svg": "Purple Book 182 - Culture as Semantics - Feedback.svg",
  "Purple Book 182 - Untitled 3 - Feedback.svg": "Purple Book 182 - Return After First Session - Feedback.svg",
  "Purple Book 182 - Untitled 4 - Feedback.svg": "Purple Book 182 - Ignoring Pluralism - Feedback.svg",
  "Purple Book 193 - Untitled 1 - Feedback.svg": "Purple Book 193 - Melting Pot - Feedback.svg",
  "Purple Book 193 - Untitled 2 - Feedback.svg": "Purple Book 193 - Ethnocentrism - Feedback.svg",
  "Purple Book 193 - Untitled 3 - Feedback.svg": "Purple Book 193 - Avoiding Religious Inquiry - Feedback.svg",
  "Purple Book 193 - Untitled 4 - Feedback.svg": "Purple Book 193 - Salad Bowl Model - Feedback.svg",
  "Purple Book 588 - Untitled 1 - Feedback.svg": "Purple Book 588 - Positive Transference - Feedback.svg",
  "Purple Book 588 - Untitled 2 - Feedback.svg": "Purple Book 588 - Negative Transference - Feedback.svg",
  "Purple Book 588 - Untitled 3 - Feedback.svg": "Purple Book 588 - Gender Bias - Feedback.svg",
  "Purple Book 588 - Untitled 4 - Feedback.svg": "Purple Book 588 - Sex Wage Discrimination - Feedback.svg",
  "Purple Book 593 - Untitled 1 - Feedback.svg": "Purple Book 593 - Ethnocentric Bias - Feedback.svg",
  "Purple Book 593 - Untitled 2 - Feedback.svg": "Purple Book 593 - Asian American Career Patterns - Feedback.svg",
  "Purple Book 593 - Untitled 3 - Feedback.svg": "Purple Book 593 - African American Career Patterns - Feedback.svg",
  "Purple Book 593 - Untitled 4 - Feedback.svg": "Purple Book 593 - Bias Free Inventories - Feedback.svg",
  "Purple Book 1039 - Untitled 1 - Feedback.svg": "Purple Book 1039 - Psychiatric Referral - Feedback.svg",
  "Purple Book 1039 - Untitled 2 - Feedback.svg": "Purple Book 1039 - Dialectical Behaviour Therapy - Feedback.svg",
  "Purple Book 1039 - Untitled 3 - Feedback.svg": "Purple Book 1039 - Family Systems Explanation - Feedback.svg",
  "Purple Book 1039 - Untitled 4 - Feedback.svg": "Purple Book 1039 - Sexual Orientation and Mental Health - Feedback.svg",
  "Purple Book 290 - Untitled 1 - Feedback.svg": "Purple Book 290 - Concreteness - Feedback.svg",
  "Purple Book 290 - Untitled 2 - Feedback.svg": "Purple Book 290 - Selective Empathy - Feedback.svg",
  "Purple Book 290 - Untitled 3 - Feedback.svg": "Purple Book 290 - Counsellor Genuineness - Feedback.svg",
  "Purple Book 290 - Untitled 4 - Feedback.svg": "Purple Book 290 - Freudian Concept - Feedback.svg",
  "Purple Book 291 - Untitled 1 - Feedback.svg": "Purple Book 291 - Understanding and Communicating - Feedback.svg",
  "Purple Book 291 - Untitled 2 - Feedback.svg": "Purple Book 291 - Behaviourism - Feedback.svg",
  "Purple Book 291 - Untitled 3 - Feedback.svg": "Purple Book 291 - Understanding and Behaviourism - Feedback.svg",
  "Purple Book 291 - Untitled 4 - Feedback.svg": "Purple Book 291 - Sympathy - Feedback.svg",
  "Purple Book 313 - Untitled 1 - Feedback.svg": "Purple Book 313 - EMDR - Feedback.svg",
  "Purple Book 313 - Untitled 2 - Feedback.svg": "Purple Book 313 - Accurate Empathy - Feedback.svg",
  "Purple Book 313 - Untitled 3 - Feedback.svg": "Purple Book 313 - Confrontation - Feedback.svg",
  "Purple Book 313 - Untitled 4 - Feedback.svg": "Purple Book 313 - Sympathy - Feedback.svg",
  "Purple Book 319 - Untitled 1 - Feedback.svg": "Purple Book 319 - Counsellor as Expert - Feedback.svg",
  "Purple Book 319 - Untitled 2 - Feedback.svg": "Purple Book 319 - Vertical Relationship - Feedback.svg",
  "Purple Book 319 - Untitled 3 - Feedback.svg": "Purple Book 319 - Horizontal Relationship - Feedback.svg",
  "Purple Book 319 - Untitled 4 - Feedback.svg": "Purple Book 319 - Empathy Unnecessary - Feedback.svg",
  "Purple Book 385 - Untitled 1 - Feedback.svg": "Purple Book 385 - Confrontation - Feedback.svg",
  "Purple Book 385 - Untitled 2 - Feedback.svg": "Purple Book 385 - Giving Advice - Feedback.svg",
  "Purple Book 385 - Untitled 3 - Feedback.svg": "Purple Book 385 - Psychological Testing - Feedback.svg",
  "Purple Book 385 - Untitled 4 - Feedback.svg": "Purple Book 385 - Person Centred Conditions - Feedback.svg",
  "Purple Book 398 - Untitled 1 - Feedback.svg": "Purple Book 398 - Basic Empathy - Feedback.svg",
  "Purple Book 398 - Untitled 2 - Feedback.svg": "Purple Book 398 - Basic Empathy - Feedback.svg",
  "Purple Book 398 - Untitled 3 - Feedback.svg": "Purple Book 398 - Basic Empathy - Feedback.svg",
  "Purple Book 398 - Untitled 4 - Feedback.svg": "Purple Book 398 - Basic Empathy - Feedback.svg",
  "Purple Book 328 - Untitled 1 - Feedback.svg": "Purple Book 328 - Contracting - Feedback.svg",
  "Purple Book 328 - Untitled 2 - Feedback.svg": "Purple Book 328 - Confrontation - Feedback.svg",
  "Purple Book 328 - Untitled 3 - Feedback.svg": "Purple Book 328 - Paraphrasing - Feedback.svg",
  "Purple Book 328 - Untitled 4 - Feedback.svg": "Purple Book 328 - Parroting - Feedback.svg",
  "Purple Book 394 - Untitled 1 - Feedback.svg": "Purple Book 394 - Verbal Tracking - Feedback.svg",
  "Purple Book 394 - Untitled 2 - Feedback.svg": "Purple Book 394 - Clarifying - Feedback.svg",
  "Purple Book 394 - Untitled 3 - Feedback.svg": "Purple Book 394 - Reflection - Feedback.svg",
  "Purple Book 394 - Untitled 4 - Feedback.svg": "Purple Book 394 - Paraphrasing - Feedback.svg",
  "Purple Book 396 - Untitled 1 - Feedback.svg": "Purple Book 396 - Modality and Learning Disability - Feedback.svg",
  "Purple Book 396 - Untitled 2 - Feedback.svg": "Purple Book 396 - Age and Doctoral Degree - Feedback.svg",
  "Purple Book 396 - Untitled 3 - Feedback.svg": "Purple Book 396 - NCC Certification - Feedback.svg",
  "Purple Book 396 - Untitled 4 - Feedback.svg": "Purple Book 396 - Competence Power and Intimacy - Feedback.svg",
  "Purple Book 935 - Untitled 1 - Feedback.svg": "Purple Book 935 - Positive Transference - Feedback.svg",
  "Purple Book 935 - Untitled 2 - Feedback.svg": "Purple Book 935 - Negative Transference - Feedback.svg",
  "Purple Book 935 - Untitled 3 - Feedback.svg": "Purple Book 935 - Countertransference - Feedback.svg",
  "Purple Book 935 - Untitled 4 - Feedback.svg": "Purple Book 935 - Ambivalent Transference - Feedback.svg",
  "Purple Book 435 - Untitled 1 - Feedback.svg": "Purple Book 435 - Unique Problems - Feedback.svg",
  "Purple Book 435 - Untitled 2 - Feedback.svg": "Purple Book 435 - Universal Solution - Feedback.svg",
  "Purple Book 435 - Untitled 3 - Feedback.svg": "Purple Book 435 - Both Prior Responses - Feedback.svg",
  "Purple Book 435 - Untitled 4 - Feedback.svg": "Purple Book 435 - Shared Human Experience - Feedback.svg",
  "Purple Book 500 - Untitled 1 - Feedback.svg": "Purple Book 500 - Agree With Adolescent - Feedback.svg",
  "Purple Book 500 - Untitled 2 - Feedback.svg": "Purple Book 500 - Perspective Taking and Role Play - Feedback.svg",
  "Purple Book 500 - Untitled 3 - Feedback.svg": "Purple Book 500 - Positive Experiences Only - Feedback.svg",
  "Purple Book 500 - Untitled 4 - Feedback.svg": "Purple Book 500 - Put Adolescent on Hot Seat - Feedback.svg"
});
const QUESTION_BY_FILE=Object.fromEntries(Object.entries(CANONICAL_NAMES).flatMap(([legacyId,currentId])=>{const m=legacyId.match(/q([1-6])(?:[-_.]|$)/i);if(m)return [[currentId,Number(m[1])]];const sg=legacyId.match(/sg-(\d+)/i);const n=sg&&QUESTION_BY_SG[Number(sg[1])];return n?[[currentId,n]]:[]}));
const TRIANGLE_VIEW_BY_ID=Object.fromEntries(Object.entries(SOURCE_ID_RENAMES).flatMap(([sourceId,previousId])=>/ought-learning-visuals/i.test(sourceId)?[[CANONICAL_NAMES[previousId],'triangle-learn']]:/triangle-visuals-valence/i.test(sourceId)?[[CANONICAL_NAMES[previousId],'triangle-compare']]:/triangle-visuals/i.test(sourceId)?[[CANONICAL_NAMES[previousId],'triangle-explore']]:[]));
function loadRenamedStorage(key){let stored={};try{stored=JSON.parse(localStorage.getItem(key))||{}}catch(e){}const migrated={};let changed=false;for(const [id,value] of Object.entries(stored)){const nextId=ID_RENAMES[id]||id;migrated[nextId]=value;if(nextId!==id)changed=true}if(changed)try{localStorage.setItem(key,JSON.stringify(migrated))}catch(e){}return migrated}
let status=loadRenamedStorage('drawings');
let edits=loadRenamedStorage('drawing-svg-edits-v2');
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n};
const escapeText=s=>String(s||'');
function isOriginalKnowledge(item){return /^(?:clinical-supervision|standard-error-of-measurement|sem-family-tree|parenting-styles-matrix|shared-therapeutic-contracting|dialectical-behavior-therapy|emic-and-etic-distinction)-knowledge\.svg$/i.test(item.file)}
function questionNumber(item){
  if(isOriginalKnowledge(item))return null;
  if(Array.isArray(item.questions)&&item.questions.length===1)return Number(item.questions[0]);
  const mapped=QUESTION_BY_FILE[item.file];if(mapped)return mapped;
  const m=item.file.match(/q([1-6])(?:[-_.]|$)/i);if(m)return Number(m[1]);
  const sg=item.file.match(/sg-(\d+)/i);return sg&&QUESTION_BY_SG[Number(sg[1])]||null;
}
function triangleView(item){if(item.triangleComponentId)return 'triangle-learn';const mapped=TRIANGLE_VIEW_BY_ID[item.file];if(mapped)return mapped;const match=item.file.match(/^triangle-(learn|explore)-/i);return match?'triangle-'+match[1].toLowerCase():null}
function isTriangle(item){return Boolean(triangleView(item))}
// Component categories are many-to-many: every view references the same item identity.
// This registry currently covers *existing Library records only*. It does not claim
// to enumerate the native Canvas/3D terminal, endpoint or transition components.
const TRIANGLE_CATEGORY_RULES=Object.freeze({
  'triangle-terminal': /terminal|intentional|habitual|reactive|object/i,
  'triangle-lines': /line|relation|connection|axis|arousal|dominance|valence/i,
  'triangle-ends': /end|endpoint|terminal|tip/i,
  'triangle-transitions': /transition|morph|animation|rotate|motion/i,
  'triangle-layers': /triangle|shape|layer|outline|geometry/i,
  'triangle-labels': /label|colour|color|semantic|etymology|people/i
});
const triangleCategoriesById=new Map(ITEMS.filter(item=>triangleView(item)).map(item=>{
  if(Array.isArray(item.categories))return [item.file,item.categories.filter(id=>Object.hasOwn(TRIANGLE_CATEGORY_RULES,id))];
  const searchable=item.file+' '+item.title;
  return [item.file,Object.entries(TRIANGLE_CATEGORY_RULES).filter(([,rule])=>rule.test(searchable)).map(([id])=>id)];
}));
function triangleCategories(item){return triangleCategoriesById.get(item.file)||[]}

function groupFor(item){
  const f=item.file.toLowerCase();
  if(/feedback/.test(f))return 'Feedback';
  if(/all-answers/.test(f))return 'All Answers';
  if(/etymology|2-term/.test(f))return 'Etymology';
  if(isOriginalKnowledge(item))return 'Original Knowledge Source';
  if(/knowledge/.test(f))return 'Theory and Concepts';
  if(/people/.test(f))return 'People';
  const view=triangleView(item);
  if(/compare/.test(f))return 'Compare';
  if(view==='triangle-learn')return 'Triangle Learn';
  if(view==='triangle-explore')return 'Triangle Explore';
  return view?'Triangle':'Study SVG';
}
function downloadFilename(item){return item.file;}
function displayName(item){
  const question=questionNumber(item);
  return `${groupFor(item)}${question?` · Q${question}`:''}`;
}
function matches(item,tab){
  // 3D geometry and motion require genuine native renderer exports, not SVG proxies.
  if(tab.startsWith('3d-'))return false;
  const qn=questionNumber(item),f=item.file.toLowerCase(),title=item.title.toLowerCase();
  if(/^q[1-6]$/.test(tab))return qn===Number(tab.slice(1));
  if(tab==='feedback')return /feedback/.test(f);
  if(tab==='answers')return /all-answers/.test(f);
  if(tab==='etymology')return /etymology|2-term/.test(f)&&!isTriangle(item);
  if(tab==='theory')return /knowledge/.test(f)&&!isTriangle(item)&&!isOriginalKnowledge(item);
  if(tab==='knowledge-sources')return isOriginalKnowledge(item);
  if(tab==='people')return /people/.test(f)&&!isTriangle(item)&&!/combined-people|people-by-question/i.test(f);
  if(tab==='combined-people')return /combined-people|people-by-question/i.test(f)&&!isTriangle(item);
  if(tab==='triangle-learn')return triangleView(item)==='triangle-learn';
  if(tab==='triangle-explore')return triangleView(item)==='triangle-explore'&&!/compare|comparison candidate/i.test(f+' '+item.title);
  if(tab==='triangle-etymology')return isTriangle(item)&&/etymology/i.test(f+' '+item.title);
  if(tab==='triangle-people')return isTriangle(item)&&/people/i.test(f+' '+item.title);
  if(Object.hasOwn(TRIANGLE_CATEGORY_RULES,tab))return triangleCategories(item).includes(tab);
  return false;
}
// Canonical Triangles palette: ICC-System / Resources/triangle/components/model/palettes.js.
// These approved concept identities are distinct from the feedback correct/incorrect status colours.
const TRIANGLE_CONCEPT_COLOURS=Object.freeze({
Thoughts:'#B38FE5',Feelings:'#00BCAA',Behaviours:'#DB9046',
Ought:'#BEA1E9',Is:'#D998CE',Want:'#9AADF4',
Valence:'#53C3D8',Dominance:'#7CC591',Arousal:'#57C7B7',
Intentional:'#EC9886',Habitual:'#E1A269',Reactive:'#C8AF5F',
Be:'#7D9DEC',Do:'#C3A1F5',Reason:'#FDA9E4',
Actuality:'#A594D3',Possibility:'#D89FCE',Necessity:'#FEB0BD',
Desire:'#56AADA',Goal:'#9DB0F9',Value:'#DDB6FF',
Pleasant:'#62B19E',Unpleasant:'#70C3D4',Neutral:'#9ECEFE',
Self:'#9BAA46',Situation:'#71CB8D',Others:'#4DE3D9',
Neural:'#6DB474',Bodily:'#48CCBB',Felt:'#62DBFC',
Choice:'#DD7DA2',Planning:'#FA9580',Execution:'#FFB969',
Context:'#E37F76',Repetition:'#EDA15A',Automaticity:'#DECA63',
Orienting:'#DA8A4C',Approach:'#D0B24C',Defence:'#B0D97F'
});
// The key is the SVG filename; labels are the precise authored visual-text meaning,
// not substring matches against ordinary grammar (e.g. "is", "be" or "do").
// Expand this semantic registry when a new feedback SVG uses a Triangles concept.
const FEEDBACK_CONCEPT_LABELS=Object.freeze({
'Purple Book 1095 - Reality Therapy - Feedback.svg':{
'Want':'Want','What do I want?':'Want','Choice and':'Choice','planning':'Planning'
},
'Purple Book 1095 - REBT - Feedback.svg':{
'feeling':'Feelings','or action':'Behaviours'
}
});
const colouredFeedbackCache=new Map();
function applyFeedbackConceptColours(file,source){
 const labels=FEEDBACK_CONCEPT_LABELS[file];
 if(!labels||!source)return source;
 const key=file+'\u0000'+source;
 if(colouredFeedbackCache.has(key))return colouredFeedbackCache.get(key);
 const doc=new DOMParser().parseFromString(source,'image/svg+xml');
 if(doc.querySelector('parsererror')||doc.documentElement.localName!=='svg')return source;
 let count=0;
 for(const node of doc.querySelectorAll('text')){
   const label=(node.textContent||'').trim().replace(/\s+/g,' ');
   const concept=labels[label];
   if(!concept)continue;
   node.setAttribute('fill',TRIANGLE_CONCEPT_COLOURS[concept]);
   node.setAttribute('data-triangle-concept',concept);
   count++;
 }
 const result=count?new XMLSerializer().serializeToString(doc.documentElement):source;
 colouredFeedbackCache.set(key,result);
 return result;
}
// Feedback art may include legacy unbordered outer panels in browser-local edits.
// Keep every stroked artwork border and remove only near-canvas panels without one.
function stripFeedbackOuterPlate(svg){
 if(!svg||!svg.includes('<rect'))return svg;
 const doc=new DOMParser().parseFromString(svg,'image/svg+xml');
 if(doc.querySelector('parsererror')||doc.documentElement.localName!=='svg')return svg;
 const vb=(doc.documentElement.getAttribute('viewBox')||'').trim().split(/[\s,]+/).map(Number);
 if(vb.length!==4||vb.some(n=>!Number.isFinite(n))||vb[2]<=0||vb[3]<=0)return svg;
 let removed=false;
 for(const rect of [...doc.querySelectorAll('rect')]){
   const n=key=>Number(rect.getAttribute(key)||0);
   const x=n('x'),y=n('y'),w=n('width'),h=n('height');
   const nearCanvas=x<=vb[0]+vb[2]*.08&&y<=vb[1]+vb[3]*.08
     &&w>=vb[2]*.83&&h>=vb[3]*.88;
   // Keep stroked artwork borders. Remove only unbordered outer panels.
   if(nearCanvas&&!rect.hasAttribute('stroke')&&rect.hasAttribute('fill')){
     rect.remove();removed=true;
   }
 }
 return removed?new XMLSerializer().serializeToString(doc.documentElement):svg;
}
// Composed drawings: a slot such as <svg data-source="Feedback/Card.svg" x y width height/>
// shows the current version of another library card, so a changed card appears in every
// drawing that uses it at the next page load. Optional slot attributes: id, data-view
// (part of the card, as a viewBox) and data-label (accessible name).
const SLOT_ATTRIBUTES=new Set(['id','x','y','width','height','data-source','data-view','data-label']);
const itemBySource=new Map(ITEMS.filter(item=>item.sourceUrl).map(item=>[decodeURIComponent(item.sourceUrl.split('?')[0]),item]));
function hasSlots(svg){return Boolean(svg)&&svg.includes('data-source=')}
function slotSources(svg){
 if(!hasSlots(svg))return [];
 const doc=new DOMParser().parseFromString(svg,'image/svg+xml');
 return [...new Set([...doc.querySelectorAll('svg[data-source]')].map(slot=>itemBySource.get(slot.getAttribute('data-source'))).filter(Boolean))];
}
function fillSlots(svg){
 if(!hasSlots(svg))return svg;
 const doc=new DOMParser().parseFromString(svg,'image/svg+xml');
 if(doc.querySelector('parsererror'))return svg;
 [...doc.querySelectorAll('svg[data-source]')].forEach((slot,index)=>{
   const item=itemBySource.get(slot.getAttribute('data-source')),raw=item&&(edits[item.file]||item.svg);
   const card=raw&&!hasSlots(raw)?new DOMParser().parseFromString(currentSvg(item),'image/svg+xml').documentElement:null;
   slot.replaceChildren();
   if(!card||card.localName!=='svg'||card.querySelector('parsererror')){
     const note=doc.createElementNS('http://www.w3.org/2000/svg','text');
     note.setAttribute('x','8');note.setAttribute('y','20');note.setAttribute('font-size','10');note.setAttribute('fill','#e06c75');
     note.textContent='Card not available';slot.append(note);return;
   }
   // Cards share IDs such as "title", so make each ID unique to its slot.
   const prefix=(slot.id||'slot-'+(index+1))+'--',ids=new Set([...card.querySelectorAll('[id]')].map(node=>node.id));
   for(const node of [card,...card.querySelectorAll('*')])for(const attr of [...node.attributes]){
     if(attr.name==='id')attr.value=prefix+attr.value;
     else if(/^aria-(labelledby|describedby)$/.test(attr.name))attr.value=attr.value.split(/\s+/).map(id=>ids.has(id)?prefix+id:id).join(' ');
     else if(/href$/.test(attr.name)&&ids.has(attr.value.slice(1))&&attr.value[0]==='#')attr.value='#'+prefix+attr.value.slice(1);
     else if(attr.value.includes('url(#'))attr.value=attr.value.replace(/url\(#([^)]+)\)/g,(all,id)=>ids.has(id)?`url(#${prefix}${id})`:all);
   }
   for(const attr of card.attributes)if(!SLOT_ATTRIBUTES.has(attr.name)&&!attr.name.startsWith('xmlns'))slot.setAttribute(attr.name,attr.value);
   if(slot.hasAttribute('data-view'))slot.setAttribute('viewBox',slot.getAttribute('data-view'));
   if(slot.hasAttribute('data-label')){slot.removeAttribute('aria-labelledby');slot.setAttribute('aria-label',slot.getAttribute('data-label'))}
   slot.append(...[...card.childNodes].map(node=>doc.importNode(node,true)));
 });
 return new XMLSerializer().serializeToString(doc.documentElement);
}
async function ensureSvg(item){
 await loadSvg(item);
 await Promise.allSettled(slotSources(edits[item.file]||item.svg).map(loadSvg));
}
async function loadSvg(item){
 if(item.svg!==null)return;
 if(!item.svgLoad){
   // no-cache: ask the server for the current version on each page load.
   item.svgLoad=fetch(item.sourceUrl,{cache:'no-cache'}).then(response=>{
     if(!response.ok)throw new Error('Could not load the SVG file');
     return response.text();
   }).then(svg=>{item.svg=svg}).finally(()=>{item.svgLoad=null});
 }
 await item.svgLoad;
}
function currentSvg(item){
 const original=edits[item.file]||item.svg;
 if(hasSlots(original))return fillSlots(original);
 if(!/feedback\.svg$/i.test(item.file))return original;
 return applyFeedbackConceptColours(item.file,stripFeedbackOuterPlate(original));
}
function previewSvg(item){
 const svg=currentSvg(item);
 if(!/etymology\.svg$/i.test(item.file))return svg;
 const ink=bk.value==="#111d2e"||bk.value==="#000000"?"#eef5ff":"#000000";
 return svg.replace(/<svg\\b([^>]*)>/i,(_match,attrs)=>'<svg'+( /\\bfill=/.test(attrs)?attrs:attrs+' fill="'+ink+'"')+'>')
   .replace(/fill="currentColor"/g,'fill="'+ink+'"');
}
function persistStatus(){try{localStorage.setItem('drawings',JSON.stringify(status))}catch(e){}}
function persistEdits(){try{localStorage.setItem('drawing-svg-edits-v2',JSON.stringify(edits));return true}catch(e){alert('The browser could not save this SVG edit. The edit has not been saved.');return false}}
const g=document.getElementById('g'),fl=document.getElementById('fl'),q=document.getElementById('q'),st=document.getElementById('st'),jump=document.getElementById('jump'),pt=document.getElementById('pt'),pf=document.getElementById('pf'),bk=document.getElementById('bk'),viewHelp=document.getElementById('viewHelp');
const cardByFile=new Map();
for(const item of ITEMS){
  const c=el('article','c');c.dataset.file=item.file;
  const heading=el('b','',item.title);c.append(heading);
  const meta=el('div','subtitle',downloadFilename(item)+' · '+displayName(item));c.append(meta);
  const stage=el('div','svg-stage'),img=el('img');if(/feedback\.svg$/i.test(item.file))c.dataset.feedback='true';img.alt=item.title;img.loading='lazy';stage.append(img);c.append(stage);
  const actions=el('div','card-actions');
  const mk=(key,label)=>{const b=el('button','btn',label);b.onclick=()=>{status[item.file]=status[item.file]===key?'':key;persistStatus();render()};actions.append(b);return b};
  const ok=mk('ok','Looks good'),fix=mk('fix','Needs fixing'),del=mk('del','Delete');
  const copy=el('button','btn','Copy SVG');copy.onclick=async()=>{try{await ensureSvg(item);await navigator.clipboard.writeText(currentSvg(item));copy.textContent='Copied';setTimeout(()=>copy.textContent='Copy SVG',1100)}catch(e){copy.textContent='Copy blocked'}};actions.append(copy);
  const download=el('button','btn','Download SVG');download.onclick=async()=>{try{await ensureSvg(item)}catch(e){alert('Could not load this SVG.');return}const blob=new Blob([currentSvg(item)],{type:'image/svg+xml'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=downloadFilename(item);a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};actions.append(download);
  const edit=el('button','btn','Edit SVG');edit.onclick=async()=>{try{await ensureSvg(item);openEditor(item)}catch(e){alert('Could not load this SVG.')}};actions.append(edit);
  const actionToggle=el('button','btn compact-actions-toggle','Show actions');actionToggle.type='button';actionToggle.setAttribute('aria-expanded','false');actionToggle.setAttribute('aria-label','Show actions for '+item.title);actionToggle.onclick=()=>{const open=c.classList.toggle('actions-open');actionToggle.setAttribute('aria-expanded',String(open));actionToggle.textContent=open?'Hide actions':'Show actions';actionToggle.setAttribute('aria-label',(open?'Hide':'Show')+' actions for '+item.title)};
  c.append(actionToggle,actions);g.append(c);
  item.card=c;item.img=img;item.ok=ok;item.fix=fix;item.del=del;
  cardByFile.set(item.file,c);
  jump.add(new Option(`${item.title} ${displayName(item)}`,item.file));
}
jump.prepend(new Option('Jump to drawing...',''));jump.value='';
for(const tab of TABS){const b=el('button','filter-btn',tab.label);b.type='button';b.setAttribute('role','tab');b.dataset.tab=tab.id;b.onclick=()=>{active=tab.id;render()};(tab.id.startsWith('q')?document.getElementById('questionFilters'):fl).append(b)}
for(const tab of OBJECT3D_TABS){
  // 3D categories belong to the native Triangle Gallery, not the SVG card filters.
  const link=el('a','filter-btn',tab.label);
  link.href='Triangle%20Gallery.html?category='+encodeURIComponent(tab.label);
  document.getElementById('object3dFilters').append(link);
}
function tabItems(){return ITEMS.filter(item=>matches(item,active))}
function render(){
  const t=q.value.toLowerCase();let shown=0,good=0,total=0;
  for(const item of ITEMS){
    const p=status[item.file]||'';
    const match=matches(item,active)&&(item.file+' '+item.title+' '+item.words).toLowerCase().includes(t)&&(st.value?(p||'none')===st.value:p!=='del');
    item.card.hidden=!match;if(match)shown++;
    if(item.migrated && item.svg===null && (!edits[item.file] || hasSlots(edits[item.file]))){
      item.img.src=item.sourceUrl;
      if(match && !item.previewLoad){
        item.previewLoad=ensureSvg(item).then(()=>{
          item.img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(previewSvg(item));
        }).catch(()=>{}).finally(()=>{item.previewLoad=null});
      }
    }else{
      item.img.src=item.sourceUrl&&!item.migrated&&!edits[item.file]?item.sourceUrl:'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(previewSvg(item));
    }
    for(const [button,key] of [[item.ok,'ok'],[item.fix,'fix'],[item.del,'del']]){button.classList.toggle('active',p===key);if(key==='del')button.textContent=p==='del'?'Restore':'Delete'}
    if(matches(item,active)&&p!=='del'){total++;if(p==='ok')good++}
  }
  if(typeof window.renderTriangle3DObjects==='function')shown+=window.renderTriangle3DObjects(active,t);
  for(const b of document.querySelectorAll('.sidebar-nav .filter-btn')){const selected=b.dataset.tab===active;b.classList.toggle('active',selected);b.setAttribute('aria-selected',selected?'true':'false')}
  pt.textContent=good+' / '+total+' look good';pf.style.width=(total?100*good/total:0)+'%';
  const label=[...TABS,...OBJECT3D_TABS].find(t=>t.id===active)?.label||'';
  const hint=active.startsWith('3d-')?'These are individual canonical graph nodes, layers and semantic edges. Canvas styling, terminal geometry and transitions are not yet exported.':Object.hasOwn(TRIANGLE_CATEGORY_RULES,active)?'Existing SVG records matching this category are shown provisionally. Native Triangle Canvas/3D component extraction and shared source-linked previews are not yet available; these are not a complete inventory.':active==='combined-people'?'These layouts use the existing People cards as live source slots. The note on each layout says what position and lines mean. Changes to source cards appear on reload.':active.startsWith('q')?'Every SVG identified for this question appears here. The same SVG is shared with its subject tab; saved edits follow it across both views.':active.startsWith('triangle-')?'Triangle materials are grouped here. Triangle Etymology and Triangle People will show any matching triangle SVGs included in this file.':'This tab collects SVGs by subject. Blank Feedback cards are linked to original Purple Book answer positions and can be edited or downloaded.';
  viewHelp.textContent=label+' · '+shown+(active.startsWith('3d-')?' source-derived components':' visible SVG'+(shown===1?'':'s'))+'. '+hint+(active==='feedback'?' · Source version: Feedback clean v4':'');
  let empty=g.querySelector('.empty-state');if(!shown){if(!empty){empty=el('div','empty-state');empty.className='empty-state';g.append(empty)}empty.textContent=active.startsWith('3d-')?'No matching 3D objects in this category yet. Existing SVG drawings remain under Drawing views.':'No SVGs match this tab and the current search or status filter.'}else if(empty)empty.remove();
}
const sidebar=document.getElementById('librarySidebar'),sidebarToggle=document.getElementById('sidebarToggle');
function setSidebarOpen(open){sidebar.hidden=!open;sidebarToggle.setAttribute('aria-expanded',String(open));sidebarToggle.textContent=open?'◀ Hide sidebar':'▶ Show sidebar'}
sidebarToggle.onclick=()=>setSidebarOpen(sidebar.hidden);
// A mostly horizontal left swipe closes the mobile sidebar; vertical swipes scroll it.
let sidebarTouch=null;
sidebar.addEventListener('touchstart',event=>{if(!window.matchMedia('(max-width: 700px)').matches||event.touches.length!==1||event.target.closest('input, textarea, select')){sidebarTouch=null;return}const touch=event.touches[0];sidebarTouch={x:touch.clientX,y:touch.clientY,id:touch.identifier}},{passive:true});
sidebar.addEventListener('touchend',event=>{if(!sidebarTouch)return;const touch=[...event.changedTouches].find(point=>point.identifier===sidebarTouch.id);if(touch){const dx=touch.clientX-sidebarTouch.x,dy=touch.clientY-sidebarTouch.y;if(dx<=-60&&Math.abs(dx)>Math.abs(dy)*1.4)setSidebarOpen(false)}sidebarTouch=null},{passive:true});
sidebar.addEventListener('touchcancel',()=>{sidebarTouch=null},{passive:true});
function connectChoices(id,select){const buttons=[...document.getElementById(id).querySelectorAll('button')];function sync(){buttons.forEach(button=>{const selected=button.dataset.value===select.value;button.classList.toggle('active',selected);button.setAttribute('aria-pressed',String(selected))})}buttons.forEach(button=>button.onclick=()=>{select.value=button.dataset.value;select.dispatchEvent(new Event('change'));sync()});sync();return sync}
const syncStatus=connectChoices('statusChoices',st);connectChoices('backgroundChoices',bk);
const jumpSearch=document.getElementById('jumpSearch'),jumpResults=document.getElementById('jumpResults');
function renderJumpResults(){jumpResults.replaceChildren();const text=jumpSearch.value.trim().toLowerCase();if(!text){jumpResults.textContent='Type a name to find a drawing.';return}const matches=ITEMS.filter(item=>(item.title+' '+item.file+' '+displayName(item)).toLowerCase().includes(text));for(const item of matches.slice(0,50)){const button=el('button','jump-result',item.title+' · '+displayName(item));button.type='button';button.onclick=()=>{jump.value=item.file;jump.dispatchEvent(new Event('change'));syncStatus()};jumpResults.append(button)}if(!matches.length)jumpResults.textContent='No drawings found.';else if(matches.length>50){const hint=el('p','view-help','Showing first 50 matches. Add more words to narrow the list.');jumpResults.append(hint)}}
jumpSearch.addEventListener('input',renderJumpResults);renderJumpResults();
q.oninput=st.onchange=render;
jump.onchange=()=>{if(!jump.value)return;const item=ITEMS.find(i=>i.file===jump.value);if(!item)return;const n=questionNumber(item);if(n)active='q'+n;else if(item.bookQuestion)active='feedback';q.value='';st.value='';render();item.card.scrollIntoView({block:'center',behavior:'smooth'});jump.value=''};
const layoutButtons=[...document.querySelectorAll('#layoutChoices button')];function setLayout(layout){g.classList.toggle('list',layout==='list');g.classList.toggle('compact-grid',layout==='compact');layoutButtons.forEach(button=>{const selected=button.dataset.layout===layout;button.classList.toggle('active',selected);button.setAttribute('aria-pressed',String(selected))})}layoutButtons.forEach(button=>button.onclick=()=>setLayout(button.dataset.layout));setLayout('grid');
bk.onchange=()=>{const checker=bk.value==='checker';g.style.setProperty('--preview-bg',checker?'#fff':bk.value);g.style.setProperty('--bk',checker?'transparent':bk.value);g.classList.toggle('checker-preview',checker);render()};
document.getElementById('th').onclick=()=>{const r=document.documentElement;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark'};
const panel=el('div','edit-panel'),box=el('section','edit-box'),editorTitle=el('h2','', 'Edit SVG');editorTitle.style.margin='0';editorTitle.style.fontSize='16px';
const editorHint=el('p','view-help','Edits are saved in this browser and shared by every tab that shows this SVG.');editorHint.style.margin='0';
const textarea=el('textarea');textarea.setAttribute('aria-label','SVG markup');const editorActions=el('div','edit-actions');
const cancel=el('button','btn','Cancel'),reset=el('button','btn','Restore original'),save=el('button','btn','Save SVG');editorActions.append(reset,cancel,save);box.append(editorTitle,editorHint,textarea,editorActions);panel.append(box);document.body.append(panel);let editing=null;
function openEditor(item){editing=item;editorTitle.textContent='Edit SVG · '+item.title;const raw=edits[item.file]||item.svg;textarea.value=hasSlots(raw)?raw:currentSvg(item);panel.classList.add('open');textarea.focus()}
function closeEditor(){panel.classList.remove('open');editing=null}
cancel.onclick=closeEditor;panel.onclick=e=>{if(e.target===panel)closeEditor()};
reset.onclick=()=>{if(!editing)return;textarea.value=editing.svg};
save.onclick=()=>{if(!editing)return;const value=textarea.value.trim();let doc;try{doc=new DOMParser().parseFromString(value,'image/svg+xml')}catch(e){alert('This SVG could not be parsed.');return}if(doc.querySelector('parsererror')||doc.documentElement?.localName!=='svg'){alert('Please provide valid SVG markup with an <svg> root element.');return}const previous=edits[editing.file];edits[editing.file]=value;if(!persistEdits()){if(previous===undefined)delete edits[editing.file];else edits[editing.file]=previous;return}const file=editing.file;closeEditor();render();if(hasSlots(value))ensureSvg(ITEMS.find(i=>i.file===file)).then(render,()=>{});const card=cardByFile.get(file);if(card)card.scrollIntoView({block:'center',behavior:'smooth'})};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&panel.classList.contains('open'))closeEditor()});
bk.onchange();