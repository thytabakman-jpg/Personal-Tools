"""Bounded Pedagogy checks. Semantic observations remain host-supplied."""
from math import isfinite, hypot, atan2, degrees
from fractions import Fraction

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


def _dimension_states(reviews, dimensions):
    """Validate declared review evidence separately from coverage reporting."""
    if not isinstance(reviews, dict) or set(reviews) - dimensions:
        raise ValueError('UNKNOWN_DIMENSION_OR_INVALID_REVIEWS')
    states = {}
    for key in sorted(dimensions):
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
        states[key] = status
    return states


def review_dimensions(reviews, *, extra_dimensions=(), scope=None):
    """Coverage relative to the chosen inventory, not empirical certification."""
    extra = tuple(extra_dimensions)
    if any(not isinstance(k, str) or not k.strip() or '.' not in k for k in extra):
        raise ValueError('INVALID_DIMENSION_ID')
    inventory = DIMENSIONS | frozenset(extra)
    selected = inventory if scope is None else frozenset(scope)
    if not selected <= inventory or not selected:
        raise ValueError('INVALID_REVIEW_SCOPE')
    states = _dimension_states(reviews, selected)
    covered = tuple(k for k, state in states.items() if state != 'open')
    pending = tuple(k for k, state in states.items() if state == 'open')
    return {'status': 'OPEN' if pending else 'COVERED_RELATIVE', 'covered': covered,
            'pending': pending, 'outside_scope': tuple(sorted(inventory - selected))}


def _finite_number(x):
    return type(x) is int or (type(x) is float and isfinite(x))


def regular_hues(count, rotation=0):
    """Equiangular hue candidates; not a harmony or perceptual-distance verdict."""
    if type(count) is not int or count < 1 or count > 360 or not _finite_number(rotation):
        raise ValueError('INVALID_PALETTE')
    rotation %= 360
    return tuple((rotation + i * 360 / count) % 360 for i in range(count))


def offset_hues(offsets, rotation=0):
    """Custom angular patterns, including analogous and split-complementary."""
    offsets = tuple(offsets)
    if not offsets or not _finite_number(rotation) or not all(_finite_number(x) for x in offsets):
        raise ValueError('INVALID_OFFSETS')
    rotation %= 360
    return tuple((rotation + x % 360) % 360 for x in offsets)


def _linear_rgb(rgb):
    rgb = tuple(rgb)
    if len(rgb) != 3 or not all(_finite_number(x) and 0 <= x <= 1 for x in rgb):
        raise ValueError('INVALID_SRGB')
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb)


def contrast_ratio(a, b):
    """WCAG sRGB contrast for opaque, already composited RGB triples."""
    def luminance(rgb):
        return sum(x * w for x, w in zip(_linear_rgb(rgb), (.2126, .7152, .0722)))
    x, y = sorted((luminance(a), luminance(b)))
    return (y + .05) / (x + .05)


def _protection_states(gates, names):
    """Evaluate selected protections without choosing the design policy."""
    if not isinstance(gates, dict) or set(gates) - GATES:
        raise ValueError('INVALID_GATES')
    failed, unknown = [], []
    for name in sorted(names):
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
    return tuple(failed), tuple(unknown)


