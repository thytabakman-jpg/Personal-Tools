/*
 * AI architecture map: map/camera.js
 * Purpose: Full Map camera, fold choreography and representation handoffs.
 * Entry points: rememberMapBridge, mapFoldPose, mapNativeBranchPoints and map camera controls.
 * Dependencies: map.js supplies SVG elements; occupancy.js supplies fit measurements; runtime state/navigation own Canvas selection.
 * Invariant: Preserve reversible handoff frames, temporary attribute restoration and map gesture ownership.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/* AI navigation: map handoff state and return cues lead into fold geometry, rendered surfaces, and assembly transitions. Temporary fold attributes have restoration paths; preserve those paths when changing transition presentation. */
/*
 * Full Triangle camera and representation-handoff controller.
 *
 * Ownership:
 * - Camera state, occupancy and focus/containment navigation.
 * - Regular/Full representation receipts and reversible handoff choreography.
 * - Map input gestures, viewport controls and the map frame loop.
 *
 * Dependencies: map.js defines the map geometry, SVG surfaces and interaction
 * targets consumed here. The shared runtime owns native Canvas projection,
 * PAD artwork and graph selection; this module must not duplicate them.
 *
 * Internal sections run from handoff state and fold geometry through camera
 * fitting, selection/focus, rendering and pointer controls. The load order is
 * intentional: preserve it when extracting functions into new modules.
 */

