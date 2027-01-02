/*
 * AI architecture map: runtime/animation.js
 * Purpose: Canvas frame orchestration, portal transitions and relationship motion choreography.
 * Entry points: RELATION_MOTION, relationMotion, relationGlyphFrame,
 * interpolatePortalVertices,
 * drawZoom, advanceScenePhases and draw.
 * Dependencies: geometry.js paints scenes; state.js supplies phase and transition records; navigation.js initiates motion.
 * Invariant: Keep the requestAnimationFrame clock and reduced-motion/phase semantics intact.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/* MOTION / PEDAGOGY CONTRACT
 * The clock here drives shared scenes and navigation, not a separate terminal
 * animation system. A terminal's motion must clarify its semantic change:
 * alternatives remain alternatives; a chosen route becomes committed;
 * an invariant persists across contexts. Verify the same meaning in a
 * stationary frame and under reduced motion. Preserve final-frame navigation
 * completion and Gallery timeline seeking when adjusting interpolation.
 */
/* === Frame orchestration and transition rendering === */
/* Triangle frame orchestration. Uses shared navigation, camera, phase, and Canvas state. */
// === Relationship motion profiles and semantic timing ===
// Motion describes the relation, not a physiological measurement or a causal claim.
// One shared semantic clock; bounded local transforms and continuous periodic envelopes.
// A glyph is a small event, evaluated from the existing pause-aware semantic clock.
// Periods are illustrative choreography, never physiological measurements.
const RELATION_MOTION = {
 'Discrepancy':['compare',3.4], 'Unfulfilled desire':['reach',3.2],
 'Tension':['strain',3.2], 'Affective agency':['radiate',2.8],
 'Activated agency':['activate',2.6], 'Affective activation':['wave',2.8],
 'Readjustment':['adjust',3.6], 'Automatic responding':['respond',2.2],
 'Modulation':['dampen',3.0], 'Normative agency':['apply',3.2],
 'Justification':['support',3.4], 'Grounding':['foundation',3.8],
 'Contingency':['alternatives',3.4], 'Constraint':['filter',3.2],
 'Necessary truth':['invariant',5.4], 'Goal formation':['arrive',3.0],
 'Self-concordance':['fit',3.6], 'Preference':['choose',3.2],
 'Ambivalence':['coexist',3.8], 'Negative contrast':['lower',3.2],
 'Positive contrast':['higher',3.2], 'Mastery':['master',3.4],
 'Influence':['responding-wave',3.6], 'Interpersonal agency':['exchange',3.8],
 'Autonomic regulation':['feedback',3.6], 'Interoception':['sense',2.8],
 'Conscious activation':['related',3.4], 'Strategizing':['consider',3.8],
 'Implementation':['steps',3.4], 'Volition':['commit-action',3.2],
 'Consistent practice':['repeat',2.6], 'Habit formation':['learn',6.4],
 'Triggering':['cue-response',2.4], 'Opportunity recognition':['orient',3.0],
 'Competition':['compete',3.4], 'Threat detection':['detect',3.2],
 'Striving':['climb',3.4], 'Self-determination':['initiate',3.2],
 'Commitment':['persist',5.2], 'Monitoring':['read',3.2],
 'Valuation':['weigh',3.6], 'Impulse management':['hold-release',3.4]
};
// === Relationship frame evaluation ===
// AI CONTRACT: a relationship is a directed semantic connection, not just
// decorative motion. The canonical label selects its path silhouettes;
// relationMotion supplies time; traces and lights are frame-local overlays.
// Return an array of layer records. An unknown label returns [] and is not
// evidence that the relationship itself is absent from the semantic model.
// staticOnly disables motion while retaining the base silhouettes; never
// substitute a frozen intermediate frame for the static teaching state.
function relationGlyphFrame(label,seconds,staticOnly=false){
 const original = RELATION_GLYPH_PATHS[label];
 if (!original) return [];
 const layers = original.map(d => ({d, x:0, y:0, sx:1, sy:1, opacity:.86, traces:[], lights:[]}));
 if (staticOnly) return layers;
 const p = relationMotion(label, seconds).phase;
 const ramp = (a,b) => motionRamp(p,a,b);
 const env = (a,b,c,d) => motionEnvelope(p,a,b,c,d);
 const hold = env(.12,.28,.70,.97);
 const recovery = 1 - ramp(.78,1);
 const flow = Math.sin(Math.PI*p)**2;
 const trace=(index,a,b,{reverse=false,head=true,tail=.24,strength=1,rangeStart=0,rangeEnd=1}={})=>{
  if(p<a||p>b)return;const u=(p-a)/(b-a),position=rangeStart+(rangeEnd-rangeStart)*(reverse?1-u:u);
  const alpha=Math.min(1,u*12,(1-u)*12)*strength;
  if(alpha<=0)return;
  const layer=layers[index],from=Math.max(rangeStart,reverse?position:position-tail),to=Math.min(rangeEnd,reverse?position+tail:position);
  layer.traces.push({segments:relationStrokeInterval(layer.d,from,to),opacity:alpha});
  if (head) {
   const segments = relationStrokeInterval(
    layer.d,
    Math.max(rangeStart, position - .035),
    Math.min(rangeEnd, position + .035)
   );
   if (segments.length) layer.lights.push({segments, opacity: alpha});
  }
 };
 const draw=(index,a,b)=>{const u=ramp(a,b)*recovery;if(u>0)layers[index].traces.push({segments:relationStrokeInterval(layers[index].d,0,u),opacity:hold});};
 const beat=env(.16,.20,.24,.33)-.55*env(.30,.34,.38,.48);
 switch(label){
 case 'Discrepancy':trace(0,.05,.32);draw(1,.30,.48);trace(1,.48,.78,{head:false,tail:.5});break;
 case 'Unfulfilled desire':layers[1].sx=1+.22*hold;trace(1,.08,.60);break;
 case 'Tension':{
  const bow=.44*hold;
  layers[0].d=`M-1 0Q-.65 ${-bow} -.2 0L-.46 -.26 M-.2 0L-.46 .26`;
  layers[1].d=`M1 0Q.65 ${bow} .2 0L.46 -.26 M.2 0L.46 .26`;
  trace(0,.06,.40);trace(1,.06,.40);break;}
 case 'Affective agency':layers[1].sx=layers[1].sy=.72+.50*hold;trace(0,.02,.25);trace(1,.22,.77,{head:false,tail:.22});break;
 case 'Activated agency':layers[0].d=relationWave(.42*flow,-1.5+3*ramp(.02,.45));trace(1,.38,.80);break;
 case 'Affective activation':layers[0].d=relationWave(.65*flow,-1.5+3*p);layers[1].d=relationWave(-.32*flow,-1.8+3*p);trace(0,.10,.84,{head:false,tail:.20});break;
 case 'Readjustment':trace(0,.02,.45);layers[1].d=`M-.2 0Q.2 ${.42*hold} .95 -.65 M.64 -.6L.95 -.65L.91 -.32`;draw(1,.42,.66);break;
 case 'Automatic responding':layers[0].d=`M-1 0H-.55L-.32 ${-.18-.68*beat}L.03 ${.18+.68*beat}L.28 0H1`;trace(0,.02,.19);trace(1,.33,.65);break;
 case 'Modulation':layers[0].d=relationWave(.78*flow,-1.5+3*p,.23);draw(1,.20,.36);trace(0,.08,.86,{head:false,tail:.17});break;
 case 'Normative agency':trace(0,.03,.30);draw(1,.29,.72);trace(1,.35,.77);break;
 case 'Justification':trace(0,.04,.45,{reverse:true,head:false,tail:.30});draw(1,.40,.70);break;
 case 'Grounding':trace(0,.04,.52,{head:false,tail:.32});trace(1,.49,.78);break;
 case 'Contingency':trace(0,.05,.43);trace(1,.48,.86);break;
 case 'Constraint':layers[0].sy=1-.30*hold;trace(0,.06,.40,{head:false,tail:.16});trace(1,.35,.84);break;
 case 'Necessary truth':draw(1,.08,.25);break;
 case 'Goal formation':layers[0].sy=1-.24*hold;trace(0,.02,.48,{head:false,tail:.35});draw(1,.43,.64);layers[1].sx=layers[1].sy=1+.16*env(.47,.54,.60,.72);break;
 case 'Self-concordance':layers[0].x=.13*hold;layers[1].x=-.13*hold;trace(0,.05,.38,{head:false});trace(1,.35,.76,{head:false,tail:.35});break;
 case 'Preference':trace(0,.03,.27,{head:false,tail:.14,strength:.55});draw(1,.28,.64);trace(1,.34,.77);break;
 case 'Ambivalence':layers[0].sy=.85+.25*Math.sin(2*Math.PI*p);layers[1].sy=.85+.25*Math.sin(2*Math.PI*p+.9);trace(0,.08,.84);trace(1,.13,.89,{reverse:true});break;
 case 'Negative contrast':trace(0,.03,.23,{head:false,tail:.1});draw(1,.26,.60);layers[1].y=.16*hold;break;
 case 'Positive contrast':trace(0,.03,.23,{head:false,tail:.1});draw(1,.26,.60);layers[1].y=-.16*hold;break;
 case 'Mastery':trace(1,.06,.51);draw(0,.49,.78);break;
 case 'Influence':layers[0].d=`M-.9 0H.9 M-.72 -.55Q0 ${.4+.35*env(.08,.28,.39,.55)} .72 -.55 M-.72 .55Q0 ${-.4-.22*env(.38,.53,.66,.83)} .72 .55`;trace(1,.12,.65);break;
 case 'Interpersonal agency':trace(1,.05,.45,{tail:.14,rangeEnd:.5});trace(1,.49,.91,{tail:.14,rangeStart:.5});break;
 case 'Autonomic regulation':layers[0].d=relationWave(.58*flow,-1.5+3*p,.52);trace(1,.29,.74,{head:false,tail:.28});break;
 case 'Interoception':layers[0].d=`M-.85 0L-.6 ${-.16-.48*beat}L-.25 ${.16+.48*beat}L0 0 M.18 0A.4 .4 0 1 0 .98 0A.4 .4 0 1 0 .18 0`;trace(1,.36,.78);break;
 case 'Conscious activation':trace(0,.04,.48,{tail:.30});trace(1,.35,.72);layers[0].opacity=.76+.18*env(.08,.24,.65,.92);break;
 case 'Strategizing':trace(0,.04,.38,{tail:.15,head:false,strength:.6});trace(0,.30,.51,{reverse:true,tail:.12,strength:.5});draw(1,.54,.82);break;
 case 'Implementation':trace(0,.04,.68,{tail:.20});draw(1,.31,.81);break;
 case 'Volition':trace(1,.12,.78,{tail:.34});draw(1,.55,.72);break;
 case 'Consistent practice':trace(0,.03,.45,{tail:.22});trace(0,.50,.92,{tail:.22});trace(1,.03,.92,{head:false,tail:.16,strength:.5});break;
 case 'Habit formation':{const training=env(.04,.60,.75,.99);layers[1].sy=1-.65*training;for(let n=0;n<3;n++)trace(1,.04+n*.29,.27+n*.29,{tail:.28});break;}
 case 'Triggering':draw(0,.04,.15);layers[1].d=`M-.58 0H-.1L.1 ${-.12-.65*env(.22,.26,.33,.44)}L.3 ${.12+.65*env(.22,.26,.33,.44)}L.5 0H1`;trace(1,.25,.76);break;
 case 'Opportunity recognition':trace(0,.03,.38,{head:false,tail:.16});layers[1].sx=.80+.20*hold;trace(1,.34,.80);break;
 case 'Competition':layers[0].x=.24*Math.sin(2*Math.PI*p);layers[1].x=-layers[0].x;trace(0,.06,.48);trace(1,.48,.90);break;
 case 'Threat detection':trace(0,.03,.35,{head:false,tail:.14});draw(1,.35,.46);trace(1,.47,.68,{head:false,tail:.55});break;
 case 'Striving':trace(0,.05,.79,{tail:.30});draw(1,.65,.80);break;
 case 'Self-determination':trace(0,.03,.26,{head:false,tail:.28});trace(1,.28,.79,{tail:.34});break;
 case 'Commitment':trace(0,.02,.35,{tail:.20});draw(1,.32,.48);break;
 case 'Monitoring':trace(1,.05,.83,{tail:.22});draw(0,.48,.55);break;
 case 'Valuation':trace(1,.10,.78,{tail:.30});layers[1].x=.12*Math.sin(2*Math.PI*p);layers[1].y=-layers[1].x;break;
 case 'Impulse management':
  layers[0].d = relationWave(.78 * flow, -1.5 + 1.5 * ramp(.02, .30), null, -1, 0) + ' M0 -.68V.68 M0 0H.95';
  layers[1].d = relationWave(.20 * flow, .10 + 1.15 * ramp(.49, .90), null, .25, .95);
  trace(1, .52, .91, {head: false, tail: .26});
  break;
 }
 return layers;
}

