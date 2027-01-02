/* Canonical individual 3D object definition inventory and semantic contracts.
 * Every authored 3D object belongs here regardless of clickability, graph depth,
 * or current paint path. Scene composition and camera are not object definitions.
 * The 27 terminal and Ought detail dispatchers select the individual artwork.
 * Scene composition and the existing renderers retain their visual behaviour.
 * Loaded before terminal-objects.js and semantic-geometry.js in manifest.json.
 */
const REVIEWED_TERMINAL_IDENTITIES=Object.freeze([
  'Be', 'Do', 'Reason', 'Actuality', 'Possibility', 'Necessity',
  'Desire', 'Goal', 'Value', 'Pleasant', 'Unpleasant', 'Neutral',
  'Self', 'Situation', 'Others', 'Neural', 'Bodily', 'Felt',
  'Choice', 'Planning', 'Execution', 'Context', 'Repetition',
  'Automaticity', 'Orienting', 'Approach', 'Defence'
]);

const TERMINAL_OBJECT_CONTRACTS=Object.freeze({
 'Be':Object.freeze({intent:"current state versus ideal state",geometry:"two depth-separated state anchors",invariant:"discrepancy connection"}),
 'Do':Object.freeze({intent:"obligation versus performed action",geometry:"subject, gate, directed route",invariant:"gate between subject and action"}),
 'Reason':Object.freeze({intent:"reasoning versus obligation",geometry:"premises, junction and outcome",invariant:"distinct supporting links"}),
 'Actuality':Object.freeze({intent:"realised state versus possibility",geometry:"one volumetric realised marker",invariant:"single actual state"}),
 'Possibility':Object.freeze({intent:"accessible alternatives without commitment",geometry:"shared fork and three depth-separated endpoints",invariant:"no selected branch"}),
 'Necessity':Object.freeze({intent:"invariant across accessible contexts",geometry:"three contexts and repeated local invariant",invariant:"same invariant in every context"}),
 'Desire':Object.freeze({intent:"attraction without commitment",geometry:"agent, attractive target and field",invariant:"uncommitted attraction"}),
 'Goal':Object.freeze({intent:"directed target versus desire",geometry:"agent, target and directed route",invariant:"identifiable target"}),
 'Value':Object.freeze({intent:"stable evaluative orientation",geometry:"faceted depth-bearing crystal and compass",invariant:"finite face normals"}),
 'Pleasant':Object.freeze({intent:"positive valence",geometry:"shared valence axis and positive direction",invariant:"positive identity remains distinct"}),
 'Unpleasant':Object.freeze({intent:"negative valence",geometry:"shared valence axis and negative direction",invariant:"negative identity remains distinct"}),
 'Neutral':Object.freeze({intent:"neutral valence",geometry:"shared valence axis and neutral position",invariant:"neutral identity remains distinct"}),
 'Self':Object.freeze({intent:"self-reference versus surroundings",geometry:"focal centre and peripheral anchors",invariant:"focal self identifiable"}),
 'Situation':Object.freeze({intent:"environment versus agent",geometry:"agent, environment and barrier",invariant:"distinct environmental structure"}),
 'Others':Object.freeze({intent:"other agents versus self",geometry:"multiple separated agents",invariant:"plural agents remain distinct"}),
 'Neural':Object.freeze({intent:"neural signalling versus felt or bodily experience",geometry:"dendrites, soma, axon, myelin and terminals",invariant:"connected neuron and distance-based pulse"}),
 'Bodily':Object.freeze({intent:"physiological activation",geometry:"body envelope and internal channels",invariant:"channels remain within body"}),
 'Felt':Object.freeze({intent:"subjective feeling versus physiological process",geometry:"spatial intensity-wave field",invariant:"subjective experience distinct"}),
 'Choice':Object.freeze({intent:"commitment versus possibility",geometry:"same fork and endpoints as Possibility",invariant:"one branch selected"}),
 'Planning':Object.freeze({intent:"anticipated action route",geometry:"ordered depth-bearing route waypoints",invariant:"shared XYZ route model"}),
 'Execution':Object.freeze({intent:"enacted action versus planning",geometry:"shared route and moving agent",invariant:"continuous XYZ traversal"}),
 'Context':Object.freeze({intent:"contextual influence versus focal response",geometry:"cue, response and nested enclosure",invariant:"focal object remains present"}),
 'Repetition':Object.freeze({intent:"recurrent episodes",geometry:"depth-separated repeated actions",invariant:"distinct episodes"}),
 'Automaticity':Object.freeze({intent:"cue-driven learned response",geometry:"cue and response route",invariant:"cue remains identifiable"}),
 'Orienting':Object.freeze({intent:"attention shift versus approach",geometry:"fixed agent, focus and stimulus",invariant:"agent does not relocate"}),
 'Approach':Object.freeze({intent:"movement toward stimulus",geometry:"agent and stimulus with travel route",invariant:"agent moves toward target"}),
 'Defence':Object.freeze({intent:"distinct responses to threat",geometry:"six organism-threat relations",invariant:"six distinct stable responses"}),
});

