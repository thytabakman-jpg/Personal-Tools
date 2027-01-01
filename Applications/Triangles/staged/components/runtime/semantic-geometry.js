/* AI architecture map: runtime/semantic-geometry.js
 * Purpose: Convert semantic identities into model-specific spatial layouts.
 * Responsibility: semantic classification/layout, affect and valence, Is gyroscope,
 * Ought tetrahedron, Thoughts product space, scene dispatch and navigation zoom.
 * Contract: authored semantic identities are not projected screen coordinates;
 * shared coordinate conversions support both painting and interaction.
 * Boundary: runtime/geometry.js owns production cameraVector/project and
 * reviewedTerminalGlyph; this module does not own the 27 terminal glyph registry.
 * Navigation: Applications/Triangles/Documentation/Terminal Object Audit.md.
 */
/*
 * SEMANTIC VS TERMINAL BOUNDARY
 * This file maps named concepts into spatial stages (e.g. affect axes,
 * Is/Ought and Thoughts). It does not author the reviewed terminal glyphs.
 * If a terminal appears flat, inspect reviewedTerminalGlyph in geometry.js
 * before changing these semantic layouts. If a stage axis appears wrong,
 * inspect semanticSpec/semanticProject and the matching hit-test conversion.
 * Pedagogical invariant: axis direction and concept identity survive camera
 * motion; decorative perspective must not reverse meaning or selection.
 *
 * Responsibility zones (source order): semantic identities and projection;
 * affect and valence coordinates; Is gyroscope; tetrahedron/Ought geometry;
 * Thoughts product space; semantic scene dispatch; affect alternatives;
 * navigation zoom. These zones share manifest-scoped bindings with geometry.js.
 * Do not split or reorder without checking manifest order, hit registration,
 * camera projection, animation, Gallery and OBS consumers.
 * Function navigation (search symbols rather than fixed line numbers):
 * semanticSpec: semantic topology and identity; semanticProject: camera-aware placement;
 * affectStageLayout / valenceBLayout: affect/valence coordinate systems;
 * isGyro* functions: Is-space rings and projection;
 * drawAffectLenses: affect display; animation.js: frame sequencing.
 * The native cameraVector/project authority lives in geometry.js, not here.
 * Conceptual terminal object distinctions: Applications/Triangles/Documentation/Terminal Object Audit.md.
 * Source ownership and publication: Applications/Triangles/README.md.
 * Coordinate contract: semantic coordinates are not Canvas pixels; keep selection
 * and hit-testing aligned with rendered projection when changing a layout.
 */
