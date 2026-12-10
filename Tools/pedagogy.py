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
            'pending': pending, 'examined': tuple(k for k in covered if states[k] == 'examined'),
            'not_applicable': tuple(k for k in covered if states[k] == 'not_applicable'),
            'outside_scope': tuple(sorted(inventory - selected))}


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
    missing = False
    for item in observations:
        if not isinstance(item, dict) or not isinstance(item.get('basis'), str) or not item['basis'].strip():
            raise ValueError('COMPARISON_BASIS_REQUIRED')
        a, b, direction = item.get('baseline'), item.get('candidate'), item.get('direction')
        if direction not in ('higher', 'lower') or not all(x is None or _finite_number(x) for x in (a, b)):
            raise ValueError('INVALID_OUTCOME')
        if a is None or b is None:
            missing = True
            continue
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
    if missing:
        return {'status': 'OPEN', 'reason': 'MISSING_OUTCOME'}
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
        result = {'status': 'REJECTED' if failed else 'OPEN', 'failed': failed, 'unknown': unknown}
    else:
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


def review_population(*, basis, scopes, observations, groups=None, extra_dimensions=(), unit_bases=None):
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
    if unit_bases is not None and (not isinstance(unit_bases, dict) or set(unit_bases) != set(scopes)
            or any(not isinstance(v, str) or not v.strip() for v in unit_bases.values())):
        raise ValueError('POPULATION_UNIT_BASIS_MISMATCH')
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
        expected_basis = basis if unit_bases is None else unit_bases[unit]
        observation = observations.get(unit)
        if observation is None:
            freshness, reviews = 'missing', {}
        elif not isinstance(observation, dict) or not isinstance(observation.get('basis'), str) or not observation['basis'].strip() or not isinstance(observation.get('reviews'), dict):
            raise ValueError('INVALID_POPULATION_OBSERVATION')
        elif observation['basis'] != expected_basis:
            freshness, reviews = 'stale', {}
        else:
            freshness, reviews = 'current', observation['reviews']
        result = review_dimensions(reviews, scope=scope, extra_dimensions=extra)
        units[unit] = {'freshness': freshness, 'basis': expected_basis, 'covered': result['covered'],
                       'pending': result['pending'], 'examined': result['examined'],
                       'not_applicable': result['not_applicable']}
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


# Optional learning, colour and SVG analysis. No new mandatory gates.
REPRESENTATION_GRAMMARS = {
    'continuous': ('axis', 'curve', 'gradient', 'coordinate_plot'),
    'discrete': ('labelled_groups', 'matrix', 'regions'),
    'hierarchy': ('tree', 'nested_regions', 'indented_table'),
    'network': ('network', 'adjacency_matrix'),
    'temporal': ('timeline', 'sequence', 'small_multiples'),
    'causal': ('directed_graph', 'feedback_loop', 'sequence'),
    'cyclic': ('cycle', 'phase_plot'),
    'set': ('set_diagram', 'matrix', 'regions'),
    'multi_axis': ('coordinate_plot', 'small_multiples', 'matrix'),
    'comparison': ('aligned_table', 'small_multiples', 'dot_plot'),
    'part_whole': ('nested_regions', 'stacked_bar', 'labelled_parts'),
    'tradeoff': ('coordinate_plot', 'matrix', 'small_multiples'),
}
EVIDENCE_KINDS = frozenset(('theory', 'prediction', 'measurement', 'simulation',
                            'learner_outcome', 'preference', 'render', 'interaction'))
LEARNING_RELATIONS = frozenset(('prerequisite', 'part_of', 'contrasts', 'causes',
                                'example_of', 'misconception_of', 'applies_to', 'related'))


def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def representation_candidates(relations):
    """Return optional visual grammars for declared knowledge structures."""
    if isinstance(relations, (str, bytes, dict)):
        raise ValueError('RELATION_COLLECTION_REQUIRED')
    relations = tuple(relations)
    if any(not isinstance(r, str) or r not in REPRESENTATION_GRAMMARS for r in relations):
        raise ValueError('UNKNOWN_KNOWLEDGE_STRUCTURE')
    return {r: REPRESENTATION_GRAMMARS[r] for r in dict.fromkeys(relations)}