const SEMANTIC_3D_OBJECT_CONTRACTS=Object.freeze({
 Is:Object.freeze({intent:'descriptive and modal relationships',geometry:'spatial modal rings and positions',invariant:'possibility, actuality and necessity remain distinguishable'}),
 Ought:Object.freeze({intent:'normative relationships',geometry:'native Ought groups and depth-aware detail',invariant:'normative group and detail identities remain distinct'}),
 Feelings:Object.freeze({intent:'affective dimensional space',geometry:'valence, arousal and dominance axes and lenses',invariant:'axis direction retains meaning under camera motion'}),
 Thoughts:Object.freeze({intent:'thought-related semantic product space',geometry:'authored spatial tiles and relationships',invariant:'thought categories remain distinguishable'}),
 Intentional:Object.freeze({intent:'intentional action relationships',geometry:'Choice, Planning and Execution positions and edges',invariant:'each action identity remains distinct'}),
 root:Object.freeze({intent:'top-level psychology perspectives',geometry:'native triangle scene geometry',invariant:'Thoughts, Feelings and Behaviours remain distinct'}),
 Reactive:Object.freeze({intent:'reactive response relationships',geometry:'orienting and response spatial relationships',invariant:'reactive concepts retain their identity'}),
 Want:Object.freeze({intent:'desire and goal-related relationships',geometry:'semantic point-and-edge layout from graph topology',invariant:'graph-authored children remain distinguishable'}),
 Behaviours:Object.freeze({intent:'behavioural modes',geometry:'semantic point-and-edge layout from graph topology',invariant:'intentional, habitual and reactive remain distinct'}),
 Habitual:Object.freeze({intent:'habitual action relationships',geometry:'semantic point-and-edge layout from graph topology',invariant:'graph-authored habitual children remain distinguishable'}),
 Valence:Object.freeze({intent:'positive-to-negative affect dimension',geometry:'authored dimensional axis',invariant:'valence orientation is preserved'}),
 Arousal:Object.freeze({intent:'activation dimension of affect',geometry:'authored dimensional axis',invariant:'arousal orientation is preserved'}),
 Dominance:Object.freeze({intent:'perceived control dimension of affect',geometry:'authored dimensional axis',invariant:'dominance orientation is preserved'})
});
const OBJECT_3D_DEFINITIONS=Object.freeze({...TERMINAL_OBJECT_CONTRACTS,...SEMANTIC_3D_OBJECT_CONTRACTS});
function object3DDefinition(identity){
 if(Object.hasOwn(OBJECT_3D_DEFINITIONS,identity))return OBJECT_3D_DEFINITIONS[identity];
 const detail=typeof detailRecord==='function'?detailRecord(identity):null;
 if(detail?.parent==='Ought'&&identity.startsWith('Ought:'))return Object.freeze({
  intent:detail.name,geometry:detail.kind+' illustration',invariant:detail.formal
 });
 return null;
}

// Runtime inventory: graph identities and authored scene identities are both
// included. This is an index, not a second graph or renderer. Graph ancestry,
// semantic relationships and ordered children stay owned by model/graph.js.
function object3DInventory(){
 const identities=new Set(Object.keys(OBJECT_3D_DEFINITIONS));
 if(typeof data==='object'&&data){
  for(const [space,record] of Object.entries(data)){
   identities.add(space);
   for(const child of record?.nodes||[])identities.add(child);
  }
 }
 if(typeof detailRegistry!=='undefined')for(const [key,record] of detailRegistry.byId)if(record.parent==='Ought'&&key.startsWith('Ought:'))identities.add(key);
 return Object.freeze([...identities].sort());
}
// All authored 3D identities share one lookup entry point. A graph identity
// without a hand-authored contract remains explicitly marked as unreviewed,
// rather than receiving an invented semantic invariant or fake geometry.
function object3DRecord(identity){
 if(!object3DInventory().includes(identity))return null;
 const contract=object3DDefinition(identity);
 return Object.freeze({
  identity,
  family:REVIEWED_TERMINAL_IDENTITIES.includes(identity)?'terminal':'semantic',
  reviewed:Boolean(contract),
  contract,
  renderOwner:identity.startsWith('Ought:')?'ought-'+identity.slice(6).toLowerCase()+'-detail.js':REVIEWED_TERMINAL_IDENTITIES.includes(identity)?identity.toLowerCase()+'-object.js':identity==='root'?'geometry.js':identity==='Is'?'is-object.js':identity==='Thoughts'?'thoughts-product-object.js':identity==='Ought'?'ought-object.js':['Feelings','Valence','Arousal','Dominance'].includes(identity)?'affect-object.js':'semantic-geometry.js'
 });
}