/* ===== runtime/semantic-geometry.js ===== */
/* Semantic and dimensional geometry, including PAD, Valence and Is renderers. */
/* ===== Design 58: continuous model geometry ===== */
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
// === Affect layout and lens anchors ===
// Distinct bands for the continuum, alternative model, and contextual lenses.
function affectStageLayout(at = origin(view()), scale = 1) {
    const safeHeight = Math.max(1, H - 112);
    const top = 64;
    const base = origin();
    const point = (x, y) => ({
        x: at.x + (x - base.x) * scale,
        y: at.y + (y - base.y) * scale
    });
    const bandWidth = Math.min(W * .48, 250);
    const bandHeight = Math.min(safeHeight * .25, Math.max(45, W * .24));
    const band = point(W * .5 - bandWidth / 2, top + .34 * safeHeight);
    const radius = Math.max(9, Math.min(18, W * .045, safeHeight * .05));
    const lensRadius = radius * scale;
    const labelHalf = (W < 500 ? 11 : 13) * .6 + 4;
    const lensY = Math.min(top + .83 * safeHeight, labelBands().clipBottom - radius - 12 - labelHalf - 2);
    return {
        axis: point(W * .5, top + .14 * safeHeight),
        b: {...band, w: bandWidth * scale, h: bandHeight * scale},
        heading: point(W * .5, lensY).y - lensRadius - 14 * scale,
        lenses: [.2, .5, .8].map(x => ({...point(W * x, lensY), r: lensRadius}))
    };
}
// === Shared affect rating coordinate conversion ===
function valenceBLayout(at = origin(view()), scale = view().zoom) {
    return affectStageLayout(at, scale).b;
}
// Model B uses the same affine coordinate map for painting and pointer input.
function valenceBPoint(bounds, pleasant, unpleasant) {
    return {
        x: bounds.x + bounds.w * (.5 + VALENCE_B_OCCUPANCY * (pleasant - .5)),
        y: bounds.y + bounds.h * (.5 - VALENCE_B_OCCUPANCY * (unpleasant - .5))
    };
}
function valenceBRatings(bounds, point) {
    return {
        pleasant: Math.round(100 * clamp(
            .5 + (point.x - bounds.x - bounds.w / 2) / (bounds.w * VALENCE_B_OCCUPANCY), 0, 1
        )),
        unpleasant: Math.round(100 * clamp(
            .5 - (point.y - bounds.y - bounds.h / 2) / (bounds.h * VALENCE_B_OCCUPANCY), 0, 1
        ))
    };
}
// === Affect lens anchors and drawing ===
function affectLensAnchors(k,at=origin(view()),scale=1){
 const layout=affectStageLayout(at,scale);
 return data[k].nodes.map((n,j)=>({...layout.lenses[j],n,color:displayConceptColour(n)}));
}
function drawAffectLenses(k,{at=origin(view()),scale=1,alpha=1,interactive=false,exclude=null,labelAlpha=1}={}){
 const layout=affectStageLayout(at,scale),pts=affectLensAnchors(k,at,scale);
 ctx.save();ctx.globalAlpha*=alpha;
 ctx.save();ctx.globalAlpha*=labelAlpha;
 text('Related lenses · not axes',at.x,layout.heading,Math.max(8,Math.min(12,11*scale)),'#a3b9d1',500);
 ctx.restore();
 for(const q of pts){
  if(q.n===exclude)continue;
  terminalGlyph(q.n,q,q.r,0);
  q.terminalHit={x:q.x,y:q.y,r:q.r};
  const fs=Math.max(8,Math.min(14,(W<500?11:13)*scale)),y=q.y+q.r+12*scale;
  ctx.save();ctx.globalAlpha*=labelAlpha;text(q.n,q.x,y,fs,'#eef5ff',600);ctx.restore();
  ctx.font='600 '+fs+'px system-ui';
  q.label={x:q.x,y,tw:ctx.measureText(q.n).width/2+5,hh:fs*.6+4,fs};
 }
 ctx.restore();
 if(interactive)hit.push(...pts.filter(q=>q.n!==exclude));
 return pts;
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
    return ([x, y, z]) => ({
        x: centre.x + x * radius,
        y: centre.y + y * radius,
        z: 0,
        f: 1
    });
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
 return ([x,y,z])=>({x:p.x+x*r,y:p.y+y*r,z:0,f:1});
}
// === Is gyroscope geometry and rendering ===
function isGyroRings(radius){
 const s=isGyroPhase,p=isGyroPrecession;
 // Possibility is the single outer orbit. Actuality is a filled inner disc
 // in the same plane, with its own local spin. Necessity belongs at the centre.
 const visual=triangleVisualDefinitions['Thoughts.Is'];
 const tilt=visual.tilt+.10*Math.sin(p*.82),yaw=.16*Math.sin(s*.95),roll=.13*Math.sin(p*.73+.2);
 return [
  {n:'Possibility',kind:'orbit',radius:radius*visual.orbitRadius,color:thoughtsVisual.is.Possibility,tilt,yaw,roll,
   labelU:-Math.PI/2-.34+.18*Math.sin(s*.34+.2),beadU:s*1.65+.55},
  {n:'Actuality',kind:'disc',radius:radius*visual.discRadius,color:thoughtsVisual.is.Actuality,tilt,yaw,roll,
   labelU:-Math.PI/2+.40+.15*Math.sin(s*.37+1.3),spin:s*1.55+.14*Math.sin(p*.31)}
 ];
}
function isGyroProject(ring,u,centre){
 let v=[ring.radius*Math.cos(u),ring.radius*Math.sin(u),0];
 v=motionRotateVector(v,[1,0,0],-ring.tilt);
 v=motionRotateVector(v,[0,1,0],ring.yaw);
 const [x,y,z]=motionRotateVector(v,[0,0,1],ring.roll);
 return {x:centre.x+x,y:centre.y+y,z};
}
function isGyroLocalPoint(disc,x,y,centre,spin=0){
 const [rx,ry]=motionRotateVector([x,y,0],[0,0,1],spin);
 const r=Math.hypot(rx,ry),u=Math.atan2(ry,rx);
 return isGyroProject({...disc,radius:r},u,centre);
}
function isGyroAnchor(name,frame){
 const centre=frame([0,0,0]),unitPoint=frame([1,0,0]),radius=Math.hypot(unitPoint.x-centre.x,unitPoint.y-centre.y);
 if(name==='Necessity')return {x:centre.x,y:centre.y,n:name,color:thoughtsVisual.is[name]||color(name)};
 const ring=isGyroRings(radius).find(r=>r.n===name);
 return ring?{...isGyroProject({...ring,radius:ring.radius+13},ring.labelU,centre),n:name,color:ring.color}:null;
}
function drawIsArcLabel(label,ring,centre){
 const fs=W<500?10.5:12,chars=[...label];
 ctx.save();ctx.font=`600 ${fs}px system-ui`;ctx.textAlign='center';ctx.textBaseline='middle';
 // Arc angle (radians) = arc length / radius; fit the whole label within 1.35 radians.
 const widths=chars.map(ch=>ctx.measureText(ch).width+.35);
 const totalArcLength=widths.reduce((sum,width)=>sum+width,0);
 const referenceRadius=Math.max(1,ring.radius);
 const unscaledAngle=totalArcLength/referenceRadius;
 const fit=Math.min(1,1.35/unscaledAngle);
 let cursor=-totalArcLength*fit/2;
 for(let i=0;i<chars.length;i++){
  const w=widths[i]*fit;
  // Position each glyph at the midpoint of its arc interval.
  const glyphMidpoint=cursor+w/2;
  const u=ring.labelU+glyphMidpoint/referenceRadius;
  const labelRing={...ring,radius:ring.radius+13};
  const q=isGyroProject(labelRing,u,centre);
  // The symmetric secant approximates the projected tangent at this glyph.
  const qa=isGyroProject(labelRing,u-.003,centre),qb=isGyroProject(labelRing,u+.003,centre);
  const tangentX=qb.x-qa.x,tangentY=qb.y-qa.y;
  let angle=Math.atan2(tangentY,tangentX);
  if(angle>Math.PI/2)angle-=Math.PI;
  if(angle< -Math.PI/2)angle+=Math.PI;
  ctx.save();ctx.translate(q.x,q.y);ctx.rotate(angle);ctx.scale(fit,fit);
  ctx.lineJoin='round';ctx.lineWidth=3.8;ctx.strokeStyle='#0a1525';ctx.strokeText(chars[i],0,0);
  ctx.fillStyle=ring.color;ctx.fillText(chars[i],0,0);ctx.restore();
  cursor+=w;
 }
 ctx.restore();
}
function drawIsOrbit(ring,centre,detail,zoomFactor=1){
 const steps=168;
 for(let i=0;i<steps;i++){
  const u0=i*Math.PI*2/steps,u1=(i+1)*Math.PI*2/steps;
  const a=isGyroProject(ring,u0,centre),b=isGyroProject(ring,u1,centre);
  ctx.save();ctx.globalAlpha*=(a.z+b.z)/2>=0?.84:.25;
  ctx.strokeStyle=ring.color;ctx.lineWidth=detail>.2?2.1:1.5;ctx.lineCap='round';
  ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();ctx.restore();
 }
 // A short trailing arc makes the one-way orbit direction legible without a second marker.
 for(let j=0;j<10;j++){
  const u0=ring.beadU-.24+j*.024,u1=u0+.024;
  const a=isGyroProject(ring,u0,centre),b=isGyroProject(ring,u1,centre);
  ctx.save();ctx.globalAlpha*=.24*(j+1)/10;ctx.strokeStyle=ring.color;ctx.lineWidth=2.4;ctx.lineCap='round';
  ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();ctx.restore();
 }
 const bead=isGyroProject(ring,ring.beadU,centre);
 ctx.save();ctx.globalAlpha*=.26;ctx.shadowColor=ring.color;ctx.shadowBlur=15;ctx.fillStyle=ring.color;
 ctx.beginPath();ctx.arc(bead.x,bead.y,8*zoomFactor,0,Math.PI*2);ctx.fill();ctx.restore();
 ctx.save();
 ctx.fillStyle=ring.color;
 ctx.beginPath();
 ctx.arc(bead.x,bead.y,3.5*zoomFactor,0,Math.PI*2);
 ctx.fill();
 ctx.restore();
}
function drawIsActualityDisc(disc,centre,detail){
 const steps=112,boundary=[];
 for(let i=0;i<steps;i++)boundary.push(isGyroProject(disc,i*Math.PI*2/steps,centre));
 ctx.save();ctx.beginPath();boundary.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.closePath();
 const grad=ctx.createRadialGradient(
  centre.x-disc.radius*.18,centre.y-disc.radius*.22,1,
  centre.x,centre.y,disc.radius*1.18
 );
 grad.addColorStop(0,disc.color+'38');grad.addColorStop(.58,disc.color+'25');grad.addColorStop(1,disc.color+'0C');
 ctx.fillStyle=grad;
 ctx.fill();
 ctx.strokeStyle=disc.color;
 ctx.globalAlpha*=.72;
 ctx.lineWidth=1.8;
 ctx.stroke();
 ctx.restore();
 // The inner disc spins around its own normal. Rotating meridian curves make
 // that spin visible while the outer Possibility orbit keeps its own precession.
 const spin=disc.spin;
 for(const band of [-.28,0,.28]){
  ctx.save();ctx.beginPath();
  for(let i=0;i<=64;i++){
   const t=-.92+1.84*i/64;
   const x=disc.radius*.70*t;
   const y=disc.radius*(band*Math.sqrt(Math.max(0,1-t*t))+.045*Math.sin(t*Math.PI));
   const q=isGyroLocalPoint(disc,x,y,centre,spin);
   i?ctx.lineTo(q.x,q.y):ctx.moveTo(q.x,q.y);
  }
  ctx.strokeStyle=disc.color;ctx.lineWidth=band===0?1.55:1.0;ctx.globalAlpha*=band===0?.38:.18;
  ctx.lineCap='round';ctx.stroke();ctx.restore();
 }
 // No second bead is used on Actuality; the rotating meridian curves carry the disc motion.
}
function isGyroFocusPath(ring,centre,samples){
 return {color:ring.color,points:Array.from({length:samples},(_,i)=>isGyroProject(ring,i*Math.PI*2/samples,centre))};
}
// Keep visible labels and their interactive focus paths in one consistent shape.
function isGyroLabelHit(name, ring, centre, samples) {
    const point = isGyroProject({...ring, radius: ring.radius + 13}, ring.labelU, centre);
    const fontSize = W < 500 ? 10.5 : 12;
    ctx.font = `600 ${fontSize}px system-ui`;
    return {
        ...point,
        n: name,
        color: ring.color,
        focusPaths: [isGyroFocusPath(ring, centre, samples)],
        label: {
            x: point.x,
            y: point.y,
            tw: Math.max(22, ctx.measureText(name).width / 2 + 12),
            hh: 15,
            fs: fontSize
        }
    };
}
function drawIsGyroscope(frame,{detail=1,alpha=1,interactive=false,exclude=null,zoomFactor=1,focusGeometry=null}={}){
 const centre=frame([0,0,0]);
 const unitPoint=frame([1,0,0]);
 const radius=Math.max(2,Math.hypot(unitPoint.x-centre.x,unitPoint.y-centre.y));
 const shapes=isGyroRings(radius);
 const orbit=shapes.find(r=>r.n==='Possibility');
 const disc=shapes.find(r=>r.n==='Actuality');
 const pts=[];
 if(focusGeometry){
  focusGeometry.centre=centre;focusGeometry.paths=[];
  if(orbit)focusGeometry.paths.push(isGyroFocusPath(orbit,centre,168));
  if(disc)focusGeometry.paths.push(isGyroFocusPath(disc,centre,112));
 }
 ctx.save();ctx.globalAlpha*=alpha;
 if(orbit&&exclude!=='Possibility'){
  drawIsOrbit(orbit,centre,detail,zoomFactor);
  if(detail>.7){
   drawIsArcLabel('Possibility',orbit,centre);
   pts.push(isGyroLabelHit('Possibility', orbit, centre, 168));
  }
 }
 if(disc&&exclude!=='Actuality'){
  drawIsActualityDisc(disc,centre,detail);
  if(detail>.7){
   drawIsArcLabel('Actuality',disc,centre);
   pts.push(isGyroLabelHit('Actuality', disc, centre, 112));
  }
 }
 if(exclude!=='Necessity'){
  const c=thoughtsVisual.is.Necessity,pulse=.5+.5*Math.sin(isGyroPhase*3.6),grow=1+.085*pulse;
  // The centre is the word itself: no bead or dot sits over Necessity.
  ctx.save();ctx.globalAlpha*=.075+.095*pulse;ctx.fillStyle=c;ctx.shadowColor=c;ctx.shadowBlur=15+13*pulse;
  ctx.beginPath();ctx.arc(centre.x,centre.y,(12+3*pulse)*zoomFactor,0,Math.PI*2);ctx.fill();ctx.restore();
  if(detail>.7){
   ctx.save();ctx.translate(centre.x,centre.y);ctx.scale(grow,grow);
   ctx.font=`650 ${W<500?11:13}px system-ui`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';
   ctx.shadowColor=c;ctx.shadowBlur=9+9*pulse;ctx.lineWidth=4;ctx.strokeStyle='#0a1525';ctx.strokeText('Necessity',0,0);
   ctx.fillStyle=c;ctx.fillText('Necessity',0,0);ctx.restore();
   const p={x:centre.x,y:centre.y,z:0,n:'Necessity',color:c,focusText:'Necessity'};
   ctx.font=`650 ${W<500?11:13}px system-ui`;
   p.label={x:centre.x,y:centre.y,tw:Math.max(28,ctx.measureText('Necessity').width/2+12),hh:16,fs:W<500?11:13};
   pts.push(p);
  }
 }
 ctx.restore();
 if(interactive){hit=pts;edgeHit=[];}
 return pts;
}

