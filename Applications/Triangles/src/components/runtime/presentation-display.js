/*
 * AI architecture map: runtime/presentation-display.js
 * Purpose: Optional OBS visual presentation layer.
 * Change routes: opacity (obsStrength / glow), spread (obsPadding / spread),
 * colour and silhouette (obsDrawGlow), independent softness (obsFeather and
 * ../styles/presentation.css #obsReadabilityGlow), and controls (bottom of file).
 * Flow: obsRefreshGlow checks obsActive and schedules obsGlowTick; the tick
 * calls obsDrawGlow -> obsCollectVisiblePoints -> canvas runs or SVG primitives.
 * Dependencies: stage canvas and Full Map SVG supply visible geometry.
 * Invariant: Glow sampling and overlays are optional; do not modify foreground renderer pixels or block native drawing.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/* OBS presentation only. The normal renderer and its foreground pixels are never modified.
 * Diagnostic boundary: apparent terminal flatness is a geometry.js concern;
 * this optional layer samples visible occupancy and adds glow only.
 * The semantic silhouette and foreground paint order must remain legible
 * with the overlay disabled. Never fix terminal depth by blurring the scene.
 * Source of truth for reviewed identities: geometry.js and Terminal Object Audit.
 */
// === Raster occupancy sampling ===
// Keep separate alpha runs separate so empty space between objects stays clear.
function obsAlphaRuns(rgba, w, h, rect) {
    const runs = [];
    for (let y = 0; y < h; y++) {
        let start = -1;
        for (let x = 0; x <= w; x++) {
            const visible = x < w && rgba[(y * w + x) * 4 + 3] >= 5;
            if (visible && start < 0) start = x;
            if (!visible && start >= 0) {
                const cy = rect.y + (y + .5) * rect.h / h;
                runs.push([{x: rect.x + start * rect.w / w, y: cy},
                    {x: rect.x + x * rect.w / w, y: cy}]);
                start = -1;
            }
        }
    }
    return runs;
}
// === Presentation settings and state ===
// Module-load configuration is intentional: the script is loaded after stage markup.
// The OBS layer and sampling canvas are allocated lazily in obsRefreshGlow.
const obsStage = $('stage'), obsToggle = $('presentationDisplay');
const obsDedicated = document.body.dataset.obsOutput === 'true';
const obsOptions = new URLSearchParams(location.search);
function obsNumber(key, fallback, min, max) {
    const raw = obsOptions.get(key);
    if (raw === null || raw.trim() === '') return fallback;
    const value = Number(raw);
    return Number.isFinite(value) ? clamp(value, min, max) : fallback;
}
const obsOpacity = $('obsGlowOpacity'), obsSpread = $('obsGlowSpread');
const obsSoftness = $('obsGlowSoftness'), obsPreset = $('obsGlowPreset');
// Opacity is a 0-1 fraction; the on-screen control displays it as a percentage.
let obsStrength = obsNumber('glow', .94, 0, 1);
// Spread is stage-space padding in pixels around the visible silhouette.
let obsPadding = obsNumber('spread', 34, 8, 90);
// Softness is independent of spread and may also be set on the OBS URL.
let obsFeather = obsNumber('softness', 16, 0, 60);
const obsPresets = {subtle: [.65, 20, 20], balanced: [.94, 34, 16], strong: [1, 52, 25]};
// Mutable presentation lifecycle: overlay, raster sampler, and frame scheduling.
let obsLayer = null, obsSampler = null, obsSampleContext = null, obsPrevious = null;
let obsFrame = 0, obsLast = -Infinity;
// === Presentation lifecycle ===
function obsActive() {
    return obsDedicated || document.body.dataset.presentationDisplay === 'true';
}
function obsRemoveLayer() {
    if (obsFrame) cancelAnimationFrame(obsFrame);
    obsFrame = 0;
    obsLayer?.remove();
    obsLayer = null;
    obsSampler = null;
    obsPrevious = null;
    obsSampleContext = null;
    obsLast = -Infinity;
}
// === Visible geometry extraction ===
function obsRectPoints(r, stage) {
    if (!r.width || !r.height) return [];
    return [{x:r.left-stage.left,y:r.top-stage.top},{x:r.right-stage.left,y:r.top-stage.top},
        {x:r.right-stage.left,y:r.bottom-stage.top},{x:r.left-stage.left,y:r.bottom-stage.top}];
}
function obsVisible(el, root, visibilityCache = null) {
    for (let n = el; n && n !== root.parentElement; n = n.parentElement) {
        let visible = visibilityCache?.get(n);
        if (visible === undefined) {
            const style = getComputedStyle(n);
            visible = !(n.hidden || style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity) === 0);
            visibilityCache?.set(n, visible);
        }
        if (!visible) return false;
        if (n === root) break;
    }
    return true;
}
// Keep SVG vertex sampling separate from visibility and element traversal.
function obsElementPoints(el, stage) {
    const tag = el.localName;
    if (!['polygon', 'polyline', 'line'].includes(tag) || !el.getScreenCTM) {
        return obsRectPoints(el.getBoundingClientRect(), stage);
    }
    const matrix = el.getScreenCTM();
    if (!matrix) return [];
    const vertices = tag === 'line'
        ? [[el.x1.baseVal.value, el.y1.baseVal.value], [el.x2.baseVal.value, el.y2.baseVal.value]]
        : Array.from({length: el.points.numberOfItems}, (_, index) => {
            const point = el.points.getItem(index);
            return [point.x, point.y];
        });
    // Preserve actual triangle vertices and line endpoints, not bounding boxes.
    return vertices.map(([x, y]) => ({
        x: matrix.a * x + matrix.c * y + matrix.e - stage.left,
        y: matrix.b * x + matrix.d * y + matrix.f - stage.top,
    }));
}

