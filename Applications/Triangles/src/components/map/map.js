/*
 * AI architecture map: map/map.js
 * Purpose: Full Triangle SVG scene and relationship painter.
 * Entry points: jumpFromMap, mapEdge, SVG assembly and map painting.
 * Dependencies: navigation.js owns graph selection; camera.js owns map camera and handoffs; geometry.js shares gradient semantics.
 * Invariant: The Full Map is an SVG surface, not the Canvas renderer; retain graph identities and selection routing.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/*
 * Full Triangle SVG scene and semantic map renderer.
 *
 * Ownership:
 * - Authored map geometry, SVG elements, relationship glyphs and portals.
 * - Map interaction targets and shared PAD artwork presentation.
 * - Persistent SVG assembly and visual updates.
 *
 * camera.js owns map camera, occupancy, focus and representation handoffs;
 * runtime geometry/animation modules own native Canvas and shared motion.
 * Keep authored graph identities and renderer surfaces aligned.
 *
 * Section order: state/primitives, selection, hit geometry, relationships,
 * persistent assembly, PAD, portals and painting.
 */

// Full Triangle uses the exact Original v2 coordinates. Graph identities own all labels.
// === Map state and SVG primitives ===
let mapScale=1,mapAngle=0,mapPrev=0,mapDrag=null,mapMoved=false,mapPanX=0,mapPanY=0;
// Shared zoom is measured as the model's maximum occupied fraction of the same stage-safe viewport.
let sharedOccupancy=null;
const MAP_MIN_SCALE=.1,MAP_MAX_SCALE=12;
const mapSvg=$('mapSvg').querySelector('svg'),mapViewport=$('mapScroll'),mapNodes=new Set(Object.keys(parent)),svgNS='http://www.w3.org/2000/svg';
const mapScene=$('mapGeometryScene'),originalMap=JSON.parse($('mapOriginalGeometry').textContent),mapGroups=new Map(),mapText=[],mapBounds=new Map();
const mapEl=(tag,attrs,container,txt)=>{
 const e=document.createElementNS(svgNS,tag);
 for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);
 if(txt!==undefined)e.textContent=txt;
 container.append(e);
 return e;
};
const avg=(pts)=>[pts.reduce((s,p)=>s+p[0],0)/pts.length,pts.reduce((s,p)=>s+p[1],0)/pts.length];
const vec=(a,b)=>[b[0]-a[0],b[1]-a[1]],norm=v=>{const l=Math.hypot(...v);return l?v.map(x=>x/l):[0,0]},add=(a,b,s=1)=>[a[0]+b[0]*s,a[1]+b[1]*s],mid=(a,b)=>avg([a,b]);
const mapCentres=Object.fromEntries(Object.entries(originalMap).map(([k,p])=>[k,avg(p)]));
const mapAngleOf=(a,b)=>Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI;
const wrapAngle=a=>((a+180)%360+360)%360-180;
function mapLabel(g,txt,p,angle,size,colour,kind,owner,a,b){
 const e=mapEl('text',{'x':0,'y':0,'font-size':size,'font-weight':kind==='name'?700:kind==='vertex'?600:500,'text-anchor':'middle','dominant-baseline':'central',fill:colour,'paint-order':'stroke fill','stroke':'#080f1c','stroke-width':Math.max(2,size*.12),'stroke-linejoin':'round','data-anchor-kind':kind,'data-anchor-owner':owner,'data-anchor-x':p[0],'data-anchor-y':p[1],'data-anchor-angle':angle,...(a?{'data-edge-a':a,'data-edge-b':b}:{})},g,txt);
 mapText.push({e,p,angle,kind});if(kind==='edge')bindRelation(e,txt);else bindMapNode(e,txt);return e;
}
// === Shared selection routing ===
// Explicit map choices use the same native selection owner, whether the destination
// is already current or is reached by a queued containment transition.
function jumpFromMap(k){
 if(!mapMode||mapScope==='all'||!mapNodes.has(k)||parent[k]!==mapScope||transition||leafTransition?.key||oughtNativeMotion||mapFocusBegin)return;
 const target=data[k]?k:parent[k],leaf=data[k]?null:k;
 rememberMapBridge('node',k,target);
 mapHandoffTarget={kind:'node',key:k};
 if(target!==current())syncPathToMapScope(target);
 setMapMode(false,false);pendingSelection=null;pendingRelationSelection=null;
 if(target===current()){
  if(leaf){select(leaf);return;}
  setTriangleSelection(null,null);activeCompanionView='Learn';update();
 }else{pendingSelection=leaf;navigate(target);}
}
function jumpFromMapRelation(label){
 const r=relationRecordByLabel.get(label);
 if(!mapMode||!r||mapScope==='all'||r.space!==mapScope||transition||leafTransition?.key||oughtNativeMotion||mapFocusBegin)return;
 const target=r.kind==='cross'?'root':r.space;
 rememberMapBridge('relation',label,target);
 mapHandoffTarget={kind:'relation',key:label};
 setMapMode(false,false);pendingSelection=null;pendingRelationSelection=null;
 if(target===current()){setTriangleSelection(selected,null);selectRelation(label);}
 else{pendingRelationSelection=label;navigate(target);}
}
function selectMapNode(k){
 if(!mapMode||mapFocusBegin)return;
 if(data[k]&&k!=='root'){if(mapScope!==k)focusMap(k,mapDepthForScope(k),false,true);return;}
 const owner=parent[k];if(owner&&originalMap[owner]&&mapScope!==owner)focusMap(owner,mapDepthForScope(owner),false,true);
 else if(owner===mapScope&&mapScope!=='all')jumpFromMap(k);
}
function selectMapRelation(label){
 const r=relationRecordByLabel.get(label);if(!r||!mapMode||mapFocusBegin)return;
 if(r.kind==='cross'||r.space==='root'){
  if(mapScope!=='all'){focusMap('all',mapDepthForScope('all'),false,true);return;}
  selectRelation(label);return;
 }
 if(mapScope!==r.space){focusMap(r.space,mapDepthForScope(r.space),false,true);return;}
 jumpFromMapRelation(label);
}
// === Activation eligibility and bindings ===
// A depth-only cycle excludes ordinary relationship context and ancestor jumps.
function mapTargetHasDepth(node,relation,portal){
 const scope=mapScope==='all'?'root':mapScope;
 if(portal)return mapScope!=='all'&&mapNodes.has(portal)&&parent[portal]===scope;
 if(relation){
  const r=relationRecordByLabel.get(relation);
  return !!r&&triangleRelationHasDepth(r.space,relation)&&pathTo(r.space).includes(scope);
 }
 if(!node||node===scope||!pathTo(node).includes(scope))return false;
 return !!data[node]||!!originalMap[parent[node]];
}
function mapPortalAllowed(owner){return mapMode&&mapScope!=='all'&&mapScope===owner;}
function mapTargetCanActivate(el){return mapMode&&!mapFocusBegin&&!mapHandoffAnimation&&el.getAttribute('aria-hidden')!=='true'&&el.getAttribute('aria-disabled')!=='true';}
function bindMapActivation(el,action){
 const run=()=>afterMotion(()=>{if(el.isConnected&&mapTargetCanActivate(el))action();});
 el.addEventListener('click',e=>{if(!mapMoved&&mapMode){e.stopPropagation();run();}});
 el.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();e.stopPropagation();if(mapMode&&!e.repeat)run();}});
}
function bindMapNode(el,k){el.dataset.mapNode=k;el.setAttribute('role','button');el.setAttribute('tabindex','0');el.setAttribute('aria-label',data[k]?'Focus '+k:'Explore '+k);bindMapActivation(el,()=>el.dataset.mapPortal?jumpFromMap(k):selectMapNode(k));}
function bindRelation(el,label){el.dataset.relation='true';el.dataset.mapRelationLabel=label;el.dataset.mapRelation='true';el.setAttribute('role','button');el.setAttribute('tabindex','0');el.setAttribute('aria-label','Explore relationship '+label);bindMapActivation(el,()=>selectMapRelation(label));}
// === Boundary intersection geometry ===
// Find the first ray intersection with the triangle boundary; separate masks and label placement manage overlap.
const cross2=(a,b)=>a[0]*b[1]-a[1]*b[0];
function boundary(k,toward){
 const centre=mapCentres[k],ray=vec(centre,toward),vertices=originalMap[k];
 if(!vertices?.length)throw Error('Empty map boundary: '+k);
 let nearestRayParameter=Infinity;
 for(let i=0;i<vertices.length;i++){
  const a=vertices[i],b=vertices[(i+1)%vertices.length],edge=vec(a,b);
  const determinant=cross2(ray,edge);
  if(Math.abs(determinant)<1e-9)continue;
  // centre + t·ray = a + u·edge, with t >= 0 and u in [0,1].
  const t=cross2(vec(centre,a),edge)/determinant;
  const u=cross2(vec(centre,a),ray)/determinant;
  if(t>=0&&u>=-1e-8&&u<=1+1e-8)nearestRayParameter=Math.min(nearestRayParameter,t);
 }
 return add(centre,ray,Number.isFinite(nearestRayParameter)?nearestRayParameter:0);
}
// === Edge gradients ===
// Use the same five OKLab stops as canvas; userSpaceOnUse follows exact edge endpoints.
let mapGradientSequence=0;
function mapEdgeGradient(a,b,first,last){
 const id='triangleMapEdgeGradient'+(++mapGradientSequence);
 const gradient=mapEl('linearGradient',{id,gradientUnits:'userSpaceOnUse',x1:a[0],y1:a[1],x2:b[0],y2:b[1]},defs);
 const stops=gradientStops(displayConceptColour(first),displayConceptColour(last));
 stops.forEach((c,i)=>mapEl('stop',{offset:i/(stops.length-1),'stop-color':c},gradient));
 return 'url(#'+id+')';
}
// === Relationship glyph animation and edges ===
// Map motion uses the same profile evaluator and the shared pause-aware phase.
const mapRelationGlyphs=[],mapBranchTargets=new Map(),mapVertexLabels=new Map();
function updateMapRelationGlyphs(){
 for(const {glyph,parts,label,group} of mapRelationGlyphs){
  const visible=links&&!group.classList.contains('map-details-collapsed');
  glyph.style.display=visible?'':'none';
  if(!visible)continue;
  const frame=relationGlyphFrame(label,motionSeconds(),reduced);
  parts.forEach((part,i)=>{
   const m=frame[i];
   part.base.setAttribute('d',m.d);
   part.group.setAttribute('transform','translate('+m.x+' '+m.y+') scale('+m.sx+' '+m.sy+')');
   part.base.setAttribute('stroke-opacity',String(m.opacity));
   // Bounded persistent accents retain each stroke's own opacity in both renderers.
   part.traces.forEach((node,j)=>{
    const trace=m.traces[j];node.setAttribute('d',trace?relationSignalPath(trace.segments):'');
    node.setAttribute('stroke-opacity',String(trace?.opacity||0));
   });
   part.lights.forEach((node,j)=>{
    const light=m.lights[j];node.setAttribute('d',light?relationSignalPath(light.segments):'');
    node.setAttribute('stroke-opacity',String(light?.opacity||0));
   });
  });
 }
}
function mapEdge(g,r,a,b,owner,centre,sz,labelColour,offset=0){
 const m=mid(a,b),v=norm(vec(a,b)),n=[-v[1],v[0]];if(centre&&((m[0]-centre[0])*n[0]+(m[1]-centre[1])*n[1])<0)n.splice(0,2,-n[0],-n[1]);
 const glyphRadius=owner==='root'?0:Math.min(10,Math.hypot(b[0]-a[0],b[1]-a[1])*.075);
 const labelOffset=glyphRadius>=4?offset+Math.sign(offset||1)*5:offset;
 const q=add(m,n,labelOffset),l=mapEl('line',{x1:a[0],y1:a[1],x2:b[0],y2:b[1],stroke:mapEdgeGradient(a,b,r.a,r.b),'stroke-width':owner==='root'?4:3,'stroke-linecap':'round','data-relation-line':r.label,'data-edge-owner':owner,'data-edge-a':r.a,'data-edge-b':r.b},g);
 if(owner==='root'||owner==='cross')l.setAttribute('mask','url(#mapClearNestedTriangles)');
 // The real authored edge, not a floating proxy, is a generous relationship target.
 const edgeHit=mapEl('line',{x1:a[0],y1:a[1],x2:b[0],y2:b[1],stroke:'transparent','stroke-width':18,'vector-effect':'non-scaling-stroke','data-anchor-kind':'edge','class':'map-edge-hit'},g);if(owner==='root'||owner==='cross')edgeHit.setAttribute('mask','url(#mapClearNestedTriangles)');bindRelation(edgeHit,r.label);
 const paths=owner==='root'?null:relationGlyphPaths(r.label);
 if(paths){
  const radius=glyphRadius;
  if(radius>=4){
   const glyphLayer=owner==='cross'?mapEl('g',{mask:'url(#mapClearNestedTriangles)'},g):g;
   const glyph=mapEl('g',{'data-relation-glyph':r.label,transform:'translate('+m.join(' ')+') rotate('+mapAngleOf(a,b)+') scale('+radius+')','pointer-events':'none'},glyphLayer);
   const parts=paths.map((d,i)=>{
    const colour=displayConceptColour(i?r.b:r.a),group=mapEl('g',{},glyph);
    const base=mapEl('path',{d,fill:'none',stroke:colour,'stroke-width':i?.14:.12,'stroke-linecap':'round','stroke-linejoin':'round','stroke-opacity':.86},group);
    const traces=Array.from({length:2},()=>mapEl('path',{d:'',fill:'none',stroke:colour,'stroke-width':.21,'stroke-linecap':'round','stroke-linejoin':'round'},group));
    const lights=Array.from({length:2},()=>mapEl('path',{d:'',fill:'none',stroke:colour,'stroke-width':.29,'stroke-linecap':'round','stroke-linejoin':'round','stroke-opacity':0},group));
    return {group,base,traces,lights};
   });
   mapRelationGlyphs.push({glyph,parts,label:r.label,group:g});
  }
 }
 const text=mapLabel(g,r.label,q,mapAngleOf(a,b),sz,labelColour,'edge',owner,r.a,r.b);text.dataset.edgeOffset=labelOffset;text.dataset.lineMidX=m[0];text.dataset.lineMidY=m[1];return l;
}
// === Persistent map assembly ===
// Preserve the original three subsystems and the nine child triangles; cross-system
// relationships are independent lines joining the exact endpoint concepts.
const globalLayer=mapEl('g',{'data-map-layer':'global'},mapScene);mapGroups.set('global',globalLayer);
// No interstitial colour wash: the stage surface remains crisp and uniform.
const defs=mapEl('defs',{},mapSvg);const mask=mapEl('mask',{id:'mapClearNestedTriangles',maskUnits:'userSpaceOnUse',x:-500,y:-500,width:3200,height:3000},defs);mapEl('rect',{x:-500,y:-500,width:3200,height:3000,fill:'white'},mask);for(const pts of Object.values(originalMap))mapEl('polygon',{points:pts.map(p=>p.join(',')).join(' '),fill:'black'},mask);

