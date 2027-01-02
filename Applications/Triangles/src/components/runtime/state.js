/*
 * AI architecture map: runtime/state.js
 * Purpose: Shared renderer state and motion mathematics.
 * Entry points: activeDetail, activeAnchorVisual, cameraFor, resetMotionPhases and motion helpers.
 * Dependencies: geometry.js, animation.js, navigation.js, input.js and map/camera.js read these shared records.
 * Invariant: Keep state ownership central; changes to motion caps, selection records or camera defaults affect both Canvas and map.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/* ===== runtime/state.js ===== */
// === Space classification and visual context ===
// These sets describe renderer eligibility, not graph containment.
const dimensionalSpaces = new Set(['Valence','Arousal','Dominance']);
// Non-dimensional evidence-appropriate panels share the portal renderer.
const structuralPanels = new Set(['Is']);
const panelSpaces = new Set([...dimensionalSpaces,...structuralPanels]);
function activeDetail(){return detailInSpace(selected,current())?detailRecord(selected):null;}
function activeAnchorVisual(k=current()){
    const anchor=selected&&detailAnchors.has(selected)&&parent[selected]===k?selected:k;
    const record=triangleVisualDefinitions.anchorVisuals?.[anchor];
    return record?{key:anchor,...record}:null;
}
const color = k => palettes[paletteMode][k] || '#b3c7df';
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
// === Navigation and selection state ===
// Keep transition, return-focus and selection records together: navigation and
// the frame renderer share these mutable values.
let path = ['root'], transition = null;
let pending = [], pendingSelection = null, pendingRelationSelection = null;
let selected = null, selectedRelation = null;
let returnFocus=null;
let viewModeMotion=null;
let leafTransition=null;
let oughtNativeView=null,oughtNativeMotion=null;
const thoughtsProductState={is:true,ought:false};

// === Camera and display state ===
// Per-space camera memories are distinct from the current camera pose.
let yaw = 0, pitch = .91, zoom = 1, panX = 0, panY = 0, spin = !reduced, xray = true, links = true;
const memories = {};
const defaultCamera = () => ({ yaw: 0, pitch: .91, zoom: 1, xray: true, panX:0,panY:0 }), cameraFor = k => memories[k] || defaultCamera();

// === Hit regions, pointer interaction and frame state ===
let hit = [], edgeHit = [], hover = null, hoverRelation = null;
let drag = null, prev = 0, W = 0, H = 0;

// Motion route: input.js changes controls; animation.js advances phases;
// geometry.js, pad.js and is-object.js consume them. The Gallery and map
// use the same phase engine with their own playback controls.
// === Affect and semantic motion state ===
// The shared frame loop advances these phases; no independent timers live here.
let feelingsMode="pad", padPhase=0, affectDemoPaused=false, feelingsGyroSpinAngle=0, feelingsGyroPrecessionAngle=0;
const AFFECT_DEMO_SPEED=.75;
let isGyroPhase=0,isGyroPrecession=0;
function resetMotionPhases(resetChild=false){
    padPhase=feelingsGyroSpinAngle=feelingsGyroPrecessionAngle=0;
    isGyroPhase=isGyroPrecession=parentSpinAngle=parentRockPhase=0;
    parentTumbleAngle=20*Math.PI/180;
    if(resetChild)childPhase=0;
}
// === Factory defaults and configurable motion ===
const DEFAULT_SPEED = 8, DEFAULT_TUMBLE = 3, DEFAULT_DURATION = 1500, DEFAULT_CHILD_ROTATION = 22;
const APPROVED_CHILD_GEOMETRY = Object.freeze({ size: 12, inset: 10.5 });
let rotationSpeed = DEFAULT_SPEED, tumbleSpeed = DEFAULT_TUMBLE;
let entryDuration = DEFAULT_DURATION, geometryMode = "perpendicular";
let childRotation = DEFAULT_CHILD_ROTATION;
let childSize = APPROVED_CHILD_GEOMETRY.size, childInset = APPROVED_CHILD_GEOMETRY.inset;
let childGlow = 0, childSurface = 0, childPhase = 0;
let parentSpinAngle = 0, parentRockPhase = 0, parentTumbleAngle = 20 * Math.PI / 180;
// === Shared mathematical utilities ===
// These pure helpers are consumed across geometry, PAD and animation.
const clamp = (a, l, h) => Math.min(h, Math.max(l, a));
// Cubic smoothstep on [0,1]: zero endpoint slopes; callers clamp progress where needed.
const ease = t => t * t * (3 - 2 * t);
// Solve target = base + newPan + factor*(anchor-base-pan) for newPan.
const anchoredPan = (target, base, anchor, pan, factor) => target-base-(anchor-base-pan)*factor;
// Preserve the existing frame caps; repeated timestamps must not advance motion.
function frameDeltaMs(now,previous,cap){return clamp(now-previous,0,cap);}

