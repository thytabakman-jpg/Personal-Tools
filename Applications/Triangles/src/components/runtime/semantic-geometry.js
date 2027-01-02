/* MOTION PREPARATION / OWNERSHIP (2027-01-02)
 * Owns semantic scene classification, layout and dispatch, not the global
 * camera, animation clock or per-object gyroscope artwork.
 * semanticSpec/semanticProject/semanticPreviewFrame select topology and
 * framing; semanticDraw/semanticScene/semanticRendererFor/drawAny dispatch.
 * Ought group layout and native entry transitions remain here for now:
 * oughtRootLayout reads parentSpinAngle; syncOughtNativeMotion and
 * drawOughtNativeStage manage selection/transition state. Keep those
 * responsibilities visible until a behaviour-preserving extraction exists.
 * Check Ought entry/return, semantic hit testing, Gallery, OBS and reduced
 * motion before moving any of these functions across file boundaries.
 */
/* Semantic scene classification, projection, Ought navigation and dispatch.
 * The Is gyroscope, Thoughts product, Ought peers and affect artwork live in
 * is-object.js, thoughts-product-object.js, ought-object.js and affect-object.js.
 * Ought detail artwork uses ought-*-detail.js files. The manifest assembles
 * all of these with the same camera, scene state and hit registration.
 * Preserve concept identity, axis direction and hit-test alignment.
 */
// Movement route: oughtRootLayout uses parentSpinAngle from the shared frame
// loop; syncOughtNativeMotion and drawOughtNativeStage handle Ought transitions.
// The named artwork files paint objects; this file arranges and selects them.
// === Semantic space classification ===
const semanticSpace = key => key === 'Feelings' || key === 'Ought' || panelSpaces.has(key);
const semanticNames = ['Valence', 'Arousal', 'Dominance'];
// Choose authored semantic topology without changing the renderer's geometry.
function semanticSpec(k) {
    if (k === 'Feelings') {
        return {axes: semanticNames.map((n, i) => ({n, v: [[1,0,0],[0,1,0],[0,0,1]][i]}))};
    }
    if (dimensionalSpaces.has(k)) {
        return {axes: [{n: k, v: [1,0,0]}]};
    }
    if (k === 'Is') {
        return {rings: true, points: [['Possibility',[-.30,-.68,0]],['Actuality',[.30,-.48,0]],['Necessity',[0,0,0]]]};
    }
    if (k === 'Intentional') {
        return {
            points: [['Choice', [0, -.80, 0]], ['Planning', [.75, .52, 0]], ['Execution', [-.75, .52, 0]]],
            edges: [[0, 1], [1, 2], [2, 0]]
        };
    }
    const names = data[k].nodes;
    const top = k === 'Ought' ? 'Reason' : k === 'Reactive' ? 'Orienting' : names[2];
    const rest = names.filter(n => n !== top);
    return {points: [[top,[0,-.78,0]],[rest[0],[-.72,.54,0]],[rest[1],[.72,.54,0]]], edges: [[0,1],[0,2]]};
}
// === Semantic projection and previews ===
function semanticProject(k, camera, at, scale) {
    const bounds = labelBands();
    const availableRadius = Math.min(W * .28, (bounds.clipBottom - bounds.clipTop) / 2 - 20);
    const radius = Math.max(1, availableRadius) * scale * camera.zoom;
    if (k === 'Feelings') {
        return padFrame({...camera, panX: 0, panY: 0}, at, scale);
    }
    const centre = semanticNames.includes(k)
        ? affectStageLayout(at, scale * camera.zoom).axis
        : at;
    const frame=([x, y, z]) => ({
        x: centre.x + x * radius,
        y: centre.y + y * radius,
        z: 0,
        f: 1
    });
    frame.camera=camera;return frame;
}
function semanticAnchor(point) {
    if (!point.world || !point.sceneCamera) return point;
    const world = point.world;
    const camera = point.sceneCamera;
    const inset = childInset / 100;
    const vertex = project(world, camera);
    const pivot = project([world[0] * (1 - inset), world[1], world[2] * (1 - inset)], camera);
    return {
        ...point,
        x: point.x + pivot.x - vertex.x,
        y: point.y + pivot.y - vertex.y,
        f: pivot.f
    };
}
function semanticPreviewFrame(k,p){
 p=semanticAnchor(p);
 const zoomFactor=p.sceneCamera?.zoom??1;
 let r=zoomFactor*Math.max(4,sceneScale()*childSize/100*(p.f||1))*(k==='Ought'?2.1:1);
 // The adjacent Four/Twelve retain their native proportions. In Thoughts
 // only, fit the whole portal against the actual Normative relation tile.
 if(k==='Ought'&&p.sceneCamera){
  const vertices=coords('Thoughts',p.sceneCamera),a=vertices.find(q=>q.n==='Ought'),b=vertices.find(q=>q.n==='Is');
  if(a&&b){
   const anchor=semanticAnchor(a),mid={x:(a.x+b.x)/2,y:(a.y+b.y)/2},length=Math.hypot(a.x-b.x,a.y-b.y);
   const tile=length>=60?Math.SQRT2*thoughtsProductTileRadius(length,zoomFactor):0;
   const clearance=Math.hypot(anchor.x-mid.x,anchor.y-mid.y)-tile-7*zoomFactor;
   r=Math.min(r,Math.max(4*zoomFactor,clearance/1.35));
  }
 }
 if(k==='Feelings')return semanticProject(k,{...defaultCamera(),zoom:1},p,r/padReferenceRadius());
 const frame=([x,y,z])=>({x:p.x+x*r,y:p.y+y*r,z:0,f:1});
 frame.camera=p.sceneCamera||view();return frame;
}
// === Ought group identities and root layout ===
/* Ought research: native geometry. Stable research record IDs and companions remain
   data-owned. These four presentation groups are not new semantic graph nodes. */