def review_learning_object(*, object_id, basis, concepts, relations=(), objective=None,
                           learner=None, structures=(), evidence=()):
    """Localize declared knowledge and evidence, never infer educational success.

    Relations are (source, type, target) triples over declared concept IDs.
    Evidence records carry kind, source, basis and claim; a current record is
    not an independent verification or causal result.
    """
    if not _nonblank(object_id) or not _nonblank(basis) or isinstance(concepts, (str, bytes, dict)):
        raise ValueError('LEARNING_OBJECT_IDENTITY_REQUIRED')
    concepts = tuple(concepts)
    if not concepts or not all(_nonblank(c) for c in concepts) or len(set(concepts)) != len(concepts):
        raise ValueError('UNIQUE_CONCEPT_IDS_REQUIRED')
    nodes = set(concepts)
    edges = []
    for edge in relations:
        if (not isinstance(edge, (tuple, list)) or len(edge) != 3
                or not all(_nonblank(v) for v in edge)
                or edge[0] not in nodes or edge[2] not in nodes or edge[1] not in LEARNING_RELATIONS):
            raise ValueError('INVALID_LEARNING_RELATION')
        edges.append(tuple(edge))
    if len(set(edges)) != len(edges):
        raise ValueError('DUPLICATE_LEARNING_RELATION')
    for value in (objective, learner):
        if value is not None and not _nonblank(value):
            raise ValueError('INVALID_LEARNING_CONTEXT')
    current, stale = [], []
    for record in evidence:
        if (not isinstance(record, dict) or not all(_nonblank(record.get(k))
                for k in ('kind', 'source', 'basis', 'claim')) or record['kind'] not in EVIDENCE_KINDS):
            raise ValueError('INVALID_LEARNING_EVIDENCE')
        row = {k: record[k] for k in ('kind', 'source', 'basis', 'claim')}
        (current if row['basis'] == basis else stale).append(row)
    pending = tuple(k for k, v in (('objective', objective), ('learner', learner)) if v is None)
    connected = {n for a, _, b in edges for n in (a, b)}
    return {'status': 'OPEN' if pending or not current else 'DECLARED_RELATIVE',
            'object_id': object_id, 'basis': basis, 'concepts': concepts, 'relations': tuple(edges),
            'objective': objective, 'learner': learner, 'pending_context': pending,
            'unconnected_concepts': tuple(c for c in concepts if c not in connected),
            'representation_candidates': representation_candidates(structures),
            'current_evidence': tuple(current), 'stale_evidence': tuple(stale),
            'evidence_kinds': tuple(sorted({r['kind'] for r in current})),
            'learner_validation': 'HOST_REVIEW_REQUIRED' if any(r['kind'] == 'learner_outcome'
                for r in current) else 'OPEN',
            'limitation': 'declared evidence only; no semantic or empirical certification'}


def _oklab_to_linear_rgb(lightness, a, b):
    l = (lightness + .3963377774*a + .2158037573*b)**3
    m = (lightness - .1055613458*a - .0638541728*b)**3
    s = (lightness - .0894841775*a - 1.2914855480*b)**3
    return (4.0767416621*l - 3.3077115913*m + .2309699292*s,
            -1.2684380046*l + 2.6097574011*m - .3413193965*s,
            -.0041960863*l - .7034186147*m + 1.7076147010*s)


def oklch_candidate(lightness, chroma, hue, *, fit=False):
    """Generate an sRGB candidate; optional bounded constant-L/h chroma reduction.

    Out-of-gamut inputs are reported, not silently clipped. Fit finds a feasible
    radial candidate by bounded search; it is not a global maximality proof or
    a CSS gamut mapping implementation.
    """
    from math import cos, sin, radians
    if (not _finite_number(lightness) or not 0 <= lightness <= 1
            or not _finite_number(chroma) or not 0 <= chroma <= 1
            or not (_finite_number(hue) or (hue is None and chroma <= 1e-7)) or type(fit) is not bool):
        raise ValueError('INVALID_OKLCH_CANDIDATE')
    hue = 0 if hue is None else hue % 360
    angle = radians(hue)
    def linear(c):
        return _oklab_to_linear_rgb(lightness, c*cos(angle), c*sin(angle))
    def feasible(rgb):
        return all(-1e-7 <= v <= 1+1e-7 for v in rgb)
    used = chroma
    requested = linear(chroma)
    in_gamut = feasible(requested)
    if not in_gamut:
        if not fit:
            return {'status': 'OUT_OF_GAMUT', 'requested': (lightness, chroma, hue), 'srgb': None}
        lo, hi = 0., float(chroma)
        for _ in range(32):
            mid = (lo+hi)/2
            if feasible(linear(mid)):
                lo = mid
            else:
                hi = mid
        used = lo
    def encode(v):
        v = min(1., max(0., v))  # numerical tolerance only
        return 12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055
    return {'status': 'IN_GAMUT' if in_gamut else 'CHROMA_REDUCED',
            'requested': (lightness, chroma, hue), 'used': (lightness, used, hue),
            'srgb': tuple(encode(v) for v in linear(used))}