// Shared motion mathematics. Renderers provide geometry and semantic pacing;
// none owns a private wall-clock oscillator or a separate rotation integrator.
const MOTION_FRAME_CAP_MS=67;
function motionFrameDelta(now,previous){return frameDeltaMs(now,previous,MOTION_FRAME_CAP_MS);}
function motionUnit(x){return clamp(x,0,1);}
function motionCycle(x){return ((x%1)+1)%1;}
function motionWave(angle){return .5+.5*Math.sin(angle);}
function motionSmooth(x){return ease(motionUnit(x));}
function motionRamp(p,a,b){
    // A collapsed interval is an instantaneous step, not a NaN-producing division.
    if(a===b)return p>=b?1:0;
    return motionSmooth((p-a)/(b-a));
}
function motionEnvelope(p,a,b,c,d){return motionRamp(p,a,b)*(1-motionRamp(p,c,d));}
function motionGate(x){return Math.sin(Math.PI*motionUnit(x))**2;}
function motionMix(a,b,u){return a.map((v,i)=>v+(b[i]-v)*u);}
function motionFadeCycle(q,enter,hold,exit){return motionSmooth(q/enter)*(1-motionSmooth((q-hold)/(exit-hold)));}
const SEMANTIC_PHASE_RATE=.31;
// One phase engine serves the native scene, map and isolated Gallery.
// Hosts choose which clocks advance; the rates and angle maths remain here.
function motionAdvancePhases(elapsedSeconds,rotationSeconds,options){
    if(options.affect) padPhase += elapsedSeconds * AFFECT_DEMO_SPEED;
    if(options.semantic) isGyroPhase += rotationSeconds * SEMANTIC_PHASE_RATE;
    if(options.spatial){
        // Match the canonical parent triangle's angular speed; reverse direction is visual only.
        feelingsGyroSpinAngle = motionAdvanceAngle(feelingsGyroSpinAngle,rotationSeconds,-rotationSpeed);
        if(options.precession) feelingsGyroPrecessionAngle = (feelingsGyroPrecessionAngle+rotationSeconds*.30)%(2*Math.PI);
        parentSpinAngle = motionAdvanceAngle(parentSpinAngle,rotationSeconds,rotationSpeed);
        if(options.rock) parentRockPhase = (parentRockPhase+rotationSeconds*(.25+tumbleSpeed*.10))%(2*Math.PI);
        parentTumbleAngle = (20+8*motionRock())*Math.PI/180;
        isGyroPrecession += rotationSeconds*.30;
    }
    if(options.child) childPhase = motionAdvanceAngle(childPhase,rotationSeconds,childRotation);
}
// Gallery seek reconstructs from zero at current settings; it does not replay
// a history of speed changes or transitions. Native playback remains incremental.
function motionSeekTimeline(seconds){
    resetMotionPhases(true);
    motionAdvancePhases(seconds,seconds,{affect:true,semantic:true,spatial:true,precession:true,rock:true,child:true});
}
function motionSeekDemonstration(seconds){
    padPhase=0;isGyroPhase=0;
    motionAdvancePhases(seconds,seconds,{affect:true,semantic:true});
}
function motionSeconds(){return reduced?0:isGyroPhase/SEMANTIC_PHASE_RATE;}
function motionRock(offset=0){return reduced||tumbleSpeed===0?0:Math.sin(parentRockPhase+offset);}
function motionAdvanceAngle(angle,seconds,degreesPerSecond){return (angle+seconds*degreesPerSecond*Math.PI/180)%(2*Math.PI);}
function motionAngleDelta(from,to){return Math.atan2(Math.sin(to-from),Math.cos(to-from));}
function motionBlendAngle(from,to,u,referenceDelta=null){
    let delta=motionAngleDelta(from,to);
    // Choose the branch nearest the transition's initial difference, not a
    // new shortest path each frame; this avoids a jump at the +/-pi boundary.
    if(referenceDelta!==null)delta+=2*Math.PI*Math.round((referenceDelta-delta)/(2*Math.PI));
    return from+delta*motionUnit(u);
}
function motionTransitionProgress(motion, now = performance.now()) {
    if (!motion) return 1;
    const duration = motion.duration ?? entryDuration;
    return duration <= 0 ? 1 : motionUnit((now - motion.start) / duration);
}
// Every containment renderer consumes the same reversible, endpoint-exact
// timeline. Reversing direction samples the same geometry and phase role.
function motionContainmentProgress(motion,now=performance.now()){
    const raw=motionTransitionProgress(motion,now);
    return {raw,p:ease(motion?.direction==='out'?1-raw:raw)};
}
function motionPoint(a,b,p){
    return {x:a.x+(b.x-a.x)*p,y:a.y+(b.y-a.y)*p};
}
// Rodrigues rotation for a unit axis, shared by all native 3D renderers.
function motionRotateVector(v,axis,angle){
    // Index access, not array destructuring: this runs for every projected point on every frame.
    const c=Math.cos(angle),s=Math.sin(angle),x=v[0],y=v[1],z=v[2];
    // Principal-axis hot paths avoid the general vector allocation cost.
    if(axis[0]===1&&axis[1]===0&&axis[2]===0)return [x,y*c-z*s,y*s+z*c];
    if(axis[0]===0&&axis[1]===1&&axis[2]===0)return [x*c+z*s,y,-x*s+z*c];
    if(axis[0]===0&&axis[1]===0&&axis[2]===1)return [x*c-y*s,x*s+y*c,z];
    const d=v.reduce((sum,q,i)=>sum+q*axis[i],0);
    const cross=[axis[1]*v[2]-axis[2]*v[1],axis[2]*v[0]-axis[0]*v[2],axis[0]*v[1]-axis[1]*v[0]];
    return v.map((q,i)=>q*c+cross[i]*s+axis[i]*d*(1-c));
}
// Arc-length sampler works for any vector dimension; a closed path repeats its first point.
function motionPathSampler(points){
    const lengths=points.slice(1).map((b,i)=>Math.hypot(...b.map((v,j)=>v-points[i][j]))),total=lengths.reduce((a,b)=>a+b,0);
    return u=>{
        if(!total)return points[0]||[];
        let d=motionUnit(u)*total;
        for(let i=0;i<lengths.length;i++){
            if(d<=lengths[i]||i===lengths.length-1)return motionMix(points[i],points[i+1],lengths[i]?motionUnit(d/lengths[i]):0);
            d-=lengths[i];
        }
        return points[points.length-1];
    };
}

