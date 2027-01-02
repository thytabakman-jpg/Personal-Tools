/* Terminal dispatch and shared scene composition.
 * Individual artwork lives in named *-object.js files; the valence variants
 * share an axis frame. The manifest loads artwork before this
 * dispatcher. Camera and spatial drawing remain in geometry.js and
 * object-geometry.js; Gallery and standalone reuse the same runtime.
 */
// === Motion profiles and defence choreography ===
// All 27 canonical terminal identities are reviewed by this module.
// One renderer serves miniature and expanded leaves; unknown identities retain
// the legacy terminalGlyph() fallback for compatibility.
// Semantic pacing is per glyph, not tied to camera speed or radius.
// Stationary meanings breathe; directed actions have a readable onset, travel and hold.
const TERMINAL_MOTION_SCALE=Object.freeze({
 Be:1.9,Do:1.35,Reason:1.4,Actuality:2,Possibility:2,Necessity:1.9,
 Desire:1.2,Goal:1.15,Value:1.7,
 Pleasant:1.9,Unpleasant:1.9,Neutral:1.9,
 Self:1.3,Situation:1.65,Others:1.3,
 Neural:1.4,Bodily:1.05,Felt:1.85,
 Choice:1.5,Planning:1.35,Execution:1.35,
 Context:1.9,Repetition:1.7,Automaticity:1.5,
 Orienting:1.5,Approach:1.5,Defence:1.5
});
// Six illustrative biological responses, not additional graph concepts.
// The shared orbit moves the local reference frames; each response has its
// own bounded clock and organism/stimulus geometry in that frame.
const DEFENCE_RESPONSES=Object.freeze([
 ['Fight',5.8,.04],['Flight',4.9,.22],['Freeze',7.1,.41],
 ['Submission',6.7,.58],['Avoidance',6.1,.73],['Guarding',7.6,.89]
]);
function defenceMotionFrame(t,index,still=false){
 const [name,period,offset]=DEFENCE_RESPONSES[index];
 const cycle=still?.50:motionCycle(t/period+offset);
 const approach=motionSmooth(cycle/.28)*(1-motionSmooth((cycle-.66)/.34));
 const response=motionSmooth((cycle-.18)/.22)*(1-motionSmooth((cycle-.70)/.30));
 const escape=motionSmooth((cycle-.27)/.13)*(1-motionSmooth((cycle-.64)/.36));
 const angle=(still?0:t*.075)+index*2*Math.PI/DEFENCE_RESPONSES.length-Math.PI/2;
 const radius=.58+(still?0:.014*Math.sin(t*.31));
 const origin=[radius*Math.cos(angle),radius*Math.sin(angle)];
 // Local +x points towards the diamond threat. No local cue or agent teleports.
 let x=-.073,y=0,rx=.079,ry=.082,cue=.205-.060*approach,guard=0,rigidity=0;
 switch(name){
  case 'Fight':
   x+=.050*response;rx+=.008+.017*response;ry+=.008+.024*response;
   cue+=.070*response;break;
  case 'Flight':
   x-=.137*escape;rx+=.012+.014*escape;ry-=.010+.016*escape;break;
  case 'Freeze':
   rigidity=1;break;
  case 'Submission':
   x-=.020*response;y+=.045*response;rx-=.006+.008*response;ry-=.020+.025*response;break;
  case 'Avoidance':
   x+=.039*response;y-=.151*response;rx-=.012;ry+=.012;break;
  case 'Guarding':
   guard=response;break;
 }
 return {name,cycle,origin,angle,agent:[x,y],rx,ry,cue,guard,rigidity,response};
}
// AI CONTRACT: terminal painter, NOT a concept classifier.
// Input k is an exact canonical identity; at is a screen-space anchor, r is
// its pixel radius, detail gates text, paint is the target Canvas context,
// hostCamera owns 3D orientation. Return true only when this function painted
// the identity; false delegates to terminalGlyph's legacy fallback.
// Semantic grouping for edit routing (not a replacement for canonical names):
// - Modal: Actuality / Possibility / Necessity / Choice.
// - Motivation and action: Desire / Goal / Value / Planning / Execution / Do.
// - Experience and regulation: Neural / Bodily / Felt / Pleasant / Unpleasant /
//   Neutral / Orienting / Approach / Defence / Automaticity.
// - Context and agency: Be / Reason / Self / Situation / Others / Context /
//   Repetition. Do not assume these groups imply identical visual semantics.
// Visual constraints: glyphs use one concept colour, support small radii,
// reduced motion and the same host camera as the standalone and Gallery.
// Shared progress normalization for pure terminal semantic models.
// Keeps model evaluation independent of Canvas, camera and frame clocks.
// === 2. Pure semantic models (Canvas-independent) ===
function terminalProgress(progress) {
 return Math.max(0,Math.min(1,progress));
}
// Semantic model for the two modal branch glyphs. This returns world-space
// geometry and a commitment state, with no Canvas, camera or animation access.
// Contract: both concepts expose the same alternatives; Choice differs only
// by selectedIndex. Callers provide progress in [0,1] when animating Choice.
function modalAlternativesModel(identity,progress=0){
 if(identity!=='Possibility'&&identity!=='Choice')return null;
 const origin=[-.82,0,0],fork=[-.28,0,0];
 const endpoints=[[.69,-.44,-.48],[.84,0,.05],[.69,.44,.48]];
 const selectedIndex=identity==='Choice'?1:null;
 const endpoint=selectedIndex===null?null:endpoints[selectedIndex];
 const clamped=terminalProgress(progress);
 const marker=endpoint===null?null:fork.map((v,axis)=>v+(endpoint[axis]-v)*clamped);
 return {origin,fork,endpoints,selectedIndex,marker};
}
// Necessity encodes one identical invariant in several distinct contexts.
// Context placement is world-space; local vertices are relative to each centre.
// This model is independent of Canvas, camera, animation and screen scale.
function necessityContextsModel(){
 const centres=[[-.57,0,-.46],[0,0,.34],[.57,0,-.26]];
 const invariant=[[0,-.115,0],[0,.07,-.105],[0,.07,.105]];
 return centres.map(centre=>({
  centre,
  vertices:invariant.map(offset=>offset.map((value,axis)=>centre[axis]+value)),
  loopRadius:.25,
  loopPlane:'yz'
 }));
}
// Planning and Execution share one ordered route. The former displays
// anticipated steps; the latter traverses that exact route by arc length.
// This model has no Canvas or animation dependencies.
function actionRouteModel(){
 const points=[[-.83,.24],[-.42,-.13],[-.04,.14],[.36,-.32],[.80,-.16]];
 // One authored route owns both its 2D semantic plan and its 3D rendering.
 // Arc-length progress must use the actual XYZ path, not a flattened XY path:
 // otherwise the cursor visibly accelerates through depth-bearing segments.
 const depths=[.12,-.20,.22,-.16,.10];
 const spatialPoints=points.map(([x,y],index)=>[x,y,depths[index]]);
 const distances=terminalArcDistances(spatialPoints);
 return {points,spatialPoints,distances};
}
// Orienting changes the location of attention; Approach changes the agent's
// location. Both share a fixed agent/stimulus frame, without Canvas coupling.
function orientApproachModel(identity,progress=0){
 if(identity!=='Orienting'&&identity!=='Approach')return null;
 const agentStart=[-.40,0],stimulus=[.67,0],focusStart=[-.22,0];
 const u=terminalProgress(progress);
 const lerp=(a,b,f)=>a.map((value,i)=>value+(b[i]-value)*f);
 return {
  agentStart,stimulus,focusStart,
  attention:identity==='Orienting'?lerp(focusStart,stimulus,u):null,
  agentPosition:identity==='Approach'?lerp(agentStart,stimulus,.72*u):agentStart
 };
}
// Canonical reviewed-terminal dispatch; keep this list aligned with the graph identities.
// The array is intentionally separate from the painter so AI tools can audit
// coverage without entering the Canvas drawing implementation.
// === 3. Reviewed terminal identity inventory ===
// Pure world-space route sampling. Shared by Planning and Execution; no Canvas,
// camera, screen anchor or terminal state is read here. Keep it independently
// testable and avoid rebuilding these closures for every terminal paint.
// Shared world-space interpolation and route helpers: object-geometry.js.
// Shared spatial artwork primitives for canonical leaves and Ought details.
// Real XYZ tube faces, shaded junctions and surfaces. Screen space is reserved
// for text; no automatic XY relief, duplicate camera or generic shape fallback.
// === 4. Shared world-space XYZ painting primitives ===
// Shared XYZ painter is owned by object-geometry.js.
// Shared scene-composition operations. These consume the existing painter;
// they do not own camera projection, semantic models or Canvas lifecycle.
// === Reviewed identity contract index (code navigation, not artwork data) ===
// Every identity is owned by exactly one family painter below. The index is
// intentionally descriptive: geometry and visuals remain in their own cases.
// Each case has the same ordered review vocabulary: intent, parameters,
// XYZ geometry, motion, rendering, labels, invariant.
// A contract describes an object; it does not select a renderer or override
// any case's parameters, coordinates, animation, labels or colours.
// === 5. Identity-specific artwork composition ===
function terminalCompositionHelpers(art,c,r,detail){
 const {line:spatialLine,node:spatialNode,loop:spatialLoop,
  farToNear:spatialFarToNear,path:beamPath,shell}=art;
 const unit=motionUnit;
 const spatialPath=(points,opacity=.75,w=1,close=false)=>beamPath(points,opacity,w,c,close);
 const lab=(a,s,col=c)=>{if(detail>.65&&r>=42){const q=art.overlay(a);text(s,q.x,q.y,Math.min(W<500?11:14,Math.max(8,r*.14)),col,600);}};
 const seek=(pts,u,col=c,size=.09,opacity=1)=>{
  spatialNode(actionSpatialPoint(pts,terminalArcDistances(pts),u),size,opacity,col);
 };
 const agent=(p,size=.15,opacity=1)=>{spatialNode(p,size,opacity);shell(p,size*1.25,.20*opacity);};
 const actionSpatialRoutePaint=(points,opacity=.5,dashed=false)=>{
  if(opacity<=0||points.length<2)return;
  if(!dashed){
   // Routes retain authored world-space XYZ coordinates; the host camera
   // supplies parallax without adding opaque beam faces.
   for(let i=1;i<points.length;i++)
    spatialLine(points[i-1],points[i],opacity,1.25);
   return;
  }
  for(let i=0;i<points.length-1;i++){
   const a=points[i],b=points[i+1];
   for(let j=0;j<5;j++){
    spatialLine(spatialMix(a,b,j/5),spatialMix(a,b,(j+.55)/5),opacity);
   }
  }
 };
 const drawModalAlternatives=(identity,phase=0)=>{
  const progress=unit(phase/.57);
  const model=modalAlternativesModel(identity,progress);
  if(!model)return;
  const {origin,fork,endpoints,selectedIndex,marker}=model;
  const selectedMode=selectedIndex!==null;
  spatialLine(origin,fork,selectedMode?.82:.8,selectedMode?1.2:1.3);
  spatialNode(origin,selectedMode?.052:.055);
  spatialNode(fork,selectedMode?.052:.055);
  spatialFarToNear(endpoints.map((endpoint,index)=>({endpoint,index})),item=>item.endpoint).forEach(({endpoint,index})=>{
   const selected=selectedMode&&index===selectedIndex;
   const opacity=selectedMode?(selected?.98:.34):.70;
   spatialLine(fork,endpoint,opacity,selected?2.1:selectedMode?1:1.2);
   spatialLoop(endpoint,selected?.12:selectedMode?.085:.105,'yz',selectedMode?opacity*.75:.52);
   // Possibility and Choice share genuinely spatial alternatives, including
   // edge-on views; commitment is expressed by emphasis, not new geometry.
   spatialLoop(endpoint,selected?.095:.075,'xz',opacity*.23);
   spatialNode(endpoint,selectedMode?.05:.052,selectedMode?opacity:.92);
  });
  if(marker)spatialNode(marker,.055,phase<.57?.94:.25);
 };

 return {spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives};
}
// Shared animation clock and easing aliases for all reviewed terminal identities.
// This is timing only; geometry and canonical identity selection stay separate.
function terminalMotionContext(k){
 // Reduced motion freezes the shared clock; identity scenes may select a stable pose.
 const t=reduced?1.75:isGyroPhase*3*(TERMINAL_MOTION_SCALE[k]||1);
 const cyc=motionCycle,osc=motionWave;
 return {t,pi:Math.PI,cyc,osc,unit:motionUnit,gate:motionGate,
  smooth:motionSmooth,fadeCycle:motionFadeCycle,f:osc(t*.7),v:cyc(t*.19)};
}

