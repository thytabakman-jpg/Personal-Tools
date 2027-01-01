/* ===== model/palettes.js ===== */
// Approved OKLCH-balanced colour tree (Triangles Colour Dial v2). Keep the neutral root unchanged.
const palettes = {
  "anchored": {
    "root": "#b3c7df",
    "Thoughts": "#B38FE5",
    "Feelings": "#00BCAA",
    "Behaviours": "#DB9046",
    "Ought": "#BEA1E9",
    "Is": "#D998CE",
    "Want": "#9AADF4",
    "Valence": "#53C3D8",
    "Dominance": "#7CC591",
    "Arousal": "#57C7B7",
    "Intentional": "#EC9886",
    "Habitual": "#E1A269",
    "Reactive": "#C8AF5F",
    "Be": "#7D9DEC",
    "Do": "#C3A1F5",
    "Reason": "#FDA9E4",
    "Actuality": "#A594D3",
    "Possibility": "#D89FCE",
    "Necessity": "#FEB0BD",
    "Desire": "#56AADA",
    "Goal": "#9DB0F9",
    "Value": "#DDB6FF",
    "Pleasant": "#62B19E",
    "Unpleasant": "#70C3D4",
    "Neutral": "#9ECEFE",
    "Self": "#9BAA46",
    "Situation": "#71CB8D",
    "Others": "#4DE3D9",
    "Neural": "#6DB474",
    "Bodily": "#48CCBB",
    "Felt": "#62DBFC",
    "Choice": "#DD7DA2",
    "Planning": "#FA9580",
    "Execution": "#FFB969",
    "Context": "#E37F76",
    "Repetition": "#EDA15A",
    "Automaticity": "#DECA63",
    "Orienting": "#DA8A4C",
    "Approach": "#D0B24C",
    "Defence": "#B0D97F"
  }
};
// Existing research and animated review assets retain their geometry; map their legacy concept tokens to the same palette.
const legacyTriangleColourConcepts = {
  "#B474F4": "Thoughts",
  "#1DB8AA": "Feelings",
  "#E69B4C": "Behaviours",
  "#C0A0E7": "Ought",
  "#DB98CC": "Is",
  "#9DACF4": "Want",
  "#54C2DB": "Valence",
  "#78C594": "Dominance",
  "#55C7BA": "Arousal",
  "#EC9983": "Intentional",
  "#DFA367": "Habitual",
  "#C6B05F": "Reactive",
  "#809CEC": "Be",
  "#C6A0F3": "Do",
  "#FFA9E1": "Reason",
  "#A894D2": "Actuality",
  "#DA9FCC": "Possibility",
  "#FFB1BB": "Necessity",
  "#57A9DD": "Desire",
  "#9FAFFB": "Goal",
  "#E0B5FE": "Value",
  "#60B1A1": "Pleasant",
  "#71C2D6": "Unpleasant",
  "#A0CDFF": "Neutral",
  "#97AB49": "Self",
  "#6CCC91": "Situation",
  "#4BE3DD": "Others",
  "#68B477": "Neural",
  "#45CCBE": "Bodily",
  "#64DBFF": "Felt",
  "#DF7D9E": "Choice",
  "#FA967C": "Planning",
  "#FCBB67": "Execution",
  "#E38072": "Context",
  "#EBA257": "Repetition",
  "#DACB64": "Automaticity",
  "#D98B49": "Orienting",
  "#CEB24B": "Approach",
  "#ADD981": "Defence"
};
function recolourTriangleLegacy(source){return source.replace(/#[0-9a-f]{6}\b/gi,token=>{const k=legacyTriangleColourConcepts[token.toUpperCase()];return k?palettes.anchored[k]:token;});}

/* Owner-approved Thoughts display palette. Scoped to the new visual treatment;
   the existing 39-concept anchored palette remains the canonical educational mapping. */
const thoughtsVisual=Object.freeze({
  anchors:triangleVisualDefinitions.Thoughts.anchors,
  relationLabels:triangleVisualDefinitions.Thoughts.relationLabels,
  is:triangleVisualDefinitions['Thoughts.Is'].colors,
  want:triangleVisualDefinitions['Thoughts.Want'].colors,
  four:triangleVisualDefinitions['Thoughts.Ought.Four'].colors,
  framework:triangleVisualDefinitions['Thoughts.Ought.Twelve'].colors,
  target:triangleVisualDefinitions['Thoughts.Ought.Twelve'].target
});

// Spatial displays preserve the approved local visual vocabulary at every scale.
// Educational concept tokens remain canonical via color(); framework roles are separate.
function displayConceptColour(concept){
  const space=parent[concept];
  const overrides=space==='Thoughts'?thoughtsVisual.anchors:space==='Is'?thoughtsVisual.is:space==='Want'?thoughtsVisual.want:null;
  return overrides?.[concept] || color(concept);
}

// Valence measurement roles are distinct from taxonomy identity: preserve the
// reviewed red unpleasant pole and green pleasant pole in both native models.
function valencePolarityColour(pole){
  if(pole==='unpleasant')return '#EF8798';
  if(pole==='pleasant')return color('Pleasant');
  return color('Neutral');
}