// === Settings storage and migration ===
// Read newest compatible record first; save only under the current design63 key.
function readStoredSettings() {
    for (const version of ['design63','design62','design61','v9','v8','v7','v4']) {
        try {
            const value = JSON.parse(localStorage.getItem('tzvi-triangles-motion-'+version) || 'null');
            if (value && typeof value === 'object' && !Array.isArray(value)) return {version, value};
        } catch { /* Try the next earlier settings record. */ }
    }
    return {version:null, value:null};
}

try {
    const {version, value:m} = readStoredSettings();
    if (m && Number.isFinite(m.rotationSpeed))
        rotationSpeed = clamp(m.rotationSpeed, 0, 20);
    if (m && Number.isFinite(m.tumbleSpeed))
        tumbleSpeed = clamp(m.tumbleSpeed, 0, 20);
    if (m && Number.isFinite(m.entryDuration))
        entryDuration = clamp(m.entryDuration, 400, 2600);
    if (m && Object.hasOwn(palettes, m.paletteMode))
        paletteMode = 'anchored';
    if (version === 'design63' && m && ["portal", "perpendicular"].includes(m.geometryMode))
        geometryMode = m.geometryMode;
    if (m && Number.isFinite(m.childRotation))
        childRotation = clamp(m.childRotation, 0, 30);
    // Migrate only the exact previous factory speed pair; retain independently customised speeds.
    if (m && m.rotationSpeed === 4.5 && m.childRotation === 30) {
        rotationSpeed = DEFAULT_SPEED; childRotation = DEFAULT_CHILD_ROTATION;
    }
    // Historical v11.16 stored accidental 7% / 5% geometry. The design63 storage key alone
    // may override the approved 12% / 10.5% recursive triangle defaults.
    if (version === 'design63' && m) {
        if (Number.isFinite(m.childSize)) childSize = clamp(m.childSize, 2, 18);
        if (Number.isFinite(m.childInset)) childInset = clamp(m.childInset, 0, 18);
        if (Number.isFinite(m.childGlow)) childGlow = clamp(m.childGlow, 0, 100);
        if (Number.isFinite(m.childSurface)) childSurface = clamp(m.childSurface, 0, 30);
    }
}
catch { }
function saveSettings() {
    try {
        localStorage.setItem('tzvi-triangles-motion-design63', JSON.stringify({ rotationSpeed, tumbleSpeed, entryDuration, paletteMode:'anchored', geometryMode, childRotation, childSize, childInset, childGlow, childSurface }));
    }
    catch { }
}
// === State accessors ===
// Read live mutable state rather than caching the selected path or camera.
const current = () => path[path.length - 1];
const view = () => ({ yaw, pitch, zoom, xray, panX, panY });