// === Relationship motion phase and envelope ===
function relationPhaseOffset(label){
 let h=0;for(let i=0;i<label.length;i++)h=(h*31+label.charCodeAt(i))>>>0;
 return (h%997)/997;
}
function relationMotion(label,seconds){
 const period=(RELATION_MOTION[label]||['',3.2])[1];
 const phase=motionCycle(seconds/period+relationPhaseOffset(label));
 return {phase,power:motionEnvelope(phase,.08,.22,.66,.94),opacity:.9};
}

// Portal interpolation is pure; drawZoom and draw retain renderer side effects.
// Blend matching portal vertices in destination coordinates without changing their identities.
// === Portal interpolation and zoom transition ===
function interpolatePortalVertices(target, portalPoints, anchor, destination, at, scale, ratio, morph) {
    const portalByName = new Map(portalPoints.map(point => [point.n, point]));
    return target.map(point => {
        const portalPoint = portalByName.get(point.n) || anchor;
        const portalOffset = {x: portalPoint.x - anchor.x, y: portalPoint.y - anchor.y};
        const targetOffset = {x: point.x - destination.x, y: point.y - destination.y};
        const blendedOffset = {
            x: portalOffset.x * (1 - morph) + targetOffset.x * ratio * morph,
            y: portalOffset.y * (1 - morph) + targetOffset.y * ratio * morph
        };
        return {
            ...point,
            x: at.x + blendedOffset.x * scale / ratio,
            y: at.y + blendedOffset.y * scale / ratio,
            z: (portalPoint.z ?? point.z) * (1 - morph) + point.z * morph
        };
    });
}

