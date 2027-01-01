/*
 * AI architecture map: runtime/animation.js
 * Purpose: Canvas frame orchestration, portal transitions and relationship motion timing.
 * Entry points: RELATION_MOTION, relationMotion, interpolatePortalVertices,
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