const oughtGroups=['Four','Reason','Be','Do'];
const oughtFourIds=['G','Q','I','C'].map(id=>'Ought:'+id);
const oughtFrameworkIds=['SDL','G3','STIT','W'];
const oughtFrameworkColourIndex={SDL:0,W:1,STIT:2,G3:3};
const oughtGroupIds=g=>g==='Four'?oughtFourIds:oughtFrameworkIds.map(f=>'Ought:'+f+'-'+g);
function isNativeOughtGroup(g){return oughtGroups.includes(g);}
// Resolve authored detail IDs once instead of rebuilding every group on each hit test.
const oughtDetailGroupIndex=new Map(oughtGroups.flatMap(group=>oughtGroupIds(group).map(id=>[id,group])));
function oughtGroupForDetail(key){return oughtDetailGroupIndex.get(key)||null;}
function isNativeOughtDetail(d){return !!d&&!!oughtGroupForDetail(d.key);}
function oughtGroupName(g){return g==='Four'?'The Four':thoughtsVisual.target[g];}
function oughtGroupSpec(g){return triangleVisualDefinitions[g==='Four'?'Thoughts.Ought.Four':'Thoughts.Ought.Twelve'];}
function oughtGroupColours(g){
 if(g==='Four')return thoughtsVisual.four;
 const palette=thoughtsVisual.framework;
 return oughtFrameworkIds.map(id=>palette[oughtFrameworkColourIndex[id]]);
}
function oughtGroupPose(g){
 const spec=oughtGroupSpec(g);
 return {angle:spec.phaseOffset,tilt:spec.tilt*Math.PI/180};
}
function oughtRootLayout(frame){
 const at=frame([0,0,0]),u=frame([1,0,0]),r=Math.max(1,Math.hypot(u.x-at.x,u.y-at.y));
 const f=oughtGroupSpec('Four'),t=oughtGroupSpec('Reason'),rock=motionRock();
 const out={Four:{x:at.x+r*f.centerX,y:at.y+r*f.rock*rock,r:r*f.radius}};
 const x=at.x+r*t.centerX,R=t.spacing*r/Math.sqrt(3),y=at.y+r*t.rock*rock;
 // Initial/reset pose: Be below Do and Reason. All three orbit as one rigid
 // equilateral family. Twice the shared parent angle is wrap-safe and gives
 // 16 degrees/second (22.5 seconds per revolution) at the factory speed.
 const orbit=reduced?0:2*parentSpinAngle;
 const offsets={Do:[-t.spacing*r/2,-R/2,0],Reason:[t.spacing*r/2,-R/2,0],Be:[0,R,0]};
 for(const [g,v] of Object.entries(offsets)){
  const [dx,dy]=motionRotateVector(v,[0,0,1],orbit);
  out[g]={x:x+dx,y:y+dy,r:r*t.radius};
 }
 // A fixed title clears the entire orbit; labels follow their own anchor.
 // On compact stages, short labels sit on the lower part of the object
 // rather than occupying the narrow gap to the next rotating object.
 const bound=1.05,fs=Math.min(W<500?10:13,Math.max(8,r*.11)),titleFs=Math.min(W<500?11:15,Math.max(9,r*.13));
 const gap=Math.max(2,Math.min(5,r*.025)),labelY={};
 const outside=motionSmooth((r-140)/20);
 for(const [g,a] of Object.entries(out)){
  const compact=a.r*bound*.28,clear=a.r*bound+gap+fs*.6;
  labelY[g]=a.y+(g==='Four'?clear:compact+(clear-compact)*outside);
 }
 return {at,r,groups:out,labelY,fs,titleFs,twelveTitle:{x,y:y-R-r*t.radius*bound-gap-titleFs*.6}};
}
function oughtFocusPaths(points){
 const hull=projectedHull(points);
 return hull.length>1?[{points:hull,color:points[0].color||color('Ought'),closed:hull.length>2}]:[];
}
function oughtRootNames(layout){
 const names=Object.fromEntries(oughtGroups.map(g=>[g,oughtGroupName(g)]));
 ctx.save();ctx.font='600 '+layout.fs+'px system-ui';
 const widest=Math.max(...['Do','Reason','Be'].map(g=>ctx.measureText(names[g]).width));ctx.restore();
 // At the full-label scale, reserve at least the conservative rotational
 // envelope separation in every direction, independent of orbit phase.
 if(layout.r<260||widest>layout.r*.49){names.Do='Do';names.Be='Be';names.Reason='Reason';}
 return names;
}
function drawThoughtsOught(frame,{detail=1,interactive=false,exclude=null,portalVertices=null,focusGeometry=null}={}){
 const layout=oughtRootLayout(frame),pts=[];
 if(focusGeometry)focusGeometry.paths=[];
 // Keep names stable throughout each revolution. At compact scale the
 // shorter names fit beside the native geometry without phase-based flips.
 const names=oughtRootNames(layout);
 if(detail>0){
  ctx.save();ctx.globalAlpha*=motionRamp(detail,0,1);
  text('The Twelve',layout.twelveTitle.x,layout.twelveTitle.y,layout.titleFs,'#eef5ff',600);ctx.restore();
 }
 for(const g of oughtGroups){
  if(g===exclude)continue;
  const a=layout.groups[g],pose=oughtGroupPose(g);
  const geom=drawOughtPeers(a,a.r,pose.angle,oughtGroupColours(g),detail,pose.tilt,frame.camera||view());
  if(portalVertices)portalVertices.push(...geom);
  const focusPaths=oughtFocusPaths(geom);
  if(focusGeometry)focusGeometry.paths.push(...focusPaths);
  const label=names[g],fs=layout.fs,labelY=layout.labelY[g];
  const col=g==='Four'?'#eef5ff':color(g),p={...a,n:g,color:col,portalPoints:projectedHull(geom),focusPaths};
  if (detail > 0) {
   ctx.save();
   ctx.globalAlpha *= motionRamp(detail, 0, 1);
   text(label, a.x, labelY, fs, col, 600);
   ctx.restore();
   ctx.font = '600 ' + fs + 'px system-ui';
   p.label = {x: a.x, y: labelY, tw: ctx.measureText(label).width / 2 + 6, hh: 9, fs};
  }
  pts.push(p);
 }
 if(interactive){clearDetailVertices();hit=pts;edgeHit=[];}return pts;
}