for(const r of data.root.relationships){const a=boundary(r.a,mapCentres[r.b]),b=boundary(r.b,mapCentres[r.a]);mapEdge(globalLayer,r,a,b,'root',avg(data.root.nodes.map(k=>mapCentres[k])),28,'#b6c6da',16)}
for(const r of cross){const a=boundary(r.a,mapCentres[r.b]),b=boundary(r.b,mapCentres[r.a]);mapEdge(globalLayer,r,a,b,'cross',null,22,'#aebed0',15)}
for(const k of Object.keys(originalMap)){
 const pts=originalMap[k],c=mapCentres[k],nodes=data[k].nodes,isBranch=nodes.every(n=>originalMap[n]),g=mapEl('g',{'data-map-group':k},mapScene);mapGroups.set(k,g);
 const col=displayConceptColour(k),poly=mapEl('polygon',{'data-map-space':k,points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:isBranch?'none':col,'stroke-width':isBranch?5:3.8,'stroke-linejoin':'round'},g);poly.setAttribute('pointer-events','none');const outlineHit=mapEl('polygon',{points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:'transparent','stroke-width':22,'vector-effect':'non-scaling-stroke','class':'map-branch-hit'},g);bindMapNode(outlineHit,k);outlineHit.dataset.mapBranchEntry=k;mapBranchTargets.set(k,outlineHit);
 if(isBranch){const outline=mapEl('polygon',{points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:col,'stroke-width':3.6,'data-map-branch-outline':k,visibility:'hidden','pointer-events':'none'},g);}

 // Branch edges follow the line joining child centres, clipped to their triangle boundaries.
 // Only the exposed part of each edge is used for the corresponding label.
 for(const r of data[k].relationships){const ai=nodes.indexOf(r.a),bi=nodes.indexOf(r.b);if(ai<0||bi<0)throw new Error('Unmapped relation '+r.label);let a=pts[ai],b=pts[bi];if(isBranch){a=boundary(r.a,mapCentres[r.b]);b=boundary(r.b,mapCentres[r.a]);}mapEdge(g,r,a,b,k,c,isBranch?26:18,col,isBranch?-24:15);}
 if(!isBranch)for(let i=0;i<pts.length;i++){
  const n=nodes[i],p=pts[i],dir=norm(vec(c,p));const q=add(p,dir,37); // one radial offset, derived from actual vertex
  const vertexColour=displayConceptColour(n),e=mapLabel(g,n,q,0,21,vertexColour,'vertex',k);e.dataset.vertexIndex=i; e.dataset.vertexX=p[0];e.dataset.vertexY=p[1];e.dataset.radialX=dir[0];e.dataset.radialY=dir[1];
  // A short radial connector keeps the word visibly tied to its vertex.
  const end=add(p,dir,18),connector=mapEl('line',{x1:p[0],y1:p[1],x2:end[0],y2:end[1],stroke:vertexColour,'stroke-width':2.2,'stroke-opacity':.85,'data-vertex-connector':n},g),dot=mapEl('circle',{cx:p[0],cy:p[1],r:3.8,fill:vertexColour,'data-map-vertex-dot':n},g);mapVertexLabels.set(n,{e,p,dir,q,connector,dot});
 }
 mapLabel(g,k,k==='Feelings'?add(c,[0,1],Math.min(...nodes.map(n=>Math.hypot(...vec(c,mapCentres[n]))))*.48):c,0,isBranch?43:23,col,'name',k);
}
// === Shared PAD artwork ===
// The structural map retains its authored relationship edges and child
// entry targets. Its Feelings branch has a coordinate glyph anchored to
// the actual branch centre, oriented toward the three child centres.
const mapPadGroup=mapEl('g',{'data-map-pad':'Feelings','pointer-events':'none','aria-hidden':'true'},mapGroups.get('Feelings'));
const mapPadCentre=mapCentres.Feelings;
const mapPadRadius=Math.min(...data.Feelings.nodes.map(n=>Math.hypot(...vec(mapPadCentre,mapCentres[n]))))*.32;
const mapPadFo=mapEl('foreignObject',{x:mapPadCentre[0]-mapPadRadius*1.3,y:mapPadCentre[1]-mapPadRadius*1.3,width:mapPadRadius*2.6,height:mapPadRadius*2.6},mapPadGroup);
const mapPadCanvas=document.createElement('canvas');mapPadCanvas.width=mapPadCanvas.height=256;
mapPadCanvas.style.cssText='display:block;width:100%;height:100%;pointer-events:none';mapPadFo.append(mapPadCanvas);
function paintMapPad(){
 const paint=mapPadCanvas.getContext('2d');if(!paint)return;
 const size=mapPadRadius*2.6,scale=mapPadCanvas.width/size;
 paint.setTransform(scale,0,0,scale,mapPadCanvas.width/2,mapPadCanvas.height/2);
 paint.clearRect(-size/2,-size/2,size,size);
 const queue=[];
 for(const n of data.Feelings.nodes){
  const dir=norm(vec(mapPadCentre,mapCentres[n]));
  const project=u=>({x:dir[0]*mapPadRadius*u,y:dir[1]*mapPadRadius*u});
  affectDesignPaint(project,n,affectAxisLineState(n),1,1,true,paint,reduced?0:padPhase,queue);
 }
 affectPaintList(queue,paint);
 affectCentre({x:0,y:0},mapPadRadius,padPhase,1,paint);
}
// === Portal and terminal presentation ===
// Reuse a single persistent SVG; no independent replacement diagram when focusing.