function drawZoom(a, t) {
    // Settle on the destination renderer on the terminal frame, not a stale portal pose.
    if (motionTransitionProgress(a, t) >= 1) {
        completeNavigation();
        drawCurrent(true);
        return;
    }
    const {p} = motionContainmentProgress(a, t);
    const base = origin(a.outerCamera);
    const destination = origin(a.innerCamera);
    const anchor = coords(a.outer, a.outerCamera).find(point => point.n === a.inner);
    if (!anchor) {
        completeNavigation();
        return;
    }
    const g = portalGeometry(anchor, a.inner, a.innerCamera);
    const target = coords(a.inner, a.innerCamera);
    const ratio = Math.max(1e-6, g.scale);
    const scale = ratio + (1 - ratio) * p;
    const displacement = {x: base.x - anchor.x, y: base.y - anchor.y};
    const at = motionPoint(anchor, destination, p);
    const outerAlpha = 1 - ease(clamp(p / .52, 0, 1));
    const outerScale = scale / ratio;
    const outerAt = {
        x: at.x + displacement.x * outerScale,
        y: at.y + displacement.y * outerScale
    };
    if (outerAlpha > .001) {
        const cameraOffset = {
            x: outerAt.x - (a.outerCamera.panX || 0) * outerScale,
            y: outerAt.y - (a.outerCamera.panY || 0) * outerScale
        };
        const departureAlpha = 1 - ease(clamp(p / .22, 0, 1));
        drawScene(a.outer, a.outerCamera, {
            alpha: outerAlpha,
            scale: outerScale,
            at: cameraOffset,
            exclude: a.inner,
            labelAlpha: departureAlpha,
            departAlpha: departureAlpha
        });
    }
    const detail = ease(clamp((p - .25) / .65, 0, 1));
    const labelAlpha = ease(clamp((p - .52) / .38, 0, 1));
    const morph = ease(clamp(p / .80, 0, 1));
    // Resolve identities once per frame, including when authored vertex order differs.
    const override = interpolatePortalVertices(target, g.points, anchor, destination, at, scale, ratio, morph);
    const parentSurface = childSurface / 100 * (1 - p) + .18 * p;
    drawScene(a.inner, a.innerCamera, {
        scale,
        at: {
            x: at.x - (a.innerCamera.panX || 0) * scale,
            y: at.y - (a.innerCamera.panY || 0) * scale
        },
        detail,
        labelAlpha,
        glow: childGlow / 100 * (1 - p),
        coreWidth: 1.9 + .2 * p,
        override,
        parentSurface
    });
}