def composite_srgb(foreground, background, alpha):
    """Normal source-over of a translucent sRGB foreground on opaque sRGB."""
    foreground, background = tuple(foreground), tuple(background)
    _linear_rgb(foreground)
    _linear_rgb(background)
    if not _finite_number(alpha) or not 0 <= alpha <= 1:
        raise ValueError('INVALID_ALPHA')
    return tuple(alpha*f+(1-alpha)*b for f, b in zip(foreground, background))


def review_palette_roles(*, modes, comparisons=(), role_links=()):
    """Inspect explicit semantic role pairings in each rendered colour mode.

    Comparisons are (foreground role, background role, use) where use is
    normal_text, large_text or non_text. Role links compare role identities
    by declared pair, not by assumed hue ordering or learner perception.
    Missing roles remain open. No universal minimum separation is imposed.
    """
    if not isinstance(modes, dict) or not modes:
        raise ValueError('PALETTE_MODES_REQUIRED')
    comparisons, role_links = tuple(comparisons), tuple(role_links)
    for entry in comparisons:
        if (not isinstance(entry, (list, tuple)) or len(entry) != 3
                or not all(_nonblank(v) for v in entry)
                or entry[2] not in ('normal_text', 'large_text', 'non_text')):
            raise ValueError('INVALID_PALETTE_COMPARISON')
    for entry in role_links:
        if not isinstance(entry, (list, tuple)) or len(entry) != 2 or not all(_nonblank(v) for v in entry):
            raise ValueError('INVALID_PALETTE_ROLE_LINK')
    reports = {}
    for mode, roles in modes.items():
        if not _nonblank(mode) or not isinstance(roles, dict) or not roles:
            raise ValueError('INVALID_PALETTE_MODE')
        colours = {}
        for role, rgb in roles.items():
            if not _nonblank(role):
                raise ValueError('INVALID_PALETTE_ROLE')
            rgb = tuple(rgb)
            _linear_rgb(rgb)
            colours[role] = rgb
        contrast, distances = [], []
        for fg, bg, use in comparisons:
            result = (contrast_assessment(colours[fg], colours[bg],
                      large_text=use == 'large_text', non_text=use == 'non_text')
                      if fg in colours and bg in colours else None)
            contrast.append({'roles': (fg, bg), 'use': use, 'assessment': result})
        for a, b in role_links:
            distance = perceptual_distance(colours[a], colours[b]) if a in colours and b in colours else None
            distances.append({'roles': (a, b), 'distance': distance})
        reports[mode] = {'contrast': tuple(contrast), 'role_distances': tuple(distances),
                         'roles': tuple(sorted(colours))}
    union = set().union(*(set(r['roles']) for r in reports.values()))
    return {'modes': reports,
            'missing_mode_roles': {mode: tuple(sorted(union-set(r['roles']))) for mode,r in reports.items()},
            'limitation': 'declared pair checks only; semantic identity, gradients, CVD, actual rendering and learning remain host-reviewed'}


