/* Shared object composition and terminal rendering. Individual artwork and
 * identity dispatch live in their named files and object-definitions.js. */
// === Shared artwork helpers and route painting ===
function terminalCompositionHelpers(art,c,r,detail){
 const {line:spatialLine,node:spatialNode,loop:spatialLoop,
  farToNear:spatialFarToNear,path:beamPath,shell}=art;
 const unit=motionUnit;
 const spatialPath=(points,opacity=.75,w=1,close=false)=>beamPath(points,opacity,w,c,close);
 // Captions use screen-aligned coordinates relative to the object centre and
 // radius. Artwork supplies text and anchors; small or low-detail objects omit
 // these captions. Scene labels use labels.js instead.
 const lab=(a,s,col=c)=>{
  if(detail>.65&&r>=42){
   const q=art.overlay(a);
   text(s,q.x,q.y,Math.min(W<500?11:14,Math.max(8,r*.14)),col,600);
  }
 };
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
   const opacity=selectedMode?(selected?1:.22):.70;
   spatialLine(fork,endpoint,opacity,selected?2:selectedMode?.85:1.2);
   if(!selectedMode)spatialLoop(endpoint,.105,'yz',.52);
   // Possibility and Choice share genuinely spatial alternatives, including
   // edge-on views; commitment is expressed by emphasis, not new geometry.
   if(!selectedMode)spatialLoop(endpoint,.075,'xz',opacity*.23);
   spatialNode(endpoint,selectedMode?(selected?.072:.045):.052,selectedMode?opacity:.92);
  });
  if(marker)spatialNode(marker,.085,.98);
 };

 return {spatialPath,lab,seek,agent,actionSpatialRoutePaint,drawModalAlternatives};
}
// Per-object internal pacing remains distinct from the common rotation controls.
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

// Shared animation clock and easing aliases for all reviewed terminal identities.
// This is timing only; geometry and canonical identity selection stay separate.
// Motion route: animation.js advances isGyroPhase; state.js defines the shared
// easing functions; the pacing table above defines per-identity motion scales.
function terminalMotionContext(k){
 // Reduced motion freezes the shared clock; identity scenes may select a stable pose.
 const t=reduced?1.75:isGyroPhase*3*(TERMINAL_MOTION_SCALE[k]||1);
 const cyc=motionCycle,osc=motionWave;
 return {t,pi:Math.PI,cyc,osc,unit:motionUnit,gate:motionGate,
  smooth:motionSmooth,fadeCycle:motionFadeCycle,f:osc(t*.7),v:cyc(t*.19)};
}

// Build the shared paint state; canonical artwork dispatch lives in object-definitions.js.
// === Build the shared context and dispatch the selected artwork ===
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
 const state={
  k,art,c,r,detail,t,pi,cyc,osc,unit,gate,smooth,fadeCycle,f,v,
  spatialLine,spatialNode,spatialLoop,spatialFace,spatial,spatialFarToNear,
  beamPath,shell,arrow,box,spatialPath,lab,seek,agent,
  actionSpatialRoutePaint,drawModalAlternatives
 };
 try{
  paintTerminalObject(state);
 }finally{
  paint.restore();
 }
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