// Continuous phase, with smooth deceleration through the camera move and recovery at both ends.
// Keep the affect demonstration clock independent of spatial rotation.
// === Frame timing and shared motion phases ===
function travelRotationFactor(t) {
    const motion = transition || leafTransition || oughtNativeMotion;
    if (!motion || reduced) return 1;
    const progress = motionTransitionProgress(motion, t);
    return 1 - .72 * Math.sin(Math.PI * progress) ** 2;
}
// Phase advancement is independent of scene painting and hit registration.
// Preserve the affect clock's real-time cadence during camera deceleration.
function advanceScenePhases(dt, t) {
    // Sample the shared transition deceleration once per frame for all spatial rotations.
    const elapsedSeconds = dt / 1000;
    const needsSpatialRotation = !drag && (spin || (!reduced && geometryMode === 'perpendicular'));
    const rotationSeconds = needsSpatialRotation ? elapsedSeconds * travelRotationFactor(t) : 0;
    if (spin && !drag) {
        const seconds = rotationSeconds;
        // Circular spin stays continuous; the second motion is a bounded rock, not an end-over-end tumble.
        // The affect demo has a slower independent clock. Holding a rating does not freeze
        // the shared terminal-symbol phase below.
        if (!reduced && !affectDemoPaused) padPhase += elapsedSeconds * AFFECT_DEMO_SPEED;
        // Feelings phase advances at 80% of the parent rate. padFrame adds bounded pitch/roll to the whole frame.
        feelingsGyroSpinAngle = motionAdvanceAngle(feelingsGyroSpinAngle, seconds, -rotationSpeed * .80);
        if (!reduced) feelingsGyroPrecessionAngle = (feelingsGyroPrecessionAngle + seconds * .30) % (2 * Math.PI);
        parentSpinAngle = motionAdvanceAngle(parentSpinAngle, seconds, rotationSpeed);
        if (tumbleSpeed > 0) parentRockPhase = (parentRockPhase + seconds * (.25 + tumbleSpeed * .10)) % (2 * Math.PI);
        parentTumbleAngle = (20 + 8 * motionRock()) * Math.PI / 180;
        isGyroPhase += seconds * SEMANTIC_PHASE_RATE;
        isGyroPrecession += seconds * .30;
    }
    if (!reduced && !drag && geometryMode === 'perpendicular') {
        childPhase = motionAdvanceAngle(childPhase, rotationSeconds, childRotation);
    }
}
// The stage element is fixed for the lifetime of this renderer; avoid a DOM lookup on every frame.
const triangleAnimationStage = $('stage');
// Opt-in local diagnostic: add ?triangleProfile=1 to the Study Guide URL.
// No sampling, timers, logging or storage writes on the normal production path.
const triangleFrameProfiling = new URLSearchParams(location.search).get('triangleProfile') === '1';
const triangleFrameSamples = triangleFrameProfiling ? {count:0,phase:0,paint:0,total:0,max:0,last:0,mode:''} : null;
// === Frame loop and optional profiling ===
function draw(t) {
    requestAnimationFrame(draw);
    // Preserve real-time cadence down to about 15 FPS, but cap long stalls/tab resumes.
    const dt = motionFrameDelta(t, prev);
    prev = t;
    if (!W || !H || triangleAnimationStage.classList.contains('full-map-active'))
        return;
    const start = triangleFrameProfiling ? performance.now() : 0;
    advanceScenePhases(dt, t);
    const phaseEnd = triangleFrameProfiling ? performance.now() : 0;
    ctx.clearRect(0, 0, W, H);
    const mode = transition ? (transition.semantic ? 'semantic-transition' : 'transition') : 'scene';
    if (transition) {
        (transition.semantic ? semanticZoom : drawZoom)(transition, t);
    } else {
        drawCurrent(true);
        flushSettledCanvasTap();
        advanceTriangleHome();
        if (typeof triangleKeyRestoreFrame === 'function') triangleKeyRestoreFrame();
        if (typeof drawTriangleKeyFocus === 'function') drawTriangleKeyFocus();
    }
    if (triangleFrameProfiling) {
        const end = performance.now(), sample = triangleFrameSamples;
        if (sample.mode !== mode) {
            sample.count=0;sample.phase=0;sample.paint=0;sample.total=0;sample.max=0;sample.last=0;sample.mode=mode;
        }
        sample.count++;
        sample.phase += phaseEnd-start;
        sample.paint += end-phaseEnd;
        sample.total += end-start;
        sample.max = Math.max(sample.max,end-start);
        if (sample.count >= 30) {
            console.info('[Triangle frame profile]', {mode,frames:sample.count,
                phaseMs:+(sample.phase/sample.count).toFixed(2),
                paintMs:+(sample.paint/sample.count).toFixed(2),
                totalMs:+(sample.total/sample.count).toFixed(2),
                maxMs:+sample.max.toFixed(2)});
            sample.count=0;sample.phase=0;sample.paint=0;sample.total=0;sample.max=0;
        }
    }
}
visualReady = true;
requestAnimationFrame(draw);



