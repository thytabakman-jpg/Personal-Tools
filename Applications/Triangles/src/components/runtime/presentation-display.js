/*
 * AI architecture map: runtime/presentation-display.js
 * Purpose: Optional OBS visual presentation layer.
 * Change routes: opacity (obsStrength / glow), spread (obsPadding / spread),
 * colour and silhouette (obsDrawGlow), feathering (obsRefreshGlow and
 * ../styles/presentation.css #obsReadabilityGlow), and controls (bottom of file).
 * Flow: obsRefreshGlow checks obsActive and schedules obsGlowTick; the tick
 * calls obsDrawGlow -> obsCollectVisiblePoints -> canvas or SVG sampling.
 * Dependencies: geometry.js supplies shared raster occupancy; stage canvas and Full Map SVG supply visible geometry.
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
function obsAlphaBounds(rgba, w, h, rect) {
    const result = [];
    forEachAlphaSpan(rgba, w, h, 5, (y, left, right) => {
        // Include the whole sampled pixel, including faint antialiased label edges.
        const top = rect.y + y * rect.h / h;
        const bottom = rect.y + (y + 1) * rect.h / h;
        for (const x of [left, right]) {
            const px = rect.x + x * rect.w / w;
            result.push({x: px, y: top}, {x: px, y: bottom});
        }
    });
    return result;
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
// Opacity is a 0-1 fraction; the on-screen control displays it as a percentage.
let obsStrength = obsNumber('glow', .94, 0, 1);
// Spread is stage-space padding in pixels around the visible silhouette.
let obsPadding = obsNumber('spread', 34, 8, 90);
// Mutable presentation lifecycle: overlay, raster sampler, and frame scheduling.
let obsLayer = null, obsSampler = null, obsSampleContext = null;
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
    const points = [];
    const visibilityCache = new Map();
    for (const el of root.querySelectorAll('polygon,polyline,line,path,circle,ellipse,rect,text,iframe,img,h3,p')) {
        if (el.closest('defs,mask,clipPath,marker,pattern,symbol') || !obsVisible(el, root, visibilityCache)) continue;
        points.push(...obsElementPoints(el, stage));
    }
    return points;
}
function obsCanvasPoints(stage) {
    const r = C.getBoundingClientRect();
    if (!C.width || !C.height || !r.width || !r.height || !obsVisible(C, obsStage)) return [];
    // Read only a small independent alpha mask; no full-resolution readback or renderer changes.
    // Sample at 144 pixels on the longest side to keep readback bounded; small sources are enlarged.
    const factor = 144 / Math.max(r.width, r.height);
    const w = Math.max(1, Math.round(r.width * factor));
    const h = Math.max(1, Math.round(r.height * factor));
    if (obsSampler.width !== w || obsSampler.height !== h) {
        obsSampler.width = w;
        obsSampler.height = h;
    }
    obsSampleContext.clearRect(0, 0, w, h);
    obsSampleContext.drawImage(C, 0, 0, w, h);
    return obsAlphaBounds(obsSampleContext.getImageData(0, 0, w, h).data, w, h, {
        x: r.left - stage.left, y: r.top - stage.top, w: r.width, h: r.height
    });
}
// === Glow rendering ===
// Collect visible primitives independently of painting the presentation glow.
function obsCollectVisiblePoints(stage) {
    const map = $('mapPanel'), detail = $('dimensionPanel');
    if (!map.hidden) return obsSvgPoints($('mapSvg'), stage);
    let points = [];
    try {
        points = obsCanvasPoints(stage);
    } catch {
        // A restricted canvas never interrupts the native renderer.
    }
    if (!detail.hidden) points.push(...obsSvgPoints(detail, stage));
    return points;
}
function obsDrawGlow() {
    const stage = obsStage.getBoundingClientRect();
    if (!stage.width || !stage.height) return;
    // Cap the overlay's longest side at 320 pixels; CSS feathering softens it.
    const ratio = Math.min(1, 320 / Math.max(stage.width, stage.height));
    const w = Math.max(1, Math.round(stage.width * ratio));
    const h = Math.max(1, Math.round(stage.height * ratio));
    if (obsLayer.width !== w || obsLayer.height !== h) {
        obsLayer.width = w;
        obsLayer.height = h;
    }
    const g = obsLayer.getContext('2d');
    g.setTransform(ratio, 0, 0, ratio, 0, 0);
    g.clearRect(0, 0, stage.width, stage.height);
    const points = obsCollectVisiblePoints(stage);
    const hull = projectedHull(points.map(point => ({
        x: clamp(point.x, 0, stage.width),
        y: clamp(point.y, 0, stage.height)
    })));
    if (!hull.length) return;
    // Dark blue-black keeps the foreground legible against an OBS scene.
    g.fillStyle = '#080f1c';
    g.strokeStyle = '#080f1c';
    g.lineWidth = 2 * obsPadding;
    g.lineCap = 'round';
    g.lineJoin = 'round';
    g.beginPath();
    g.moveTo(hull[0].x, hull[0].y);
    for (const point of hull.slice(1)) g.lineTo(point.x, point.y);
    if (hull.length > 2) {
        g.closePath();
        g.fill();
    }
    if (hull.length > 1) {
        g.stroke();
    } else {
        g.beginPath();
        g.arc(hull[0].x, hull[0].y, obsPadding, 0, 2 * Math.PI);
        g.fill();
    }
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
        obsSampleContext = obsSampler.getContext('2d', {willReadFrequently: true});
    }
    obsLayer.style.opacity = String(obsStrength);
    obsLayer.style.setProperty('--obs-feather', Math.max(8, obsPadding * .46) + 'px');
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
obsToggle?.addEventListener('click', obsRefreshGlow);

// === Initial presentation setup ===
if (obsDedicated) {
    document.body.dataset.presentationDisplay = 'true';
    if (obsOptions.get('background') === 'opaque') {
        document.body.dataset.obsBackground = 'opaque';
    }
}
obsRefreshGlow();