def _compare_outcomes(observations):
    if not observations:
        return {'status': 'OPEN', 'reason': 'COMPARABLE_OUTCOMES_REQUIRED'}
    changes, exact_changes = [], []
    for item in observations:
        if not isinstance(item, dict) or not isinstance(item.get('basis'), str) or not item['basis'].strip():
            raise ValueError('COMPARISON_BASIS_REQUIRED')
        a, b, direction = item.get('baseline'), item.get('candidate'), item.get('direction')
        if a is None or b is None:
            return {'status': 'OPEN', 'reason': 'MISSING_OUTCOME'}
        if direction not in ('higher', 'lower') or not all(_finite_number(x) for x in (a, b)):
            raise ValueError('INVALID_OUTCOME')
        exact = Fraction(b) - Fraction(a)
        if direction == 'lower':
            exact = -exact
        exact_changes.append(exact)
        if exact.denominator == 1:
            changes.append(exact.numerator)
        else:
            try:
                approx = float(exact)
            except OverflowError:
                approx = None
            changes.append(approx if approx is not None and isfinite(approx) else str(exact))
    status = ('INCOMPARABLE' if min(exact_changes) < 0 < max(exact_changes) else
              'WORSE' if min(exact_changes) < 0 else 'IMPROVED_RELATIVE' if max(exact_changes) > 0 else 'EQUAL_RELATIVE')
    return {'status': status, 'changes': tuple(changes), 'exact_changes': tuple(map(str, exact_changes))}


def compare_design(gates, observations, *, protections=None):
    """Legacy strict mode if omitted; explicit empty selection is advisory mode.

    Only caller-selected protections block the comparison in explicit mode.
    Advisory concerns remain visible and do not imply authorization or evidence.
    """
    selected = GATES if protections is None else frozenset(protections)
    if not selected <= GATES:
        raise ValueError('UNKNOWN_PROTECTION')
    failed, unknown = _protection_states(gates, selected)
    if failed or unknown:
        return {'status': 'REJECTED' if failed else 'OPEN', 'failed': failed, 'unknown': unknown}
    result = _compare_outcomes(tuple(observations))
    if protections is not None:
        concerns, unresolved = _protection_states(gates, GATES - selected)
        result.update(advisory_failed=concerns, advisory_unknown=unresolved)
    return result


def recommend_design(gates, observations, *, protections=()):
    """Preferred flexible interface; only explicitly selected protections bind."""
    return compare_design(gates, observations, protections=protections)


def srgb_to_oklab(rgb):
    """Convert an in-gamut opaque sRGB triple to OKLab, D65."""
    r, g, b = _linear_rgb(rgb)
    l = (0.4122214708*r + 0.5363325363*g + 0.0514459929*b)**(1/3)
    m = (0.2119034982*r + 0.6806995451*g + 0.1073969566*b)**(1/3)
    s = (0.0883024619*r + 0.2817188376*g + 0.6299787005*b)**(1/3)
    return (0.2104542553*l + 0.7936177850*m - 0.0040720468*s,
            1.9779984951*l - 2.4285922050*m + 0.4505937099*s,
            0.0259040371*l + 0.7827717662*m - 0.8086757660*s)


def srgb_to_oklch(rgb):
    """Convert in-gamut opaque sRGB to OKLCH; neutral hue is undefined."""
    lightness, a, b = srgb_to_oklab(rgb)
    chroma = hypot(a, b)
    hue = None if chroma <= 1e-7 else degrees(atan2(b, a)) % 360
    return (lightness, chroma, hue)


def perceptual_distance(a, b):
    """OKLab Euclidean distance, not a guarantee of colour discrimination."""
    return hypot(*(x-y for x,y in zip(srgb_to_oklab(a),srgb_to_oklab(b))))


def contrast_assessment(foreground, background, *, large_text=False, non_text=False):
    """Apply the relevant WCAG contrast threshold to a precomposited sRGB pair.

    This checks only the supplied pair; it is not whole-interface conformance.
    """
    if type(large_text) is not bool or type(non_text) is not bool:
        raise ValueError('CONTRAST_USE_KIND_MUST_BE_BOOLEAN')
    ratio = contrast_ratio(foreground, background)
    threshold = 3.0 if large_text or non_text else 4.5
    criterion = 'WCAG_2_2_SC_1_4_11' if non_text else 'WCAG_2_2_SC_1_4_3'
    category = 'NON_TEXT' if non_text else 'LARGE_TEXT' if large_text else 'NORMAL_TEXT'
    return {'ratio': ratio, 'threshold': threshold, 'passes': ratio >= threshold,
            'criterion': criterion, 'category': category,
            'basis': 'opaque precomposited sRGB pair',
            'limitation': 'pairwise contrast only; not complete accessibility conformance'}