// === Shared tetrahedron geometry ===
/* Thoughts: a shared regular tetrahedron for the Four and all three
   target-specific members of the Twelve. Coordinates are local, then projected. */
const thoughtsTetraFaces=[[0,1,2],[0,2,3],[0,3,1],[1,2,3]];
function thoughtsTetraPoints(at,r,angle,tilt=22*Math.PI/180){
  // Unit base circumradius gives edge length sqrt(3) and apex height sqrt(2).
  // Subtract one quarter of the apex height to centre all four vertices.
  const height=Math.SQRT2;
  return [0,1,2,3].map(i=>{
    const phase=angle+(i-1)*Math.PI*2/3;
    const base=i===0?[0,0,height*3/4]:[0,1,-height/4];
    const local=motionRotateVector(base,[0,0,1],-phase);
    const [x,y,z]=motionRotateVector(local,[1,0,0],Math.PI/2-tilt);
    return {x:at.x+r*x,y:at.y+r*y,z};
  });
}
function drawThoughtsTetra(at,r,angle,colours,labels,detail,tilt,drawVertices=true){
  const pts=thoughtsTetraPoints(at,r,angle,tilt*Math.PI/180).map((p,i)=>({...p,color:colours[i]}));
  const pulse=reduced?.48:motionWave(motionSeconds()*1.25);
  const faces = thoughtsTetraFaces.map(face => face.map(index => pts[index]));
  faces.sort((left, right) =>
   right.reduce((sum, point) => sum + point.z, 0) - left.reduce((sum, point) => sum + point.z, 0)
  );
  for(const f of faces){
    ctx.save();polygon(f);ctx.fillStyle=f[0].color;ctx.globalAlpha*=.085+.035*pulse;ctx.fill();ctx.restore();
  }
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    const a=pts[i],b=pts[j],width=Math.max(.7,Math.min(1.7,r/12));
    ctx.save();ctx.globalAlpha*=.13+.10*pulse;ctx.shadowColor=a.color;ctx.shadowBlur=3+5*pulse;
    line(a,b,a.color,b.color,width*1.8,.58);ctx.restore();
    line(a,b,a.color,b.color,width,.92);
  }
  if(drawVertices){
   ctx.save();
   ctx.globalAlpha*=typeof drawVertices==='number'?drawVertices:1;
   for(const i of [0,1,2,3].sort((a,b)=>pts[b].z-pts[a].z)){
    const p=pts[i],dotR=detail>.7?Math.min(9,Math.max(3,r*.19)):Math.max(1.1,Math.min(3,r*.14));
    const haloR=Math.max(4,dotR*(2.5+.55*pulse));
    ctx.save();const halo=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,haloR);
    halo.addColorStop(0,p.color);halo.addColorStop(1,'rgba(0,0,0,0)');
    ctx.globalAlpha*=.13+.10*pulse;
    ctx.fillStyle=halo;
    ctx.beginPath();ctx.arc(p.x,p.y,haloR,0,Math.PI*2);
    ctx.fill();ctx.restore();
    ctx.save();ctx.fillStyle=p.color;ctx.shadowColor=p.color;ctx.shadowBlur=4+5*pulse;
    ctx.beginPath();ctx.arc(p.x,p.y,dotR,0,Math.PI*2);ctx.fill();
    if(detail>.7&&dotR>=5&&labels&&labels[i]){
      ctx.shadowBlur=0;ctx.fillStyle='#101827';ctx.font='700 '+Math.min(10,dotR*1.25)+'px system-ui';
      ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(labels[i],p.x,p.y);
    }
    ctx.restore();
  }ctx.restore();}
  return pts;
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
function oughtGroupPhase(g,detail=0){
 const offset=oughtGroupSpec(g).phaseOffset;
 if(reduced)return offset;
 if(detail<=0)return childPhase+offset;
 if(detail>=1)return parentSpinAngle+offset;
 return motionBlendAngle(childPhase,parentSpinAngle,detail,oughtNativeMotion?.rotationDelta??null)+offset;
}
function oughtGroupPose(g,camera,detail){
 const spec=oughtGroupSpec(g),rock=(parentTumbleAngle-20*Math.PI/180)*180/Math.PI;
 return {angle:oughtGroupPhase(g,detail)+camera.yaw*detail,
  tilt:clamp(spec.tilt+((camera.pitch-.91)*180/Math.PI+rock)*detail,12,70)};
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
 const bound=Math.sqrt(9/8),fs=Math.min(W<500?10:13,Math.max(8,r*.11)),titleFs=Math.min(W<500?11:15,Math.max(9,r*.13));
 const gap=Math.max(2,Math.min(5,r*.025)),labelY={};
 const outside=motionSmooth((r-140)/20);
 for(const [g,a] of Object.entries(out)){
  const compact=a.r*bound*.28,clear=a.r*bound+gap+fs*.6;
  labelY[g]=a.y+(g==='Four'?clear:compact+(clear-compact)*outside);
 }
 return {at,r,groups:out,labelY,fs,titleFs,twelveTitle:{x,y:y-R-r*t.radius*bound-gap-titleFs*.6}};
}
function tetraFocusPaths(points){
 return points.flatMap((a,i)=>points.slice(i+1).map(b=>({points:[a,b],color:a.color,closed:false})));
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
  const a=layout.groups[g],s=oughtGroupSpec(g);
  const geom=drawThoughtsTetra(a,a.r,oughtGroupPhase(g),oughtGroupColours(g),[],detail,s.tilt);
  if(portalVertices)portalVertices.push(...geom);
  const focusPaths=tetraFocusPaths(geom);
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
/* Concept-specific world-space primitives; the normal Triangle camera, shared
   OKLab line renderer, palette and stage bounds own all main-stage paint. */
/* Main-stage Ought geometry is intentionally independent of pedagogical content.
   The 3D stage draws a tetrahedron from the object's colour; main/companion SVGs,
   explanatory text and theory-specific diagrams remain in the Learning Companion. */
function oughtDetailPoints(at,r,camera,breathe){
 const local=[[0,-.78,0],[-.76,.48,.44],[.76,.48,.44],[0,.48,-.86]];
 const projectLocal=v=>{
  const [cx,cy,cz]=cameraVector(v.map(x=>x*breathe),camera),f=4.8/(4.8+cz);
  return {x:at.x+cx*r*f,y:at.y+cy*r*f,z:cz,f};
 };
 return local.map(projectLocal);
}
function oughtTerminalModel(key,at,r,camera){
 const d=detailRecord(key);if(!d||r<=0)return;
 const c=d.colour||color('Ought'),hi=gradientStops(c,'#eef5ff')[2];
 // The tetrahedron is geometry, not its own motion system. Expanded details
 // use the identical parent spin/rock and camera projection as regular geometry.
 // Keep the semantic light and breathing, with no extra local spin or bob.
 const now=motionSeconds();
 const seed=[...String(key)].reduce((sum,ch)=>sum+ch.charCodeAt(0),0)*.019;
 const pulse=reduced?.48:motionWave(now*1.65+seed);
 const breathe=reduced?1:1+.035*(2*motionWave(now*1.45+seed)-1);
 const vertices=oughtDetailPoints(at,r,camera,breathe),edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 const faces = thoughtsTetraFaces.map(face => face.map(index => vertices[index]));
 faces.sort((left, right) =>
  right.reduce((sum, point) => sum + point.z, 0) - left.reduce((sum, point) => sum + point.z, 0)
 );
 for(const face of faces){
  ctx.save();polygon(face);ctx.fillStyle=c;ctx.globalAlpha*=.11+.035*pulse;ctx.fill();ctx.restore();
 }
 for(const [i,j] of edges){
  const a=vertices[i],b=vertices[j];
  ctx.save();ctx.globalAlpha*=.13+.12*pulse;ctx.shadowColor=c;ctx.shadowBlur=4+7*pulse;
  line(a,b,c,hi,Math.max(1.1,r*.028),.62);ctx.restore();
  line(a,b,c,hi,Math.max(.8,r*.016),.94);
 }
 for(const p of vertices){
  const rad=Math.max(1.8,r*.034),haloR=Math.max(5,r*(.12+.018*pulse));
  ctx.save();const g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,haloR*2.4);
  g.addColorStop(0,hi);g.addColorStop(.36,c);g.addColorStop(1,'rgba(0,0,0,0)');
  ctx.globalAlpha*=.13+.13*pulse;
  ctx.fillStyle=g;
  ctx.beginPath();ctx.arc(p.x,p.y,haloR*2.4,0,Math.PI*2);
  ctx.fill();ctx.restore();
  ctx.save();ctx.shadowColor=c;ctx.shadowBlur=5+7*pulse;ctx.fillStyle=hi;
  ctx.beginPath();ctx.arc(p.x,p.y,rad,0,Math.PI*2);ctx.fill();ctx.restore();
 }
 // A single luminous pulse travels around the tetrahedron's edges. Reduced-motion
 // mode keeps the geometric object and its soft glow static.
 if(!reduced){
  // A closed walk covers all six edges without jumping between nonadjacent edges.
  const walk=[0,1,2,0,3,1,3,2,0],u=motionCycle((now*.95+seed)/(walk.length-1));
  const sample=motionPathSampler(walk.map(i=>[vertices[i].x,vertices[i].y]));
  const point=q=>{const [x,y]=sample(motionCycle(q));return {x,y};};
  const p=point(u);
  ctx.save();ctx.shadowColor=hi;ctx.shadowBlur=12;
  for (let j = 0; j < 7; j++) {
   const a = point(u - .028 + j * .004);
   const b = point(u - .028 + (j + 1) * .004);
   line(a, b, hi, hi, Math.max(1.4, r * .032), .10 + .06 * j);
  }
  ctx.restore();
  const pr=Math.max(2.6,r*.05);ctx.save();
  const g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,pr*2.3);
  g.addColorStop(0,'#ffffff');g.addColorStop(.24,hi);g.addColorStop(1,'rgba(0,0,0,0)');
  ctx.globalAlpha*=.85;ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,pr*2.3,0,Math.PI*2);ctx.fill();ctx.restore();
 }
 return vertices;
}