def inspect_svg(source, *, concept_elements=None):
    """Bounded XML structural inspection of SVG source, not a sanitizer or renderer.

    concept_elements optionally maps concept IDs to element IDs. It tests
    declared coverage, not whether a shape faithfully communicates a concept.
    """
    import re
    from xml.etree import ElementTree as ET
    if not isinstance(source, str) or len(source) > 256000 or not source.strip():
        raise ValueError('SVG_SOURCE_REQUIRED_OR_TOO_LARGE')
    if re.search(r'<!\s*(?:DOCTYPE|ENTITY)', source, re.I):
        raise ValueError('SVG_DTD_OR_ENTITY_DECLARATION_NOT_ADMITTED')
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        raise ValueError('INVALID_SVG_XML') from exc
    def local(name):
        return name.rsplit('}', 1)[-1]
    if root.tag not in ('svg', '{http://www.w3.org/2000/svg}svg'):
        raise ValueError('SVG_ROOT_REQUIRED')
    elements = list(root.iter())
    if len(elements) > 10000:
        raise ValueError('SVG_ELEMENT_LIMIT')
    ids, duplicates, refs, external, active = set(), set(), set(), [], []
    for element in elements:
        tag = local(element.tag)
        identifier = element.get('id')
        if identifier:
            if identifier in ids:
                duplicates.add(identifier)
            ids.add(identifier)
        if tag in ('script', 'foreignObject', 'style', 'animate', 'animateMotion', 'animateTransform', 'set'):
            active.append(tag)
        for key, value in element.attrib.items():
            name = local(key)
            if name.lower().startswith('on'):
                active.append(name)
            if name == 'href':
                if value.startswith('#'):
                    refs.add(value[1:])
                elif value:
                    external.append(value)
            if name in ('aria-labelledby', 'aria-describedby'):
                refs.update(value.split())
            for match in re.findall(r'url\(\s*([^)]*?)\s*\)', value, re.I):
                target = match.strip().strip('"').strip("'")
                if target.startswith('#'):
                    refs.add(target[1:])
                elif target:
                    external.append(target)
    raw = root.get('viewBox', '')
    try:
        viewbox = tuple(float(x) for x in re.split(r'[\s,]+', raw.strip()))
    except ValueError:
        viewbox = ()
    valid = len(viewbox) == 4 and all(isfinite(x) for x in viewbox) and min(viewbox[2:]) > 0
    if concept_elements is not None and (not isinstance(concept_elements, dict)
            or any(not _nonblank(k) or not _nonblank(v) for k,v in concept_elements.items())):
        raise ValueError('INVALID_SVG_CONCEPT_MAPPING')
    mapping = concept_elements or {}
    missing = tuple(sorted(k for k,v in mapping.items() if v not in ids))
    return {'viewbox_valid': valid, 'element_count': len(elements),
            'duplicate_ids': tuple(sorted(duplicates)), 'unresolved_references': tuple(sorted(refs-ids)),
            'external_references': tuple(sorted(set(external))), 'active_or_style_features': tuple(sorted(set(active))),
            'title_present': any(local(e.tag) == 'title' and ''.join(e.itertext()).strip() for e in root),
            'description_present': any(local(e.tag) == 'desc' and ''.join(e.itertext()).strip() for e in root),
            'text_element_count': sum(local(e.tag) == 'text' for e in elements),
            'mapped_concepts': tuple(sorted(mapping)), 'missing_concept_elements': missing,
            'limitation': 'bounded source inspection only; CSS, clipping, text extents, security, visual and semantic quality require separate review'}



def review_palette_collection(*, reference_roles, objects):
    """Compare declared role swatches across related objects in one named mode.

    The caller selects a shared palette/theme and supplies rendered swatches.
    Missing roles are reported as inventory gaps, not universal requirements.
    """
    def admit(roles):
        if not isinstance(roles, dict) or not roles:
            raise ValueError('ROLE_MAP_REQUIRED')
        result = {}
        for key, value in roles.items():
            if not _nonblank(key):
                raise ValueError('INVALID_ROLE_ID')
            rgb = tuple(value)
            _linear_rgb(rgb)
            result[key] = rgb
        return result
    ref = admit(reference_roles)
    if not isinstance(objects, dict) or not objects:
        raise ValueError('PALETTE_OBJECTS_REQUIRED')
    reports = {}
    for key, roles in objects.items():
        if not _nonblank(key):
            raise ValueError('INVALID_PALETTE_OBJECT_ID')
        actual = admit(roles)
        shared = set(ref) & set(actual)
        reports[key] = {'role_distance': {r: perceptual_distance(ref[r],actual[r]) for r in sorted(shared)},
                        'missing_reference_roles': tuple(sorted(set(ref)-set(actual))),
                        'additional_roles': tuple(sorted(set(actual)-set(ref)))}
    return {'objects': reports, 'reference_roles': tuple(sorted(ref)),
            'limitation': 'one declared mode; role distances are observations, not design verdicts'}