// OBJECT CASE CONTRACT: intent -> parameters -> XYZ geometry -> motion ->
// rendering -> labels -> invariants. These are logical sections, not mandatory
// new functions. Preserve each object's geometry, paint order and styling.
// Verify finite XYZ, still poses, camera rotation, miniature/expanded views,
// standalone, Gallery and OBS output.
// The dispatcher creates one scene-state vocabulary and passes it directly
// to each family. Do not rebuild or copy it: this keeps the native camera,
// painting context and identity-specific coordinates in one ownership path.
// Core concepts and modal identities.
// Returns true when the identity is owned by this family.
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

// This dispatcher composes identity-specific scenes from the semantic models
// and shared painter. Keep a case here only when its meaning needs a distinct
// composition; avoid separate per-identity rendering engines.
// Cases follow REVIEWED_TERMINAL_IDENTITIES in graph leaf order; related valence cases share one block.
// Within each case, keep semantic intent, model/coordinates, motion, projected painting
// and labels in that sequence as dependencies permit. Shared models stay above the dispatcher.
// === 6. Canonical identity dispatch ===
function reviewedTerminalGlyph(k,at,r,detail=0,paint=ctx,hostCamera=view()){
 if(!REVIEWED_TERMINAL_IDENTITIES.includes(k))return false;
 const {t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v}=terminalMotionContext(k);
 const c=displayConceptColour(k);
 const art=objectSpatialPainter(at,r,hostCamera,paint,c);
 const {line:spatialLine,node:spatialNode,loop:spatialLoop,face:spatialFace,
  project:spatial,farToNear:spatialFarToNear,path:beamPath,shell,arrow,box}=art;
 const {spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives}=
  terminalCompositionHelpers(art,c,r,detail);

 paint.save();
 const state={k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,beamPath,shell,arrow,box,spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives};
 try{
  if(!paintTerminalConcepts(state)&&!paintTerminalExperience(state))paintTerminalActions(state); }finally{paint.restore();}
 return true;
}
// The 27 canonical identities are handled above. This generic fallback
// is only for unreviewed identities; removed legacy per-identity branches were
// unreachable because reviewedTerminalGlyph returns first for all 27.
// === 7. Compatibility fallback ===
function terminalGlyph(k,at,r,detail=0,hostCamera=view()){
 if(reviewedTerminalGlyph(k,at,r,detail,ctx,hostCamera))return;
 const c=displayConceptColour(k),t=isGyroPhase*3,f=.5+.5*Math.sin(t);
 const angle=.14*Math.sin(t*.55),co=Math.cos(angle),si=Math.sin(angle);
 const pos=(x,y)=>({x:at.x+r*(x*co-y*si),y:at.y+r*(x*si+y*co)});
 const centre=pos(0,0),moving=pos(.46*Math.cos(t),.36*Math.sin(t));
 ctx.save();
 ctx.strokeStyle=c;ctx.lineWidth=detail?1.8:1.2;
 ctx.beginPath();ctx.ellipse(centre.x,centre.y,r*.52,r*(.40+.10*f),angle,0,2*Math.PI);ctx.stroke();
 ctx.fillStyle=c;ctx.beginPath();ctx.arc(moving.x,moving.y,detail?4:Math.max(1,4*.43),0,2*Math.PI);ctx.fill();
 ctx.restore();
}
