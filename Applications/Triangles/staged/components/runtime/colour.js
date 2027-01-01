/*
 * Triangle stage colour conversion and gradient-stop cache.
 *
 * Entry points:
 * - rgbLab(hex): decode a six-digit sRGB colour to OKLab.
 * - labHex([L,a,b]): encode OKLab to displayable sRGB, reducing out-of-gamut chroma.
 * - gradientStops(a,b): return five cached perceptually interpolated stops.
 *
 * Dependencies and consumers:
 * - Loaded in the shared Triangle script scope in manifest order.
 * - geometry.js and map.js consume gradientStops for matching Canvas/SVG edges.
 * - paletteMode selects the active palette; the actual palette data lives in
 *   model/palettes.js, not in this conversion module.
 *
 * Keep the interpolation, cache keys, channel rounding and gamut recursion
 * unchanged: they are part of the rendered colour contract.
 */
/* ===== runtime/colour.js ===== */
let paletteMode = 'anchored';
const gradientCache = new Map(), surfaceCache = new Map();
function rgbLab(hex) {
    // Decode the normalized sRGB channels into linear light before the OKLab matrices.
    const normalizedSRGB = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255);
    const rgb = normalizedSRGB.map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4);
    const [r, g, b] = rgb, l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
    return [.2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .808675766 * s];
}
// OKLab matrices are rounded; tolerate sub-millionth linear RGB reconstruction error.
const OKLAB_GAMUT_EPSILON = 1e-6;
function labHex([L, a, b]) {
    const l = (L + .3963377774 * a + .2158037573 * b) ** 3, m = (L - .1055613458 * a - .0638541728 * b) ** 3, s = (L - .0894841775 * a - 1.291485548 * b) ** 3;
    const rgb = [4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.707614701 * s];
    const outsideGamut = rgb.some(v => v < -OKLAB_GAMUT_EPSILON || v > 1 + OKLAB_GAMUT_EPSILON);
    // Contract chroma by 5% at fixed lightness and hue until the gamut guard admits it.
    if (outsideGamut && Math.hypot(a, b) > 1e-6)
        return labHex([L, a * .95, b * .95]);
    // Encode linear light, clamp to the display interval, then quantize to 8 bits.
    return '#' + rgb.map(v => {
        const encodedSRGB = v <= .0031308 ? 12.92 * v : 1.055 * v ** (1 / 2.4) - .055;
        const clampedChannel = Math.max(0, Math.min(1, encodedSRGB));
        return Math.round(255 * clampedChannel).toString(16).padStart(2, '0');
    }).join('');
}
function gradientStops(a, b) {
    const key = a + '|' + b;
    if (!gradientCache.has(key)) {
        const A = rgbLab(a), B = rgbLab(b);
        // Interpolate along the OKLab segment A + t(B - A), not the encoded RGB segment.
        const interpolateLab = t => A.map((v, i) => v + (B[i] - v) * t);
        gradientCache.set(key, [0, .25, .5, .75, 1].map(t => labHex(interpolateLab(t))));
    }
    return gradientCache.get(key);
}