// === Expanded Ought layout and transitions ===
function oughtExpandedLayout(camera){
 const at=origin(camera),b=labelBands(),r=Math.max(1,Math.min(W*.24,(b.clipBottom-b.clipTop)*.27))*camera.zoom;
 return {...at,r};
}
function oughtExpandedGroup(g,at,camera,detail,interactive=false,exclude=null){
 const {angle:phase,tilt}=oughtGroupPose(g,camera,detail);
 const keys=oughtGroupIds(g),colours=oughtGroupColours(g);
 const vertexAlpha=1-ease(clamp((detail-.15)/.60,0,1));
 const points=drawThoughtsTetra(at,at.r,phase,colours,[],1,tilt,vertexAlpha);
 if(detail>.15){
  ctx.save();ctx.globalAlpha*=ease(clamp((detail-.15)/.60,0,1));
  const fs=W<500?10:13;
  const short=g==='Four'?['Grammar','Quotient','Invariance','Closure']:['SDL','G3sdl','Horty–STIT','Watkins'];
  const labels=[];
  for(let i=0;i<4;i++){
   const p=points[i],key=keys[i];if(key===exclude)continue;
   const vertices=oughtTerminalModel(key,p,at.r*.24,camera);
   if(vertices)p.focusPaths=tetraFocusPaths(vertices.map(v=>({...v,color:colours[i]})));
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
 const {angle,tilt}=oughtGroupPose(g,camera,detail);
 const p=thoughtsTetraPoints(at,at.r,angle,tilt*Math.PI/180)[oughtGroupIds(g).indexOf(key)];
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
// === Thoughts product tile and space ===
// Shared by paint, clearance and reverse travel.
function thoughtsProductTileRadius(length,zoomFactor=1){
 const v=triangleVisualDefinitions['Thoughts.ProductSpace'];
 return clamp(
  Math.min(length*v.tileFraction,sceneScale()*v.sceneFraction*zoomFactor),
  v.minRadius*zoomFactor,v.maxRadius*zoomFactor
 );
}
function drawThoughtsProductTile(a,b,hot=false,zoomFactor=a.sceneCamera?.zoom??1){
  const length=Math.hypot(b.x-a.x,b.y-a.y);
  if(length<60)return null;
  const at={x:(a.x+b.x)/2,y:(a.y+b.y)/2};
  const v=triangleVisualDefinitions['Thoughts.ProductSpace'];
  const r=thoughtsProductTileRadius(length,zoomFactor),c=thoughtsVisual.anchors;
  const tilt=reduced?0:Math.sin(isGyroPhase*.8)*v.wobbleDegrees*Math.PI/180;
  ctx.save();const inheritedAlpha=ctx.globalAlpha;ctx.translate(at.x,at.y);ctx.rotate(tilt);
  ctx.shadowColor = c.Ought;
  ctx.shadowBlur = hot ? v.hotGlow : v.glow;
  ctx.strokeStyle = c.Ought;
  ctx.lineWidth = hot ? 2 : 1.4;
  ctx.strokeRect(-r, -r, 2 * r, 2 * r);
  ctx.shadowBlur = 0;
  ctx.fillStyle='#0a1525';ctx.globalAlpha*=.92;ctx.fillRect(-r,-r,2*r,2*r);
  ctx.globalAlpha=inheritedAlpha;
  const phase=relationMotion('Discrepancy',motionSeconds()).phase;
  const emphasis=reduced?0:motionEnvelope(phase,.25,.40,.70,.94);
  ctx.fillStyle=c.Ought;ctx.globalAlpha=inheritedAlpha*(.35+.19*emphasis);ctx.fillRect(-r,-r,r,r);
  ctx.fillStyle=c.Is;ctx.globalAlpha=inheritedAlpha*(.35+.19*emphasis);ctx.fillRect(0,0,r,r);
  if(!reduced){
   // Trace the mismatch-cell borders after comparison inputs arrive; truth values stay fixed.
   const progress=motionRamp(phase,.28,.62),fade=1-motionRamp(phase,.76,1);
   for(const [x,y,colour] of [[-r,-r,c.Ought],[0,0,c.Is]]){
    const corners=[[x,y],[x+r,y],[x+r,y+r],[x,y+r],[x,y]];
    ctx.strokeStyle=colour;ctx.globalAlpha=inheritedAlpha*fade;ctx.lineWidth=2.3;
    ctx.beginPath();ctx.moveTo(x,y);
    for (let n = 0; n < 4; n++) {
     const t = clamp(progress * 4 - n, 0, 1);
     if (!t) break;
     ctx.lineTo(
      corners[n][0] + (corners[n + 1][0] - corners[n][0]) * t,
      corners[n][1] + (corners[n + 1][1] - corners[n][1]) * t
     );
    }
    ctx.stroke();
   }
  }
  ctx.globalAlpha=inheritedAlpha;ctx.strokeStyle=c.Ought;ctx.lineWidth=1.1;ctx.strokeRect(-r,-r,2*r,2*r);
  ctx.beginPath();ctx.moveTo(-r,0);ctx.lineTo(r,0);ctx.moveTo(0,-r);ctx.lineTo(0,r);ctx.stroke();ctx.restore();
  return {...at,tw:r*1.12,hh:r*1.12,angle:0,visible:true};
}
function thoughtsProductRadius(){
  const b=labelBands();return Math.max(15,Math.min((W-108)/4,(b.clipBottom-b.clipTop-100)/4,110));
}
function drawThoughtsProductSpace(camera){
  const o=origin(camera),r=thoughtsProductRadius()*camera.zoom,size=2*r;
  const x=o.x-size,y=o.y-size,c=thoughtsVisual.anchors;
  ctx.save();
  text('Is × Ought',o.x,y-30,W<500?14:19,'#eef5ff',650);
  for(let n=0;n<2;n++)for(let d=0;d<2;d++){
    const xx=x+d*size,yy=y+(1-n)*size;
    const active=Boolean(d)===thoughtsProductState.is&&Boolean(n)===thoughtsProductState.ought;
    const colour=d===n?'#91ABC8':n?c.Ought:c.Is;
    ctx.save();ctx.globalAlpha=active?.25:.07;ctx.fillStyle=colour;ctx.fillRect(xx,yy,size,size);ctx.restore();
    ctx.strokeStyle=colour;ctx.lineWidth=active?2.5:1;ctx.strokeRect(xx,yy,size,size);
    const fs=Math.min(W<500?11:14,size/7.8);
    text(d===n?(d?'Both true':'Both false'):'Counterexample',xx+r,yy+r-(d===n?0:7),fs,'#eef5ff',600);
    if(d!==n)text(n?'Ought → Is':'Is → Ought',xx+r,yy+r+9,fs,colour);
    if(active){ctx.fillStyle=colour;ctx.beginPath();ctx.arc(xx+r,yy+size*.2,4,0,2*Math.PI);ctx.fill();}
  }
  text('False',x+r,y+2*size+13,11);text('True',x+3*r,y+2*size+13,11);
  text('True',x-21,y+r,11);text('False',x-21,y+3*r,11);
  text('Is',o.x,y+2*size+30,15,c.Is,650);
  ctx.save();ctx.translate(x-42,o.y);ctx.rotate(-Math.PI/2);text('Ought',0,0,15,c.Ought,650);ctx.restore();
  text('Under coordinate separation and joint realizability',o.x,y+2*size+46,Math.min(10,W/39),'#dce9f7');
  ctx.restore();
  hit=[];edgeHit=[];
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
 const dot=(p,c,r)=>{ctx.fillStyle=c;ctx.beginPath();ctx.arc(p.x,p.y,r,0,Math.PI*2);ctx.fill();};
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
 if(spec.axes){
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
 }else{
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
    // Only actual authored edges, not dimensional axes, rings or tetrahedron topology.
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
 if(detail>.2){
  ctx.save();ctx.globalAlpha*=ease(clamp((detail-.2)/.5,0,1));
  for(const a of layoutSceneLabels(k==='Feelings'?'PAD':'semantic',labels)){
   renderSceneLabel(a);a.p.label={x:a.x,y:a.y,tw:a.tw,hh:a.hh,fs:a.fs};
  }
  ctx.restore();
 }
 ctx.restore();if(interactive){hit=pts;edgeHit=localEdgeHits;}return pts;
}
// === Affect alternative model coordinates and rendering ===
const VALENCE_B_OCCUPANCY=.82;
// A and B are native geometry, not embedded Learning Companion cards.
// The second point is a single illustrative state, never a second control marker.
const affectModelBSpecs={
 Valence:{a:'Bipolar',b:'Separate positive and negative ratings',x:'Pleasantness',y:'Unpleasantness'},
 Arousal:{a:'Activation',b:'Energetic and tense arousal',x:'Energy',y:'Tension'},
 Dominance:{a:'Perceived control',b:'Actual vs perceived control',x:'Actual control',y:'Perceived control'}
};

function drawAffectModelB(k,alpha=1,at=origin(view()),scale=view().zoom,labelAlpha=1,formation=1,drawAxes=true){
 const spec=affectModelBSpecs[k];if(!spec)return;
 const base=origin(),layout=affectStageLayout(base,1);
 const {x,y,w,h}=layout.b,bounds={x,y,w,h},cx=x+w/2,cy=y+h/2;
 const val=k==='Valence',ar=k==='Arousal';
 const {x:xcol,y:ycol}=affectModelBAxisColours(k);
 ctx.save();ctx.globalAlpha*=alpha;
 ctx.translate(at.x,at.y);ctx.scale(scale,scale);ctx.translate(-base.x,-base.y);
 // Unfold the independent second rating from the Model A continuum. At zero
 // formation the comparison occupies one line; at one it has its full 2D
 // geometry. The same transform carries the axes, marker and their captions.
 const unfold=Math.max(1e-6,clamp(formation,0,1));
 ctx.translate(layout.axis.x,layout.axis.y);ctx.scale(1,unfold);ctx.translate(-layout.axis.x,-layout.axis.y);
 // Keep each label attached to its transformed anchor, but cap screen-space
 // type and outline size at the settled size. Fade parent labels with the dive.
 const modelLabel=(value,x,y,size=14,colour='#eaf3ff',weight=500)=>{
  if(labelAlpha<=.001)return;
  ctx.save();ctx.globalAlpha*=labelAlpha;ctx.translate(x,y);
  // Preserve label proportions through the vertical axis-unfold transform.
   // Cap the text at its settled size so zoom does not crowd the controls.
   const cap=1/Math.max(1,scale);ctx.scale(cap,cap/unfold);
  text(value,0,0,size,colour,weight);ctx.restore();
 };
 // Model A enters vertically from above the viewport while the existing
 // camera and axis choreography remain untouched. The offset is expressed
 // in screen space, then converted into the label's transformed coordinates.
 const modelAProgress=ease(clamp((formation-.12)/.88,0,1));
 const modelAFinalY=layout.axis.y-26;
 const modelAScreenY=at.y+scale*(layout.axis.y+unfold*(modelAFinalY-layout.axis.y)-base.y);
 const modelAStartScreenY=-24;
 const modelAOffset=(modelAStartScreenY-modelAScreenY)*(1-modelAProgress)/Math.max(1e-12,scale*unfold);
 modelLabel('Model A · '+spec.a,layout.axis.x,modelAFinalY+modelAOffset,12,'#dce9f7');
 modelLabel((k==='Dominance'?'Model C · ':'Model B · ')+spec.b,cx,y-12,W<500?10:12,'#dce9f7');
 const low=valenceBPoint(bounds,0,0);
 const right=valenceBPoint(bounds,1,0);
 const top=valenceBPoint(bounds,0,1);
 const corner=valenceBPoint(bounds,1,1);
 if(!val){line(top,corner,ycol,xcol,1,.25);line(right,corner,xcol,ycol,1,.25);}
 if(drawAxes){line(low,right,xcol,xcol,1.7,.85);line(low,top,ycol,ycol,1.7,.85);
 affectAxisBulb(right,xcol,2);affectAxisBulb(top,ycol,2);}
 modelLabel('Low',low.x,low.y+14,10);modelLabel('High',right.x,right.y+14,10);
 modelLabel(spec.x,cx,low.y+30,11,xcol);
 modelLabel('High',top.x-20,top.y,10);modelLabel('Low',low.x-20,low.y,10);
 ctx.save();ctx.translate(low.x-38,cy);ctx.rotate(-Math.PI/2);modelLabel(spec.y,0,0,11,ycol);ctx.restore();
 // The affect demo uses a slower shared phase, independent of 3D rotation.
 // Holding a rating freezes this marker while shared terminal symbols keep moving.
 const {x:px,y:py}=affectModelBState(k,padPhase);
 const point=valenceBPoint(bounds,px,py);
 if(k==='Dominance'){
  // Equality and perception gap use the same affine map as the point.
  line(low,corner,xcol,ycol,1,.32);
  const equal=valenceBPoint(bounds,px,px);
  line(equal,point,'#DB9046','#DB9046',1.8,.76);
  const projected=valenceBPoint(bounds,0,py);
  line(projected,point,xcol,xcol,1,.26);
 }
 // Valence: high-high is vivid and soft, low-low dim and sharp; the two
 // evaluations remain separately encoded by position. Arousal: energy
 // controls luminosity and tension controls sharpness. Neither is valence.
 const magnitude=(px+py)/2;
 const brightness=val?magnitude:ar?px:.68;
 const softness=val?magnitude:ar?1-py:.40;
 const markerColour=affectAxisColour(ycol,xcol,(px-py)*.16);
 affectVivid(point,markerColour,brightness,softness,4.6);
 ctx.restore();
}
function drawValenceB(alpha=1){drawAffectModelB('Valence',alpha);}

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
function drawAny(k, camera, opts = {}) {
    return semanticSpace(k) && !(k === 'Feelings' && feelingsMode === 'triangle')
        ? semanticScene(k, camera, opts)
        : drawScene(k, camera, opts);
}
// Pure camera choreography for a semantic dive. The existing easing and
// camera offsets are shared by the parent and child render paths.
function semanticDiveCamera(progress, base, outerBase, anchor) {
    const travel = ease(clamp(progress / .88, 0, 1));
    const outerScale = 1 + 1.35 * travel;
    const diveAt = {
        x: base.x - (anchor.x - outerBase.x) * outerScale,
        y: base.y - (anchor.y - outerBase.y) * outerScale
    };
    const outerAt = {
        x: outerBase.x + (diveAt.x - outerBase.x) * travel,
        y: outerBase.y + (diveAt.y - outerBase.y) * travel
    };
    const outerAlpha = 1 - ease(clamp((progress - .68) / .32, 0, 1));
    return {outerScale, outerAt, outerAlpha};
}

// Resolve the source geometry for a semantic dive before camera interpolation.
// The PAD, Is, and ordinary parent scenes have distinct authored anchors.
function semanticDiveSource(navigation) {
    if (navigation.outer === 'Feelings' && feelingsMode === 'pad') {
        const sourceFrame = semanticProject('Feelings', navigation.outerCamera, origin(navigation.outerCamera), 1);
        const axis = semanticSpec('Feelings').axes.find(item => item.n === navigation.inner);
        const direction = axis?.v || [1, 0, 0];
        return {
            anchor: sourceFrame([0, 0, 0]),
            startFrame: ([x, y, z]) => sourceFrame(direction.map(value => value * x)),
            startNative: sourceFrame
        };
    }
    if (navigation.outer === 'Is') {
        const outerFrame = semanticProject('Is', navigation.outerCamera, origin(navigation.outerCamera), 1);
        const anchor = isGyroAnchor(navigation.inner, outerFrame);
        return {anchor, startFrame: anchor ? semanticPreviewFrame(navigation.inner, anchor) : undefined};
    }
    const source = coords(navigation.outer, navigation.outerCamera)
        .find(point => point.n === navigation.inner);
    return {
        anchor: source ? semanticAnchor(source) : undefined,
        startFrame: source ? semanticPreviewFrame(navigation.inner, source) : undefined
    };
}

function semanticZoom(navigation, time) {
    // Terminal frame uses the same renderer as the following idle frame.
    if (motionTransitionProgress(navigation, time) >= 1) {
        completeNavigation();
        drawCurrent(true);
        return;
    }
    const a = navigation;
    const {raw, p} = motionContainmentProgress(a, time);
    const base = origin(a.innerCamera);
    const outerBase = origin(a.outerCamera);
    const {anchor, startFrame, startNative} = semanticDiveSource(a);
    if (!anchor) {
        completeNavigation();
        return;
    }
    const dest = semanticProject(a.inner, a.innerCamera, base, 1);
 // Move the camera toward the selected object while the same geometry expands from its anchor.
 const {outerScale,outerAt,outerAlpha}=semanticDiveCamera(p,base,outerBase,anchor);
 if(outerAlpha>.001){
  if(semanticSpace(a.outer)&&!(a.outer==='Feelings'&&feelingsMode==='triangle')){
   const outerFrame=semanticProject(a.outer,a.outerCamera,outerAt,outerScale);
   semanticDraw(a.outer, outerFrame, {
    detail: 1,
    alpha: outerAlpha,
    exclude: a.inner,
    excludeAxes: a.outer === 'Feelings' && semanticNames.includes(a.inner) ? semanticNames : null,
    zoomFactor: a.outerCamera.zoom
   });
   if (semanticNames.includes(a.outer)) {
    const scale = outerScale * a.outerCamera.zoom;
    drawAffectModelB(a.outer, outerAlpha, outerAt, scale, outerAlpha);
    drawAffectLenses(a.outer, {at: outerAt, scale, alpha: outerAlpha, labelAlpha: outerAlpha});
   }
  } else {
   drawScene(a.outer, a.outerCamera, {
    alpha: outerAlpha,
    scale: outerScale,
    at: {
     x: outerAt.x - (a.outerCamera.panX || 0) * outerScale,
     y: outerAt.y - (a.outerCamera.panY || 0) * outerScale
    },
    exclude: a.inner,
    labelAlpha: outerAlpha,
    departAlpha: 1 - ease(clamp(p / .22, 0, 1))
   });
  }
 }
 const morph=ease(clamp((p-.04)/.96,0,1));
 const frame=v=>{
  const q=startFrame(v),r=dest(v);
  // The selected geometry travels with the expanding parent camera until its own scale takes over.
  const moved={x:outerAt.x+(q.x-outerBase.x)*outerScale,y:outerAt.y+(q.y-outerBase.y)*outerScale};
  return {x:moved.x+(r.x-moved.x)*morph,y:moved.y+(r.y-moved.y)*morph,z:(q.z||0)*(1-morph)+(r.z||0)*morph,f:1};
 };
 const fromPad=a.outer==='Feelings'&&feelingsMode==='pad';
 if (startNative) {
  frame.affectNative = (name, projectAxis) => affectAttachSpatial(
   projectAxis,
   name,
   vertex => {
    const projected = startNative(vertex);
    return {
     x: outerAt.x + (projected.x - outerBase.x) * outerScale,
     y: outerAt.y + (projected.y - outerBase.y) * outerScale,
     z: projected.z || 0
    };
   },
   1 - morph
  );
 }
 // The parent renderer excludes the selected portal. Its replacement must
 // therefore already be visible at the first frame, including on Back.
 const innerAlpha=1;
 const detail=fromPad?1:ease(clamp((p-.12)/.88,0,1));
 const sourceZoom=a.outerCamera.zoom*outerScale;
 const zoomFactor=sourceZoom+(a.innerCamera.zoom-sourceZoom)*morph;
 if (semanticSpace(a.inner)) {
  semanticDraw(a.inner, frame, {
   detail,
   alpha: innerAlpha,
   zoomFactor,
   drawAxisLines: true,
   axisCaptionAlpha: fromPad ? motionRamp(p, .12, 1) : null,
   axisSourceLabelAlpha: fromPad ? 1 - motionRamp(p, 0, .65) : 0
  });
 }
 if(semanticNames.includes(a.inner)){
  // Assemble the auxiliary model and semantic lenses from the selected
  // parent's portal instead of revealing a stationary, completed scene.
  // One shared transform carries every label, glyph and Model B axis.
  // Use the same interpolated semantic frame as the primary geometry.
  // Independent interpolation of the auxiliary scene made Model B and the
  // related lenses appear to fade in at a different position and speed.
  const sourceCentre=frame([0,0,0]);
  const sourceUnit=frame([1,0,0]);
  const targetCentre=dest([0,0,0]);
  const targetUnit=dest([1,0,0]);
  const sourceRadius=Math.hypot(sourceUnit.x-sourceCentre.x,sourceUnit.y-sourceCentre.y);
  const targetRadius=Math.max(1e-6,Math.hypot(targetUnit.x-targetCentre.x,targetUnit.y-targetCentre.y));
  const at={x:base.x+sourceCentre.x-targetCentre.x,
            y:base.y+sourceCentre.y-targetCentre.y};
  const scale=a.innerCamera.zoom*Math.max(.02,sourceRadius/targetRadius);
  const alpha=ease(clamp(p/.32,0,1));
  const assembly=morph; // Keep auxiliary unfolding on the same clock as endpoint travel.
  drawAffectModelB(a.inner,alpha,at,scale,alpha,assembly,!fromPad);
  if(fromPad){
   // The two unselected PAD axes are the actual source geometry for the
   // auxiliary model axes. Interpolate their endpoints, not their opacity.
   const parentFrame=semanticProject('Feelings',a.outerCamera,outerAt,outerScale);
   const layout=affectStageLayout(base,1),bounds=layout.b;
   const low=valenceBPoint(bounds,0,0),right=valenceBPoint(bounds,1,0),top=valenceBPoint(bounds,0,1);
   const unfold=Math.max(1e-6,clamp(assembly,0,1));
   const targetPoint=point=>({
    x:at.x+scale*(point.x-base.x),
    y:at.y+scale*(layout.axis.y+unfold*(point.y-layout.axis.y)-base.y)
   });
   const axesByName=Object.fromEntries(semanticSpec('Feelings').axes.map(axis=>[axis.n,axis]));
   // Explicit source identities for each destination. Keep the established visual
   // mapping, but make it independent of the source array's incidental order.
   const axisRoutes={
    Valence:{x:'Arousal',y:'Dominance'},
    Arousal:{x:'Valence',y:'Dominance'},
    Dominance:{x:'Valence',y:'Arousal'}
   };
   const destinations={x:[low,right],y:[low,top]};
   const colours=affectModelBAxisColours(a.inner);
   const blend=(source,target)=>({x:source.x+(target.x-source.x)*morph,y:source.y+(target.y-source.y)*morph});
   const sourceCentre=parentFrame([0,0,0]);
   ctx.save();
   ctx.globalAlpha *= 1 - morph;
   const radius = Math.max(...Object.values(axesByName).map(axis => {
    const point = parentFrame(axis.v);
    return Math.hypot(point.x - sourceCentre.x, point.y - sourceCentre.y);
   }));
   affectCentre(sourceCentre, radius, padPhase, zoomFactor);
   ctx.restore();
   Object.entries(axisRoutes[a.inner]).forEach(([destination,sourceName])=>{
    const axis=axesByName[sourceName];
    const sourceLo=parentFrame(axis.v.map(v=>-v)),sourceHi=parentFrame(axis.v);
    const [targetLo,targetHi]=destinations[destination].map(targetPoint);
    const c=colours[destination];
    const lo=blend(sourceLo,targetLo),hi=blend(sourceHi,targetHi);
    const midpoint=blend(sourceCentre,targetLo);
    const project=u=>{
     const a=u<0?lo:midpoint,b=u<0?midpoint:hi,t=u<0?u+1:u;
     return {x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t};
    };
    affectAttachSpatial(project,sourceName,parentFrame,1-morph);
    ctx.save();
    ctx.globalAlpha*=1-morph;
    affectAxisPulse(project,sourceName,affectAxisLineState(sourceName),1,zoomFactor);
    ctx.restore();
    ctx.save();ctx.globalAlpha*=morph;line(lo,hi,c,c,1.7,.85);affectAxisBulb(hi,c,2);ctx.restore();
   });
  }
  drawAffectLenses(a.inner,{at,scale,alpha,labelAlpha:alpha});
 }
 if(raw>=1)completeNavigation();
}