// Shared stage, hierarchy and normalized camera adapter for Full Triangle.
// === Camera and handoff state ===
const mapScopeDepths=new Map();
let mapFocusPanFrom={x:0,y:0};
let mapMode=false,mapScope='all',mapDepth=mapDepthForScope('all'),mapFocus=null,mapFocusStart=null,mapFocusTarget=null,mapFocusBegin=0,mapFocusFrom=new Map(),mapFocusTo=new Map();
const rootCentre=avg(data.root.nodes.map(k=>mapCentres[k]));
// A one-use representation receipt, never a competing Back history.
let mapRegularCameraReceipt=null;
let mapBridgeOrigin=null,mapHandoffAnimation=null,mapRegularFade=null,mapReturnTimer=null,mapReturnElement=null,mapHandoffTarget=null;
const MAP_HANDOFF_MS=600,MAP_RETURN_MS=1600;
let mapRootFold=null;
// === Representation receipts and return cues ===
function rememberMapBridge(kind,key,owner){
 mapBridgeOrigin={kind,key,owner,scope:mapScope,depth:mapDepth,panX:mapPanX,panY:mapPanY};
}
function mapRegularIdentity(){
 const nav=triangleInputMapBridge.snapshot(),owner=nav.current;
 if(nav.selectedRelation){const r=relationRecordByLabel.get(nav.selectedRelation);if(r)return {kind:'relation',key:nav.selectedRelation,owner:r.kind==='cross'?'root':r.space};}
 if(nav.selected&&mapNodes.has(nav.selected))return {kind:'node',key:nav.selected,owner};
 if(nav.selected&&detailRecord(nav.selected)){
  const group=owner==='Ought'&&isNativeOughtDetail(detailRecord(nav.selected))?oughtGroupForDetail(nav.selected):null;
  const anchor=group&&mapNodes.has(group)?group:objectPath(nav.selected).slice().reverse().find(k=>mapNodes.has(k));
  if(anchor)return {kind:'node',key:anchor,owner};
 }
 return {kind:'node',key:owner,owner};
}
function mapBridgeMatches(receipt,identity){
 return !!receipt&&!!identity&&receipt.kind===identity.kind&&receipt.key===identity.key&&receipt.owner===identity.owner;
}
function clearMapReturnCue(){
 if(mapReturnTimer!==null)clearTimeout(mapReturnTimer);
 mapReturnTimer=null;mapReturnElement?.removeAttribute('data-map-return-focus');mapReturnElement=null;
}
function markMapReturn(identity){
 clearMapReturnCue();
 if(!identity||!mapMode)return;
 const labels=[...mapSvg.querySelectorAll('text[data-map-node],text[data-map-relation-label]')];
 const visible=el=>el.getAttribute('aria-hidden')!=='true'&&Number(el.getAttribute('opacity')??1)>.1;
 const exact=labels.find(el=>visible(el)&&(identity.kind==='relation'?el.dataset.mapRelationLabel===identity.key:el.dataset.mapNode===identity.key));
 const fallback=labels.find(el=>visible(el)&&el.dataset.mapNode===identity.owner);
 const el=exact||fallback;if(!el)return;
 mapReturnElement=el;el.setAttribute('data-map-return-focus','true');
 mapReturnTimer=setTimeout(clearMapReturnCue,MAP_RETURN_MS);
}
function settleMapHandoff(){
 clearMapRootFold();
 const stage=$('stage'),panel=$('mapPanel');
 for(const animation of [mapHandoffAnimation,mapRegularFade])if(animation?.cancel){animation.onfinish=null;animation.cancel();}
 mapHandoffAnimation=null;mapRegularFade=null;stage.classList.remove('map-handoff');
 panel.hidden=!mapMode;panel.inert=!mapMode;panel.setAttribute('aria-hidden',String(!mapMode));
}
// === Handoff anchor and frame geometry ===
function mapHandoffAnchor(identity){
 const panel=$('mapPanel'),box=panel.getBoundingClientRect();
 const candidates=[...mapSvg.querySelectorAll('[data-map-portal],text[data-map-node],text[data-map-relation-label]')];
 // Derive the handoff from the authored triangle centre, vertex or edge midpoint.
 let point=null;
 if(identity?.kind==='node'){
  const owner=parent[identity.key];
  point=mapCentres[identity.key]||(originalMap[owner]&&originalMap[owner][data[owner].nodes.indexOf(identity.key)]);
 }else if(identity?.kind==='relation'){
  const edge=[...mapSvg.querySelectorAll('line[data-relation-line]')].find(l=>l.dataset.relationLine===identity.key);
  if(edge)point=[(+edge.getAttribute('x1') + +edge.getAttribute('x2'))/2,(+edge.getAttribute('y1') + +edge.getAttribute('y2'))/2];
 }
 const matrix=mapScene.getScreenCTM();
 const screen=point&&matrix&&typeof DOMPoint!=='undefined'?new DOMPoint(...point).matrixTransform(matrix):null;
 const available=e=>e.getAttribute('aria-hidden')!=='true'&&e.style.display!=='none';
 const el=candidates.find(e=>available(e)&&(identity?.kind==='relation'?e.dataset.mapRelationLabel===identity.key:e.dataset.mapPortal===identity?.key))||candidates.find(e=>available(e)&&(identity?.kind==='relation'?e.dataset.mapRelationLabel===identity.key:e.dataset.mapNode===identity?.key));
 const rect=el?.getBoundingClientRect();
 const x=screen?screen.x-box.left:rect&&rect.width?rect.left+rect.width/2-box.left:box.width/2,y=screen?screen.y-box.top:rect&&rect.height?rect.top+rect.height/2-box.top:box.height/2;
 return {x,y,dx:box.width/2-x,dy:box.height/2-y,scale:rect?.width?Math.min(2.4,Math.max(1.18,Math.min(box.width,box.height)*.42/rect.width)):1.22};
}
function mapHandoffFrames(on,anchor){
 const {x,y,dx,dy,scale}=anchor;
 const settled={opacity:1,transform:'translate(0px,0px) scale(1)',transformOrigin:x+'px '+y+'px'};
 const enlarged={opacity:0,transform:'translate('+dx+'px,'+dy+'px) scale('+scale+')',transformOrigin:x+'px '+y+'px'};
 return on?[enlarged,settled]:[settled,enlarged];
}
// === Fold geometry and temporary attributes ===
// Root-only handoff: unfold the actual authored groups from the corresponding
// Regular portal centres. A single normalized clock drives the exact reverse.
function mapFoldProgress(time,on){const u=clamp(time/MAP_HANDOFF_MS,0,1);return on?u:1-u;}
function mapFoldPose(centre,compact,u,level=1,rootPose=null){
 const growth=motionSmooth(u);
 if(rootPose){
  const q=motionSmooth((u-.18)/.82),at=mapFoldPoint(centre,rootPose);
  return {centre,at,scale:rootPose.scale*(.08+.92*q),angle:rootPose.angle,alpha:q};
 }
 return {centre,at:[compact.at[0]+(centre[0]-compact.at[0])*growth,compact.at[1]+(centre[1]-compact.at[1])*growth],
  scale:compact.scale+(1-compact.scale)*growth,angle:compact.angle*(1-growth),alpha:1};
}
function mapFoldPoint(p,pose){
 const dx=(p[0]-pose.centre[0])*pose.scale,dy=(p[1]-pose.centre[1])*pose.scale,c=Math.cos(pose.angle),s=Math.sin(pose.angle);
 return [pose.at[0]+dx*c-dy*s,pose.at[1]+dx*s+dy*c];
}
function mapFoldMatrix(pose){
 const a=Math.cos(pose.angle)*pose.scale,b=Math.sin(pose.angle)*pose.scale,o=mapFoldPoint([0,0],pose);
 return 'matrix('+[a,b,-b,a,o[0],o[1]].join(' ')+')';
}
function mapFoldSegment(a,b,aa,bb){
 const dx=b[0]-a[0],dy=b[1]-a[1],den=dx*dx+dy*dy;
 if(den<1e-9)return null;
 const x=bb[0]-aa[0],y=bb[1]-aa[1],c=(x*dx+y*dy)/den,s=(y*dx-x*dy)/den;
 return 'matrix('+[c,s,-s,c,aa[0]-c*a[0]+s*a[1],aa[1]-s*a[0]-c*a[1]].join(' ')+')';
}
// Exact affine correspondence from the authored Full parent triangle to
// its interpolated native-to-map frame. Reflections are allowed to pass
// through an edge-on pose; the source frame itself remains non-degenerate.
function mapBranchFoldMatrix(source,target,u){
 // Build the exact affine map from the authored Full Triangle parent frame
 // to the current interpolated frame. The native target is allowed to be
 // reflected or edge-on: mapAssemblyFrame carries it through that pose rather
 // than substituting a different, merely similar triangle.
 const frame=mapAssemblyFrame(target,source,u);
 const [a,b,c]=source,[A,B,C]=frame;
 const sx=b[0]-a[0],sy=b[1]-a[1],tx=c[0]-a[0],ty=c[1]-a[1],det=sx*ty-sy*tx;
 if(Math.abs(det)<1e-9)return null;
 const ux=B[0]-A[0],uy=B[1]-A[1],vx=C[0]-A[0],vy=C[1]-A[1];
 const m00=(ux*ty-vx*sy)/det,m01=(-ux*tx+vx*sx)/det;
 const m10=(uy*ty-vy*sy)/det,m11=(-uy*tx+vy*sx)/det;
 return [m00,m10,m01,m11,A[0]-m00*a[0]-m01*a[1],A[1]-m10*a[0]-m11*a[1]];
}
function mapFoldAttr(el,key,value){
 const old=el.getAttribute(key);mapRootFold.undo.push(()=>old===null?el.removeAttribute(key):el.setAttribute(key,old));
 if(value===null)el.removeAttribute(key);else el.setAttribute(key,String(value));
}
function mapFoldStyle(el,key,value,priority=''){
 const old=el.style.getPropertyValue(key),oldPriority=el.style.getPropertyPriority(key);
 mapRootFold.undo.push(()=>old?el.style.setProperty(key,old,oldPriority):el.style.removeProperty(key));
 el.style.setProperty(key,String(value),priority);
}
function restoreMapRootFoldFrame(){
 if(!mapRootFold)return;
 for(const undo of mapRootFold.undo.reverse())undo();
 mapRootFold.undo.length=0;
}
function clearMapRootFold(){
 if(!mapRootFold)return;
 restoreMapRootFoldFrame();
 for(const restore of mapRootFold.surfaceRestore)restore();
 mapRootFold=null;
}
// === Native branch geometry ===
// The native scene supplies the corresponding identities. A semantic
// representation can have axes, rings or tetrahedra instead of triangle edges;
// those retain their own topology and crossfade from the matched anchor frame.
function mapNativeBranchPoints(key,camera){
 const nodes=data[key].nodes,at=origin(camera);
 if(dimensionalSpaces.has(key)){const pts=affectLensAnchors(key,at,camera.zoom),byName=new Map(pts.map(p=>[p.n,p]));return nodes.map(n=>byName.get(n));}
 if(key==='Is'){const f=semanticProject(key,camera,at,1);return nodes.map(n=>isGyroAnchor(n,f));}
 if(key==='Ought'){const f=semanticProject(key,camera,at,1),layout=oughtRootLayout(f);return nodes.map(n=>layout.groups[n]);}
 if(key==='Feelings'&&feelingsMode!=='triangle'){const f=semanticProject(key,camera,at,1),spec=semanticSpec(key);return nodes.map(n=>{const v=spec.axes.find(a=>a.n===n)?.v;return v?f(v):null;});}
 const pts=coords(key,camera);return nodes.map(n=>pts.find(p=>p.n===n));
}
// === Ought fold meshes ===
// Ought has four tetrahedra, not three planar control points. Follow their
// six edges until the authored map outline takes over, in either direction.
function oughtFoldMeshes(camera){
 const full=oughtExpandedLayout(camera),key=selected;
 const detail=isNativeOughtDetail(activeDetail());
 const expanded=isNativeOughtGroup(key);
 const layout=oughtRootLayout(semanticProject('Ought',camera,origin(camera),1));
 const meshes=[];
 function terminal(id,at,r,corner){
  const seed=[...String(id)].reduce((sum,ch)=>sum+ch.charCodeAt(0),0)*.019;
  const breathe=reduced?1:1+.035*(2*motionWave(motionSeconds()*1.45+seed)-1);
  const c=detailRecord(id)?.colour||color('Ought');
  meshes.push({points:oughtDetailPoints(at,r,camera,breathe),colours:[c,c,c,c],corner});
 }
 if(detail){terminal(key,full,full.r*1.22,-1);return meshes;}
 for(const g of expanded?[key]:oughtGroups){
  const at=expanded?full:layout.groups[g];
  const pose=expanded?oughtGroupPose(g,camera,1):{angle:oughtGroupPhase(g),tilt:oughtGroupSpec(g).tilt};
  const points=thoughtsTetraPoints(at,at.r,pose.angle,pose.tilt*Math.PI/180);
  meshes.push({points,colours:oughtGroupColours(g),corner:expanded?-1:data.Ought.nodes.indexOf(g)});
  if(expanded)oughtGroupIds(g).forEach((id,i)=>terminal(id,points[i],at.r*.24,i===0?3:i-1));
 }
 return meshes;
}
function oughtFoldPose(points,triangle,corner,u){
 const centre=avg(triangle),q=motionSmooth((u-.08)/.82);
 const destination=corner===3?centre:triangle[corner];
 return points.map((p,i)=>mapAssemblyMix(p,corner<0?(i?triangle[i-1]:centre):destination,q));
}
function drawOughtFold(fold,toMap,u){
 const triangle=originalMap.Ought;
 const layer=mapEl('g',{'pointer-events':'none','aria-hidden':'true'},mapScene);
 fold.undo.push(()=>layer.remove());
 const reveal=motionSmooth(u/.22);
 const finish=motionSmooth((u-.72)/.28);
 const collapse=motionSmooth((u-.5)/.4);
 for(const mesh of oughtFoldMeshes(view())){
  const pts=oughtFoldPose(mesh.points.map(toMap),triangle,mesh.corner,u);
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
   const [x1,y1]=pts[i],[x2,y2]=pts[j];
   const interior=mesh.corner>=0||i===0;
   mapEl('line',{x1,y1,x2,y2,stroke:mesh.colours[j],'stroke-width':1.8,
    'vector-effect':'non-scaling-stroke','stroke-linecap':'round',
    opacity:reveal*(1-(interior?collapse:finish))},layer);
  }
 }
 for(const [name,g] of mapGroups){
  const a=name==='Ought'?finish:motionSmooth((u-.6)/.4);
  mapFoldStyle(g,'opacity',Number(g.style.opacity||1)*a);
 }
 return true;
}
// === Affect handoff surfaces and projected folds ===
// Use projected geometry from the visible model. All paths are in the
// authored map coordinate system, including when the stage is panned.
// The temporary map handoff uses the shared native Compass artwork.
// No independent SVG recreation of the vine, ECG or rope.
// Reuse the actual Compass paint surface for the moving map projection.
// A small fixed-capacity transparent bitmap belongs to the existing SVG handoff;
// its geometry and clock are identical to the regular and settled map renderers.
function mapAffectSurface(layer,x,y,w,h,alpha,painter){
 const fo=mapEl('foreignObject',{x,y,width:w,height:h,opacity:alpha,'pointer-events':'none','aria-hidden':'true'},layer);
 const canvas=document.createElement('canvas');
 const matrix=mapScene.getScreenCTM?.(),pixelScale=matrix?Math.hypot(matrix.a,matrix.b):1;
 const scale=Math.min(2*Math.max(.1,pixelScale),768/Math.max(w,h));
 canvas.width=Math.max(1,Math.ceil(w*scale));canvas.height=Math.max(1,Math.ceil(h*scale));
 canvas.style.cssText='display:block;width:100%;height:100%;pointer-events:none';fo.append(canvas);
 const paint=canvas.getContext('2d');if(!paint)return;
 paint.setTransform(canvas.width/w,0,0,canvas.height/h,-x*canvas.width/w,-y*canvas.height/h);
 painter(paint);
}
function mapAffectHandoff(layer,project,name,alpha){
 if(alpha<=.001)return;
 // Include off-axis Compass artwork (ECG, rings and vine), not only the axis.
 // The former 20% margin could clip projected strokes at oblique poses.
 const f=affectCompassFrame(project,name),ends=[f.lo,f.centre,f.hi],margin=Math.max(5,f.length*.65);
 const x=Math.min(...ends.map(p=>p.x))-margin,y=Math.min(...ends.map(p=>p.y))-margin;
 const w=Math.max(1,Math.max(...ends.map(p=>p.x))-x+margin),h=Math.max(1,Math.max(...ends.map(p=>p.y))-y+margin);
 mapAffectSurface(layer,x,y,w,h,alpha,paint=>affectDesignPaint(project,name,affectAxisLineState(name),1,1,true,paint,reduced?0:padPhase));
}
function mapAffectCentre(layer,centre,radius,alpha){
 if(alpha<=.001)return;
 const r=Math.max(2,radius/110)*3;
 mapAffectSurface(layer,centre[0]-r,centre[1]-r,r*2,r*2,alpha,paint=>affectCentre({x:centre[0],y:centre[1]},radius,padPhase,1,paint));
}
function projectedFold(fold,toMap,u,matrix){
 const k=fold.branch,cam=view(),o=origin(cam),tri=originalMap[k];
 const leaf=graphLeaf(selected),grid=k==='Thoughts'&&selectedRelation==='Discrepancy';
 const pad=k==='Feelings'&&feelingsMode==='pad';
 if(!leaf&&!grid&&!pad&&k!=='Is'&&!dimensionalSpaces.has(k))return false;
 fold.projected=true;
 const layer=mapEl('g',{'pointer-events':'none','aria-hidden':'true'},mapScene);
 fold.undo.push(()=>layer.remove());
 const q=motionSmooth((u-.08)/.82),enter=motionSmooth(u/.22),finish=motionSmooth((u-.72)/.28);
 const vertex=n=>tri[data[k].nodes.indexOf(n)],mix=mapAssemblyMix;
 const path=(start,end,colour)=>{
  const points=start.map((p,i)=>mix(toMap(p),end[i],q).join(',')).join(' ');
  mapEl('polyline',{points,fill:'none',stroke:colour,'stroke-width':2,'stroke-linejoin':'round','vector-effect':'non-scaling-stroke',opacity:enter*(1-finish)},layer);
 };
 const segment=(a,b,i,j,c)=>path([a,b],[tri[i],tri[j]],c);
 const glyph=(n,at,r)=>{
  const p=mix(toMap(at),vertex(n),q);
  const unit=Math.max(.0001,Math.hypot(matrix.a,matrix.b));
  const target=mapTerminalPresentation(k,n).size*17/42;
  const radius=r/unit*(1-q)+target*q;
  const fo=mapEl('foreignObject',{x:-1.6,y:-1.6,width:3.2,height:3.2,opacity:enter*(1-finish),
   transform:'translate('+p.join(' ')+') rotate('+(-mapAngle)+') scale('+radius+')'},layer);
  const pool=fold.glyphs??=new Map();
  let canvas=pool.get(n);
  if(!canvas){
   canvas=document.createElement('canvas');pool.set(n,canvas);
   canvas.width=canvas.height=Math.max(96,Math.min(768,Math.ceil(r*4)));
  }
  canvas.style.cssText='display:block;width:100%;height:100%';fo.append(canvas);
  const paint=canvas.getContext('2d'),z=canvas.width/3.2;
  paint.resetTransform();paint.clearRect(0,0,canvas.width,canvas.height);
  paint.setTransform(z/r,0,0,z/r,canvas.width/2,canvas.height/2);
  reviewedTerminalGlyph(n,{x:0,y:0},r,0,paint);
 };
 if(leaf){
  glyph(selected,o,Math.max(6,sceneScale()*.93)*cam.zoom);
  const p=vertex(selected);
  const outline=tri.map(v=>mix(p,v,motionSmooth((u-.3)/.6)));
  mapEl('polygon',{points:outline.map(v=>v.join(',')).join(' '),fill:'none',stroke:color(k),'stroke-width':2,'vector-effect':'non-scaling-stroke',opacity:motionSmooth((u-.3)/.3)*(1-finish)},layer);
 }else if(grid){
  const edge=mapScene.querySelector('line[data-relation-line="Discrepancy"]');
  const a=edge?[+edge.getAttribute('x1'),+edge.getAttribute('y1')]:vertex('Ought');
  const b=edge?[+edge.getAttribute('x2'),+edge.getAttribute('y2')]:vertex('Is');
  const r=2*thoughtsProductRadius()*cam.zoom;
  for(let i=0;i<=2;i++){
   const d=(i-1)*r,t=mix(a,b,i/2);
   path([{x:o.x-r,y:o.y+d},{x:o.x+r,y:o.y+d}],[a,b],color('Ought'));
   path([{x:o.x+d,y:o.y-r},{x:o.x+d,y:o.y+r}],[t,t],color('Is'));
  }
 }else{
  const frame=semanticProject(k,cam,o,1),centre=frame([0,0,0]);
  if(pad){
   for(const {n,v} of semanticSpec(k).axes){
    const targetDir=norm(vec(mapPadCentre,mapCentres[n]));
    const project=t=>{const src=toMap(frame(v.map(x=>x*t))),dst=add(mapPadCentre,targetDir,mapPadRadius*t),p=mix(src,dst,q);return {x:p[0],y:p[1]};};
    affectAttachSpatial(project,n,v=>{const p=frame(v),m=toMap(p);return {x:m[0],y:m[1],z:p.z||0};},1-q);
    mapAffectHandoff(layer,project,n,enter*(1-finish));
   }
   const c=mix(toMap(centre),mapPadCentre,q);mapAffectCentre(layer,c,mapPadRadius,enter*(1-finish));
  }else if(k==='Is'){
   const unit=frame([1,0,0]),radius=Math.max(2,Math.hypot(unit.x-centre.x,unit.y-centre.y));
   for(const ring of isGyroRings(radius)){
    const start=[],end=[],i=data.Is.nodes.indexOf(ring.n);
    for(let j=0;j<=96;j++){
     const a=(i+Math.floor(j/32))%3;
     start.push(isGyroProject(ring,ring.labelU+j*Math.PI/48,centre));
     end.push(mix(tri[a],tri[(a+1)%3],(j%32)/32));
    }
    path(start,end,ring.color);
   }
   const p=mix(toMap(centre),vertex('Necessity'),q);
   mapEl('circle',{cx:p[0],cy:p[1],r:4/Math.max(.0001,Math.hypot(matrix.a,matrix.b)),fill:color('Necessity'),opacity:enter*(1-finish)},layer);
  }else{
   const b=affectStageLayout(o,cam.zoom).b,low=valenceBPoint(b,0,0),high=valenceBPoint(b,1,1);
   const right=valenceBPoint(b,1,0),top=valenceBPoint(b,0,1),c=affectModelBAxisColours(k);
   const axisProject=t=>{const p=mix(toMap(frame([t,0,0])),mix(tri[0],tri[1],(t+1)/2),q);return {x:p[0],y:p[1]};};
   mapAffectHandoff(layer,axisProject,k,enter*(1-finish));
   segment(low,right,2,1,c.x);segment(low,top,2,0,c.y);
   if(k!=='Valence'){
    path([top,high,right],[tri[0],mix(tri[0],tri[1],.5),tri[1]],c.x);
   }
   for(const lens of affectLensAnchors(k,o,cam.zoom))glyph(lens.n,lens,lens.r);
  }
 }
 for(const [name,g] of mapGroups){
  const opacity=Number(g.style.opacity||1),to=pad&&data.Feelings.nodes.includes(name)?mapCentres[name]:null;
  if(!to){mapFoldStyle(g,'opacity',opacity*(name===k?finish:motionSmooth((u-.5)/.5)));continue;}
  // Each PAD child triangle grows out of the tip of its own axis, so it never just appears.
  const grow=motionSmooth((u-.4)/.6),at=mix(add(mapPadCentre,norm(vec(mapPadCentre,to)),mapPadRadius),to,grow);
  mapFoldAttr(g,'transform','translate('+at.join(' ')+') scale('+(.08+.92*grow)+') translate('+(-to[0])+' '+(-to[1])+')');
  mapFoldStyle(g,'opacity',opacity*motionSmooth((u-.4)/.15));
 }
 return true;
}
// === Child previews and branch fold ===
// During a parent fold the child previews move into their own moving
// outlines. Use the same parent matrix as the map, including edge-on poses.
function foldChildPreviews(fold,points,toMap,a,u){
 const key=fold.branch;
 if(!data[key].nodes.every(n=>originalMap[n]))return;
 const layer=mapEl('g',{'pointer-events':'none','aria-hidden':'true'},mapScene);
 fold.undo.push(()=>layer.remove());
 // Keep each moving child preview visible until its authored destination
 // geometry is nearly in place; the earlier 65% fade began too early.
 const q=motionSmooth(u/.8),alpha=motionSmooth(u/.22)*(1-motionSmooth((u-.82)/.18));
 const move=([x,y])=>[a[0]*x+a[2]*y+a[4],a[1]*x+a[3]*y+a[5]];
 const stroke=(pts,c,opacity=alpha)=>mapEl('polyline',{points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:c,'stroke-width':1.7,'vector-effect':'non-scaling-stroke',opacity},layer);
 for(const p of points){
  const n=p.n,triangle=originalMap[n].map(move);
  if(n==='Ought'){
   const layout=oughtRootLayout(semanticPreviewFrame(n,p));
   for(const g of oughtGroups){
    const at=layout.groups[g],colours=oughtGroupColours(g);
    const pts=thoughtsTetraPoints(at,at.r,oughtGroupPhase(g),oughtGroupSpec(g).tilt*Math.PI/180);
    const mesh=oughtFoldPose(pts.map(toMap),triangle,data.Ought.nodes.indexOf(g),u);
    for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)stroke([mesh[i],mesh[j]],colours[j],i===0?alpha*(1-q):alpha);
   }
  }else if(n==='Is'){
   const frame=semanticPreviewFrame(n,p),c=frame([0,0,0]),v=frame([1,0,0]);
   for(const ring of isGyroRings(Math.max(2,Math.hypot(v.x-c.x,v.y-c.y)))){
    const pts=[];
    for(let j=0;j<=48;j++){
     const i=(data.Is.nodes.indexOf(ring.n)+Math.floor(j/16))%3;
     const dest=mapAssemblyMix(triangle[i],triangle[(i+1)%3],j%16/16);
     pts.push(mapAssemblyMix(toMap(isGyroProject(ring,ring.labelU+j*Math.PI/24,c)),dest,q));
    }
    stroke(pts,ring.color);
   }
  }else if(dimensionalSpaces.has(n)){
   const f=semanticPreviewFrame(n,p);
   const pts=[-1,0,1].map((x,i)=>mapAssemblyMix(toMap(f([x,0,0])),triangle[i],q));
   const project=t=>{const p=mapAssemblyMix(toMap(f([t,0,0])),mapAssemblyMix(triangle[0],triangle[2],(t+1)/2),q);return {x:p[0],y:p[1]};};
   mapAffectHandoff(layer,project,n,alpha);
   stroke([...pts,mapAssemblyMix(pts[2],pts[0],q)],color(n),alpha*q);
  }else{
   const native=portalGeometry(p,n).points;
   const coords=data[n].nodes.map(id=>toMap(native.find(v=>v.n===id)));
   // Match the preview's geometry clock to its fade: the named corners
   // reach their authored destinations before the preview starts disappearing.
   const pts=mapAssemblyFrame(coords,triangle,q);
   stroke([...pts,pts[0]],color(n));
  }
 }
}
// Project native canvas coordinates into the map's SVG coordinate system.
function mapCanvasToSvg(p,canvas,inverse){
  const q=new DOMPoint(canvas.left+p.x*canvas.width/W,canvas.top+p.y*canvas.height/H).matrixTransform(inverse);
  return [q.x,q.y];
}
function mapBranchFoldFrame(fold){
 const key=fold.branch,matrix=mapScene.getScreenCTM(),canvas=C.getBoundingClientRect();
 if(typeof DOMPoint==="undefined"||!matrix||!canvas.width||!canvas.height||!W||!H||!originalMap[key])return;
 let inverse;try{inverse=matrix.inverse();}catch{return;}
 const toMap=p=>mapCanvasToSvg(p,canvas,inverse);
 if(key==='Ought'&&fold.surface===C)return drawOughtFold(fold,toMap,mapFoldProgress(fold.currentTime,fold.on));
 if(fold.surface===C&&projectedFold(fold,toMap,mapFoldProgress(fold.currentTime,fold.on),matrix))return true;
 // The actual parent outline is the source frame. Child-triangle centres
 // are not interchangeable with its vertices: using them makes a second,
 // displaced triangle appear before the fold begins.
 const source=originalMap[key].map(p=>p.slice());
 const native=mapNativeBranchPoints(key,view());
 if(source.length!==3||native.length!==3||native.some(p=>!p||!Number.isFinite(p.x)||!Number.isFinite(p.y)))return;
 const target=native.map(toMap),u=mapFoldProgress(Number(mapHandoffAnimation.currentTime)||0,fold.on);
 const a=mapBranchFoldMatrix(source,target,u);if(!a||!a.every(Number.isFinite))return;
 if(fold.surface===C)foldChildPreviews(fold,native,toMap,a,u);
 const det=a[0]*a[3]-a[1]*a[2],detAbs=Math.abs(det),labelFrameStable=detAbs>1e-4;
 const alpha=motionSmooth(u/.18),background=motionSmooth((u-.3)/.7),uniform=labelFrameStable?Math.sqrt(detAbs):0;
 const inverseLabel=labelFrameStable?[a[3]*uniform/det,-a[1]*uniform/det,-a[2]*uniform/det,a[0]*uniform/det,0,0]:null;
 for(const [name,g] of mapGroups){
  const opacity=Number(g.style.opacity||1);if(opacity<=0)continue;
  const attached=name===key||name!=='global'&&pathTo(name).includes(key);
  if(!attached){mapFoldStyle(g,'opacity',opacity*background);continue;}
  mapFoldAttr(g,'transform','matrix('+a.join(' ')+')');mapFoldStyle(g,'opacity',opacity*(name!==key&&fold.surface===C?motionSmooth((u-.55)/.45):alpha));
  // Keep labels and terminal glyphs attached to their translated anchors but
  // compensate affine distortion; edge paths inherit the real moving geometry.
  for(const el of g.querySelectorAll('text,[data-map-terminal-glyph]')){
   const tr=el.getAttribute('transform')||'',parts=tr.match(/^translate\(([^)]+)\)(.*)$/);
   if(parts&&inverseLabel)mapFoldAttr(el,'transform','translate('+parts[1]+') matrix('+inverseLabel.join(' ')+')'+parts[2]);
   // Labels stay upright through ordinary motion; suppress them only during
   // the mathematically edge-on instant where no inverse affine map exists.
   // Preserve authored label/glyph opacity instead of forcing it to 1.
   // Only suppress the singular edge-on frame where inversion is undefined.
   if(!labelFrameStable)mapFoldStyle(el,'opacity',0);
  }
 }
 return true;
}
// === Root assembly geometry and rendering ===
// Mechanical root assembly: named vertex frames, not approximate group scale.
// A reflected projection passes through an edge-on plane, as a physical fold
// would. Keep the first edge positive and rotate by the shortest angle, so a
// half-turn never shrinks all three vertices to the centroid.
function mapAssemblyMix(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];}
function mapAssemblyFrame(compact,expanded,u){
 const q=motionSmooth(u);
 if(q===0)return compact.map(p=>p.slice());
 if(q===1)return expanded.map(p=>p.slice());
 const basis=ps=>{
  const dx=ps[1][0]-ps[0][0],dy=ps[1][1]-ps[0][1],l=Math.hypot(dx,dy),a=Math.atan2(dy,dx);
  const x=ps[2][0]-ps[0][0],y=ps[2][1]-ps[0][1],c=Math.cos(a),s=Math.sin(a);
  return {l,a,x:x*c+y*s,y:-x*s+y*c};
 };
 const a=basis(compact),b=basis(expanded);
 if(a.l<1e-7||b.l<1e-7)return compact.map((p,i)=>mapAssemblyMix(p,expanded[i],q));
 const r=a.a+q*Math.atan2(Math.sin(b.a-a.a),Math.cos(b.a-a.a)),c=Math.cos(r),s=Math.sin(r);
 const l=a.l+(b.l-a.l)*q,x=a.x+(b.x-a.x)*q,y=a.y+(b.y-a.y)*q;
 const v=[[0,0],[l*c,l*s],[x*c-y*s,x*s+y*c]],centre=avg(v),at=mapAssemblyMix(avg(compact),avg(expanded),q);
 return v.map(p=>[at[0]+p[0]-centre[0],at[1]+p[1]-centre[1]]);
}
function mapAssemblyPoint(p,source,target){
 // Barycentric coordinates in the authored frame; the moving target can
 // be exactly edge-on without needing to invert it.
 const [a,b,c]=source,dx=b[0]-a[0],dy=b[1]-a[1],ex=c[0]-a[0],ey=c[1]-a[1],det=dx*ey-dy*ex;
 if(Math.abs(det)<1e-9)return target[0].slice();
 const x=p[0]-a[0],y=p[1]-a[1],v=(x*ey-y*ex)/det,w=(dx*y-dy*x)/det;
 return [target[0][0]*(1-v-w)+target[1][0]*v+target[2][0]*w,target[0][1]*(1-v-w)+target[1][1]*v+target[2][1]*w];
}
function mapAssemblyChild(source,anchor,u,depth){
 const start=.12+(depth-2)*.10,q=motionSmooth((u-start)/Math.max(.1,.90-start));
 const centre=avg(source);
 // Every descendant is mounted at its moving immediate parent's named
 // corner, not positioned independently from the root centre.
 return source.map(p=>[anchor[0]+(p[0]-centre[0])*q,anchor[1]+(p[1]-centre[1])*q]);
}
function mapAssemblyEdge(a,b,u,emerging){
 // Newly revealed connections extend from a real endpoint; existing
 // root and baby-triangle edges are never length-revealed or substituted.
 const q=emerging?motionSmooth((u-.40)/.55):1;
 return [a,mapAssemblyMix(a,b,q)];
}
function mapAssemblyMoveAnchor(el,from,to,extra=''){
 const tr=el.getAttribute('transform')||'';
 mapFoldAttr(el,'transform','translate('+(to[0]-from[0])+' '+(to[1]-from[1])+') '+tr+extra);
}
function mapRootFoldFrame(){
 const fold=mapRootFold;if(!fold||!mapHandoffAnimation)return;
 restoreMapRootFoldFrame();
 if(fold.branch)return mapBranchFoldFrame(fold);
 const matrix=mapScene.getScreenCTM(),canvas=C.getBoundingClientRect();
 if(typeof DOMPoint==="undefined"||!matrix||!canvas.width||!canvas.height||!W||!H)return;
 let inverse;try{inverse=matrix.inverse();}catch{return;}
 const toMap=p=>mapCanvasToSvg(p,canvas,inverse);
 const u=mapFoldProgress(Number(mapHandoffAnimation.currentTime)||0,fold.on);
 if(u>=1)return true; // leave the exact authored SVG, not an approximation
 const camera=view(),nativeRoot=new Map(),frames=new Map(),sources=new Map(),depths=new Map();let nativePadPreview=null;
 const anchors=k=>data[k].nodes.map((n,i)=>mapCentres[n]||originalMap[k][i]);
 for(const vertex of coords('root',camera)){
  const key=vertex.n;if(!originalMap[key]||!data[key])continue;
  const source=anchors(key);
  // Feelings uses real PAD axes, not a fake native triangle. Its positive
  // axis tips supply named anchors for the newly assembled planar edges.
  const preview=key==='Feelings'?semanticPreviewFrame(key,vertex):null;if(preview)nativePadPreview=preview;
  const pts=preview?data[key].nodes.map(n=>{const axis=semanticSpec(key).axes.find(a=>a.n===n);return axis?{...preview(axis.v),n}:null;}):portalGeometry(vertex,key).points;
  const ordered=data[key].nodes.map(n=>pts.find(p=>p?.n===n));
  if(ordered.some(p=>!p||!Number.isFinite(p.x)||!Number.isFinite(p.y)))return;
  nativeRoot.set(key,toMap(vertex));sources.set(key,source);depths.set(key,1);
  frames.set(key,mapAssemblyFrame(ordered.map(toMap),source,u));
 }
 if(frames.size!==data.root.nodes.length)return;
 const keys=Object.keys(originalMap).sort((a,b)=>pathTo(a).length-pathTo(b).length);
 for(const key of keys){
  if(frames.has(key))continue;
  const owner=parent[key],f=frames.get(owner),i=data[owner]?.nodes.indexOf(key);
  if(!f||i<0)continue;
  const source=anchors(key),depth=(depths.get(owner)||1)+1;
  sources.set(key,source);depths.set(key,depth);
  frames.set(key,mapAssemblyChild(source,f[i],u,depth));
 }
 const move=(k,p)=>frames.has(k)?mapAssemblyPoint(p,sources.get(k),frames.get(k)):p;
 const mounted=(k,p)=>frames.has(k)?move(k,p):p;
 const reveal=motionSmooth(u/.18),details=motionSmooth((u-.20)/.55);
 const scale=Math.max(.001,Math.hypot(matrix.a,matrix.b));
 // Keep the existing mask polygons attached to the very same moving
 // boundaries. There is no interval with unmasked crossing edges.
 const mask=mapSvg.querySelector('#mapClearNestedTriangles');
 if(mask){const polygons=mask.querySelectorAll('polygon');Object.keys(originalMap).forEach((k,i)=>{
  if(polygons[i]&&frames.has(k))mapFoldAttr(polygons[i],'points',originalMap[k].map(p=>move(k,p).join(',')).join(' '));
 });}
 for(const [key,g] of mapGroups){
  const global=key==='global',depth=depths.get(key)||1;
  if(!global&&!frames.has(key))continue;
  const opacity=Number(g.style.opacity||1);if(opacity<=0)continue;
  const groupReveal=global||depth===1?reveal:motionSmooth((u-.12-(depth-2)*.10)/.28);
  mapFoldStyle(g,'opacity',opacity*groupReveal);
  if(!global){
   for(const poly of g.querySelectorAll('polygon[data-map-space],polygon[data-map-branch-outline],polygon.map-branch-hit')){
    mapFoldAttr(poly,'points',originalMap[key].map(p=>move(key,p).join(',')).join(' '));
   }
   // The leaf polygon and its coloured relation edges represent the same
   // geometry: the edge layer owns the visible assembly, not a second outline.
   for(const poly of g.querySelectorAll('polygon[data-map-space],polygon[data-map-branch-outline]'))mapFoldAttr(poly,'stroke-opacity',details);
   for(const el of g.querySelectorAll('text:not([data-map-relation-label])')){
    const p=[+el.dataset.anchorX,+el.dataset.anchorY];if(!p.every(Number.isFinite))continue;
    mapAssemblyMoveAnchor(el,p,move(key,p));mapFoldStyle(el,'opacity',details);
   }
   for(const el of g.querySelectorAll('[data-vertex-connector]')){
    const a=move(key,[+el.getAttribute('x1'),+el.getAttribute('y1')]),b=move(key,[+el.getAttribute('x2'),+el.getAttribute('y2')]);
    for(const [attr,value] of Object.entries({x1:a[0],y1:a[1],x2:b[0],y2:b[1]}))mapFoldAttr(el,attr,value);
    mapFoldAttr(el,'opacity',details);
   }
   for(const el of g.querySelectorAll('[data-map-vertex-dot]')){
    const p=move(key,[+el.getAttribute('cx'),+el.getAttribute('cy')]);mapFoldAttr(el,'cx',p[0]);mapFoldAttr(el,'cy',p[1]);mapFoldAttr(el,'opacity',details);
   }
   if(key==='Feelings'){
    mapFoldStyle(mapPadGroup,'opacity',0);
    if(nativePadPreview){
     const layer=mapEl('g',{'pointer-events':'none','aria-hidden':'true'},g);fold.undo.push(()=>layer.remove());
     for(const {n,v} of semanticSpec(key).axes){
      const targetDir=norm(vec(mapPadCentre,mapCentres[n]));
      const project=t=>{const src=toMap(nativePadPreview(v.map(x=>x*t))),dst=add(mapPadCentre,targetDir,mapPadRadius*t),p=mapAssemblyMix(src,dst,u);return {x:p[0],y:p[1]};};
      affectAttachSpatial(project,n,v=>{const p=nativePadPreview(v),m=toMap(p);return {x:m[0],y:m[1],z:p.z||0};},1-u);
      mapAffectHandoff(layer,project,n,1);
     }
     mapAffectCentre(layer,mapAssemblyMix(toMap(nativePadPreview([0,0,0])),mapPadCentre,u),mapPadRadius,1);
    }
   }
   for(const portal of mapPortals)if(portal.owner===key){
    mapAssemblyMoveAnchor(portal.g,portal.p,move(key,portal.p));mapFoldStyle(portal.g,'opacity',details);
   }
  }
  const labels=[...g.querySelectorAll('text[data-map-relation-label]')];
  for(const line of g.querySelectorAll('line[data-relation-line]')){
   const name=line.dataset.relationLine,owner=line.dataset.edgeOwner,ka=line.dataset.edgeA,kb=line.dataset.edgeB;
   const a=[+line.getAttribute('x1'),+line.getAttribute('y1')],b=[+line.getAttribute('x2'),+line.getAttribute('y2')];
   let aa=mounted(ka,a),bb=mounted(kb,b);
   if(!frames.has(ka)&&!global)aa=move(key,a);
   if(!frames.has(kb)&&!global)bb=move(key,b);
   if(owner==='root'){
    const q=motionSmooth(u/.48);
    aa=mapAssemblyMix(nativeRoot.get(ka)||aa,aa,q);bb=mapAssemblyMix(nativeRoot.get(kb)||bb,bb,q);
   }
   const emerging=owner==='cross';
   [aa,bb]=mapAssemblyEdge(aa,bb,u,emerging);
   const length=Math.hypot(bb[0]-aa[0],bb[1]-aa[1]),baseLength=Math.hypot(b[0]-a[0],b[1]-a[1]);
   const lineAlpha=emerging?motionSmooth((u-.40)/.20):1;
   for(const [attr,value] of Object.entries({x1:aa[0],y1:aa[1],x2:bb[0],y2:bb[1]}))mapFoldAttr(line,attr,value);
   mapFoldAttr(line,'opacity',lineAlpha);
   const width=+line.getAttribute('stroke-width')||3;
   mapFoldAttr(line,'stroke-width',width+(1.9/scale-width)*(1-motionSmooth(u/.65)));
   // Each authored edge has its own gradient. Reuse it with the moving
   // endpoints so the semantic endpoint colours never slide or swap.
   const gradientId=(line.getAttribute('stroke')||'').match(/^url\(#([^)]*)\)$/)?.[1];
   const gradient=gradientId&&document.getElementById(gradientId);
   if(gradient)for(const [attr,value] of Object.entries({x1:aa[0],y1:aa[1],x2:bb[0],y2:bb[1]}))mapFoldAttr(gradient,attr,value);
   const m=mid(a,b),mm=mid(aa,bb),label=labels.find(el=>el.dataset.mapRelationLabel===name);
   const angle=length>1e-7?mapAngleOf(aa,bb):mapAngleOf(a,b),delta=wrapAngle(angle-mapAngleOf(a,b)),rad=delta*Math.PI/180;
   if(label){
    const p=[+label.dataset.anchorX,+label.dataset.anchorY],dx=p[0]-m[0],dy=p[1]-m[1],c=Math.cos(rad),s=Math.sin(rad);
    const at=[mm[0]+(dx*c-dy*s)*details,mm[1]+(dx*s+dy*c)*details];
    const orient=uprightEdgeLabel((angle+mapAngle)*Math.PI/180);
    mapFoldAttr(label,'transform','translate('+at.join(' ')+') rotate('+(orient.angle*180/Math.PI-mapAngle)+')');
    mapFoldStyle(label,'opacity',details*lineAlpha*orient.opacity);
   }
   const glyph=mapRelationGlyphs.find(x=>x.group===g&&x.label===name)?.glyph;
   if(glyph){
    const radius=Math.min(10,length*.075);
    mapFoldAttr(glyph,'transform','translate('+mm.join(' ')+') rotate('+angle+') scale('+Math.max(.001,radius)+')');
    mapFoldAttr(glyph,'opacity',details*lineAlpha*(baseLength>0?Math.min(1,length/Math.min(50,baseLength)):0));
   }
  }
 }
 return true;
}
// === Handoff animation lifecycle ===
// Geometry and opacity advance only together. A slow frame cannot consume
// the whole fold, even after a tab resumes or a layout takes several hundred ms.
function drawHandoffFrame(t){
 const fold=mapRootFold;
 if(!fold)return;
 const dt=fold.last==null?0:clamp(t-fold.last,0,40);
 fold.last=t;
 const time=Math.min(MAP_HANDOFF_MS,fold.currentTime+dt);
 fold.currentTime=time;
 const u=mapFoldProgress(time,fold.on);
 const painted=mapRootFoldFrame();
 if(!painted){
  // Layout can be unavailable on the first frame after unhiding an SVG.
  // Keep both endpoints attached to the same clock while the viewport recovers.
  restoreMapRootFoldFrame();
  const scale=.25+.75*motionSmooth(u);
  const centre=mapCentres[fold.branch]||rootCentre;
  const fallbackTransform='translate('+centre.join(' ')+') scale('+scale+') translate('+(-centre[0])+' '+(-centre[1])+')';
  const fallbackOpacity=motionSmooth(u/.42);
  for(const [name,g] of mapGroups){
   mapFoldAttr(g,'transform',fallbackTransform);
   mapFoldStyle(g,'opacity',Number(g.style.opacity||1)*fallbackOpacity);
  }
 }
 const fade=painted&&(fold.projected||fold.branch==='Ought')&&fold.surface===C?motionSmooth(u/.22):
  !painted?motionSmooth((u-.10)/.38):motionSmooth(u/.18);
 mapFoldStyle(fold.surface,'opacity',1-fade,'important');
 if(time>=MAP_HANDOFF_MS)settleMapHandoff();
}
function animateMapRootFold(on,panel,stage,branch=null){
 const surface=stage.classList.contains('dimension-active')?$('dimensionPanel'):C;
 const surfaceRestore=[];
 for(const el of [panel,mapViewport]){
  const old=el.style.getPropertyValue('background'),priority=el.style.getPropertyPriority('background');
  surfaceRestore.push(()=>old?el.style.setProperty('background',old,priority):el.style.removeProperty('background'));
  el.style.setProperty('background','transparent','important');
 }
 mapRootFold={on,branch,undo:[],surfaceRestore,surface,currentTime:0,last:null};
 mapHandoffAnimation=mapRootFold;
 drawHandoffFrame(null);
 return true;
}
function animateMapHandoff(on,anchor={x:0,y:0,dx:0,dy:0,scale:1.22},rootFold=false,branch=null){
 const stage=$('stage'),panel=$('mapPanel');
 if(reduced||(!(rootFold||branch)&&typeof panel.animate!=='function')){settleMapHandoff();return;}
 // Crossfade the actual surfaces, never clone a scene or duplicate hit targets.
 stage.classList.add('map-handoff');panel.hidden=false;panel.inert=!on;panel.setAttribute('aria-hidden',String(!on));
 if((rootFold||branch)&&animateMapRootFold(on,panel,stage,branch))return;
 const options={duration:MAP_HANDOFF_MS,easing:'cubic-bezier(.2,.65,.25,1)',fill:'both'};
 const a=panel.animate(mapHandoffFrames(on,anchor),options);mapHandoffAnimation=a;
 if(document.body.dataset.obsOutput==='true'||document.body.dataset.presentationDisplay==='true'){
  const surface=stage.classList.contains('dimension-active')?$('dimensionPanel'):C;
  if(typeof surface.animate==='function')mapRegularFade=surface.animate([{opacity:on?1:0},{opacity:on?0:1}],options);
 }
 a.onfinish=()=>{if(mapHandoffAnimation===a)settleMapHandoff();};
}
// === Scope and regular representation context ===
function mapDepthForScope(k){
 const scope=k==='all'?'root':k;
 if(mapScopeDepths.has(scope))return mapScopeDepths.get(scope);
 let depth=1;
 for(const id of Object.keys(originalMap)){
  const route=pathTo(id),i=route.indexOf(scope);
  if(i>=0)depth=Math.max(depth,route.length-i);
 }
 mapScopeDepths.set(scope,depth);
 return depth;
}
function mapContextFromRegular(){
 const k=triangleInputMapBridge.snapshot().current,identity=mapRegularIdentity(),geometryKey=regularGeometryKey(),receipt=mapBridgeOrigin;
 if(mapBridgeMatches(receipt,identity)&&(receipt.scope==='all'||originalMap[receipt.scope])){
  return {scope:receipt.scope,depth:receipt.depth,geometryKey,panX:receipt.panX,panY:receipt.panY,identity};
 }
 const anchor=identity.kind==='node'?identity.key:k;
 const scope=anchor!=='root'&&parent[anchor]&&originalMap[parent[anchor]]&&!data[anchor]?parent[anchor]:
  k!=='root'&&originalMap[k]?k:parent[k]&&originalMap[parent[k]]?parent[k]:'all';
 return {scope,depth:mapDepthForScope(scope),geometryKey,identity};
}
function regularGeometryKey(){
 const k=triangleInputMapBridge.snapshot().current;
 if(data[k])return k;
 const p=parent[k];return p&&data[p]?p:'root';
}
// Occupancy and fit helpers live in map/occupancy.js (loaded immediately before this module).
// === Shared occupancy state and synchronization ===
let achievedMapOccupancy=null,mapOccupancyNeedsMeasurement=false;
// Preserve the requested occupancy separately from the realizable occupancy at scale limits.
function mapCurrentOccupancy(){
 if(mapOccupancyNeedsMeasurement&&mapMode){
  const r=mapViewport.getBoundingClientRect(),m=mapViewportMetrics(r);
  const actual=measureMapOccupancy(mapScope,mapDepth,m);
  if(Number.isFinite(actual))achievedMapOccupancy=actual;
  mapOccupancyNeedsMeasurement=false;
 }
 return Number.isFinite(achievedMapOccupancy)?achievedMapOccupancy:mapBaseOccupancy()*mapScale;
}
function applyMapOccupancy(base,value){
 const scale=clamp(value/base,MAP_MIN_SCALE,MAP_MAX_SCALE);
 return {scale,occupancy:base*scale};
}
function setSharedOccupancy(value){
 sharedOccupancy=clamp(value,.03,8);
 const result=applyMapOccupancy(mapBaseOccupancy(mapScope,mapDepth,mapAngle),sharedOccupancy);
 mapScale=result.scale;achievedMapOccupancy=result.occupancy;mapOccupancyNeedsMeasurement=false;
}
// === Hierarchy and representation switching ===
function syncPathToMapScope(k,record=true){
 const target=k==='all'?'root':k,nav=triangleInputMapBridge.snapshot();
 if(!data[target])return;
 if(nav.current===target&&!nav.selected&&!nav.selectedRelation)return;
 if(record)trackJump(target);
 const targetCamera=cameraFor(target);
 triangleInputMapBridge.setPath(pathTo(target));triangleInputMapBridge.resetSelectionContext();triangleInputMapBridge.clearPendingSelection();
 returnFocus=null;
 yaw=targetCamera.yaw;pitch=targetCamera.pitch;xray=targetCamera.xray;panX=mapPanX;panY=mapPanY;
 zoom=targetCamera.zoom;
 update();
}
function stageParent(){
 if(mapMode){
  if(mapScope==='all'||mapFocusBegin||mapHandoffAnimation)return;
  const previous=takeJumpReturn();
  if(previous&&originalMap[previous]){
   focusMap(previous,mapDepthForScope(previous),false,true,false);return;
  }
  const p=parent[mapScope];
  if(p&&p!=='root'&&originalMap[p])focusMap(p,mapDepthForScope(p),false,true);
  else focusMap('all',mapDepthForScope('all'),false,true);
  return;
 }
 if(transition||leafTransition?.key||oughtNativeMotion||viewModeMotion||mapHandoffAnimation){afterMotion(stageParent);return;}
 mapBridgeOrigin=null;
 visualBack();
}
function setMapMode(on,syncScope=true){
 if(on===mapMode||mapHandoffAnimation||on&&(transition||leafTransition?.key||oughtNativeMotion||viewModeMotion||deferredTriangleAction))return;
 settleMapHandoff();clearMapReturnCue();
 const focused=document.activeElement,focusWillBeHidden=on?(focused===C||$('dimensionPanel').contains(focused)):$('mapPanel').contains(focused);
 triangleInputMapBridge.clearFocus();
 let returnIdentity=null,handoffAnchor=null;
 const nav=triangleInputMapBridge.snapshot();
 const rootHandoff=nav.current==='root';
 if(!on)handoffAnchor=mapHandoffAnchor(mapHandoffTarget||{kind:'node',key:mapScope==='all'?'root':mapScope});
 if(on){
  const context=mapContextFromRegular(),regularCamera=view();mapBridgeOrigin=null;returnIdentity=context.identity;
  memories[nav.current]=regularCamera;
  mapScope=context.scope;mapDepth=context.depth;mapAngle=parentSpinAngle*180/Math.PI;applyMapCollapsedState(mapScope,mapDepth);
  mapMode=true;$('stage').classList.add('full-map-active');$('mapPanel').hidden=false;C.setAttribute('aria-hidden','true');C.inert=true;
  mapPanX=context.panX??(panX||0);mapPanY=context.panY??(panY||0);mapFocus=mapFitBox(mapScope,mapDepth);mapFocusStart=mapFocusTarget=mapFocus;mapFocusBegin=0;
  const occ=regularBaseOccupancy(context.geometryKey)*zoom;sharedOccupancy=occ;
  mapVisibility(visibleMapGroups(mapScope,mapDepth));setSharedOccupancy(occ);renderMap();handoffAnchor=mapHandoffAnchor(returnIdentity);
  mapRegularCameraReceipt={identity:returnIdentity,scope:mapScope,depth:mapDepth,occupancy:sharedOccupancy,panX:mapPanX,panY:mapPanY,camera:regularCamera};
 }else{
  const occupancy=mapCurrentOccupancy();parentSpinAngle=mapAngle*Math.PI/180;mapMode=false;$('stage').classList.remove('full-map-active');$('mapPanel').hidden=true;C.setAttribute('aria-hidden','false');C.inert=false;
  mapFocusBegin=0;mapDrag=null;mapMoved=false;mapPinch=null;mapTouches.clear();
  const targetKey=syncScope?regularGeometryKey():triangleInputMapBridge.snapshot().current;
  const receipt=mapRegularCameraReceipt;
  const unchanged=syncScope&&!mapHandoffTarget&&receipt&&mapBridgeMatches(receipt.identity,mapRegularIdentity())&&receipt.scope===mapScope&&receipt.depth===mapDepth&&receipt.occupancy===sharedOccupancy&&receipt.panX===mapPanX&&receipt.panY===mapPanY;
  const targetCamera=unchanged?{...receipt.camera}:{...cameraFor(targetKey),zoom:clamp(occupancy/regularBaseOccupancy(targetKey),.35,8),panX:mapPanX,panY:mapPanY};
  mapRegularCameraReceipt=null;
  memories[targetKey]=targetCamera;
  if(syncScope&&targetKey!==triangleInputMapBridge.snapshot().current&&data[targetKey])navigate(targetKey,false);
  else {yaw=targetCamera.yaw;pitch=targetCamera.pitch;zoom=targetCamera.zoom;xray=targetCamera.xray;panX=targetCamera.panX;panY=targetCamera.panY;update();}
  resize();
 }
 syncMapControls();
 if(focusWillBeHidden)$('fullMap').focus({preventScroll:true});
 const identity=on?returnIdentity:mapHandoffTarget||mapRegularIdentity();
 if(!on&&syncScope&&!mapHandoffTarget)rememberMapBridge(identity.kind,identity.key,identity.owner);
 const finalNav=triangleInputMapBridge.snapshot();
 // A leaf or edge changes selection, not the triangle that owns its fold.
 const branch=originalMap[finalNav.current]?finalNav.current:null;
 animateMapHandoff(on,handoffAnchor,rootHandoff&&finalNav.current==='root',branch);mapHandoffTarget=null;
 if(on)markMapReturn(returnIdentity);
}
function toggleMapMode(){if(mapHandoffAnimation||mapFocusBegin)return;setMapMode(!mapMode);}
// === Map visibility and label orientation ===
function visibleMapGroups(k,depth){
 const v=new Set(),seen=new Set();
 let level=[k==='all'?'root':k];
 for(let i=0;i<depth&&level.length;i++){
  const next=[];
  for(const id of level){
   if(seen.has(id))continue;
   seen.add(id);
   if(k==='all'&&id==='root')v.add('global');
   else if(originalMap[id])v.add(id);
   next.push(...(data[id]?.nodes||[]));
  }
  level=next;
 }
 return v;
}
function updateMapTextOrientation(angle=mapAngle){
 const a=angle*Math.PI/180,cos=Math.cos(a),sin=Math.sin(a);
 for(const {e,p,angle:edgeAngle,kind} of mapText){
  const world=wrapAngle(edgeAngle+angle),orientation=kind==='edge'?uprightEdgeLabel(world*Math.PI/180):null;
  const rot=orientation?orientation.angle*180/Math.PI-angle:-angle;
  e.setAttribute('transform',`translate(${p[0]} ${p[1]}) rotate(${rot})`);
  e.setAttribute('opacity',orientation?String(orientation.opacity):'1');
  if(orientation)syncMapTargetAvailability(e);
  if(kind==='vertex'){
   const rx=+e.dataset.radialX,ry=+e.dataset.radialY,sx=rx*cos-ry*sin;let w=Number(e.dataset.labelWidth);
   if(!w){w=e.getComputedTextLength();if(w)e.dataset.labelWidth=w;}
   e.setAttribute('text-anchor','middle');e.setAttribute('x',String((w||0)*.5*sx));
  }
 }
 // Rotation alone can hide an edge label while focus is on it.
 syncMapTargetFocus();
}
const mapFitBoxes=new Map();
// === Target eligibility and focus ===
// Group visibility, links, collapsed details and edge orientation jointly own
// target eligibility. A rotating label must never re-enable a hidden branch.
function mapAttributeIfChanged(el,key,value){
 const next=String(value);if(el.getAttribute(key)!==next)el.setAttribute(key,next);
}
function syncMapTargetAvailability(el){
 // Reuse the original child triangle's hit polygon. Its label still focuses
 // containment, while the actual triangle surface deliberately opens Regular.
 if(el.dataset.mapBranchEntry){
  const k=el.dataset.mapBranchEntry,owner=parent[k],entry=mapPortalAllowed(owner);
  if(entry){el.dataset.mapPortal=k;el.dataset.mapPortalOwner=owner;el.setAttribute('aria-label','Open '+k+' in Regular triangle');el.setAttribute('fill','transparent');}
  else{delete el.dataset.mapPortal;delete el.dataset.mapPortalOwner;el.setAttribute('aria-label','Focus '+k);el.setAttribute('fill','none');}
 }
 const group=el.closest('[data-map-group],[data-map-layer]');
 const relation=!!el.dataset.mapRelationLabel;
 const kind=el.dataset.anchorKind;
 const hidden=(el.dataset.mapPortal&&!mapPortalAllowed(el.dataset.mapPortalOwner))||group?.getAttribute('aria-hidden')==='true'||
  (group?.classList.contains('map-details-collapsed')&&(kind==='vertex'||kind==='edge'))||
  (relation&&(!links||Number(el.getAttribute('opacity')??1)<=.1));
 const atScope=!relation&&!el.dataset.mapPortal&&el.dataset.mapNode===mapScope;
 mapAttributeIfChanged(el,'aria-hidden',!!hidden);
 mapAttributeIfChanged(el,'aria-disabled',atScope);
 if(atScope)mapAttributeIfChanged(el,'aria-current','true');else if(el.hasAttribute('aria-current'))el.removeAttribute('aria-current');
 const available=!hidden&&!atScope;
 mapAttributeIfChanged(el,'tabindex',available?'0':'-1');const pointer=available?(el.dataset.mapBranchEntry&&el.dataset.mapPortal?'all':''):'none';if(el.style.pointerEvents!==pointer)el.style.pointerEvents=pointer;

}
function syncMapTargetFocus(){
 triangleInputMapBridge.syncFocus();
 const el=document.activeElement;
 if(mapMode&&mapSvg.contains(el)&&el.matches('[data-map-node],[data-map-relation-label]')&&!mapTargetCanActivate(el)){
  $('fullMap').focus({preventScroll:true});
 }
}
function mapVisibility(v){
 for(const [k,g] of mapGroups){
  const o=v instanceof Map?(v.get(k)||0):(v.has(k)?1:0);
  const opacity=String(o),pointer=o>.95?'':'none';if(g.style.opacity!==opacity)g.style.opacity=opacity;if(g.style.pointerEvents!==pointer)g.style.pointerEvents=pointer;mapAttributeIfChanged(g,'aria-hidden',o<.95);
  for(const el of g.querySelectorAll('[data-map-node],[data-map-relation-label]'))syncMapTargetAvailability(el);
  const outline=g.querySelector('[data-map-branch-outline]');
  if(outline)mapAttributeIfChanged(outline,'visibility',data[k].nodes.some(n=>(v instanceof Map?(v.get(n)||0):(v.has(n)?1:0))>.01)?'hidden':'visible');
 }
 syncMapTargetFocus();
}
// === Controls and scope focus ===
function syncMapControls(){
 syncStageControls();
 mapSvg.classList.toggle('hide-relationships',!links);updateMapRelationGlyphs();
 if(mapMode){
  for(const el of mapSvg.querySelectorAll('[data-map-node],[data-map-relation-label]'))syncMapTargetAvailability(el);
  syncMapTargetFocus();
 }
}
function applyMapCollapsedState(k,depth){
 for(const [n,g] of mapGroups){const collapsed=k!=='all'&&depth===1&&data[k]?.nodes.includes(n)&&originalMap[n];g.classList.toggle('map-details-collapsed',!!collapsed);}
}
function focusMap(k,depth=mapDepthForScope(k),instant=false,syncPath=false,record=true){
 if(mapHandoffAnimation||mapFocusBegin)return;
 if(k==='root')k='all';if(k!=='all'&&!originalMap[k])return;
 triangleInputMapBridge.clearFocus();
 clearMapReturnCue();
 const previousOccupancy=mapMode?mapCurrentOccupancy():sharedOccupancy;
 mapScope=k;mapDepth=depth;
 applyMapCollapsedState(k,depth);
 const targetVisible=visibleMapGroups(k,depth);
 mapFocusFrom=new Map([...mapGroups].map(([n,g])=>[n,Number(g.style.opacity||0)]));mapFocusTo=new Map([...mapGroups].map(([n])=>[n,targetVisible.has(n)?1:0]));
 mapFocusStart=mapFocus||mapFitBox('all',3);mapFocusTarget=mapFitBox(k,depth);mapFocusBegin=instant||reduced?0:performance.now();
 if(syncPath)syncPathToMapScope(k,record);
 if(!Number.isFinite(previousOccupancy))sharedOccupancy=mapBaseOccupancy(k,depth,mapAngle);else sharedOccupancy=previousOccupancy;
 setSharedOccupancy(sharedOccupancy);mapFocusPanFrom={x:mapPanX,y:mapPanY};
 if(!mapFocusBegin){mapPanX=mapPanY=0;mapFocus=mapFocusTarget;mapVisibility(targetVisible);}
 syncMapControls();renderMap();
}
// === Map rendering and frame loop ===
function renderMap(){
 if(!mapMode)return;
 restoreMapRootFoldFrame();
 const r=mapViewport.getBoundingClientRect(),host=$('mapSvg');if(!r.width||!r.height)return;
 const m=mapViewportMetrics(r),f=mapFocus||mapFitBox(mapScope,mapDepth);
 const fit=box=>mapFitScale(box,mapAngle,m);
 let scale=fit(f);if(mapFocusBegin){const q=f.q||0;scale=fit(mapFocusStart)**(1-q)*fit(mapFocusTarget)**q;}
 const targetBase=mapBaseMetrics(mapScope,mapDepth,mapAngle,{rect:r,metrics:m}),result=applyMapOccupancy(targetBase.occupancy,sharedOccupancy);
 mapScale=result.scale;achievedMapOccupancy=result.occupancy;
 // Apply the same measured fit correction used by the occupancy calculation.
 scale*=mapScale*targetBase.correction;
 // mapBaseMetrics has already set the viewport and oriented every label at this exact angle.
 host.style.transform='none';
 mapScene.setAttribute('transform',`translate(${mapPanX} ${mapPanY+m.offsetY}) scale(${scale}) rotate(${mapAngle}) translate(${-f.x} ${-f.y})`);
 // Base measurement already positioned the portals at the same angle; only paint at final scale.
 // Defer the final screen-space measurement until a control needs it; font metrics
 // are not perfectly scale-linear, so the exact measurement is still retained.
 paintMapPortals(scale);paintMapPad();
 mapOccupancyNeedsMeasurement=true;
 if(mapRootFold)drawHandoffFrame(mapRootFold.last);
}
function mapFrame(t){
 requestAnimationFrame(mapFrame);
 const dt=motionFrameDelta(t,mapPrev);mapPrev=t;
 if(mapRootFold){drawHandoffFrame(t);return;}
 if(!mapMode){if(mapHandoffAnimation){updateMapRelationGlyphs();for(const portal of mapPortals)if(portal.g.style.display!=='none')drawMapPortal(portal);if(mapRootFold)mapRootFoldFrame();}return;}
 let changed=false;
 if(spin&&!mapDrag&&!reduced){
  mapAngle=motionAdvanceAngle(mapAngle*Math.PI/180,dt/1000,rotationSpeed)*180/Math.PI;
  isGyroPhase+=dt/1000*SEMANTIC_PHASE_RATE;
  if(!affectDemoPaused&&document.getElementById('stage').classList.contains('full-map-active'))padPhase+=dt/1000*AFFECT_DEMO_SPEED;
  updateMapRelationGlyphs();changed=true;
 }
 if(mapFocusBegin){
  const duration=Math.max(180,entryDuration||450);
  const u=Math.min(1,(t-mapFocusBegin)/duration),q=ease(u);
  const a=mapFocusStart,b=mapFocusTarget;
  mapPanX=mapFocusPanFrom.x*(1-q);mapPanY=mapFocusPanFrom.y*(1-q);
  // Interpolate camera centre and radius between the two focus boxes.
  mapFocus={x:a.x+(b.x-a.x)*q,y:a.y+(b.y-a.y)*q,r:a.r+(b.r-a.r)*q,pts:b.pts,pad:b.pad,q};
  // Visibility is the weighted sum of the two endpoint opacities.
  mapVisibility(new Map([...mapGroups.keys()].map(k=>{
   const fromOpacity=mapFocusFrom.get(k)||0,toOpacity=mapFocusTo.get(k)||0;
   return [k,fromOpacity*(1-q)+toOpacity*q];
  })));
  if(u>=1){mapFocusBegin=0;mapFocus=mapFocusTarget;mapVisibility(mapFocusTo);}
  changed=true;
 }
 if(changed)renderMap();else if(mapRootFold)mapRootFoldFrame();
 triangleInputMapBridge.restoreFocus();
}
requestAnimationFrame(mapFrame);new ResizeObserver(()=>{if(mapMode)renderMap();}).observe(mapViewport);
// === Camera controls and pointer gestures ===
function fitMap(){if(mapRootFold||mapFocusBegin||mapHandoffAnimation)return;mapAngle=0;mapPanX=mapPanY=0;sharedOccupancy=mapBaseOccupancy(mapScope,mapDepth,mapAngle);setSharedOccupancy(sharedOccupancy);renderMap();}
function scaleMap(f){if(mapRootFold||mapFocusBegin||mapHandoffAnimation)return;setSharedOccupancy(mapCurrentOccupancy()*f);renderMap();}
const mapTouches=new Map();let mapPinch=null;
mapViewport.addEventListener('pointerdown',e=>{
 if(e.button!==0||mapRootFold||mapFocusBegin||mapHandoffAnimation)return;
 if(e.pointerType==='touch'){if(mapTouches.size>=2)return;mapTouches.set(e.pointerId,{x:e.clientX,y:e.clientY});if(mapTouches.size===2){mapPinch=pinchSnapshot(mapTouches);mapMoved=true;return;}}
 if(mapDrag)return;mapMoved=false;mapDrag={pointerId:e.pointerId,x:e.clientX,y:e.clientY,startX:e.clientX,startY:e.clientY,pan:e.shiftKey||(mapScale>1&&e.pointerType==='touch')};
});
mapViewport.addEventListener('pointermove',e=>{
 if(mapTouches.has(e.pointerId)){mapTouches.set(e.pointerId,{x:e.clientX,y:e.clientY});if(mapPinch&&mapTouches.size===2){const n=pinchSnapshot(mapTouches),r=mapViewport.getBoundingClientRect(),ox=r.left+r.width/2,oy=r.top+r.height/2,before=mapCurrentOccupancy(),oldScale=mapScale;setSharedOccupancy(before*n.distance/mapPinch.distance);const f=mapScale/oldScale;mapPanX=anchoredPan(n.centre.x,ox,mapPinch.centre.x,mapPanX,f);mapPanY=anchoredPan(n.centre.y,oy,mapPinch.centre.y,mapPanY,f);renderMap();mapPinch=n;return;}}
 if(!mapDrag||mapDrag.pointerId!==e.pointerId)return;if(Math.hypot(e.clientX-mapDrag.startX,e.clientY-mapDrag.startY)>5){mapMoved=true;if(spin){spin=false;syncMapControls();}}if(mapMoved){if(mapDrag.pan){mapPanX+=e.clientX-mapDrag.x;mapPanY+=e.clientY-mapDrag.y;}else mapAngle+=(e.clientX-mapDrag.x)*.35;renderMap();}mapDrag.x=e.clientX;mapDrag.y=e.clientY;
});
// === Pointer release and cancellation ===
function cancelMapDrag(e){if(mapPinch&&!mapTouches.has(e.pointerId))return;mapTouches.delete(e.pointerId);if(mapPinch){mapPinch=null;const rem=[...mapTouches.entries()][0];mapDrag=rem?{pointerId:rem[0],x:rem[1].x,y:rem[1].y,startX:rem[1].x,startY:rem[1].y,pan:true}:null;mapMoved=true;return;}if(mapDrag&&mapDrag.pointerId===e.pointerId)mapDrag=null;}
window.addEventListener('pointerup',cancelMapDrag);window.addEventListener('pointercancel',cancelMapDrag);mapViewport.addEventListener('wheel',e=>{e.preventDefault();scaleMap(Math.exp(-e.deltaY*.001));},{passive:false});


// === Workspace initialization ===
setTab('Learn');
update();

const triangleWorkspace=$('triangleVisual').closest('.workspace');
triangleWorkspace.id='triangleWorkspace';
bindViewFullscreen('stageFullscreen','triangleWorkspace','triangleWorkspace');
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&mapMode&&!e.defaultPrevented&&!document.querySelector('dialog[open]')&&!document.fullscreenElement&&!triangleWorkspace.classList.contains('pb-expanded')&&$('settingsPanel').hidden){e.preventDefault();e.stopImmediatePropagation();stageParent();}},true);