def sample_gradient_contrast(stops, foreground, background, *, samples=33,
                             foreground_alpha=1, large_text=False, non_text=False):
    """Sample an explicit sRGB gradient over opaque background, not a bound.

    Stops are (position, RGB, alpha), strictly ordered from 0 to 1. RGB
    interpolation is premultiplied encoded sRGB; other CSS modes are external.
    Sample every stop and a regular grid, including endpoints.
    """
    if type(samples) is not int or not 2 <= samples <= 1001:
        raise ValueError('INVALID_GRADIENT_SAMPLE_COUNT')
    foreground, background = tuple(foreground), tuple(background)
    composite_srgb(foreground, background, foreground_alpha)
    stops = tuple(stops)
    if not 2 <= len(stops) <= 1001:
        raise ValueError('INVALID_GRADIENT_STOP_COUNT')
    normalized = []
    for stop in stops:
        if not isinstance(stop, (tuple, list)) or len(stop) != 3:
            raise ValueError('INVALID_GRADIENT_STOP')
        pos, rgb, alpha = stop
        if not _finite_number(pos) or not 0 <= pos <= 1:
            raise ValueError('INVALID_GRADIENT_POSITION')
        rgb = tuple(rgb)
        composite_srgb(rgb, background, alpha)
        normalized.append((pos, rgb, alpha))
    if (normalized[0][0] != 0 or normalized[-1][0] != 1
            or any(a[0] >= b[0] for a,b in zip(normalized,normalized[1:]))):
        raise ValueError('GRADIENT_POSITIONS_MUST_STRICTLY_SPAN_UNIT_INTERVAL')
    positions = sorted({i/(samples-1) for i in range(samples)} | {p for p,_,_ in normalized})
    rows, index = [], 0
    for pos in positions:
        while index < len(normalized)-2 and pos > normalized[index+1][0]:
            index += 1
        a, b = normalized[index:index+2]
        t = (pos-a[0])/(b[0]-a[0])
        alpha = (1-t)*a[2]+t*b[2]
        premult = tuple((1-t)*x*a[2]+t*y*b[2] for x,y in zip(a[1],b[1]))
        bg = tuple(min(1., max(0., x+(1-alpha)*y)) for x,y in zip(premult,background))
        fg = composite_srgb(foreground,bg,foreground_alpha)
        result = contrast_assessment(fg,bg,large_text=large_text,non_text=non_text)
        rows.append({'position':pos,'ratio':result['ratio'],'passes':result['passes']})
    worst = min(rows,key=lambda r:r['ratio'])
    return {'samples':tuple(rows),'minimum_sample':worst,'all_samples_pass':all(r['passes'] for r in rows),
            'limitation':'sampled encoded-sRGB interpolation only; not continuous minimum or actual render conformance'}


def review_svg_layout(*, basis, viewport, boxes, check_pairs=()):
    """Check host-measured bounds in one common rendered coordinate system.

    Boxes are (x, y, width, height). Only nominated pairs are checked for
    overlap so deliberate containment/overlays are not indiscriminately flagged.
    Missing nominated boxes remain open; bounds do not prove clipping/visibility.
    """
    def box(value, positive=False):
        if (not isinstance(value, (tuple,list)) or len(value) != 4
                or not all(_finite_number(v) and abs(v) <= 1e12 for v in value)
                or min(value[2:]) < 0 or (positive and min(value[2:]) <= 0)):
            raise ValueError('INVALID_LAYOUT_BOX')
        return tuple(value)
    if not _nonblank(basis) or not isinstance(boxes,dict) or not boxes:
        raise ValueError('LAYOUT_BASIS_AND_BOXES_REQUIRED')
    vx,vy,vw,vh = box(viewport,positive=True)
    measured = {}
    for key, value in boxes.items():
        if not _nonblank(key):
            raise ValueError('INVALID_LAYOUT_ELEMENT_ID')
        measured[key] = box(value)
    overflow = {}
    for key,(x,y,w,h) in measured.items():
        margins = (max(0,vx-x),max(0,vy-y),max(0,x+w-vx-vw),max(0,y+h-vy-vh))
        if any(margins):
            overflow[key] = margins  # left, top, right, bottom
    pairs = []
    for pair in check_pairs:
        if (not isinstance(pair,(tuple,list)) or len(pair)!=2 or not all(_nonblank(v) for v in pair)
                or pair[0]==pair[1]):
            raise ValueError('INVALID_LAYOUT_PAIR')
        a,b=pair
        if a not in measured or b not in measured:
            area=None
        else:
            x,y,w,h=measured[a]
            u,v,s,t=measured[b]
            area=max(0,min(x+w,u+s)-max(x,u))*max(0,min(y+h,v+t)-max(y,v))
        pairs.append({'elements':(a,b),'intersection_area':area})
    return {'basis':basis,'viewport':(vx,vy,vw,vh),'outside_viewport':overflow,
            'pair_intersections':tuple(pairs),
            'limitation':'host-supplied axis-aligned bounds only; not a rendering, clipping or semantic verdict'}
