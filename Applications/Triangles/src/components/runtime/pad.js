/* MOTION PREPARATION / OWNERSHIP (2027-01-02)
 * Owns Feelings/PAD frame, affect axes, artwork and hit-aligned labels.
 * padFrame projects the state-owned pose; drawPAD paints it. Motion time and
 * speed are owned by animation.js/state.js, not by this file.
 * rotatePadVector delegates to motionRotateVector deliberately: preserve
 * that shared rotation authority rather than introducing PAD-only maths.
 * Verify axis intersections, handedness, labels, reduced motion, Gallery
 * seek and OBS presentation before changing geometry or playback.
 */
/* === Feelings PAD geometry and artwork renderer === */
/* AI navigation: PAD frame geometry, rating-to-axis mapping, model comparisons, and artwork rendering form a shared visual contract. Preserve the distinction between authored ratings and illustrative animation phases when editing calculations. */
/* ===== runtime/pad.js ===== */
// Centred affect-dimensional renderer with attached labels and independent phase.
// Retain the established PAD call surface; the common rigid rotation owns the maths.
// Motion route: animation.js advances the Feelings angles and padPhase;
// state.js owns their values and rotation maths. padFrame applies the pose;
// drawPAD paints the scene. Gallery seek uses component-isolated-view.js.
// === Frame rotation and projection ===
function rotatePadVector(v,axis,angle){return motionRotateVector(v,axis,angle);}
// Reserve settled label clearance without changing miniature portal sizes.
function padReferenceRadius() {
    const band = labelBands();
    const height = Math.max(1, band.clipBottom - band.clipTop);
    const clearance = Math.min(W < 500 ? 38 : 44, height * .25);
    return Math.max(1, Math.min(W * .27, height / 2 - clearance));
}
function padFrame(camera,at=origin(),scale=1){
 const s=padReferenceRadius()*camera.zoom*scale;
 const baseTilt=20*Math.PI/180,baseYaw=30*Math.PI/180;
 const orient=v=>rotatePadVector(rotatePadVector(v,[0,0,1],baseYaw),[1,0,0],baseTilt);
 const arousalAxis=orient([0,1,0]);
 return v=>{
  // Apply one rigid rotation to the full frame, followed by the bounded
  // pitch and roll of the review gallery's three-axis motion.
  const phase=feelingsGyroSpinAngle;
  let q=rotatePadVector(orient(v),arousalAxis,phase);
  q=rotatePadVector(q,[1,0,0],.22*Math.sin(phase));
  q=rotatePadVector(q,[0,0,1],.10*Math.sin(phase+.7));
  // Independent slow precession, centred at the fixed shared origin. Bounded
  // pitch/roll preserve the upright presentation without pinning Arousal.
  const precession=reduced?0:feelingsGyroPrecessionAngle;
  q=rotatePadVector(q,[0,0,1],.29*Math.sin(precession));
  q=rotatePadVector(q,[1,0,0],.16*Math.cos(precession));
  q=rotatePadVector(q,[0,1,0],camera.yaw);
  q=rotatePadVector(q,[1,0,0],camera.pitch);
  const [x,y,z]=q;
  return {x:at.x+(camera.panX||0)*scale+s*x,y:at.y+(camera.panY||0)*scale-s*y,z,f:1};
 };
}
// The native PAD and dimensional views share the same axis-value and pulse maps.
// === Axis values and demonstration phases ===
const affectAxisPhases={Valence:[2.5,.6],Arousal:[2.9,2.6],Dominance:[2.1,4.8]};
// Map rating 0..100 to axis coordinate -1..1; the pulse below is independent of the rating.
function affectAxisValue(name){return (axisValues[name]-50)/50;}
function affectAxisMotion(name,phase=padPhase){
 // One illustrative state drives the parent PAD and expanded comparison. The
 // Valence difference and Arousal mean are teaching projections, not scoring rules.
 if(name==='Valence'||name==='Arousal'||name==='Dominance'){
  const {x,y}=affectModelBState(name,phase);
  return name==='Valence'?x-y:name==='Dominance'?2*y-1:x+y-1;
 }
 const [rate,offset]=affectAxisPhases[name]||[.9,0];
 return .90*Math.sin(phase*rate+offset);
}
function affectAxisCircle(p,c,r,opacity=1){
 ctx.save();ctx.globalAlpha*=opacity;ctx.fillStyle=c;ctx.beginPath();ctx.arc(p.x,p.y,r,0,Math.PI*2);ctx.fill();ctx.restore();
}
function affectAxisBulb(p,c,r=3,zoomFactor=1){
 r*=zoomFactor;
 affectAxisCircle(p,c,r+3*zoomFactor,.14);affectAxisCircle(p,c,r);
 affectAxisCircle({x:p.x-r*.28,y:p.y-r*.28},'#eaf3ff',r*.24,.8);
}
function affectAxisBead(p,c,phase,r=4.2){
 affectAxisCircle(p,c,r*(2.1+.4*Math.sin(phase*2)),.13);
 affectAxisCircle(p,c,r*1.5,.3);affectAxisCircle(p,c,r,.82);
 affectAxisCircle({x:p.x-r*.26,y:p.y-r*.26},'#eaf3ff',r*.32,.95);
}
// The reference glow is centred exactly on the projected coordinate origin.
function affectCentre(centre,radius,phase=padPhase,zoomFactor=1,paint=ctx){
 const r=Math.max(2,radius/110);
 paint.save();
 const halo=paint.createRadialGradient(centre.x,centre.y,r*.2,centre.x,centre.y,r*2.8);
 halo.addColorStop(0,'rgba(156,238,211,.42)');halo.addColorStop(1,'rgba(156,238,211,0)');
 paint.fillStyle=halo;paint.beginPath();paint.arc(centre.x,centre.y,r*2.8,0,Math.PI*2);paint.fill();
 const pearl=paint.createRadialGradient(centre.x-r*.3,centre.y-r*.3,r*.1,centre.x,centre.y,r);
 pearl.addColorStop(0,'#E7FFF5');pearl.addColorStop(.6,'#9CEED3');pearl.addColorStop(1,'#77DCC7');
 paint.fillStyle=pearl;paint.beginPath();paint.arc(centre.x,centre.y,r,0,Math.PI*2);paint.fill();paint.restore();
}
// Map the model's native ratings into line behaviour without collapsing paired inputs.
// Model A uses its single continuum; Model B/C preserve their separately reported inputs.
function affectAxisLineState(name,phase=padPhase){
 const bounded=value=>clamp(Number.isFinite(value)?value:.5,0,1);
 if(spin&&!affectDemoPaused&&typeof affectModelBState==='function'){
  try{const pair=affectModelBState(name,phase);if(pair&&Number.isFinite(pair.x)&&Number.isFinite(pair.y))return {x:bounded(pair.x),y:bounded(pair.y)};}
  catch{/* Fall through to the explicitly selected manual model. */}
 }
 const scalar=bounded(typeof axisValues!=='undefined'&&Number.isFinite(axisValues[name])?axisValues[name]/100:.5);
 if(name==='Valence'){
  const model=typeof dimensionState!=='undefined'?dimensionState:null;
  if(model?.model==='B')return {x:bounded(model.pleasant/100),y:bounded(model.unpleasant/100)};
  const balance=scalar*2-1;return {x:Math.max(0,balance),y:Math.max(0,-balance)};
 }
 if(name==='Arousal'){
  const model=typeof researchState!=='undefined'?researchState.Arousal:null;
  if(model?.model==='B')return {x:bounded(model.energy/100),y:bounded(model.tension/100)};
  // Model A reports one activation continuum; neutral tension is a visual baseline, not a rating.
  return {x:scalar,y:.5};
 }
 if(name==='Dominance'){
  const model=typeof researchState!=='undefined'?researchState.Dominance:null;
  if(model?.model==='C')return {x:bounded(model.actual/100),y:bounded(model.perceived/100)};
  return {x:null,y:scalar};
 }
 return {x:scalar,y:scalar};
}
// Actual and perceived control are the requested main-stage comparison.
// The richer coping-appraisal alternative remains in the Learning Companion.
function affectModelBState(k,phase){
 if(!spin||affectDemoPaused){
  if(k==='Valence')return {x:dimensionState.pleasant/100,y:dimensionState.unpleasant/100};
  const r=researchState[k];
  if(k==='Arousal')return {x:r.energy/100,y:r.tension/100};
  if(k==='Dominance')return {x:r.actual/100,y:r.perceived/100};
 }
 const offset=k==='Valence'?0:k==='Arousal'?1.3:2.6;
 return {x:.5+.46*Math.sin(phase*.90+.4+offset),y:.5+.46*Math.sin(phase*1.22+1.7+offset)};
}

