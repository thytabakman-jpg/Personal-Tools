/* MOTION PREPARATION / OWNERSHIP (2027-01-02)
 * Owns the Is gyroscope's orbit/disc geometry, label placement and hit shapes.
 * isGyroRings computes a pose from isGyroPhase/isGyroPrecession, advanced
 * elsewhere by animation.js and stored in state.js. isGyroProject uses the
 * common motionRotateVector; semantic-geometry.js owns scene selection.
 * Keep Possibility orbit, Actuality disc and Necessity centre distinct.
 * Future motion consolidation must preserve local orbit/disc phases,
 * label/hit alignment, reduced motion and isolated Gallery seek behaviour.
 */
/* Authored is artwork and its rendering helpers. */
// === Is gyroscope geometry and rendering ===
// Motion route: animation.js advances isGyroPhase and isGyroPrecession in
// state.js; these functions turn those phases into the Is orbit and disc.
// semantic-geometry.js selects the scene; the isolated view supplies seek time.
// === Orbital pose and projection ===
function isGyroRings(radius){
 // The Is orbit and disc follow the canonical parent triangle rotation clock.
 // Precession remains a separate bounded orientation wobble.
 const s=parentSpinAngle,p=isGyroPrecession;
 // Possibility is the single outer orbit. Actuality is a filled inner disc
 // in the same plane, with its own local spin. Necessity belongs at the centre.
 const visual=triangleVisualDefinitions['Thoughts.Is'];
 const tilt=visual.tilt+.10*Math.sin(p*.82),yaw=.16*Math.sin(s*.95),roll=.13*Math.sin(p*.73+.2);
 return [
  {n:'Possibility',kind:'orbit',radius:radius*visual.orbitRadius,color:thoughtsVisual.is.Possibility,tilt,yaw,roll,
   labelU:-Math.PI/2-.34+.18*Math.sin(s*.34+.2),beadU:s+.55},
  {n:'Actuality',kind:'disc',radius:radius*visual.discRadius,color:thoughtsVisual.is.Actuality,tilt,yaw,roll,
   labelU:-Math.PI/2+.40+.15*Math.sin(s*.37+1.3),spin:s+.14*Math.sin(p*.31)}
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
// === Orbit and disc painting ===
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
// === Focus geometry, hit regions and scene entry ===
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