// === Ought detail geometry ===
// All sixteen records retain their canonical identities and
// companion diagrams. Each native illustration expresses its authored kind
// (syntax, quotient, invariance, closure, modal, proof, choice or reason model).
// These are illustrative relationships, not new logical proof claims.
function oughtTerminalModel(key,at,r,camera){
 const d=detailRecord(key);if(!d||r<=0)return;
 const c=d.colour||color('Ought'),art=objectSpatialPainter(at,r,camera,ctx,c);
 const phase=reduced?.62:motionCycle(motionSeconds()*.23),nodes=[];
 const node=(p,size=.12,opacity=1,col=c)=>{nodes.push(art.project(p));art.node(p,size,opacity,col);};
 const chamber=(p,size=.29,opacity=.31)=>{art.shell(p,size,opacity);nodes.push(art.project([p[0]-size,p[1],p[2]]),art.project([p[0]+size,p[1],p[2]]));};
 const link=(a,b,opacity=.73)=>art.arrow(a,b,opacity,1.5);
 const pulse=(a,b)=>node(spatialMix(a,b,phase),.065,.87);
 const a=[-.68,0,-.27],b=[.68,0,.27],o=[0,0,0];
 const detailState={d,art,nodes,node,chamber,link,pulse,a,b,o,phase};
 if(!paintOughtDetail(key,detailState))node(o,.18);
 if(r>=95&&d.kind==='nogap'){text('Same information',at.x-r*.49,at.y+r*.62,11,c,600);text('Different reasons',at.x+r*.45,at.y+r*.62,11,c,600);}
 return nodes.map(v=>({...v,color:c}));
}