// Independent Feelings Compass v8 artwork contract. Do not add scene controls,
// clocks or a second camera here. The host supplies the current axis frame.
// Source: 3d_feelings_compass_v8.html, SHA-256 6042fc6bf7d20af349d08ceee5197050bb830be0f4d51e019496a798c1578e6d.
// === Axis artwork coordinates and drawing inputs ===
const affectDesignColours=Object.freeze({
 Valence:['#71C2D6','#60B1A1'],Arousal:['#377C74','#55C7BA','#99EEE2'],
 Dominance:['#4B7B5D','#78C594','#AFECC3']
});
const affectCompassAxes=Object.freeze({Valence:0,Arousal:1,Dominance:2});
// A shared semantic axis parameter is always -1..1. All off-axis geometry
// is expressed in the same world units as the supplied v8 reference.
function affectCompassFrame(projectAxis,name){
 const index=affectCompassAxes[name],lo=projectAxis(-1),centre=projectAxis(0),hi=projectAxis(1);
 const len=Math.hypot(hi.x-centre.x,hi.y-centre.y)+Math.hypot(lo.x-centre.x,lo.y-centre.y);
 const radius=Math.max(.001,len/2),a=(hi.x-lo.x)/(len||1),b=(hi.y-lo.y)/(len||1);
 const radial=[0,1,2].filter(i=>i!==index),angle=.68,ca=Math.cos(angle),sa=Math.sin(angle);
 function flat(v){
  const p=projectAxis(v[index]),side=v[radial[0]]*ca+v[radial[1]]*sa,depth=-v[radial[0]]*sa+v[radial[1]]*ca;
  return {x:p.x-b*radius*side,y:p.y+a*radius*side,z:(p.z||0)+depth};
 }
 function projected(v){return projectAxis.spatial?projectAxis.spatial(v,flat):flat(v);}
 const basis=[0,1,2].map(i=>{const v=[0,0,0];v[i]=1;return projected(v);});
 const inferred=Math.sqrt(basis.reduce((sum,p)=>sum+(p.x-centre.x)**2+(p.y-centre.y)**2,0)/2);
 const unit=Math.max(.001,inferred||radius)/4.4;
 // ECG's positive R peak belongs above the oriented low-to-high baseline.
 // Canvas screen Y increases downward, so project the X/Z transverse basis
 // onto the upper normal (dy,-dx), not onto screen-right. This also keeps the
 // waveform's polarity correct as the axis rotates and expands into Model A.
 const tx=hi.x-centre.x,ty=hi.y-centre.y,span=Math.hypot(tx,ty);
 const nx=span>.00001?ty/span:b,ny=span>.00001?-tx/span:-a;
 const dx=(basis[0].x-centre.x)*nx+(basis[0].y-centre.y)*ny;
 const dz=(basis[2].x-centre.x)*nx+(basis[2].y-centre.y)*ny;
 const n=Math.hypot(dx,dz);
 const rightVec=n>.00001?[dx/n,0,dz/n]:[1,0,0];
 return {lo,centre,hi,length:Math.max(len,inferred*2),unit,rightVec,project:(x,y,z)=>{
  const p=projected([x/4.4,y/4.4,z/4.4]);
  return {sx:p.x,sy:p.y,depth:-(p.z||0),scale:unit};
 }};
}
// Retain exact host-projected endpoints while importing the off-axis displacement
// from the actual 3D frame; blend to the host's planar representation at handoff.
function affectAttachSpatial(projectAxis,name,native,amount=1){
 const i=affectCompassAxes[name];
 projectAxis.spatial=(v,flat)=>{
  const along=[0,0,0];along[i]=v[i];
  const a=native(along),b=native(v),p=projectAxis(v[i]),f=flat(v);
  const original={x:p.x+b.x-a.x,y:p.y+b.y-a.y,z:(p.z??a.z??0)+(b.z||0)-(a.z||0)};
  return {x:f.x+(original.x-f.x)*amount,y:f.y+(original.y-f.y)*amount,z:f.z+(original.z-f.z)*amount};
 };
 return projectAxis;
}
// BEGIN REPLACEABLE COMPASS ARTWORK: sprite factory + geometry, no host controls.
let affectBasilSprites=null;
function createAffectBasilSprites() {
  function makeLeaf(shadeTone) {
    const c = document.createElement('canvas');
    c.width = 160;
    c.height = 96;
    const g = c.getContext('2d');
    g.save();
    g.translate(16, 48);

    g.shadowColor = 'rgba(0, 0, 0, 0.45)';
    g.shadowBlur = 5;
    g.shadowOffsetX = -1.5;
    g.shadowOffsetY = 2;

    // Short petiole
    g.beginPath();
    g.moveTo(-8, 0);
    g.lineTo(8, 0);
    g.strokeStyle = '#60B1A1';
    g.lineWidth = 2.6;
    g.lineCap = 'round';
    g.stroke();

    // Slightly slimmer sweet basil silhouette for tighter axis profile
    const L = 124, Wl = 37;
    g.beginPath();
    g.moveTo(4, 0);
    g.bezierCurveTo(L * 0.16, -Wl * 0.85, L * 0.62, -Wl * 1.12, L, 0);
    g.bezierCurveTo(L * 0.62, Wl * 1.12, L * 0.16, Wl * 0.85, 4, 0);
    g.closePath();

    const grad = g.createRadialGradient(L * 0.45, -Wl * 0.22, 4, L * 0.5, 0, L * 0.72);
    const tone = shadeTone === 'dark' ? '#4f998b' : shadeTone === 'mid' ? '#60B1A1' : '#6fc0af';
    grad.addColorStop(0, tone);
    grad.addColorStop(1, tone);
    g.fillStyle = grad;
    g.fill();

    g.shadowColor = 'transparent';
    g.lineWidth = 1.6;
    g.strokeStyle = '#60B1A1';
    g.stroke();

    // Subtle specular highlight
    g.beginPath();
    g.ellipse(L * 0.48, -Wl * 0.30, L * 0.24, Wl * 0.15, -0.06, 0, Math.PI * 2);
    g.fillStyle = 'rgba(182, 235, 218, 0.12)';
    g.fill();

    // Midrib + delicate veins
    g.beginPath();
    g.moveTo(6, 0);
    g.quadraticCurveTo(L * 0.52, -Wl * 0.06, L * 0.91, 0);
    g.strokeStyle = 'rgba(182, 235, 218, 0.95)';
    g.lineWidth = 1.9;
    g.stroke();

    g.lineWidth = 1.1;
    g.strokeStyle = 'rgba(182, 235, 218, 0.75)';
    [0.24, 0.42, 0.60, 0.76].forEach((f) => {
      const vx = 6 + L * f;
      const spanX = L * 0.15 * (1 - f * 0.35);
      const spanY = Wl * 0.66 * Math.sin(f * Math.PI);
      g.beginPath();
      g.moveTo(vx, 0);
      g.quadraticCurveTo(vx + spanX * 0.45, -spanY * 0.62, vx + spanX, -spanY * 0.84);
      g.stroke();
      g.beginPath();
      g.moveTo(vx, 0);
      g.quadraticCurveTo(vx + spanX * 0.45, spanY * 0.62, vx + spanX, spanY * 0.84);
      g.stroke();
    });

    g.restore();
    return c;
  }
  return {
    dark: makeLeaf('dark'),
    mid: makeLeaf('mid'),
    bright: makeLeaf('bright')
  };
}