// Individual artwork dispatch shares the canonical identity owner.
function paintTerminalConcepts(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;
 switch(k){

  // BE | XYZ: two state anchors and discrepancy.
  // Invariant: separation survives camera rotation; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Be':paintBeObject(state);break;

  // DO | XYZ: subject, gate and action route.
  // Invariant: gate stays between subject and action; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Do':paintDoObject(state);break;

  // REASON | XYZ: reasoning structure and links.
  // Invariant: reason stays distinct from obligation; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Reason':paintReasonObject(state);break;

  // ACTUALITY | XYZ: realised state marker.
  // Invariant: actual state differs from alternatives; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Actuality':paintActualityObject(state);break;

  // POSSIBILITY | XYZ: modal branches.
  // Invariant: all alternatives remain available; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Possibility':paintPossibilityObject(state);break;

  // NECESSITY | XYZ: contextual invariant.
  // Invariant: the invariant holds in every context; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Necessity':paintNecessityObject(state);break;

  // DESIRE | XYZ: attraction field.
  // Invariant: desire differs from a committed goal; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Desire':paintDesireObject(state);break;

  // GOAL | XYZ: target and directed path.
  // Invariant: target remains identifiable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Goal':paintGoalObject(state);break;

  // VALUE | XYZ: faceted 3D geometry.
  // Invariant: finite normals and depth-ordered faces; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Value':paintValueObject(state);break;

  default:return false;
 }
 return true;
}

// Experience, embodiment and social identities.
// Returns true when the identity is owned by this family.
function paintTerminalExperience(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;
 switch(k){
  // VALENCE | shared geometry, distinct positive/negative/neutral semantics.
  // Invariant: all three identities remain independently dispatchable.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Pleasant':paintPleasantObject(state);break;
  case 'Unpleasant':paintUnpleasantObject(state);break;
  case 'Neutral':paintNeutralObject(state);break;

  // SELF | XYZ: self-reference and surrounding frame.
  // Invariant: self remains identifiable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Self':paintSelfObject(state);break;

  // SITUATION | XYZ: environment and agent.
  // Invariant: environment differs from agent; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Situation':paintSituationObject(state);break;

  // OTHERS | XYZ: multiple agents.
  // Invariant: agents remain distinct; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Others':paintOthersObject(state);break;

  // NEURAL: dedicated reference artwork; same shared painter and state.
  case 'Neural':paintNeuralObject(state);break;

  // BODILY | XYZ: body channels.
  // Invariant: channels remain inside authored body; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Bodily':paintBodilyObject(state);break;

  // FELT | XYZ: intensity waves.
  // Invariant: felt experience differs from bodily change; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Felt':paintFeltObject(state);break;

  // CHOICE | XYZ: modal branches and selection.
  // Invariant: one branch is committed; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Choice':paintChoiceObject(state);break;

  default:return false;
 }
 return true;
}

// Action, repetition, orientation and defence.
// Returns true when the identity is owned by this family.
function paintTerminalActions(state){
 const {k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=state;
 switch(k){
  // PLANNING | XYZ: anticipated route.
  // Invariant: XYZ arc-length sampling; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Planning':paintPlanningObject(state);break;

  // EXECUTION | XYZ: route and moving agent.
  // Invariant: continuous XYZ route traversal; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Execution':paintExecutionObject(state);break;

  // CONTEXT | XYZ: nested contextual structure.
  // Invariant: context does not replace focal object; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Context':paintContextObject(state);break;

  // REPETITION | XYZ: recurrent episodes.
  // Invariant: episodes remain distinct; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Repetition':paintRepetitionObject(state);break;

  // AUTOMATICITY | XYZ: cue and response.
  // Invariant: cue remains identifiable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Automaticity':paintAutomaticityObject(state);break;

  // ORIENTING | XYZ: attention and target.
  // Invariant: orienting differs from approach; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Orienting':paintOrientingObject(state);break;

  // APPROACH | XYZ: agent and target trajectory.
  // Invariant: movement stays target-directed; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Approach':paintApproachObject(state);break;

  // DEFENCE | XYZ: six threat responses.
  // Invariant: all six remain distinct and still-mode stable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Defence':paintDefenceObject(state);break;
  default:return false;
 }
 return true;
}

function paintOughtDetail(key,detailState){
 switch(key){
 case 'Ought:G': paintOughtGDetail(detailState);break;
 case 'Ought:C': paintOughtCDetail(detailState);break;
 case 'Ought:I': paintOughtIDetail(detailState);break;
 case 'Ought:Q': paintOughtQDetail(detailState);break;
 case 'Ought:SDL-Be': paintOughtSdlBeDetail(detailState);break;
 case 'Ought:SDL-Do': paintOughtSdlDoDetail(detailState);break;
 case 'Ought:SDL-Reason': paintOughtSdlReasonDetail(detailState);break;
 case 'Ought:G3-Be': paintOughtG3BeDetail(detailState);break;
 case 'Ought:G3-Do': paintOughtG3DoDetail(detailState);break;
 case 'Ought:G3-Reason': paintOughtG3ReasonDetail(detailState);break;
 case 'Ought:STIT-Be': paintOughtStitBeDetail(detailState);break;
 case 'Ought:STIT-Do': paintOughtStitDoDetail(detailState);break;
 case 'Ought:STIT-Reason': paintOughtStitReasonDetail(detailState);break;
 case 'Ought:W-Be': paintOughtWBeDetail(detailState);break;
 case 'Ought:W-Do': paintOughtWDoDetail(detailState);break;
 case 'Ought:W-Reason': paintOughtWReasonDetail(detailState);break;
 default: return false;
 }
 return true;
}