// Traverse only visible presentation primitives, caching ancestor visibility.
function obsSvgPoints(root, stage) {
    const shapes = [];
    const visibilityCache = new Map();
    for (const el of root.querySelectorAll('polygon,polyline,line,path,circle,ellipse,rect,text,iframe,img,h3,p')) {
        if (el.closest('defs,mask,clipPath,marker,pattern,symbol') || !obsVisible(el, root, visibilityCache)) continue;
        const points = obsElementPoints(el, stage);
        if (points.length) shapes.push(points);
    }
    return shapes;
}
function obsCanvasPoints(stage) {
    const r = C.getBoundingClientRect();
    if (!C.width || !C.height || !r.width || !r.height || !obsVisible(C, obsStage)) return [];
    // Read only a small independent alpha mask; no full-resolution readback or renderer changes.
    // Sample at 256 pixels on the longest side to keep readback bounded; small sources are enlarged.
    const factor = 256 / Math.max(r.width, r.height);
    const w = Math.max(1, Math.round(r.width * factor));
    const h = Math.max(1, Math.round(r.height * factor));
    if (obsSampler.width !== w || obsSampler.height !== h) {
        obsSampler.width = w;
        obsSampler.height = h;
    }
    obsSampleContext.clearRect(0, 0, w, h);
    obsSampleContext.drawImage(C, 0, 0, w, h);
    return obsAlphaRuns(obsSampleContext.getImageData(0, 0, w, h).data, w, h, {
        x: r.left - stage.left, y: r.top - stage.top, w: r.width, h: r.height
    });
}
// === Glow rendering ===
// Collect visible primitives independently of painting the presentation glow.
function obsCollectVisiblePoints(stage) {
    const map = $('mapPanel'), detail = $('dimensionPanel');
    if (!map.hidden) return obsSvgPoints($('mapSvg'), stage);
    let shapes = [];
    try {
        shapes = obsCanvasPoints(stage);
    } catch {
        // A restricted canvas never interrupts the native renderer.
    }
    if (!detail.hidden) shapes.push(...obsSvgPoints(detail, stage));
    return shapes;
}
function obsDrawGlow() {
    const stage = obsStage.getBoundingClientRect();
    if (!stage.width || !stage.height) return;
    // Render a bounded mask with enough detail for small labels and thin lines.
    const ratio = Math.min(1, 640 / Math.max(stage.width, stage.height));
    const w = Math.max(1, Math.round(stage.width * ratio));
    const h = Math.max(1, Math.round(stage.height * ratio));
    const resized = obsLayer.width !== w || obsLayer.height !== h;
    if (resized) {
        obsLayer.width = obsPrevious.width = w;
        obsLayer.height = obsPrevious.height = h;
    }
    const g = obsLayer.getContext('2d');
    const previous = obsPrevious.getContext('2d');
    // Keep a short fading history to soften changes without delaying the foreground.
    if (!resized) {
        previous.setTransform(1, 0, 0, 1, 0, 0);
        previous.clearRect(0, 0, w, h);
        previous.drawImage(obsLayer, 0, 0);
    }
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.clearRect(0, 0, w, h);
    if (!resized) {
        g.globalAlpha = .25;
        g.drawImage(obsPrevious, 0, 0);
        g.globalAlpha = 1;
    }
    g.setTransform(ratio, 0, 0, ratio, 0, 0);
    g.fillStyle = g.strokeStyle = '#080f1c';
    g.lineWidth = 2 * obsPadding;
    g.lineCap = g.lineJoin = 'round';
    // Each visible run or SVG primitive gets its own outline. Nearby outlines
    // naturally merge; distant objects no longer create one enormous hull.
    const shapes = obsCollectVisiblePoints(stage);
    // Batch the many raster runs into one stroke to keep updates inexpensive.
    g.beginPath();
    for (const shape of shapes) {
        if (shape.length !== 2) continue;
        g.moveTo(shape[0].x, shape[0].y);
        g.lineTo(shape[1].x, shape[1].y);
    }
    g.stroke();
    for (const shape of shapes) {
        if (!shape.length || shape.length === 2) continue;
        g.beginPath();
        g.moveTo(shape[0].x, shape[0].y);
        for (const point of shape.slice(1)) g.lineTo(point.x, point.y);
        if (shape.length > 2) {
            g.closePath();
            g.fill();
        }
        if (shape.length > 1) g.stroke();
        else {
            g.beginPath();
            g.arc(shape[0].x, shape[0].y, obsPadding, 0, 2 * Math.PI);
            g.fill();
        }
    }
    // Fade only the shadow near the capture boundary. The capture itself still
    // clips anything outside the stage, so keep the foreground inside the frame.
    g.globalCompositeOperation = 'destination-in';
    for (const horizontal of [true, false]) {
        const length = horizontal ? stage.width : stage.height;
        const edge = Math.min(.2, 18 / length);
        const fade = g.createLinearGradient(0, 0, horizontal ? length : 0, horizontal ? 0 : length);
        fade.addColorStop(0, 'rgba(0,0,0,.55)');
        fade.addColorStop(edge, 'black');
        fade.addColorStop(1 - edge, 'black');
        fade.addColorStop(1, 'rgba(0,0,0,.55)');
        g.fillStyle = fade;
        g.fillRect(0, 0, stage.width, stage.height);
    }
    g.globalCompositeOperation = 'source-over';
}
// === Frame scheduling and refresh ===
function obsGlowTick(t) {
    obsFrame = 0;
    if (!obsActive() || obsStrength === 0) {
        obsRemoveLayer();
        return;
    }
    // Canvas follows the actual rendered labels, glyphs and transitions; SVG layout reads are bounded.
    const interval = $('mapPanel').hidden && $('dimensionPanel').hidden ? 33 : 66;
    if (t - obsLast >= interval) {
        obsLast = t;
        try {
            obsDrawGlow();
        } catch {
            // Presentation effects are optional and cannot stop rendering.
        }
    }
    obsFrame = requestAnimationFrame(obsGlowTick);
}
function obsRefreshGlow() {
    if (!obsActive() || obsStrength === 0) {
        obsRemoveLayer();
        return;
    }
    if (!obsLayer) {
        obsLayer = document.createElement('canvas');
        obsLayer.id = 'obsReadabilityGlow';
        obsLayer.setAttribute('aria-hidden', 'true');
        obsStage.prepend(obsLayer);
        obsSampler = document.createElement('canvas');
        obsPrevious = document.createElement('canvas');
        obsSampleContext = obsSampler.getContext('2d', {willReadFrequently: true});
    }
    obsLayer.style.opacity = String(obsStrength);
    obsLayer.style.setProperty('--obs-feather', obsFeather + 'px');
    if (!obsFrame) obsFrame = requestAnimationFrame(obsGlowTick);
}
// === Presentation control bindings ===
// Bind optional presentation controls without affecting the regular renderer.
if (obsOpacity) {
    obsOpacity.value = String(Math.round(obsStrength * 100));
    obsOpacity.addEventListener('input', () => {
        obsStrength = Number(obsOpacity.value) / 100;
        obsRefreshGlow();
    });
}
if (obsSpread) {
    obsSpread.value = String(obsPadding);
    obsSpread.addEventListener('input', () => {
        obsPadding = Number(obsSpread.value);
        obsRefreshGlow();
    });
}
if (obsSoftness) {
    obsSoftness.value = String(obsFeather);
    obsSoftness.addEventListener('input', () => {
        obsFeather = Number(obsSoftness.value);
        if (obsPreset) obsPreset.value = 'custom';
        obsRefreshGlow();
    });
}
for (const control of [obsOpacity, obsSpread]) {
    control?.addEventListener('input', () => { if (obsPreset) obsPreset.value = 'custom'; });
}
if (obsPreset) {
    obsPreset.value = obsStrength === .94 && obsPadding === 34 && obsFeather === 16 ? 'balanced' : 'custom';
    obsPreset.addEventListener('change', () => {
        const preset = obsPresets[obsPreset.value];
        if (!preset) return;
        [obsStrength, obsPadding, obsFeather] = preset;
        if (obsOpacity) obsOpacity.value = String(Math.round(obsStrength * 100));
        if (obsSpread) obsSpread.value = String(obsPadding);
        if (obsSoftness) obsSoftness.value = String(obsFeather);
        obsRefreshGlow();
    });
}
obsToggle?.addEventListener('click', obsRefreshGlow);

// === Initial presentation setup ===
if (obsDedicated) {
    document.body.dataset.presentationDisplay = 'true';
    if (obsOptions.get('background') === 'opaque') {
        document.body.dataset.obsBackground = 'opaque';
    }
}
obsRefreshGlow();