// === Expanded Ought layout and transitions ===
function oughtExpandedLayout(camera){
 const at=origin(camera),b=labelBands(),r=Math.max(1,Math.min(W*.24,(b.clipBottom-b.clipTop)*.27))*camera.zoom;
 return {...at,r};
}
function oughtExpandedGroup(g,at,camera,detail,interactive=false,exclude=null){
 const {angle:phase,tilt}=oughtGroupPose(g);
 const keys=oughtGroupIds(g),colours=oughtGroupColours(g);
 const vertexAlpha=1-ease(clamp((detail-.15)/.60,0,1));
 const points=drawOughtPeers(at,at.r,phase,colours,1,tilt,camera,vertexAlpha);
 if(detail>.15){
  ctx.save();ctx.globalAlpha*=ease(clamp((detail-.15)/.60,0,1));
  const fs=W<500?10:13;
  const short=g==='Four'?['Grammar','Quotient','Invariance','Closure']:['SDL','G3sdl','Horty–STIT','Watkins'];
  const labels=[];
  for(let i=0;i<4;i++){
   const p=points[i],key=keys[i];if(key===exclude)continue;
   const vertices=oughtTerminalModel(key,p,at.r*.24,camera);
   if(vertices)p.focusPaths=oughtFocusPaths(vertices.map(v=>({...v,color:colours[i]})));
   labels.push({id:key,kind:'node',label:short[i],fs,weight:600,ax:p.x,ay:p.y,p,color:colours[i],visible:true});
  }
  for(const a of layoutSceneLabels('Ought',labels)){
   renderSceneLabel(a);
   a.p.label={x:a.x,y:a.y,tw:a.tw,hh:a.hh,fs:a.fs};
  }
  ctx.restore();
 }
 if(interactive){
  registerDetailVertices(points,keys);
  hit=points.map((p,i)=>({...p,n:keys[i],color:colours[i]}));
  edgeHit=[];
 }
 return points;
}
function oughtTerminalAnchor(g,key,at,camera,detail=1){
 const {angle,tilt}=oughtGroupPose(g);
 const p=oughtPeerPoints(at,at.r,angle,tilt,camera)[oughtGroupIds(g).indexOf(key)];
 return {...p,r:Math.max(4,at.r*(detail>.25?.24:.10))};
}
function syncOughtNativeMotion() {
    if (current() !== 'Ought') {
        oughtNativeView = null;
        oughtNativeMotion = null;
        return false;
    }
    const detail = activeDetail();
    const key = isNativeOughtDetail(detail) ? detail.key : isNativeOughtGroup(selected) ? selected : null;
    if (detail && !isNativeOughtDetail(detail)) {
        oughtNativeView = null;
        oughtNativeMotion = null;
        return false;
    }
    if (mapMode) {
        oughtNativeView = key;
        oughtNativeMotion = null;
        return true;
    }
    if (key !== oughtNativeView) {
        oughtNativeMotion = reduced ? null : {
            from: oughtNativeView,
            to: key,
            start: performance.now(),
            duration: entryDuration,
            rotationDelta: motionAngleDelta(childPhase, parentSpinAngle)
        };
        oughtNativeView = key;
    }
    return true;
}
function drawOughtNativeStage(interactive=true){
 if(!syncOughtNativeMotion())return false;
 const key=oughtNativeView;
 const cam = view();
 const frame = semanticProject('Ought', cam, origin(cam), 1);
 const root = oughtRootLayout(frame);
 const full = oughtExpandedLayout(cam);
 const drawRoot = (alpha = 1, exclude = null, enabled = false) =>
  semanticDraw('Ought', frame, {detail: 1, alpha, exclude, interactive: enabled});
 const drawLayer=(k,alpha=1,enabled=false,exclude=null)=>{
  if(k===null){drawRoot(alpha,exclude,enabled);return;}
  ctx.save();ctx.globalAlpha*=alpha;
  if(isNativeOughtGroup(k))oughtExpandedGroup(k,full,cam,1,enabled,exclude);
  else oughtTerminalModel(k,full,full.r*1.22,cam);
  ctx.restore();
 };
 const raw=motionTransitionProgress(oughtNativeMotion);
 if(raw>=1){
  oughtNativeMotion=null;
  if(interactive){hit=[];edgeHit=[];}
  drawLayer(key,1,interactive);
  return true;
 }
 if(interactive){hit=[];edgeHit=[];}
 const {from,to}=oughtNativeMotion,p=ease(raw);
 const isParent=(a,b)=>a===null&&b!==null||isNativeOughtGroup(a)&&oughtGroupForDetail(b)===a;
 let outer,inner,t;
 if(isParent(from,to)){outer=from;inner=to;t=p;}
 else if(isParent(to,from)){outer=to;inner=from;t=1-p;}
 else{drawLayer(from,1-p);drawLayer(to,p);return true;}
 const group=isNativeOughtGroup(inner),g=group?inner:oughtGroupForDetail(inner);
 const parentAt=outer===null?root.groups[g]:full;
 const initial=group?parentAt:oughtTerminalAnchor(g,inner,parentAt,cam,outer===null?0:1);
 const targetR=group?full.r:full.r*1.22;
 const at={x:initial.x+(full.x-initial.x)*t,y:initial.y+(full.y-initial.y)*t,r:initial.r+(targetR-initial.r)*t};
 // Parent context recedes while the very same child geometry expands, and
 // the exact inverse path is used on Back. No card, iframe or second camera.
 const parentAlpha=1-ease(clamp(t/.72,0,1));
 if(parentAlpha>.001)drawLayer(outer,parentAlpha, false, outer===null?g:inner);
 // The selected group's own name leaves gradually; its geometry is already travelling.
 const departAlpha=outer===null?1-ease(clamp(t/.22,0,1)):0;
 if (departAlpha > .001) {
  ctx.save();
  ctx.globalAlpha *= departAlpha;
  text(oughtRootNames(root)[g], root.groups[g].x, root.labelY[g], root.fs,
       g === 'Four' ? '#eef5ff' : color(g), 600);
  ctx.restore();
 }
 if(group)oughtExpandedGroup(inner,at,cam,t,false);
 else oughtTerminalModel(inner,at,at.r,cam);
 return true;
}
// === Semantic axes, points and labels ===
function paintSemanticAxes(k,spec,frame,centre,pts,labels,localEdgeHits,{detail,interactive,exclude,axisProjection,drawAxisLines,zoomFactor,focusGeometry,axisCaptionAlpha,axisSourceLabelAlpha,excludeAxes}){
  const queue=k==='Feelings'?[]:null;
  for(const {n,v} of spec.axes){
   if(n===exclude||excludeAxes?.includes(n))continue;
   const extent=1;
    const projectAxis=a=>axisProjection?axisProjection(n,a):frame(v.map(x=>x*a*extent));
    if(k==='Feelings')affectAttachSpatial(projectAxis,n,frame,axisProjection?.affectSpatialAmount??1);
    else if(frame.affectNative)frame.affectNative(n,projectAxis);
    const lo=projectAxis(-1),hi=projectAxis(1),c=color(n);
    affectAxisPulse(projectAxis,n,affectAxisLineState(n,padPhase),detail,zoomFactor,drawAxisLines,queue);
    const q={...hi,n,color:c,axisEnds:[lo,hi],axisCentre:centre};pts.push(q);
   if(k==='Feelings')labels.push({
    id:n,kind:'node',label:n,fs:W<500?12:16,weight:600,
    ax:hi.x,ay:hi.y,p:q,color:c,visible:true
   });
   else if((detail>.2||axisCaptionAlpha!==null)&&axisSpecs[n]){
    // Axis captions follow their transformed endpoints and appear gradually;
    // the old hard threshold made both labels pop into view mid-flight.
    ctx.save();ctx.globalAlpha*=axisCaptionAlpha??ease(clamp((detail-.2)/.8,0,1));
    text(axisSpecs[n][0],lo.x,lo.y+24,W<500?10:12);
    text(axisSpecs[n][2],hi.x,hi.y+24,W<500?10:12);
    ctx.restore();
   }
   if(axisSourceLabelAlpha>0){
    ctx.save();ctx.globalAlpha*=axisSourceLabelAlpha;
    const dx=hi.x-centre.x,dy=hi.y-centre.y,d=Math.hypot(dx,dy)||1;
    text(n,hi.x+26*dx/d,hi.y+26*dy/d,W<500?12:16,c,600);ctx.restore();
   }
  }
  if(queue)affectPaintList(queue);
   if (k === 'Feelings' && pts.length && !axisProjection) {
   const radius = Math.max(zoomFactor, ...pts.map(point => Math.hypot(point.x - centre.x, point.y - centre.y)));
   affectCentre(centre, radius, undefined, zoomFactor);
  }
  if (focusGeometry) {
   focusGeometry.centre = centre;
   focusGeometry.axes = pts.filter(point => point.axisEnds).map(point => ({
    ends: point.axisEnds, color: point.color
   }));
  }
}
// Discrete semantic spaces: authored rings/edges, relationship glyphs and labels.
function paintSemanticPoints(k,spec,frame,centre,pts,labels,localEdgeHits,{detail,interactive,exclude,zoomFactor}){
 const dot=(p,c,r)=>{ctx.fillStyle=c;ctx.beginPath();ctx.arc(p.x,p.y,r,0,Math.PI*2);ctx.fill();};
  const entries=spec.points.filter(([n])=>n!==exclude);
  for(const [n,v] of entries)pts.push({...frame(v),n,color:color(n)});
  if(spec.rings){
   const edge=frame([.78,0,0]),r=Math.hypot(edge.x-centre.x,edge.y-centre.y);
   for(const [i,ratio] of [1,.64,.3].entries())if(entries[i]){
    ctx.strokeStyle=color(entries[i][0]);ctx.lineWidth=1.6;
    ctx.beginPath();ctx.arc(centre.x,centre.y,r*ratio,0,Math.PI*2);ctx.stroke();
   }
  }else if(spec.edges){
   for(const [i,j] of spec.edges){
    const aName=spec.points[i][0],bName=spec.points[j][0];
    const aPoint=pts.find(q=>q.n===aName),bPoint=pts.find(q=>q.n===bName);
    if(!aPoint||!bPoint)continue;
    line(aPoint,bPoint,color(aName),color(bName),detail>.2?2.1:1.6,.95);
    // Only actual authored edges, not dimensional axes or grouping rings.
    if(detail>.7){
     const relation=data[k].relationships.find(r=>(r.a===aName&&r.b===bName)||(r.a===bName&&r.b===aName));
     if(relation){
      const selected=triangleKeySelection==='relation:'+relation.label;
      const tile=drawRelationGlyph(k,relation,aPoint,bPoint,selected,zoomFactor);
      if(interactive) localEdgeHits.push({
       ...tile,label:relation.label,a:aName,b:bName,
       p1:aPoint,p2:bPoint,visible:!!tile,keyboardVisible:links
      });
     }
    }
   }
  }
  for(const q of pts){
   if(!spec.rings)dot(q,q.color,(2+2*detail)*zoomFactor);
   labels.push({id:q.n,kind:'node',label:q.n,fs:W<500?12:16,weight:600,ax:q.x,ay:q.y,p:q,color:q.color,visible:true});
  }
}