def palette_report(colours, background=None):
    """Report every pair's separation and optional background contrast."""
    colours = tuple(tuple(c) for c in colours)
    if not colours:
        raise ValueError('EMPTY_PALETTE')
    labs = tuple(srgb_to_oklab(c) for c in colours)
    pairs = tuple((i,j,hypot(*(x-y for x,y in zip(labs[i],labs[j]))))
                  for i in range(len(labs)) for j in range(i+1,len(labs)))
    contrast = None if background is None else tuple(contrast_ratio(c, background) for c in colours)
    return {'oklab': labs, 'oklch': tuple(srgb_to_oklch(c) for c in colours), 'pairwise_distances': pairs,
            'minimum_distance': min((p[2] for p in pairs),default=None),
            'background_contrast': contrast}


def review_population(*, basis, scopes, observations, groups=None, extra_dimensions=()):
    """Aggregate declared unit/dimension coverage without promoting observations to verdicts.

    Each observation contains its own basis and a review_dimensions mapping.
    Optional groups enable cross-unit opportunities to be located by support bin,
    module or other caller-defined grouping. Missing/stale observations stay open;
    even full coverage does not prove semantic correctness or learner outcomes.
    """
    from collections import Counter, defaultdict
    if not isinstance(basis, str) or not basis.strip() or not isinstance(scopes, dict) or not scopes:
        raise ValueError('POPULATION_BASIS_AND_SCOPE_REQUIRED')
    if not isinstance(observations, dict) or set(observations) - set(scopes):
        raise ValueError('POPULATION_OBSERVATION_OUTSIDE_SCOPE')
    if groups is not None and (not isinstance(groups, dict) or set(groups) != set(scopes)):
        raise ValueError('POPULATION_GROUP_SCOPE_MISMATCH')
    extra = tuple(extra_dimensions)
    totals, grouped, dimensions, units = Counter(), defaultdict(Counter), defaultdict(Counter), {}
    for unit, scope in scopes.items():
        if not isinstance(unit, str) or not unit.strip() or isinstance(scope, (str, bytes)):
            raise ValueError('INVALID_POPULATION_UNIT')
        scope = tuple(scope)
        if len(set(scope)) != len(scope):
            raise ValueError('DUPLICATE_POPULATION_DIMENSION')
        group = groups[unit] if groups is not None else 'all'
        if not isinstance(group, str) or not group.strip():
            raise ValueError('INVALID_POPULATION_GROUP')
        observation = observations.get(unit)
        if observation is None:
            freshness, reviews = 'missing', {}
        elif not isinstance(observation, dict) or not isinstance(observation.get('basis'), str) or not observation['basis'].strip() or not isinstance(observation.get('reviews'), dict):
            raise ValueError('INVALID_POPULATION_OBSERVATION')
        elif observation['basis'] != basis:
            freshness, reviews = 'stale', {}
        else:
            freshness, reviews = 'current', observation['reviews']
        result = review_dimensions(reviews, scope=scope, extra_dimensions=extra)
        units[unit] = {'freshness': freshness, 'covered': result['covered'], 'pending': result['pending']}
        totals['units'] += 1
        totals[freshness] += 1
        grouped[group]['units'] += 1
        grouped[group][freshness] += 1
        covered = set(result['covered'])
        for dimension in scope:
            state = 'covered' if dimension in covered else 'pending'
            totals[state] += 1
            grouped[group][state] += 1
            dimensions[dimension][state] += 1
    return {'status': 'OPEN' if totals['pending'] else 'COVERED_RELATIVE',
            'basis': basis, 'totals': dict(totals), 'groups': {k: dict(v) for k,v in grouped.items()},
            'dimensions': {k: dict(v) for k,v in dimensions.items()}, 'units': units,
            'limitation': 'declared population coverage only; semantic and empirical quality remain separate'}
