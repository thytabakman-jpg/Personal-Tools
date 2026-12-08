"""Bounded Pedagogy checks. Semantic observations remain host-supplied."""
from math import isfinite

ATLAS = {
    'chromatic': 'hue saturation chroma temperature harmony palette_geometry gamut semantic_colour',
    'photometric': 'lightness luminance brightness contrast adaptation simultaneous_contrast',
    'geometric': 'shape curvature corner_radius angle symmetry proportion orientation dimensionality topology',
    'optical': 'glow halo blur edge_softness edge_sharpness opacity diffusion focus',
    'material': 'texture gradient shading reflection highlight shadow elevation',
    'spatial': 'position alignment proximity scale spacing negative_space overlap depth layering',
    'typographic': 'typeface size weight line_length line_height letter_spacing case hierarchy',
    'temporal': 'speed rhythm acceleration duration transition timing direction animation_control reduced_motion',
    'compositional': 'balance repetition unity variety density visual_weight focal_point consistency',
    'semantic': 'identity magnitude midpoint category_order association symbolism state_encoding redundancy',
    'interaction': 'affordance navigation feedback discoverability control error_recovery responsiveness',
    'instructional': 'fidelity prior_knowledge objective scaffolding sequencing explanation examples representation retrieval retention transfer accessibility',
    'aesthetic': 'theme palette_identity atmosphere craftsmanship beauty coherence clutter',
}
DIMENSIONS = frozenset(f'{family}.{name}' for family, names in ATLAS.items() for name in names.split())
GATES = frozenset(('fidelity', 'accessibility', 'theme', 'beauty', 'clarity', 'clutter', 'functionality'))


def review_dimensions(reviews):
    """Return declared atlas coverage, not semantic or empirical certification."""
    if not isinstance(reviews, dict) or set(reviews) - DIMENSIONS:
        raise ValueError('UNKNOWN_DIMENSION_OR_INVALID_REVIEWS')
    covered, pending = [], []
    for key in sorted(DIMENSIONS):
        record = reviews.get(key, {})
        if not isinstance(record, dict):
            raise ValueError('INVALID_REVIEW')
        status = record.get('status', 'open')
        if status not in ('examined', 'not_applicable', 'open'):
            raise ValueError('INVALID_STATUS')
        if status != 'open' and not all(isinstance(record.get(k), str) and record[k].strip() for k in ('reason', 'evidence')):
            raise ValueError('REVIEW_WITNESS_REQUIRED')
        if status == 'examined' and not (isinstance(record.get('alternative'), str) and record['alternative'].strip()):
            raise ValueError('ALTERNATIVE_OR_RETENTION_REASON_REQUIRED')
        (pending if status == 'open' else covered).append(key)
    return {'status': 'OPEN' if pending else 'COVERED_RELATIVE', 'covered': tuple(covered), 'pending': tuple(pending)}


def regular_hues(count, rotation=0):
    """Equiangular hue candidates; not a harmony or perceptual-distance verdict."""
    if type(count) is not int or count < 1 or count > 360 or not isfinite(rotation):
        raise ValueError('INVALID_PALETTE')
    return tuple((rotation + i * 360 / count) % 360 for i in range(count))


def offset_hues(offsets, rotation=0):
    """Custom angular patterns, including analogous and split-complementary."""
    offsets = tuple(offsets)
    if not offsets or not isfinite(rotation) or not all(isfinite(x) for x in offsets):
        raise ValueError('INVALID_OFFSETS')
    return tuple((rotation + x) % 360 for x in offsets)


def contrast_ratio(a, b):
    """WCAG sRGB contrast for opaque, already composited RGB channel triples."""
    def luminance(rgb):
        rgb = tuple(rgb)
        if len(rgb) != 3 or not all(isfinite(x) and 0 <= x <= 1 for x in rgb):
            raise ValueError('INVALID_SRGB')
        linear = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
        return sum(x * w for x, w in zip(linear, (.2126, .7152, .0722)))
    x, y = sorted((luminance(a), luminance(b)))
    return (y + .05) / (x + .05)


def compare_design(gates, observations):
    """Noncompensatory protection; comparable host-supplied benefit coordinates."""
    if not isinstance(gates, dict) or set(gates) - GATES:
        raise ValueError('INVALID_GATES')
    failed, unknown = [], []
    for name in sorted(GATES):
        record = gates.get(name, {})
        if not isinstance(record, dict):
            raise ValueError('INVALID_GATE')
        state = record.get('status', 'open')
        if state not in ('pass', 'fail', 'open'):
            raise ValueError('INVALID_GATE_STATUS')
        if state != 'open' and not (isinstance(record.get('evidence'), str) and record['evidence'].strip()):
            raise ValueError('GATE_WITNESS_REQUIRED')
        if state == 'fail':
            failed.append(name)
        elif state == 'open':
            unknown.append(name)
    if failed or unknown:
        return {'status': 'REJECTED' if failed else 'OPEN', 'failed': tuple(failed), 'unknown': tuple(unknown)}
    if not observations:
        return {'status': 'OPEN', 'reason': 'COMPARABLE_OUTCOMES_REQUIRED'}
    changes = []
    for item in observations:
        if not isinstance(item, dict) or not isinstance(item.get('basis'), str) or not item['basis'].strip():
            raise ValueError('COMPARISON_BASIS_REQUIRED')
        a, b, direction = item.get('baseline'), item.get('candidate'), item.get('direction')
        if a is None or b is None:
            return {'status': 'OPEN', 'reason': 'MISSING_OUTCOME'}
        if direction not in ('higher', 'lower') or not all(isfinite(x) for x in (a, b)):
            raise ValueError('INVALID_OUTCOME')
        changes.append((b - a) if direction == 'higher' else (a - b))
    status = ('INCOMPARABLE' if min(changes) < 0 < max(changes) else
              'WORSE' if min(changes) < 0 else 'IMPROVED_RELATIVE' if max(changes) > 0 else 'EQUAL_RELATIVE')
    return {'status': status, 'changes': tuple(changes)}
