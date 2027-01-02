/* Canonical terminal artwork | AI navigation and ownership
 *
 * Owner: 27 reviewed terminal identities, their pure semantic models,
 * motion choreography, reusable XYZ painting primitives and compositions.
 * Consumer: geometry.js supplies the host camera and projection; the Gallery
 * adapter and isolated view reuse this renderer rather than duplicating it.
 * Loaded after geometry.js by src/manifest.json.
 *
 * SEARCH ROUTES (in source order)
 * 1. TERMINAL_MOTION_SCALE / DEFENCE_RESPONSES / defenceMotionFrame
 *    -> identity pacing and illustrative defence motion.
 * 2. terminalProgress / modalAlternativesModel / necessityContextsModel /
 *    actionRouteModel / orientApproachModel -> camera-free concept models.
 * 3. REVIEWED_TERMINAL_IDENTITIES -> canonical inventory (27).
 * 4. terminalSpatialPainter -> shared XYZ faces, paths, projection and depth.
 * 5. terminalCompositionHelpers -> concept-specific authored compositions.
 * 6. reviewedTerminalGlyph -> identity dispatch; terminalGlyph -> fallback.
 *
 * CHANGE CONTRACT
 * - Edit meaning -> world-space model -> motion -> geometry -> label ->
 *   small and expanded rendering; keep pure models Canvas-independent.
 * - Preserve Possibility/Choice commitment, Necessity invariance, reduced
 *   motion, camera parity and the light holographic visual language.
 * - Do not move camera, graph taxonomy, navigation, Gallery integration,
 *   publishing or Study Guide compatibility into this file.
 * - Verify standalone, Gallery and OBS rendering, not only XYZ data.
 * - Integration/release instructions: Applications/Triangles/README.md.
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
const REVIEWED_TERMINAL_IDENTITIES=Object.freeze([
  'Be', 'Do', 'Reason', 'Actuality', 'Possibility', 'Necessity',
  'Desire', 'Goal', 'Value', 'Pleasant', 'Unpleasant', 'Neutral',
  'Self', 'Situation', 'Others', 'Neural', 'Bodily', 'Felt',
  'Choice', 'Planning', 'Execution', 'Context', 'Repetition',
  'Automaticity', 'Orienting', 'Approach', 'Defence'
]);
// Pure world-space route sampling. Shared by Planning and Execution; no Canvas,
// camera, screen anchor or terminal state is read here. Keep it independently
// testable and avoid rebuilding these closures for every terminal paint.
const TERMINAL_GEOMETRY=Object.freeze({loopSegments:24,strokeScale:.027,arrowMaxLength:.16,faceMaxOpacity:.12});
function spatialMix(a,b,u){
 return a.map((value,axis)=>value+(b[axis]-value)*u);
}
// Sample a polyline by physical XYZ distance, not by its vertex count.
// A path is a finite, non-degenerate sequence in one consistent dimension.
// Reject duplicate consecutive waypoints: they create zero-width intervals
// whose interpolation depends on which side of the duplicate is sampled.
function terminalArcDistances(points){
 if(!Array.isArray(points)||points.length<2)throw Error('Terminal path requires two points');
 const dimension=points[0]?.length;
 if(![2,3].includes(dimension)||points.some(p=>!Array.isArray(p)||p.length!==dimension||!p.every(Number.isFinite))){
  throw Error('Terminal path requires finite, consistently dimensioned coordinates');
 }
 const lengths=points.slice(1).map((p,i)=>Math.hypot(...p.map((v,j)=>v-points[i][j])));
 if(lengths.some(length=>!(length>0)&&Number.isFinite(length)))throw Error('Terminal path has repeated waypoints');
 const total=lengths.reduce((a,b)=>a+b,0);
 if(!Number.isFinite(total)||!(total>0))throw Error('Terminal path has invalid length');
 const distances=[0];
 for(const length of lengths)distances.push(distances.at(-1)+length/total);
 distances[distances.length-1]=1;
 return distances;
}
function actionSpatialPoint(points,distances,u){
 // Clamp finite progress, but never silently turn NaN into world coordinates.
 // At the destination remain there, rather than wrapping to the first segment.
 if(!Number.isFinite(u)||!Array.isArray(points)||!Array.isArray(distances)||
    points.length<2||distances.length!==points.length||
    !distances.every((d,i)=>Number.isFinite(d)&&(i===0?d===0:d>distances[i-1]))||
    distances[distances.length-1]!==1)throw Error('Invalid action spatial route');
 const progress=terminalProgress(u);
 if(progress>=1)return points[points.length-1].slice();
 let i=0;
 while(i<points.length-2&&progress>distances[i+1])i++;
 const span=distances[i+1]-distances[i];
 return spatialMix(points[i],points[i+1],terminalProgress((progress-distances[i])/span));
}

// Shared spatial artwork primitives for canonical leaves and Ought details.
// Real XYZ tube faces, shaded junctions and surfaces. Screen space is reserved
// for text; no automatic XY relief, duplicate camera or generic shape fallback.
// === 4. Shared world-space XYZ painting primitives ===
function terminalSpatialPainter(at,r,hostCamera,paint,c){
 const pi=Math.PI,coordinates=terminalCoordinateContract(hostCamera,at,r);
 const spatial=coordinates.project;
 const width=(w=1)=>Math.max(.65,Math.min(2.8,r*TERMINAL_GEOMETRY.strokeScale))*w;
 // Spatial meaning comes from authored XYZ coordinates and camera parallax.
 // A luminous projected stroke is the default; physical beams made simple
 // conceptual relationships appear heavy and competed with their labels.
 const spatialLine=(a,b,opacity=.8,w=1,col=c)=>{
  if(opacity<=0)return;
  const qa=spatial(a),qb=spatial(b);
  line(qa,qb,col,col,width(w)*.82,opacity,paint);
 };
 // Native camera depth controls apparent radius. A soft transparent highlight
 // keeps junctions legible without implying a solid material.
 const spatialNode=(v3,size=.045,opacity=.85,col=c)=>{
  if(opacity<=0)return;
  const q=spatial(v3),radius=Math.max(.7,r*size*q.f);
  paint.save();paint.globalAlpha*=opacity;
  paint.beginPath();paint.arc(q.x,q.y,radius,0,2*pi);
  if(radius>=2.2){
   // Keep nodes translucent and luminous rather than shaded as opaque balls.
   const light=paint.createRadialGradient(q.x,q.y,0,q.x,q.y,radius);
   light.addColorStop(0,col);
   light.addColorStop(.28,col);
   light.addColorStop(1,'rgba(16,27,49,0)');
   paint.fillStyle=light;
  }else paint.fillStyle=col;
  paint.fill();paint.restore();
 };
 // Camera-space positive z is farther away. Stable far-to-near order keeps
 // near branches and repeated context markers legible during host rotation.
 const spatialFarToNear=(items,position)=>terminalFarToNear(items,position,coordinates.depth);
 const spatialFace=(vertices,fillOpacity=.22,edgeOpacity=.9,edgeWidth=1,col=c)=>{
  if(vertices.length<3||(fillOpacity<=0&&edgeOpacity<=0))return;
  const projected=vertices.map(spatial);
  if(fillOpacity>0){
   paint.save();paint.globalAlpha*=Math.min(fillOpacity,TERMINAL_GEOMETRY.faceMaxOpacity);paint.fillStyle=col;
   paint.beginPath();
   projected.forEach((q,i)=>{if(i)paint.lineTo(q.x,q.y);else paint.moveTo(q.x,q.y);});
   paint.closePath();paint.fill();paint.restore();
  }
  if(edgeOpacity>0){
   for(let i=0;i<projected.length;i++)
    line(projected[i],projected[(i+1)%projected.length],col,col,width(edgeWidth),edgeOpacity,paint);
  }
 };
 // A loop has 24 distinct world-space vertices. The shared path renderer
 // closes it with the original projected first vertex, avoiding a redundant
 // 25th projection and guaranteeing an identical seam under camera motion.
 const spatialLoop=(centre,rad,plane='yz',opacity=.48,col=c)=>{
  const pts=Array.from({length:TERMINAL_GEOMETRY.loopSegments},(_,i)=>{const a=i*2*pi/TERMINAL_GEOMETRY.loopSegments,u=rad*Math.cos(a),v=rad*Math.sin(a);
   return plane==='yz'?[centre[0],centre[1]+u,centre[2]+v]:
    plane==='xz'?[centre[0]+u,centre[1],centre[2]+v]:
    [centre[0]+u,centre[1]+v,centre[2]];});
  // Retain world-space loops without turning each edge into a solid tube.
  for(let i=0;i<pts.length;i++)
   spatialLine(pts[i],pts[(i+1)%pts.length],opacity,.8,col);

 };
 // Paths retain authored XYZ vertices and use the same restrained stroke.
 const path=(points,opacity=.8,w=1,col=c,closed=false)=>{
  for(let i=1;i<points.length;i++)spatialLine(points[i-1],points[i],opacity,w,col);
  if(closed&&points.length>2)spatialLine(points.at(-1),points[0],opacity,w,col);
 };
 const shell=(centre,rad,opacity=.35,col=c)=>{
  for(const plane of ['xy','yz','xz'])spatialLoop(centre,rad,plane,opacity,col);
 };
 const arrow=(a,b,opacity=.8,w=1,col=c)=>{
  const delta=b.map((v,i)=>v-a[i]),n=Math.hypot(...delta);if(n<1e-5)return;
  const axis=delta.map(v=>v/n),ref=Math.abs(axis[1])<.9?[0,1,0]:[1,0,0];
  const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
  const norm=u=>{const l=Math.hypot(...u);return u.map(v=>v/l);};
  const u=norm(cross(axis,ref)),v=norm(cross(axis,u));
  const length=Math.min(TERMINAL_GEOMETRY.arrowMaxLength,n*.34),base=b.map((x,i)=>x-axis[i]*length);
  spatialLine(a,base,opacity,w,col);
  const corners=Array.from({length:6},(_,i)=>{const t=i*pi/3;return base.map((x,j)=>x+length*.44*(u[j]*Math.cos(t)+v[j]*Math.sin(t)));});
  // Open wireframe arrowhead: retain world-space direction without a solid cone.
  for(let i=0;i<corners.length;i+=2)spatialLine(corners[i],b,opacity*.72,w*.8,col);
 };
 // Light spatial enclosure, with optional open front to express accessible space.
 const box=(centre,size,opacity=.22,col=c,open=false)=>{
  const v=Array.from({length:8},(_,i)=>centre.map((x,j)=>x+size[j]*(((i>>j)&1) ? .5 : -.5)));
  const ids=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]];
  // Deduplicate shared face edges: drawing each face separately doubled
  // several strokes and made transparent enclosures appear heavy.
  const edges=new Set();
  for(const face of ids.filter((_,i)=>!open||i!==0)){
   for(let i=0;i<face.length;i++){
    const a=face[i],b=face[(i+1)%face.length];
    edges.add(Math.min(a,b)+':'+Math.max(a,b));
   }
  }
  for(const edge of edges){
   const [a,b]=edge.split(':').map(Number);
   spatialLine(v[a],v[b],opacity*.72,.85,col);
  }
  return v;
 };
 // A shaped body has its own three world-space dimensions; the orientation
 // transform is supplied by the authored scene rather than the screen.
 const ellipsoid=(centre,radii,transform=v=>v,opacity=.95,col=c)=>{
  const ring=(lat,i)=>{const lon=i*pi/4;return transform([radii[0]*Math.cos(lat)*Math.cos(lon),radii[1]*Math.sin(lat),radii[2]*Math.cos(lat)*Math.sin(lon)]).map((x,j)=>x+centre[j]);};
  // Sparse latitude and longitude contours read as a light hologram,
  // without the repeated polygon edges of a faceted solid.
  for(const lat of [-pi/4,0,pi/4]){
   const contour=Array.from({length:16},(_,i)=>{
    const lon=i*2*pi/16;
    return transform([radii[0]*Math.cos(lat)*Math.cos(lon),radii[1]*Math.sin(lat),radii[2]*Math.cos(lat)*Math.sin(lon)]).map((x,j)=>x+centre[j]);
   });
   path(contour,opacity*(lat===0?.55:.34),.8,col,true);
  }
  for(const i of [0,2,4,6]){
   const meridian=Array.from({length:13},(_,j)=>ring(-pi/2+j*pi/12,i));
   path(meridian,opacity*.32,.75,col);
  }
 };
 return {project:spatial,overlay:coordinates.overlay,farToNear:spatialFarToNear,
  line:spatialLine,node:spatialNode,face:spatialFace,loop:spatialLoop,path,shell,arrow,box,ellipsoid};
}
// Shared scene-composition operations. These consume the existing painter;
// they do not own camera projection, semantic models or Canvas lifecycle.
// === Reviewed identity contract index (code navigation, not artwork data) ===
// Every identity is owned by exactly one family painter below. The index is
// intentionally descriptive: geometry and visuals remain in their own cases.
// Each case has the same ordered review vocabulary: intent, parameters,
// XYZ geometry, motion, rendering, labels, invariant.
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
  case 'Be':{
   // Current and ideal are distinct positions in one shared 3D frame.
   // The connecting distance is the discrepancy; camera rotation reveals
   // the separation without altering its meaning or the screen-space labels.
   const a=[-.48,.08,-.20],b=[.48,.08,.20],y=-.31;
   // Front-readable XY rings preserve a recognisable silhouette at zero yaw.
   // The two centres retain distinct Z positions for perspective/parallax.
   spatialLoop(a,.23,'xy',.72);spatialLoop(b,.23,'xy',.95);
   // Distinct depth meridians keep current and ideal recognisable edge-on.
   spatialLoop(a,.18,'yz',.27);spatialLoop(b,.18,'yz',.27);
   spatialNode(a,.075);spatialNode(b,.075);
   spatialLine([a[0],y,a[2]],[b[0],y,b[2]],.45+.45*f,1.3);
   spatialPath([[a[0],y-.07,a[2]],[a[0],y+.07,a[2]]],.86);
   spatialPath([[b[0],y-.07,b[2]],[b[0],y+.07,b[2]]],.86);
   spatialLoop(a,.25+.035*f,'xy',.26);spatialLoop(b,.25+.035*f,'xy',.26);
   lab([-.48,.52],'Current');lab([.48,.52],'Ideal');lab([0,-.53],'Discrepancy');break;
  }

  // DO | XYZ: subject, gate and action route.
  // Invariant: gate stays between subject and action; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Do':{
   // Obligation is a gate between a subject and an action, not a flat arrow.
   const a=[-.73,.17,-.29],gateAt=[-.14,.03,.13],b=[.70,-.14,.38],route=[a,[-.4,.17,-.29],gateAt,b];
   box(gateAt,[.24,.68,.56],.20,c,true);agent(a,.12);shell(b,.18,.28);
   // The obligation gate occupies space between actor and outcome.
   spatialLoop(gateAt,.30,'yz',.20);arrow(gateAt,b,.88,1.6);
   beamPath(route,.55,1.2);seek(route,reduced?1:cyc(t*.16));lab([0,.77],'Obligation to act');break;}

  // REASON | XYZ: reasoning structure and links.
  // Invariant: reason stays distinct from obligation; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Reason':{
   const a=[-.67,-.39,-.42],b=[-.67,.39,.42],j=[-.08,0,0],z=[.74,0,.12],
     ca=displayConceptColour('Actuality'),cb=displayConceptColour('Possibility'),q=reduced?.86:cyc(t*.15);
   spatialNode(a,.13,.95,ca);spatialNode(b,.13,.95,cb);
   arrow(a,j,.83,1.3+f,ca);arrow(b,j,.83,1.8-f,cb);spatialNode(j,.13);spatialLoop(j,.20,'yz',.22);arrow(j,z,.78,1.5);
   shell(z,.18,.5);seek([a,j],unit(q/.45),ca,.075);seek([b,j],unit((q-.07)/.45),cb,.075);
   if(q>.5)seek([j,z],unit((q-.5)/.45));lab([.12,.77],'Reasons converge on judgment');break;}

  // ACTUALITY | XYZ: realised state marker.
  // Invariant: actual state differs from alternatives; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Actuality': {
   // Actuality is one realised state, not a menu of alternatives.
   // The enclosing world-space meridians convey a bounded 3D state;
   // the solid, depth-scaled centre distinguishes it from Possibility.
   const centre=[0,0,0],radius=.37;
   spatialLoop(centre,radius,'yz',.40);
   spatialLoop(centre,radius,'xy',.30);
   // Orthogonal meridian keeps the realised state legible at side-on yaw.
   spatialLoop(centre,radius,'xz',.25);
   for(const latitude of [-.19,.19]){
    const section=Math.sqrt(radius*radius-latitude*latitude);
    spatialLoop([0,latitude,0],section,'xz',.26);
   }
   spatialNode(centre,.16,.96);
   lab([0,.70],'Realised state');
   break;
  }

  // POSSIBILITY | XYZ: modal branches.
  // Invariant: all alternatives remain available; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Possibility': {
   // Unselected branch set: accessibility without commitment.
   drawModalAlternatives('Possibility');
   lab([0,.82],'Available alternatives');
   break;
  }

  // NECESSITY | XYZ: contextual invariant.
  // Invariant: the invariant holds in every context; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Necessity': {
   // One invariant across distinct contexts, not one selected alternative.
   spatialFarToNear(necessityContextsModel(),context=>context.centre).forEach(({centre,vertices,loopRadius,loopPlane})=>{
    spatialLoop(centre,loopRadius,loopPlane,.48);
    // An orthogonal context contour keeps the shared invariant in a
    // spatial frame when its first portal is viewed edge-on.
    spatialLoop(centre,loopRadius*.78,'xz',.19);
    // The same invariant has a genuine face in every context, rather
    // than only a wire outline. Draw the translucent face first so its
    // edges and centre remain readable at small portal sizes.
    spatialFace(vertices,.035,.78,1.05);
    spatialNode(centre,.025,.58);
   });
   lab([0,.70],'Same invariant in every context');
   break;
  }

  // DESIRE | XYZ: attraction field.
  // Invariant: desire differs from a committed goal; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Desire':{
   const a=[-.68,0,-.32],b=[.66,0,.32];agent(a,.17);spatialNode(b,.15);shell(b,.25,.34);
   // One strong attraction with two faint alternative impulses avoids
   // five overlapping paths that read as a tangled cable.
   const primary=[a,[-.25,.18,-.18],[.22,.12,.13],b];
   spatialLoop(b,.28,'yz',.22);
   beamPath(primary,.86,1.65);seek(primary,reduced?1:v,c,.09);
   for(const y of [-.35,.35]){
    const q=[-.12,y,.05];spatialLine(a,q,.23,1);arrow(q,b,.25,1);
   }
   lab([0,.79],'Attraction toward wanted');break;}

  // GOAL | XYZ: target and directed path.
  // Invariant: target remains identifiable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Goal':{
   const a=[-.77,.12,-.36],b=[.44,-.04,.30],phase=reduced?.85:v,
    form=smooth(phase/.28),travel=smooth((phase-.30)/.42);
   const points=[a,[-.37,-.18,-.17],[-.05,-.18,.10],b];
   spatialNode(a,.10);shell(b,.29,.58);shell(b,.16,.63);
   spatialLoop(b,.34,'yz',.23);spatialNode(b,.09+.06*form);
   beamPath(points,.62,1.4);seek(points,travel,c,.085);
   lab([0,.80],'Intended outcome');break;}

  // VALUE | XYZ: faceted 3D geometry.
  // Invariant: finite normals and depth-ordered faces; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Value':{
   // A stable value provides an orientation in a field of possible directions.
   // A faceted 3D compass crystal, not a set of planar rings.
   // Eight triangular surface facets enclose a real XYZ volume. Depth-sort
   // facets through the native camera so turning it changes visible surfaces.
   // The invariant north pole represents the guiding principle; three
   // independent choices orbit its lower hemisphere without moving that pole.
   const north=[0,.67,0],south=[0,-.57,0];
   const belt=[[.46,0,0],[0,0,.46],[-.46,0,0],[0,0,-.46]];
   const faces=[];
   for(let i=0;i<4;i++){
    const a=belt[i],b=belt[(i+1)%4];
    faces.push([north,a,b],[south,b,a]);
   }
   spatialFarToNear(faces,vertices=>vertices.reduce((sum,p)=>sum.map((x,j)=>x+p[j]/3),[0,0,0]))
    .forEach(vertices=>{
     const a=vertices[0],b=vertices[1],d=vertices[2];
     const u=b.map((x,j)=>x-a[j]),v=d.map((x,j)=>x-a[j]);
     const normal=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
     const len=Math.hypot(...normal)||1;
     const light=[.45,.72,.53],lightLength=Math.hypot(...light);
     const lighting=Math.abs((normal[0]*light[0]+normal[1]*light[1]+normal[2]*light[2])/(len*lightLength));
     spatialFace(vertices,.045+.075*lighting,.24+.34*lighting,.8);
    });
   // The centre-to-pole needle is three-dimensional and never follows a choice.
   spatialLine(south,north,.86,1.9);
   spatialNode(north,.105,.97);spatialNode(south,.065,.58);
   // A quiet transverse compass reference gives the crystal a legible
   // orientation from oblique views without thickening its surfaces.
   spatialLoop([0,0,0],.50,'xz',.16);
   const choices=[[-.62,-.22,-.27],[.59,-.24,-.31],[.03,-.28,.66]];
   const phase=reduced?.70:cyc(t*.12),chosen=Math.min(2,Math.floor(phase*3));
   for(let i=0;i<choices.length;i++){
    const q=choices[i],active=i===chosen;
    spatialLine([0,-.12,0],q,active?.82:.28,active?1.6:.9);
    spatialNode(q,active?.095:.055,active?.96:.45);
    if(active)seek([[0,-.12,0],q],reduced?1:unit((phase-i/3)*3),c,.07);
   }
   lab([0,.79],'Stable principle · changing choices');break;}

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
  case 'Pleasant': case 'Unpleasant': case 'Neutral':{
   const a=[-.75,0,-.38],m=[0,0,0],b=[.75,0,.38],
    lo=valencePolarityColour('unpleasant'),hi=valencePolarityColour('pleasant'),mid=valencePolarityColour('neutral');
   spatialLine(a,m,.78,1.8,lo);spatialLine(m,b,.78,1.8,hi);
   spatialNode(a,.09,.95,lo);spatialNode(b,.09,.95,hi);
   // A spatial balance frame remains volumetric when the valence axis turns edge-on.
   spatialLoop(m,.16,'yz',.40,mid);
   spatialLoop(m,.16,'xz',.25,mid);
   const p=k==='Neutral'?m:spatialMix(m,k==='Pleasant'?b:a,.71),col=k==='Neutral'?mid:k==='Pleasant'?hi:lo;
   spatialNode(p,.15,.98,col);
   if(k==='Neutral'){
    // Balanced forces cancel rather than merely placing a marker at zero.
    arrow([-.39,.25,-.16],[-.11,.25,0],.62,1.35,lo);
    arrow([.39,-.25,.16],[.11,-.25,0],.62,1.35,hi);
    spatialLoop(m,.29,'xz',.48,mid);
    spatialLoop(m,.29,'yz',.35,mid);
   }else if(k==='Pleasant'){
    arrow(m,p,.74,1.65,hi);shell(p,.25+.04*f,.35,hi);
   }else{
    arrow(m,p,.74,1.65,lo);shell(p,.25+.04*f,.35,lo);
   }
   lab([-.49,.63],'Unpleasant',lo);lab([.49,.63],'Pleasant',hi);break;}

  // SELF | XYZ: self-reference and surrounding frame.
  // Invariant: self remains identifiable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Self':{
   const o=[0,0,0],ends=[[.53,-.24,-.39],[-.50,-.28,.34],[0,.59,.24]];
   // A stable agent evaluates several possible directions; the self is
   // the common origin, not an anonymous sphere of outgoing arrows.
   agent(o,.24);spatialLoop(o,.39,'xz',.40);spatialLoop(o,.29,'yz',.24);
   ends.forEach((q,i)=>{
    spatialLine(o,q,.22,1);spatialNode(q,.065,.44);
    if(i===2){arrow(o,q,.92,1.8);seek([o,q],reduced?1:cyc(v),c,.075);}
   });
   lab([0,.82],'One agent · many responses');break;}

  // SITUATION | XYZ: environment and agent.
  // Invariant: environment differs from agent; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Situation':{
   const a=[-.63,.05,-.27],b=[.59,.05,.29],barrier=[.02,0,.02];
   // A situation is a particular obstacle and available route, unlike
   // Context's distributed background conditions.
   agent(a,.17);spatialNode(b,.13,.88);spatialLoop(b,.19,'yz',.28);
   box(barrier,[.12,.53,.37],.45);
   const detour=[a,[-.28,-.38,-.20],[.25,-.38,.10],b];
   beamPath(detour,.62,1.5);seek(detour,reduced?1:v,c,.08);
   arrow(detour[2],b,.80,1.5);
   lab([0,.83],'Obstacle · available path');break;}

  // OTHERS | XYZ: multiple agents.
  // Invariant: agents remain distinct; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Others':{
   const a=[-.49,0,-.36],b=[.49,0,.36],q=reduced?.54:cyc(t*.17);
   agent(a,.19);agent(b,.19);
   // Two separate interaction volumes make reciprocity visible from either side.
   spatialLoop(a,.24,'yz',.21);spatialLoop(b,.24,'yz',.21);
   const path1=[a,[-.15,-.26,-.10],[.18,-.26,.12],b],path2=[b,[.18,.26,.12],[-.15,.26,-.10],a];
   for(const [i,p] of [path1,path2].entries()){beamPath(p,.45,1.3);arrow(p[2],p[3],.78,1.4);seek(p,reduced?.54:cyc(q+i*.46),c,.085);}
   lab([0,.80],'Reciprocal influence');break;}

  // NEURAL | XYZ: dendrites, soma, axon, myelin, terminals.
  // Invariant: connected anatomy and distance-based pulse; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Neural':{
   // Biological multipolar neuron: dendritic arbor -> soma -> axon hillock
   // -> myelinated axon -> terminal arbor. All points live in the shared XYZ
   // camera frame; branches are connected, not decorative radial spokes.
   const soma=[-.37,0,0],phase=reduced?.76:cyc(t*.17);
   const lerp=spatialMix;
   const dendrites=[
    [soma,[-.53,.16,.07],[-.70,.32,.15],[-.86,.43,.21]],
    [[-.70,.32,.15],[-.77,.53,.07],[-.88,.61,.02]],
    [[-.77,.53,.07],[-.84,.62,-.12]],
    [soma,[-.57,-.13,.13],[-.73,-.28,.26],[-.87,-.35,.32]],
    [[-.73,-.28,.26],[-.79,-.43,.17],[-.88,-.53,.13]],
    [soma,[-.53,.03,-.15],[-.72,.12,-.31],[-.86,.22,-.38]],
    [[-.72,.12,-.31],[-.79,-.08,-.40],[-.90,-.17,-.45]],
    [soma,[-.55,-.20,-.11],[-.69,-.35,-.24],[-.81,-.48,-.33]],
    [[-.69,-.35,-.24],[-.82,-.29,-.40]]
   ];
   // Taper from the soma towards fine terminal twigs. Junctions share exact
   // coordinates, preventing floating or broken-looking branch segments.
   dendrites.forEach((branch,i)=>{
    for(let j=1;j<branch.length;j++)
     spatialLine(branch[j-1],branch[j],.86-j*.09,Math.max(.7,2.4-j*.46-(i>3?.2:0)));
   });
   art.ellipsoid(soma,[.20,.17,.15],undefined,.84);
   spatialNode(soma,.16,.78);
   spatialNode([-.39,.02,.055],.064,.88); // nucleus, offset within soma
   const hillock=[[-.19,-.025,.012],[-.11,-.04,.035]];
   spatialPath([soma,...hillock],.95,2.6);
   const axon=[hillock[1],[.07,-.07,.07],[.25,-.055,.11],
    [.43,-.075,.09],[.60,-.055,.14],[.74,-.07,.18]];
   spatialPath(axon,.89,1.35);
   // Separate sheath internodes, with visible unmyelinated Ranvier gaps.
   // Small paired contours imply thickness without false ring connections.
   const axonDistances=terminalArcDistances(axon);
   // Sheath boundaries are authored as X positions on the axon. Locate
   // each boundary on its actual XYZ segment rather than treating X as
   // cumulative arc length (which drifts on a bent axon).
   const axonAtX=x=>{
    for(let i=1;i<axon.length;i++){
     const a=axon[i-1],b=axon[i];
     if(x>=a[0]&&x<=b[0])return lerp(a,b,(x-a[0])/(b[0]-a[0]));
    }
    throw new RangeError('Neural sheath boundary outside axon');
   };
   for(const [start,end] of [[.08,.22],[.28,.41],[.47,.59]]){
    const p=axonAtX(start),q=axonAtX(end);
    // Sample each crossed polyline vertex so the sheath follows the axon
    // instead of cutting diagonally across its bends.
    const sheath=[p,...axon.filter(v=>v[0]>start&&v[0]<end),q];
    spatialPath(sheath,.95,4.1);
    spatialNode(p,.028,.45);spatialNode(q,.028,.45);
   }
   const terminal=[
    [axon.at(-1),[.83,.08,.23],[.92,.21,.28]],
    [[.83,.08,.23],[.92,.05,.39]],
    [axon.at(-1),[.84,-.20,.15],[.94,-.32,.20]],
    [[.84,-.20,.15],[.93,-.18,.02]],
    [axon.at(-1),[.84,-.04,.34],[.95,-.02,.47]]
   ];
   terminal.forEach(branch=>spatialPath(branch,.77,1.05));
   terminal.forEach(branch=>spatialNode(branch.at(-1),.038,.92));
   // The action potential follows the axon, never the dendrites backwards.
   const pulse=unit((phase-.24)/.65);
   if(pulse>0&&pulse<1)spatialNode(actionSpatialPoint(axon,axonDistances,pulse),.047,.92,c);
   lab([-.39,.78],'Soma · dendrites');
   lab([.53,.78],'Myelinated axon');break;}

  // BODILY | XYZ: body channels.
  // Invariant: channels remain inside authored body; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Bodily':{
   // Bodily activation propagates through spatial physiological channels.
   const phase=reduced?.72:cyc(t*.22),amp=.10+.25*f;
   const channels=Array.from({length:5},(_,j)=>Array.from({length:25},(_,i)=>{
    const u=i/24,theta=j*2*pi/5,rad=Math.max(.04,.24+amp*Math.sin(pi*u)*Math.sin(5*pi*u-t));
    return [-.82+1.64*u,rad*Math.cos(theta),rad*Math.sin(theta)];
   }));
   channels.forEach((p,j)=>{beamPath(p,j===0?.95:.38,j===0?1.6:1.1);seek(p,phase,c,.085,j===0?.95:.45);});
   for(const x of [-.63,0,.63])spatialLoop([x,0,0],.28,'yz',.22);
   // One longitudinal contour ties the transverse physiological channels
   // into a readable volume instead of disconnected edge-on cross sections.
   spatialLoop([0,0,0],.37,'xz',.16);
   lab([0,.79],'Bodily activation');break;}

  // FELT | XYZ: intensity waves.
  // Invariant: felt experience differs from bodily change; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Felt':{
   // Felt intensity is one subjective experience, not another physiological path.
   const o=[0,0,0],intensity=.26+.69*f;
   // Felt is an embodied inner signal: outer awareness, an internal
   // fluctuating sensation and a clear path between them.
   shell(o,.50,.20);
   // A depth-separated inner ring makes the distinction between awareness
   // and sensation legible even from the side.
   spatialLoop([0,-.10,.22],.31,'yz',.22);
   const sensation=[0,-.10,.22],awareness=[0,.46,-.22];
   spatialNode(sensation,.13+.10*intensity,.92);
   spatialLoop(sensation,.21+.09*intensity,'xz',.30);
   arrow(sensation,awareness,.64,1.4);
   spatialNode(awareness,.085,.72);
   lab([0,.78],'Sensation becomes felt');break;}

  // CHOICE | XYZ: modal branches and selection.
  // Invariant: one branch is committed; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Choice': {
   // Same branch set; one committed option retains visible alternatives.
   drawModalAlternatives('Choice',reduced?1:cyc(t*.13));
   lab([0,.82],'One selected option');
   break;
  }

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
  case 'Planning': {
    const {distances,spatialPoints:points}=actionRouteModel();
    const phase=reduced?.82:cyc(t*.15),progress=unit(phase/.82);
    // Dashed 3D segments indicate an anticipated route, not completed action.
    actionSpatialRoutePaint(points,.68,true);
    spatialFarToNear(points,p=>p).forEach(point=>{
     spatialLoop(point,.105,'yz',.16);
     spatialNode(point,.065,.8);
    });
    const cursor=actionSpatialPoint(points,distances,progress);
    spatialNode(cursor,.052,.82*gate(phase));
    lab([0,.65],'Anticipated steps');
    break;
  }

  // EXECUTION | XYZ: route and moving agent.
  // Invariant: continuous XYZ route traversal; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Execution':{
   const {distances:dist,spatialPoints:points}=actionRouteModel();
   const q=reduced?.78:cyc(t*.15),u=smooth(q/.78),fade=reduced?1:1-smooth((q-.82)/.18);
   actionSpatialRoutePaint(points,.28);
   // Completed sections form a continuous 3D trail, unlike Planning's
   // uncommitted dashes. Progress uses the same model arc-length fractions.
   for(let i=0;i<points.length-1;i++){
    const part=unit((u-dist[i])/(dist[i+1]-dist[i]));
    if(part>0)spatialLine(points[i],spatialMix(points[i],points[i+1],part),.93*fade,2);
   }
   spatialFarToNear(points,p=>p).forEach(point=>{
    spatialLoop(point,.10,'yz',.15);
    spatialNode(point,.057,.55);
   });
   spatialNode(actionSpatialPoint(points,dist,u),.085,fade);
   lab([0,.65],'Action in progress');
   break;}

  // CONTEXT | XYZ: nested contextual structure.
  // Invariant: context does not replace focal object; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Context':{
   const cue=[-.43,.02,.28],response=[.48,.02,-.25];
   // Context is the surrounding conditions that change a cue's meaning,
   // not simply a stack of boxes.
   const anchors=[[-.65,.49,-.42],[.61,.49,-.40],[-.58,-.44,-.32],[.60,-.42,.36]];
   anchors.forEach(p=>{spatialNode(p,.07,.48);spatialLine(p,cue,.20,1);});
   spatialNode(cue,.14,.93);shell(cue,.22+.04*f,.34);
   // Context spans foreground and background rather than a flat cue line.
   spatialLoop([-.02,0,-.12],.48,'yz',.17);
   arrow(cue,response,.80,1.7);spatialNode(response,.12,.84);
   lab([0,.82],'Surroundings shape response');break;}

  // REPETITION | XYZ: recurrent episodes.
  // Invariant: episodes remain distinct; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Repetition':{
   // One action recurs in three successive depth-separated episodes.
   // Unlike Automaticity, no cue triggers a single response; each orbit
   // completes before the next begins. Earlier episodes remain as traces.
   const episodes=[[-.43,-.13,-.35],[0,.15,0],[.43,-.13,.35]];
   const cycle=reduced?1:cyc(t*.10),episode=cycle*3;
   episodes.forEach(([cx,cy,z],index)=>{
    const progress=unit(episode-index),active=episode>=index;
    // Separate each episode in screen space as well as depth: three
    // coincident circles collapse into one from the default camera.
    const radius=.26;
    // A second orthogonal arc reveals the episode's volume at edge-on yaw.
    spatialLoop([cx,cy,z],radius,'xy',active?.32+.26*progress:.14);
    spatialLoop([cx,cy,z],radius*.72,'yz',active?.19+.16*progress:.10);
    if(active){
     const angle=-pi/2+2*pi*progress;
     spatialNode([cx+radius*Math.cos(angle),cy+radius*Math.sin(angle),z],
      .075+.018*progress,.55+.40*progress);
    }
    if(index<episodes.length-1)
     spatialLine([cx+radius*.75,cy,z],episodes[index+1],.25,1);
   });
   lab([0,.79],'Repeated action');break;}

  // AUTOMATICITY | XYZ: cue and response.
  // Invariant: cue remains identifiable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Automaticity':{
   // A cue precedes a rapid learned response. Unlike Repetition, this
   // illustrates one cue-triggered episode, not three recurring actions.
   const a=[-.70,.12,-.35],b=[.70,-.10,.35],route=[a,[-.18,0,-.07],[.28,-.02,.16],b],
    phase=reduced?.82:cyc(t*.19),response=unit((phase-.20)/.46);
   box(a,[.20,.20,.20],phase<.20?.70:.38);spatialNode(a,.08,phase<.20?.95:.50);
   spatialNode(b,.13);spatialLoop(b,.20,'yz',.24);
   beamPath(route,.42+.40*response,2.4);
   arrow(route[2],b,.40+.54*response,2.1);
   seek(route,response,c,.095,.40+.58*response);
   lab([-.51,.74],'Cue');lab([.52,.74],'Response');break;}

  // ORIENTING | XYZ: attention and target.
  // Invariant: orienting differs from approach; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Orienting':{
   const q=reduced?.62:cyc(t*.16),u=smooth(q/.62),o=reduced?1:fadeCycle(q,.12,.68,.94);
   const model=orientApproachModel(k,u),a=[model.agentStart[0],0,-.30],b=[model.stimulus[0],0,.33];
   const attention=spatialMix([model.focusStart[0],0,-.19],b,u);
   agent(a,.18);shell(b,.16,.46);spatialNode(b,.09);
   spatialLoop(a,.24,'yz',.22);
   arrow(a,attention,.70*o,1.2);shell(attention,.15,.62*o);
   lab([0,.80],'Attention shifts');break;}

  // APPROACH | XYZ: agent and target trajectory.
  // Invariant: movement stays target-directed; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Approach':{
   const q=reduced?.77:cyc(t*.16),u=smooth((q-.09)/.68),o=reduced?1:fadeCycle(q,.09,.77,.94);
   const model=orientApproachModel(k,u),a=[model.agentStart[0],0,-.30],b=[model.stimulus[0],0,.33];
   const p=[model.agentPosition[0],0,-.30+.63*.72*u];
   shell(b,.16,.47);spatialNode(b,.09);spatialLine(a,b,.35,1.25);
   spatialLoop(b,.23,'yz',.24);
   agent(a,.13,.22);agent(p,.18,Math.max(.30,o));arrow(p,spatialMix(p,b,.65),.78*o,1.2);
   lab([0,.80],'Distance closes');break;}

  // DEFENCE | XYZ: six threat responses.
  // Invariant: all six remain distinct and still-mode stable; retain unique motion, render and labels.
  // Review order: intent -> parameters -> XYZ geometry -> motion -> rendering -> labels -> invariant.
  case 'Defence':{
   // Six independently clocked organism–threat relations retain their
   // existing response frames, now placed on a spatial ring with a real body.
   DEFENCE_RESPONSES.forEach((_,index)=>{
    const f=defenceMotionFrame(t,index,reduced),cs=Math.cos(f.angle),sn=Math.sin(f.angle),z=.27*Math.sin(f.angle);
    const local=(x,y)=>[f.origin[0]+x*cs-y*sn,f.origin[1]+x*sn+y*cs,z+x*.40];
    const [x,y]=f.agent,body=local(x,y),threat=local(f.cue,0);
    art.ellipsoid(body,[f.rx*1.12,f.ry*1.12,Math.max(.055,f.rx*.82)],v=>motionRotateVector(v,[0,0,1],f.angle),.98);
    if(f.rigidity)art.shell(body,.103,.43);
    // A faint body-centred depth ring distinguishes organism volume from
    // the separately projected threat across the six response positions.
    spatialLoop(body,Math.max(.065,f.rx*.85),'yz',.16);
    // Threat is a separate angular solid, not a second organism.
    box(threat,[.072,.072,.072],.60);
    if(f.name==='Guarding'){const reach=.12+.04*f.guard;const path=Array.from({length:9},(_,i)=>{const a=-1.19+i*2.38/8;return local(x+reach*Math.cos(a),y+reach*Math.sin(a));});beamPath(path,.35+.55*f.guard,1.4);}
    if(detail>.65&&r>=70){const q=art.project(local(.05,-.17));text(f.name,q.x,q.y,Math.max(8,Math.min(11,r*.085)),c,600);}
   });break;}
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
 const art=terminalSpatialPainter(at,r,hostCamera,paint,c);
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