// The authored child polygon is the branch entry surface. Only the actual
// terminal glyph occupies a vertex; never draw a second miniature triangle.
const mapPortals=[];
function createMapPortal(owner,k,p){
 const group=mapGroups.get(owner);
 const g=mapEl('g',{'data-map-portal':k,'data-map-portal-owner':owner,'data-map-node':k,'data-map-terminal-glyph':k,role:'button',tabindex:'-1','aria-label':'Open '+k+' in Regular triangle','aria-hidden':'true','class':'map-floating-portal'},group);
 g.style.display='none';
 const target=mapEl('rect',{x:-26,y:-26,width:52,height:52,rx:8,fill:'transparent',stroke:'transparent','stroke-width':12,'vector-effect':'non-scaling-stroke','class':'map-portal-hit'},g);
 const visual=mapEl('g',{'pointer-events':'none','class':'map-portal-visual'},g);
 const fo=mapEl('foreignObject',{x:-21,y:-21,width:42,height:42,'pointer-events':'none'},visual);
 const canvas=document.createElement('canvas');canvas.width=84;canvas.height=84;canvas.style.cssText='display:block;width:42px;height:42px;pointer-events:none';fo.append(canvas);
 const paint=canvas.getContext('2d');
 bindMapActivation(g,()=>jumpFromMap(k));
 mapPortals.push({owner,k,p,g,target,visual,paint});
}
for(const [owner,pts] of Object.entries(originalMap)){
 const nodes=data[owner].nodes;
 for(let i=0;i<nodes.length;i++)if(!data[nodes[i]])createMapPortal(owner,nodes[i],pts[i]);
}
function drawMapPortal(portal){
 const {paint,k}=portal;if(!paint)return;
 const pixelScale=paint.canvas.width/42;
  paint.setTransform(pixelScale,0,0,pixelScale,0,0);paint.clearRect(0,0,42,42);
 reviewedTerminalGlyph(k,{x:21,y:21},17,0,paint);
}
const mapTerminalSeparation=new Map();
function mapTerminalPresentation(owner,k){
 const active=mapPortalAllowed(owner),preview=mapMode&&mapScope!=='all'&&parent[owner]===mapScope;
 const visible=(active||preview)&&mapGroups.get(owner)?.getAttribute('aria-hidden')!=='true'&&!mapGroups.get(owner)?.classList.contains('map-details-collapsed');
 // Authored vertex coordinates are immutable; only presentation state changes per frame.
 let separation=mapTerminalSeparation.get(k);
 if(separation===undefined){
  const pts=originalMap[owner],i=data[owner].nodes.indexOf(k),p=pts[i];
  separation=Math.min(...pts.filter((_,j)=>i!==j).map(q=>Math.hypot(q[0]-p[0],q[1]-p[1])));
  mapTerminalSeparation.set(k,separation);
 }
 const size=active?Math.min(42,Math.max(22,separation*.24)):Math.min(30,Math.max(16,separation*.19));
 // Model-space dimensions; the SVG camera applies zoom exactly once.
  return {active,visible,size,hitSize:Math.max(size,Math.min(52,Math.max(24,separation*.65)))};
}
// === Portal updates and painting ===
function updateMapPortals(scale,angle,paintFrame=true){
 for(const portal of mapPortals){
  const {g,owner,k,p,target,visual}=portal,{visible,size,hitSize}=mapTerminalPresentation(owner,k);
  g.style.display=visible?'':'none';
  const label=mapVertexLabels.get(k);
  if(label){
   // The radial label and its connector belong to this exact vertex.
   const offset=visible?Math.max(37,size/2+12):37;
   const q=add(label.p,label.dir,offset);
   label.q[0]=q[0];label.q[1]=q[1];
   label.e.dataset.anchorX=q[0];label.e.dataset.anchorY=q[1];
   label.e.setAttribute('transform','translate('+q.join(' ')+') rotate('+(-angle)+')');
   const end=add(label.p,label.dir,visible?Math.min(offset-6,Math.max(18,size/2+3)):18);
   label.connector.setAttribute('x2',end[0]);label.connector.setAttribute('y2',end[1]);
   label.dot.style.display=visible?'none':'';
  }
  if(!visible){g.setAttribute('aria-hidden','true');g.setAttribute('tabindex','-1');g.style.pointerEvents='none';continue;}
  g.setAttribute('transform','translate('+p.join(' ')+') rotate('+(-angle)+')');
  visual.setAttribute('transform','scale('+(size/42)+')');
  target.setAttribute('x',-hitSize/2);target.setAttribute('y',-hitSize/2);target.setAttribute('width',hitSize);target.setAttribute('height',hitSize);
  syncMapTargetAvailability(g);
   if(paintFrame)paintMapPortalAtScale(portal,size,scale);
 }
}
function paintMapPortalAtScale(portal,size,scale){
 if(!portal.paint)return;
 // Discrete backing resolutions keep zoomed symbols sharp without per-frame reallocations.
 const resolution=Math.min(1024,84*2**Math.max(0,Math.ceil(Math.log2(Math.max(1,size*scale/42)))));
 const canvas=portal.paint.canvas;
 if(canvas.width!==resolution){canvas.width=resolution;canvas.height=resolution;}
 drawMapPortal(portal);
}
function paintMapPortals(scale){
 // The measurement pass has already updated the exact same presentation state.
 for(const portal of mapPortals){
  if(portal.g.style.display==='none')continue;
  const {size}=mapTerminalPresentation(portal.owner,portal.k);
  paintMapPortalAtScale(portal,size,scale);
 }
}