function affectCompassV8(projectAxis,name,state,detail,zoomFactor,halo,ctx,simTime){
 const frame=affectCompassFrame(projectAxis,name);
 if(frame.length<.25)return [];
 const project=frame.project,rightVec=frame.rightVec,opacity=ctx.globalAlpha;
 const ratingX=clamp(Number.isFinite(state?.x)?state.x:.5,0,1),ratingY=clamp(Number.isFinite(state?.y)?state.y:.5,0,1);
 const energy=.90+.10*ratingX,timing=.90+.20*ratingY;
 // The complete v8 geometry is used in the expanded stage. Projected previews
 // retain the same equations with bounded sampling, not another drawing.
 const quality=clamp(frame.unit*8.8/250,.15,1);
 const samples=(n,min)=>Math.max(min,Math.round(n*quality));
 const drawList=[];
const HALF_LEN = 4.4;

function branchOffset(x) {
  const t = (x + HALF_LEN) / (HALF_LEN * 2);
  // Subtle organic curve that stays tight near the axis line
  return [
    Math.sin(t * Math.PI * 2.4) * 0.035 * Math.sin(t * Math.PI)-Math.sin(1.2*Math.PI)*.035*(1-Math.abs(x)/HALF_LEN),
    Math.cos(t * Math.PI * 2.0) * 0.030 * Math.sin(t * Math.PI)+.030*(1-Math.abs(x)/HALF_LEN)
  ];
}

function pqrst(u) {
  const p = ((u % 1) + 1) % 1;
  return (
    0.14 * Math.exp(-Math.pow((p - 0.18) / 0.045, 2)) -
    0.12 * Math.exp(-Math.pow((p - 0.33) / 0.016, 2)) +
    1.00 * Math.exp(-Math.pow((p - 0.37) / 0.018, 2)) -
    0.28 * Math.exp(-Math.pow((p - 0.41) / 0.018, 2)) +
    0.24 * Math.exp(-Math.pow((p - 0.62) / 0.065, 2))
  );
}

const R = 0.36; // shared half-width: the widest any axis gets
function evalArousal(y, t) {
  const ay = Math.abs(y);
  if (ay < 0.24) return [0, 0];
  const grow = Math.pow(Math.min(1, ay / HALF_LEN), 1.2);
  const fade = Math.min(1, (HALF_LEN - ay) / 0.25);
  const w = (y < 0 ? 0.5 * pqrst(ay * 0.7 * timing - t * 0.52) : pqrst(ay * 1.32 * timing - t * 1.62)) * R * grow * fade * energy;
  // swing across the screen so the beat reads from every angle
  return [w * rightVec[0], w * rightVec[2]];
}

  // --------------------------------------------------------------------------
  // 1. VALENCE AXIS (X-Axis: Living Outward Thorns on -X <-> Slim Basil on +X)
  // --------------------------------------------------------------------------
  if (name === 'Valence') {
    const segs = samples(80,16);
    for (let i = 0; i < segs; i++) {
      const t0 = i / segs;
      const t1 = (i + 1) / segs;
      const tm = (t0 + t1) * 0.5;
      const x0 = -HALF_LEN + t0 * HALF_LEN * 2;
      const x1 = -HALF_LEN + t1 * HALF_LEN * 2;
      const [y0, z0] = branchOffset(x0);
      const [y1, z1] = branchOffset(x1);
      const p0 = project(x0, y0, z0);
      const p1 = project(x1, y1, z1);
      if (!p0 || !p1) continue;

      // Slimmer spine than v2
      const worldRadius = tm < 0.5 ? 0.085 - tm * 0.13 : 0.020 - (tm - 0.5) * 0.008;
      const strokeCol = tm < 0.5 ? '#71C2D6' : '#60B1A1';
      drawList.push({
        depth: (p0.depth + p1.depth) * 0.5,
        draw: () => {
          ctx.beginPath();
          ctx.moveTo(p0.sx, p0.sy);
          ctx.lineTo(p1.sx, p1.sy);
          ctx.strokeStyle = strokeCol;
          ctx.lineWidth = Math.max(0.7, worldRadius * 0.3 * (p0.scale + p1.scale));
          ctx.lineCap = 'round';
          ctx.stroke();
        }
      });
    }

    // Rigid woody spikes: bigger and denser toward the -X end
    const thornCount = 30;
    for (let i = 0; i < thornCount; i++) {
      const out = Math.pow((i + 0.5) / thornCount, 0.8); // 0 centre, 1 far end
      const x = -0.3 - out * (HALF_LEN - 0.4);
      const [oy, oz] = branchOffset(x);
      const wrap = i * 2.39996;
      // quick jab, slow pull back
      const c = (((simTime * 0.7 - out * 1.6) % 1) + 1) % 1;
      const jab = c < 0.08 ? c / 0.08 : Math.pow(1 - (c - 0.08) / 0.92, 3);
      const len = (0.06 + out * 0.32) * (i % 3 === 1 ? 0.6 : 1) * (1 + jab * 0.16 * out) * (.90+.10*ratingY);
      const lean = 0.42;
      const rad = Math.cos(lean) * len;
      const pB = project(x, oy, oz);
      const pT = project(x - Math.sin(lean) * len, oy + Math.cos(wrap) * rad, oz + Math.sin(wrap) * rad);
      if (!pB || !pT) continue;
      const half = Math.max(0.6, (0.008 + out * 0.016) * pB.scale);
      drawList.push({
        depth: (pB.depth + pT.depth) * 0.5,
        draw: () => {
          const dx = pT.sx - pB.sx, dy = pT.sy - pB.sy;
          const l = Math.hypot(dx, dy) || 1;
          const nx = -dy / l * half, ny = dx / l * half;
          ctx.beginPath();
          ctx.moveTo(pB.sx + nx, pB.sy + ny);
          ctx.lineTo(pT.sx, pT.sy);
          ctx.lineTo(pB.sx - nx, pB.sy - ny);
          ctx.closePath();
          ctx.fillStyle = 'rgba(113, 194, 214, 0.34)';
          ctx.fill();
          ctx.strokeStyle = '#71C2D6';
          ctx.lineWidth = 0.9;
          ctx.stroke();
        }
      });
    }

    // Tight Helical Wrapping Green Vine on +X
    const vSegs = samples(88,18);
    for (let i = 0; i < vSegs; i++) {
      const f0 = i / vSegs;
      const f1 = (i + 1) / vSegs;
      const x0 = 0.24 + f0 * (HALF_LEN - 0.26);
      const x1 = 0.24 + f1 * (HALF_LEN - 0.26);
      const [oy0, oz0] = branchOffset(x0);
      const [oy1, oz1] = branchOffset(x1);
      const th0 = f0 * Math.PI * 10;
      const th1 = f1 * Math.PI * 10;
      const r0 = 0.024 + f0 * 0.016;
      const r1 = 0.024 + f1 * 0.016;

      const p0 = project(x0, oy0 + Math.cos(th0) * r0, oz0 + Math.sin(th0) * r0);
      const p1 = project(x1, oy1 + Math.cos(th1) * r1, oz1 + Math.sin(th1) * r1);
      if (!p0 || !p1) continue;

      drawList.push({
        depth: (p0.depth + p1.depth) * 0.5,
        draw: () => {
          ctx.beginPath();
          ctx.moveTo(p0.sx, p0.sy);
          ctx.lineTo(p1.sx, p1.sy);
          ctx.strokeStyle = '#60B1A1';
          ctx.lineWidth = Math.max(0.5, 0.004 * (p0.scale + p1.scale));
          ctx.lineCap = 'round';
          ctx.stroke();
        }
      });
    }

    // Leaves drift outward, growing as they go, then fold into the flower and fade
    const leafCount = 30;
    for (let i = 0; i < leafCount; i++) {
      const u = (i / leafCount + simTime * 0.032) % 1;
      const x = 0.24 + Math.pow(u, 0.82) * (HALF_LEN - 0.3);
      const [oy, oz] = branchOffset(x);
      const merge = Math.max(0, (u - 0.84) / 0.16);
      const s = (0.05 + 0.4 * Math.pow(u, 1.2)) * (1 - merge * 0.65) * (.90+.10*ratingX);
      const open = (0.15 + 0.75 * Math.min(1, u / 0.45)) * (1 - merge * 0.8);
      const az = i * 2.39996;
      const pBase = project(x, oy, oz);
      const pTip = project(x + Math.cos(open) * s,
        oy + Math.cos(az) * Math.sin(open) * s,
        oz + Math.sin(az) * Math.sin(open) * s);
      if (!pBase || !pTip) continue;
      const tone = pTip.depth < pBase.depth - 0.04 ? 'bright'
        : pTip.depth > pBase.depth + 0.04 ? 'dark' : 'mid';
      drawList.push({
        depth: (pBase.depth + pTip.depth) * 0.5,
        draw: () => {
          const dx = pTip.sx - pBase.sx, dy = pTip.sy - pBase.sy;
          const w = Math.max(1.5, Math.hypot(dx, dy) * 1.15);
          ctx.save();
          ctx.translate(pBase.sx, pBase.sy);
          ctx.rotate(Math.atan2(dy, dx));
          ctx.globalAlpha = opacity * Math.min(1, u / 0.06) * (1 - merge * merge);
          ctx.drawImage((affectBasilSprites??=createAffectBasilSprites())[tone], -w * 0.1, -s * 0.27 * pBase.scale, w, s * 0.54 * pBase.scale);
          ctx.restore();
        }
      });
    }

    // Flower at the +X tip, two rings of petals cupping the arriving leaves
    const breathe = 1 + 0.07 * Math.sin(simTime * 0.8);
    const fx = HALF_LEN - 0.06;
    const [fy, fz] = branchOffset(fx);
    [[6, 0.4, 1.05, '#AFECC3', 0], [5, 0.22, 0.6, '#E7FFF5', 0.5]].forEach(([n, len, open, col, turn]) => {
      for (let k = 0; k < n; k++) {
        const a = (k + turn) / n * Math.PI * 2;
        const at = (f, side) => {
          const l = len * breathe * f, rad = Math.sin(open) * l;
          return project(fx + Math.cos(open) * l,
            fy + Math.cos(a) * rad - Math.sin(a) * side,
            fz + Math.sin(a) * rad + Math.cos(a) * side);
        };
        const b = at(0, 0), l = at(0.65, len * 0.3), t = at(1, 0), q = at(0.65, -len * 0.3);
        if (!b || !l || !t || !q) continue;
        drawList.push({
          depth: t.depth,
          draw: () => {
            ctx.beginPath();
            ctx.moveTo(b.sx, b.sy);
            ctx.quadraticCurveTo(l.sx, l.sy, t.sx, t.sy);
            ctx.quadraticCurveTo(q.sx, q.sy, b.sx, b.sy);
            ctx.globalAlpha = opacity * 0.72;
            ctx.fillStyle = col;
            ctx.fill();
            ctx.globalAlpha = opacity;
          }
        });
      }
    });
  }

  // --------------------------------------------------------------------------
  // 2. AROUSAL AXIS (Y-Axis: Calm Pulse on -Y <-> Sharp Heartbeat on +Y)
  // --------------------------------------------------------------------------
  if (name === 'Arousal') {
    const ekgSegs = samples(720,100);
    for (let i = 0; i < ekgSegs; i++) {
      const t0 = i / ekgSegs;
      const t1 = (i + 1) / ekgSegs;
      const y0 = -HALF_LEN + t0 * HALF_LEN * 2;
      const y1 = -HALF_LEN + t1 * HALF_LEN * 2;
      const [dx0, dz0] = evalArousal(y0, simTime * 0.18);
      const [dx1, dz1] = evalArousal(y1, simTime * 0.18);
      const p0 = project(dx0, y0, dz0);
      const p1 = project(dx1, y1, dz1);
      if (!p0 || !p1) continue;

      const isHigh = (y0 + y1) > 0;
      const col = y0 < -1.5 ? '#377C74' : y0 < 1.5 ? '#55C7BA' : '#99EEE2';
      drawList.push({
        depth: (p0.depth + p1.depth) * 0.5,
        draw: () => {
          const w = Math.max(0.7, (isHigh ? 0.006 : 0.005) * (p0.scale + p1.scale));
          ctx.beginPath();
          ctx.moveTo(p0.sx, p0.sy);
          ctx.lineTo(p1.sx, p1.sy);
          ctx.strokeStyle = col;
          ctx.lineWidth = w * 2.4;
          ctx.globalAlpha = opacity * 0.14;
          ctx.lineCap = 'round';
          if(halo)ctx.stroke();

          ctx.lineWidth = w;
          ctx.globalAlpha = opacity * 0.94;
          ctx.stroke();
        }
      });
    }

    const calmDist = 0.28 + ((simTime * 0.16) % 1.0) * (HALF_LEN - 0.42);
    const [cdx, cdz] = evalArousal(-calmDist, simTime * 0.18);
    const pCalm = project(cdx, -calmDist, cdz);
    if (pCalm && halo) {
      drawList.push({
        depth: pCalm.depth,
        draw: () => {
          const r = Math.max(1.2, 0.018 * pCalm.scale);
          const g = ctx.createRadialGradient(pCalm.sx, pCalm.sy, 0, pCalm.sx, pCalm.sy, r * 3);
          g.addColorStop(0, 'rgba(85, 199, 186, 0.95)');
          g.addColorStop(1, 'rgba(85, 199, 186, 0)');
          ctx.fillStyle = g;
          ctx.beginPath();
          ctx.arc(pCalm.sx, pCalm.sy, r * 3, 0, Math.PI * 2);
          ctx.fill();
        }
      });
    }

    const highDist = 0.28 + ((simTime * 0.3) % 1.0) * (HALF_LEN - 0.42);
    const [hdx, hdz] = evalArousal(highDist, simTime * 0.18);
    const pHigh = project(hdx, highDist, hdz);
    if (pHigh && halo) {
      drawList.push({
        depth: pHigh.depth,
        draw: () => {
          const r = Math.max(1.4, 0.023 * pHigh.scale);
          const g = ctx.createRadialGradient(pHigh.sx, pHigh.sy, 0, pHigh.sx, pHigh.sy, r * 3.2);
          g.addColorStop(0, 'rgba(153, 238, 226, 1)');
          g.addColorStop(0.4, 'rgba(85, 199, 186, 0.6)');
          g.addColorStop(1, 'rgba(85, 199, 186, 0)');
          ctx.fillStyle = g;
          ctx.beginPath();
          ctx.arc(pHigh.sx, pHigh.sy, r * 3.2, 0, Math.PI * 2);
          ctx.fill();
        }
      });
    }
  }

  // --------------------------------------------------------------------------
  // 3. DOMINANCE AXIS (Z-Axis: Slim Frayed on -Z <-> Tight Micro-Braid on +Z)
  // --------------------------------------------------------------------------
  if (name === 'Dominance') {
    // Three thick strands laid tight on +Z, coming apart into fibres on -Z
    const line = (p0, p1, col, width, edge) => drawList.push({
      depth: (p0.depth + p1.depth) * 0.5,
      draw: () => {
        const w = Math.max(0.5, width * (p0.scale + p1.scale) * 0.5);
        ctx.beginPath();
        ctx.moveTo(p0.sx, p0.sy);
        ctx.lineTo(p1.sx, p1.sy);
        if (edge) {
          ctx.lineCap = 'butt';
          ctx.strokeStyle = '#356B50';
          ctx.lineWidth = w + 1;
          ctx.stroke();
        }
        ctx.lineCap = 'round';
        ctx.strokeStyle = col;
        ctx.lineWidth = w;
        ctx.stroke();
      }
    });
    const path = (n, fn, col, width, edge) => {
      let prev = null;
      for (let i = 0; i <= n; i++) {
        const p = project(...fn(i / n));
        if (p && prev) line(prev, p, typeof col === 'function' ? col(i) : col, width, edge);
        prev = p;
      }
    };
    const unlay = (z) => Math.pow(Math.max(0, (0.4 - z) / (HALF_LEN + 0.4)), 1.6);
    const strand = (s, z) => {
      const u = unlay(z);
      const a = (s / 3) * Math.PI * 2 + z * 5.2;
      const r = 0.026 + u * 0.16 * (1.1-.2*ratingY);
      const sway = Math.sin(simTime * 1.2 + s * 2 + z) * u * 0.04;
      return [Math.cos(a) * r + sway, Math.sin(a) * r - sway, z];
    };
    const zStart = -HALF_LEN * 0.68;
    for (let s = 0; s < 3; s++) {
      path(samples(110,30), (f) => strand(s, zStart + f * (HALF_LEN - zStart)),
        (i) => { const z = zStart + i / samples(110,30) * (HALF_LEN - zStart); return i % 3 === 0 ? '#4B7B5D' : z < 0 ? '#78C594' : z < 2 ? '#94d8ab' : '#AFECC3'; }, 0.038, true);
      const root = strand(s, zStart);
      for (let k = 0; k < 16; k++) {
        const a = k * 2.39996 + s * 2.1;
        const spread = 0.04 + (k % 5) * 0.05;
        const reach = (0.6 + (k % 4) * 0.22) * (.90+.10*(1-ratingX));
        // some fibres peel off higher up the strand
        const from = k % 3 === 0 ? strand(s, zStart + (k % 5) * 0.28) : root;
        path(samples(14,5), (f) => {
          const wave = Math.sin(simTime * 1.3 + k + f * 4) * 0.09 * f;
          return [
            from[0] + Math.cos(a) * spread * f * f + wave,
            from[1] + Math.sin(a) * spread * f * f + Math.cos(simTime * 1.1 + k * 1.7 + f * 5) * 0.07 * f,
            from[2] - reach * f
          ];
        }, ['#4B7B5D', '#78C594', '#4B7B5D'][k % 3], k % 4 === 0 ? 0.008 : 0.004, false);
      }
    }
    // Whipping that binds the intact end
    for (let b = 0; b < 6; b++) {
      const z = HALF_LEN - 0.05 - b * 0.07;
      path(samples(24,8), (f) => [Math.cos(f * Math.PI * 2) * 0.052, Math.sin(f * Math.PI * 2) * 0.052, z],
        '#C2F4D1', 0.015, false);
    }
  }

 return drawList;
}
// END REPLACEABLE COMPASS ARTWORK
// === Paint queue and scene composition ===
function affectPaintList(list,paint=ctx){
 // Painting order is local: callers may retain the original queue for other surfaces.
 for(const item of [...list].sort((a,b)=>b.depth-a.depth)){
  paint.save();try{item.draw();}finally{paint.restore();}
 }
}
function affectDesignPaint(projectAxis,name,state,detail=1,zoomFactor=1,halo=true,paint=ctx,phase=padPhase,queue=null){
 const list=affectCompassV8(projectAxis,name,state,detail,zoomFactor,halo,paint,phase);
 if(queue){for(const item of list)queue.push(item);}else affectPaintList(list,paint);
}
function affectAxisPulse(projectAxis,name,state,detail=1,zoomFactor=1,drawHalo=true,queue=null){
 affectDesignPaint(projectAxis,name,state,detail,zoomFactor,drawHalo,ctx,reduced?0:padPhase,queue);
}
function affectAxisColour(low,high,value){
 const t=clamp((value+.16)/.32,0,1),a=rgbLab(low),b=rgbLab(high);
 return labHex(a.map((v,i)=>v+(b[i]-v)*t));
}
function affectTone(c,level){
 const rgb=/^#[0-9a-f]{6}$/i.test(c)?[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)):[110,190,170];
 return '#'+rgb.map(v=>Math.round(v*level).toString(16).padStart(2,'0')).join('');
}
function affectPoleColours(name){
 if(name==='Valence')return {low:valencePolarityColour('unpleasant'),mid:valencePolarityColour('neutral'),high:valencePolarityColour('pleasant')};
 if(name==='Arousal')return {low:color('Neural'),mid:color('Bodily'),high:color('Felt')};
 if(name==='Dominance')return {low:color('Self'),mid:color('Situation'),high:color('Others')};
 const c=color(name);return {low:affectTone(c,.52),mid:c,high:c};
}
function affectModelBAxisColours(k){
 if(k==='Valence')return {x:valencePolarityColour('pleasant'),y:valencePolarityColour('unpleasant')};
 if(k==='Arousal')return {x:color('Neural'),y:color('Felt')};
 return {x:color('Situation'),y:color('Self')};
}
function affectVivid(p,c,brightness,softness,r=4.5){
 const b=Math.max(0,Math.min(1,brightness)),s=Math.max(0,Math.min(1,softness));
 const radius=r*(1.25+2.4*s);
 ctx.save();
 const g=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,radius);
 g.addColorStop(0,c);g.addColorStop(.28,c+'88');g.addColorStop(1,c+'00');
 ctx.globalAlpha*=.12+.58*b;ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,radius,0,Math.PI*2);ctx.fill();ctx.restore();
 affectAxisCircle(p,affectTone(c,.40+.60*b),r,.85+.15*b);
 affectAxisCircle({x:p.x-r*.25,y:p.y-r*.25},'#eaf3ff',r*.24,.10+.82*b);
}
// Hollow glowing marker for the reviewed bipolar valence model.
function affectAxisTriangle(p,c,angle=0,r=6){
 ctx.save();ctx.strokeStyle=c;ctx.lineWidth=1.6;ctx.shadowColor=c;ctx.shadowBlur=8;ctx.beginPath();
 for(let i=0;i<3;i++){const theta=angle-Math.PI/2+2*Math.PI*i/3;const x=p.x+r*Math.cos(theta),y=p.y+r*Math.sin(theta);if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);}
 ctx.closePath();ctx.stroke();ctx.restore();
}
function drawPAD(camera,interactive=false,alpha=1,at=origin(),scale=1,labelAlpha=1){
 const projectPad=padFrame(camera,at,scale),centre=projectPad([0,0,0]),defs=[['Valence',[1,0,0]],['Arousal',[0,1,0]],['Dominance',[0,0,1]]],pts=[],labels=[],queue=[];
 ctx.save();ctx.globalAlpha*=alpha;ctx.save();clipVisualGeometry();
 for(const [name,v] of defs){
  const hi=projectPad(v),lo=projectPad(v.map(x=>-x)),c=color(name);
  const projectAxis=affectAttachSpatial(u=>projectPad(v.map(x=>x*u)),name,projectPad);
  affectAxisPulse(projectAxis,name,affectAxisLineState(name,padPhase),1,camera.zoom,true,queue);
  const p={...hi,n:name,color:c,axisEnds:[lo,hi],axisCentre:centre};pts.push(p);
  const dx=hi.x-centre.x,dy=hi.y-centre.y,d=Math.hypot(dx,dy)||1;
  const ux=dx/d,uy=dy/d;
  labels.push({opposite:lo,id:name,kind:'node',label:name,fs:W<500?13:17,weight:600,ax:hi.x,ay:hi.y,x:hi.x+ux*26,y:hi.y+uy*26,ux,uy,color:c,visible:true,p});
 }
 affectPaintList(queue);
 affectCentre(centre,Math.max(camera.zoom,...pts.map(p=>Math.hypot(p.x-centre.x,p.y-centre.y))),padPhase,camera.zoom);
 ctx.restore();
 const placed=layoutSceneLabels('PAD',labels);
 ctx.globalAlpha*=labelAlpha;
 for(const a of placed)if(a.visible){renderSceneLabel(a);a.p.label={x:a.x,y:a.y,tw:a.tw,hh:a.hh,fs:a.fs};}
 ctx.restore();if(interactive){hit=pts;edgeHit=[];}return pts;
}