// Labels share the same projected semantic points as the hit geometry.
function paintSemanticLabels(k,labels,detail){
 if(detail>.2){
  ctx.save();ctx.globalAlpha*=ease(clamp((detail-.2)/.5,0,1));
  for(const a of layoutSceneLabels(k,labels,k==='Feelings'?labelBands():undefined)){
   renderSceneLabel(a);a.p.label={x:a.x,y:a.y,tw:a.tw,hh:a.hh,fs:a.fs};
  }
  ctx.restore();
 }
}

// === Semantic scene drawing and hit registration ===
function semanticDraw(k, frame, {
 detail = 1,
 alpha = 1,
 interactive = false,
 extra = false,
 exclude = null,
 portalVertices = null,
 axisProjection = null,
 drawAxisLines = true,
 zoomFactor = 1,
 focusGeometry = null,
 axisCaptionAlpha = null,
 axisSourceLabelAlpha = 0,
 excludeAxes = null
} = {}) {
 const spec=semanticSpec(k),centre=frame([0,0,0]),pts=[],labels=[],localEdgeHits=[];
 ctx.save();ctx.globalAlpha*=alpha;
 if (k === 'Is') {
  const isPoints = drawIsGyroscope(frame, {detail, alpha: 1, interactive, exclude, zoomFactor, focusGeometry});
  ctx.restore();
  if (interactive) {
   hit = isPoints;
   edgeHit = [];
  }
  return isPoints;
 }
 if (k === 'Ought') {
  const result = drawThoughtsOught(frame, {detail, interactive, exclude, portalVertices, focusGeometry});
  ctx.restore();
  return result;
 }
 if(spec.axes)paintSemanticAxes(k,spec,frame,centre,pts,labels,localEdgeHits,{detail,interactive,exclude,axisProjection,drawAxisLines,zoomFactor,focusGeometry,axisCaptionAlpha,axisSourceLabelAlpha,excludeAxes});
 else paintSemanticPoints(k,spec,frame,centre,pts,labels,localEdgeHits,{detail,interactive,exclude,zoomFactor});
 paintSemanticLabels(k,labels,detail);
 ctx.restore();if(interactive){hit=pts;edgeHit=localEdgeHits;}return pts;
}
// === Semantic scene dispatch and zoom ===
function semanticScene(k, camera, opts = {}) {
    const {
        at = origin(camera), scale = 1, detail = 1, alpha = 1,
        interactive = false, exclude = null, labelAlpha = 1
    } = opts;
    const zoomFactor = camera.zoom * scale;
    const pts = semanticDraw(k, semanticProject(k, camera, at, scale), {
        detail, alpha, interactive, exclude, zoomFactor: camera.zoom
    });
    if (semanticNames.includes(k)) {
        drawAffectModelB(k, alpha, at, zoomFactor, labelAlpha);
        drawAffectLenses(k, {at, scale: zoomFactor, alpha, interactive, exclude, labelAlpha});
    }
    return pts;
}
// Final semantic dispatch boundary. Do not add gallery-specific fallbacks here.
function semanticRendererFor(k) {
    if (!Object.hasOwn(data, k)) throw Error('Unknown semantic scene: '+k);
    // Feelings triangle mode uses the ordinary scene geometry deliberately.
    return semanticSpace(k) && !(k === 'Feelings' && feelingsMode === 'triangle')
        ? semanticScene : drawScene;
}
function drawAny(k, camera, opts = {}) {
    return semanticRendererFor(k)(k, camera, opts);
}
