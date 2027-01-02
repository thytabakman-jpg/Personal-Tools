/* Reusable 3D object geometry helpers. Loaded after object-definitions.js and
 * before object-rendering.js. The shared painter consumes a Canvas and camera;
 * it does not own the scene, camera or Gallery.
 * Route sampling and shared semantic models use world-space coordinates;
 * no individual object artwork is defined here.
 */
// Navigation: route sampling -> objectSpatialPainter -> motion parameters ->
// pure semantic models. Named artwork is dispatched by object-definitions.js;
// object-rendering.js passes these helpers and a shared clock to the painter.
// === Shared dimensions and route sampling ===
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


// Shared world-space XYZ painter. Camera projection remains in geometry.js.
// === Camera-aware shared 3D painter ===
function objectSpatialPainter(at,r,hostCamera,paint,c){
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

// Shared object models and motion parameters.
// === Per-identity pacing and defence response ===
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
