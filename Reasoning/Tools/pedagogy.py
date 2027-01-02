"""Optional instructional review, colour, SVG and learning-collection checks.

For orientation use capability_guide(); for the governing model and worked
examples see Documentation/Tool Specifications/Pedagogy Specification.md.
Native reports are evidence-relative; semantic judgments remain host-supplied.
"""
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
    # The extrema of the signed improvement vector determine its Pareto disposition.
    minimum_change, maximum_change = min(exact_changes), max(exact_changes)
    status = ('INCOMPARABLE' if minimum_change < 0 < maximum_change else
              'WORSE' if minimum_change < 0 else 'IMPROVED_RELATIVE' if maximum_change > 0 else 'EQUAL_RELATIVE')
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
            # Axis-aligned intersection is the product of the two clipped interval lengths.
            overlap_width = max(0, min(x+w, u+s) - max(x,u))
            overlap_height = max(0, min(y+h, v+t) - max(y,v))
            area = overlap_width * overlap_height
        pairs.append({'elements':(a,b),'intersection_area':area})
    return {'basis':basis,'viewport':(vx,vy,vw,vh),'outside_viewport':overflow,
            'pair_intersections':tuple(pairs),
            'limitation':'host-supplied axis-aligned bounds only; not a rendering, clipping or semantic verdict'}



def bound_gradient_contrast(stops, foreground, background, *, foreground_alpha=1,
                            large_text=False, non_text=False, tolerance=.01, max_splits=1024):
    """Numerical enclosure of the minimum under the declared encoded-sRGB model.

    Composited background and foreground channels are affine on each segment.
    Monotone channel linearization gives luminance intervals; their extrema
    bound the ratio. Subdivide the interval with smallest lower bound.
    Floating-point arithmetic is not a formal outward-rounded certificate.
    """
    from heapq import heappush, heappop
    if (not _finite_number(tolerance) or not 0 < tolerance <= 1
            or type(max_splits) is not int or not 0 <= max_splits <= 10000):
        raise ValueError('INVALID_CONTRAST_BOUND_BUDGET')
    stops = tuple((p,tuple(rgb),a) for p,rgb,a in stops)
    fg,bg = tuple(foreground),tuple(background)
    initial = sample_gradient_contrast(stops,fg,bg,samples=2,foreground_alpha=foreground_alpha,
                                       large_text=large_text,non_text=non_text)
    threshold = 3. if large_text or non_text else 4.5
    best = initial['minimum_sample']['ratio']
    best_position = initial['minimum_sample']['position']
    queue = []
    serial = 0
    weights = (.2126,.7152,.0722)
    def lum(rgb):
        return sum(w*v for w,v in zip(weights,_linear_rgb(rgb)))
    def luminance_range(a,b):
        return (lum(tuple(min(x,y) for x,y in zip(a,b))),
                lum(tuple(max(x,y) for x,y in zip(a,b))))
    def add(left,right,a,b):
        nonlocal serial,best,best_position
        fa,fb = composite_srgb(fg,a,foreground_alpha),composite_srgb(fg,b,foreground_alpha)
        al,ah = luminance_range(a,b)
        fl,fh = luminance_range(fa,fb)
        lower = max(1.,(al+.05)/(fh+.05),(fl+.05)/(ah+.05))
        # A small numerical margin is not a substitute for directed rounding.
        lower = max(1.,lower-1e-10)
        mid = (left+right)/2
        rgb = tuple((x+y)/2 for x,y in zip(a,b))
        ratio = contrast_ratio(composite_srgb(fg,rgb,foreground_alpha),rgb)
        if ratio < best:
            best,best_position = ratio,mid
        serial += 1
        heappush(queue,(lower,serial,left,right,a,b))
    for (left,a,aa),(right,b,ba) in zip(stops,stops[1:]):
        add(left,right,composite_srgb(a,bg,aa),composite_srgb(b,bg,ba))
    count=0
    while count < max_splits and best-queue[0][0] > tolerance:
        lower,_,left,right,a,b = heappop(queue)
        mid=(left+right)/2
        if mid==left or mid==right:
            heappush(queue,(lower,serial+1,left,right,a,b))
            break
        rgb=tuple((x+y)/2 for x,y in zip(a,b))
        add(left,mid,a,rgb)
        add(mid,right,rgb,b)
        count+=1
    lower=min(best,queue[0][0])
    status=('SAMPLE_FAIL' if best < threshold else
            'NUMERIC_BOUND_PASS' if lower >= threshold else 'OPEN')
    return {'status':status,'lower_estimate':lower,'upper_witness':best,
            'witness_position':best_position,'threshold':threshold,'gap':best-lower,
            'splits':count,'tolerance_reached':best-lower<=tolerance,
            'limitation':'numerical interval enclosure for declared model only; not directed-rounding proof or renderer certification'}


def compare_outcome_intervals(observations):
    """Robust Pareto comparison of supplied closed outcome intervals.

    Each record identifies an objective, common basis, direction and baseline
    and candidate bounds. Intervals describe admitted uncertainty, not inferred
    confidence levels. Exact rational arithmetic is used for admitted values.
    """
    def interval(v):
        if v is None:
            return None
        if (not isinstance(v,(tuple,list)) or len(v)!=2
                or not all(_finite_number(x) or type(x) is Fraction for x in v)):
            raise ValueError('INVALID_OUTCOME_INTERVAL')
        a,b=map(Fraction,v)
        if a>b:
            raise ValueError('REVERSED_OUTCOME_INTERVAL')
        return a,b
    results={}
    for row in observations:
        if (not isinstance(row,dict) or not all(_nonblank(row.get(k)) for k in ('objective','basis'))
                or row.get('direction') not in ('higher','lower') or row['objective'] in results):
            raise ValueError('INVALID_INTERVAL_OBJECTIVE')
        a,b=interval(row.get('baseline')),interval(row.get('candidate'))
        if a is None or b is None:
            bounds=None
        else:
            bounds=(b[0]-a[1],b[1]-a[0])
            if row['direction']=='lower':
                bounds=(-bounds[1],-bounds[0])
        results[row['objective']]={'basis':row['basis'],'bounds':bounds}
    values=[v['bounds'] for v in results.values()]
    if not values or any(v is None for v in values):
        status='OPEN'
    elif all(lo>=0 for lo,hi in values) and any(lo>0 for lo,hi in values):
        status='ROBUST_GAIN_RELATIVE'
    elif all(hi<=0 for lo,hi in values) and any(hi<0 for lo,hi in values):
        status='ROBUST_LOSS_RELATIVE'
    elif all(lo==hi==0 for lo,hi in values):
        status='EQUAL_RELATIVE'
    elif any(lo>0 for lo,hi in values) and any(hi<0 for lo,hi in values):
        status='ROBUST_TRADEOFF'
    else:
        status='OPEN'
    return {'status':status,'objectives':{k:{'basis':v['basis'],
                'delta_interval':None if v['bounds'] is None else tuple(map(str,v['bounds']))}
                for k,v in results.items()},
            'limitation':'conditional on supplied joint bounds and comparable bases; no causal or statistical inference'}


def review_learning_collection(*, objects, concept_relations=(), sequence=None, targets=()):
    """Graph-relative review of the instructional relationship across objects.

    objects maps stable object IDs to concept IDs; relations use typed concept
    triples (prerequisite source precedes dependent target). Sequence is optional
    and represents first presentation, not mastery. Missing targets remain visible.
    """
    if not isinstance(objects,dict) or not objects:
        raise ValueError('LEARNING_COLLECTION_REQUIRED')
    inventory={}
    for key,values in objects.items():
        if not _nonblank(key) or isinstance(values,(str,bytes,dict)):
            raise ValueError('INVALID_COLLECTION_OBJECT')
        values=tuple(values)
        if not values or not all(_nonblank(v) for v in values) or len(set(values))!=len(values):
            raise ValueError('INVALID_COLLECTION_CONCEPTS')
        inventory[key]=set(values)
    if isinstance(targets,(str,bytes,dict)):
        raise ValueError('TARGET_COLLECTION_REQUIRED')
    targets=tuple(targets)
    if not all(_nonblank(v) for v in targets):
        raise ValueError('INVALID_COLLECTION_TARGET')
    carriers={}
    for key,concepts in inventory.items():
        for concept in concepts:
            carriers.setdefault(concept,[]).append(key)
    if sequence is not None:
        if isinstance(sequence,(str,bytes,dict)):
            raise ValueError('INVALID_COLLECTION_SEQUENCE')
        sequence=tuple(sequence)
        if not all(_nonblank(v) for v in sequence) or len(set(sequence))!=len(sequence) or set(sequence)!=set(objects):
            raise ValueError('INVALID_COLLECTION_SEQUENCE')
        order={k:i for i,k in enumerate(sequence)}
    else:
        order=None
    edges=set()
    for edge in concept_relations:
        if (not isinstance(edge,(tuple,list)) or len(edge)!=3 or not all(_nonblank(v) for v in edge)
                or edge[1] not in LEARNING_RELATIONS):
            raise ValueError('INVALID_COLLECTION_RELATION')
        edge=tuple(edge)
        if edge in edges:
            raise ValueError('DUPLICATE_COLLECTION_RELATION')
        edges.add(edge)
    missing=set(targets)-set(carriers)
    rows=[]
    prereqs={}
    for a,r,b in sorted(edges):
        left,right=carriers.get(a,[]),carriers.get(b,[])
        missing.update(n for n in (a,b) if n not in carriers)
        if r=='prerequisite':
            prereqs.setdefault(a,set()).add(b)
        shared=set(left)&set(right)
        timing=None
        if r=='prerequisite' and order is not None and left and right:
            x,y=min(order[k] for k in left),min(order[k] for k in right)
            timing='EARLIER' if x<y else 'SAME_OBJECT' if x==y else 'LATER'
        rows.append({'relation':(a,r,b),'source_objects':tuple(sorted(left)),
                     'target_objects':tuple(sorted(right)),'shared_objects':tuple(sorted(shared)),
                     'sequence':timing})
    # A prerequisite cycle is a graph flag, not a pedagogical error by itself.
    cyclic=[]
    for node in sorted(prereqs):
        seen=set()
        pending=list(prereqs[node])
        while pending:
            n=pending.pop()
            if n in seen:
                continue
            seen.add(n)
            pending.extend(prereqs.get(n,()))
        if node in seen:
            cyclic.append(node)
    return {'concept_objects':{k:tuple(sorted(v)) for k,v in sorted(carriers.items())},
            'missing_concepts':tuple(sorted(missing)), 'relations':tuple(rows),
            'cyclic_prerequisites':tuple(cyclic),
            'limitation':'declared graph and first-presentation sequence only; no mastery, fidelity or automatic transfer verdict'}


def affected_learning_objects(*, dependencies, changed):
    """Reverse transitive closure of explicit object/context dependencies.

    dependencies maps dependent IDs to the IDs they depend on. The caller
    includes shared objectives, palettes, diagrams and evidence as nodes.
    Cycles terminate; absence of an edge is not proof of independence.
    """
    if not isinstance(dependencies,dict) or not dependencies or isinstance(changed,(str,bytes,dict)):
        raise ValueError('DEPENDENCY_MAP_REQUIRED')
    reverse={k:set() for k in dependencies}
    if not all(_nonblank(k) for k in reverse):
        raise ValueError('INVALID_DEPENDENCY_ID')
    for key,parents in dependencies.items():
        if isinstance(parents,(str,bytes,dict)):
            raise ValueError('INVALID_DEPENDENCY_LIST')
        for parent in parents:
            if not _nonblank(parent) or parent not in reverse:
                raise ValueError('UNDECLARED_DEPENDENCY')
            reverse[parent].add(key)
    changed=tuple(changed)
    if not all(_nonblank(k) and k in reverse for k in changed):
        raise ValueError('UNDECLARED_CHANGE')
    reached=set(changed)
    pending=list(reached)
    while pending:
        for node in reverse[pending.pop()]-reached:
            reached.add(node)
            pending.append(node)
    return {'affected':tuple(sorted(reached)), 'unchanged_in_graph':tuple(sorted(set(reverse)-reached)),
            'limitation':'closure of declared edges only; unseen dependencies remain open'}



def review_representation_bridges(*, basis, collection, witnesses=()):
    """Separate declared concept co-occurrence from witnessed relation presentation.

    A witness identifies a relation, its source and target object, the
    connecting mechanism, and its evidence/revision. A bridge may be within
    one object. This reports declared coverage, not the truth of the witness.
    """
    if not _nonblank(basis) or not isinstance(collection,dict) or not isinstance(collection.get('relations'),(list,tuple)):
        raise ValueError('BRIDGE_COLLECTION_REQUIRED')
    inventory={}
    for row in collection['relations']:
        if (not isinstance(row,dict) or not isinstance(row.get('relation'),(list,tuple))
                or len(row['relation'])!=3 or not all(_nonblank(v) for v in row['relation'])
                or row['relation'][1] not in LEARNING_RELATIONS):
            raise ValueError('INVALID_BRIDGE_RELATION')
        edge=tuple(row['relation'])
        if edge in inventory:
            raise ValueError('DUPLICATE_BRIDGE_RELATION')
        sides=[]
        for side in ('source_objects','target_objects'):
            values=row.get(side)
            if not isinstance(values,(list,tuple)) or not all(_nonblank(v) for v in values):
                raise ValueError('INVALID_BRIDGE_CARRIERS')
            sides.append(set(values))
        inventory[edge]=sides
    current={key:[] for key in inventory}
    stale={key:[] for key in inventory}
    for w in witnesses:
        if (not isinstance(w,dict) or not isinstance(w.get('relation'),(tuple,list))
                or len(w['relation'])!=3 or not all(_nonblank(x) for x in w['relation'])
                or not all(_nonblank(w.get(k)) for k in ('source_object','target_object','mechanism','evidence','basis'))):
            raise ValueError('INVALID_BRIDGE_WITNESS')
        key=tuple(w['relation'])
        if key not in inventory or w['source_object'] not in inventory[key][0] or w['target_object'] not in inventory[key][1]:
            raise ValueError('BRIDGE_WITNESS_OUTSIDE_CARRIERS')
        row={k:w[k] for k in ('source_object','target_object','mechanism','evidence','basis')}
        (current if w['basis']==basis else stale)[key].append(row)
    rows=[]
    for edge,(left,right) in sorted(inventory.items()):
        status=('MISSING_CARRIER' if not left or not right else
                'DECLARED_WITNESS' if current[edge] else 'OPEN')
        rows.append({'relation':edge,'status':status,'cooccurs':bool(left&right),
                     'current':tuple(current[edge]),'stale':tuple(stale[edge])})
    return {'basis':basis,'relations':tuple(rows),
            'open_relations':tuple(r['relation'] for r in rows if r['status']!='DECLARED_WITNESS'),
            'limitation':'declared bridge witnesses only; semantic correctness and learner comprehension remain open'}




def review_learning_journey(*, basis, parents, witnesses=()):
    """Audit both directions of each declared parent-child learning transition."""
    if not _nonblank(basis) or not isinstance(parents, dict) or not parents:
        raise ValueError('JOURNEY_INVENTORY_REQUIRED')
    for node, parent in parents.items():
        if not _nonblank(node) or (parent is not None and
                (not _nonblank(parent) or parent not in parents)):
            raise ValueError('INVALID_JOURNEY_PARENT')
    for node in parents:
        seen = set()
        while node is not None:
            if node in seen:
                raise ValueError('CYCLIC_JOURNEY')
            seen.add(node)
            node = parents[node]
    edges = {(a, b) for child, parent in parents.items() if parent is not None
             for a, b in ((parent, child), (child, parent))}
    current = {edge: [] for edge in edges}
    stale = {edge: [] for edge in edges}
    for witness in witnesses:
        if not isinstance(witness, dict) or not all(_nonblank(witness.get(k))
                for k in ('source', 'target', 'basis', 'mechanism', 'evidence')):
            raise ValueError('INVALID_JOURNEY_WITNESS')
        edge = (witness['source'], witness['target'])
        if edge not in edges:
            raise ValueError('UNDECLARED_JOURNEY_EDGE')
        (current if witness['basis'] == basis else stale)[edge].append(dict(witness))
    rows = tuple({'edge': edge, 'direction': 'DOWN' if parents[edge[1]] == edge[0] else 'UP',
                  'status': 'DECLARED_WITNESS' if current[edge] else 'OPEN',
                  'current': tuple(current[edge]), 'stale': tuple(stale[edge])}
                 for edge in sorted(edges))
    return {'basis': basis, 'transitions': rows,
            'open_transitions': tuple(r['edge'] for r in rows if r['status'] == 'OPEN'),
            'status': 'OPEN' if any(r['status'] == 'OPEN' for r in rows) else 'REVIEWED_RELATIVE',
            'limitation': 'declared hierarchy and directional witnesses only; continuity, rendering and learning remain unverified'}


def review_visual_distinctions(*, basis, encodings, distinctions):
    """Compare declared visual channels for explicitly selected concept pairs."""
    if not _nonblank(basis) or not isinstance(encodings, dict) or not encodings:
        raise ValueError('ENCODING_INVENTORY_REQUIRED')
    for obj, channels in encodings.items():
        if not _nonblank(obj) or not isinstance(channels, dict) or not all(
                _nonblank(k) and (v is None or _nonblank(v)) for k, v in channels.items()):
            raise ValueError('INVALID_VISUAL_ENCODING')
    rows, seen = [], set()
    for pair in distinctions:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not all(
                _nonblank(x) and x in encodings for x in pair) or pair[0] == pair[1]:
            raise ValueError('INVALID_VISUAL_DISTINCTION')
        edge = tuple(sorted(pair))
        if edge in seen:
            raise ValueError('DUPLICATE_VISUAL_DISTINCTION')
        seen.add(edge)
        a, b = (encodings[x] for x in edge)
        known = {k for k in a.keys() & b.keys() if a[k] is not None and b[k] is not None}
        different = tuple(sorted(k for k in known if a[k] != b[k]))
        shared = tuple(sorted(k for k in known if a[k] == b[k]))
        unknown = tuple(sorted((a.keys() | b.keys()) - known))
        status = ('DECLARED_DIFFERENCE' if different else 'OPEN' if unknown or not known
                  else 'DECLARED_COLLISION')
        rows.append({'pair': edge, 'different': different, 'shared': shared,
                     'unknown': unknown, 'status': status})
    if not rows:
        raise ValueError('DISTINCTIONS_REQUIRED')
    rows = tuple(sorted(rows, key=lambda row: row['pair']))
    return {'basis': basis, 'pairs': rows,
            'status': 'OPEN' if any(r['status'] != 'DECLARED_DIFFERENCE' for r in rows)
                      else 'REVIEWED_RELATIVE',
            'limitation': 'declared channel differences only; perceptibility and semantic fitness require independent evidence'}


# Optional task-oriented navigation. Each existing public operation has one
# primary teaching location; it may be useful in other contexts as well.
_CAPABILITY_GROUPS = (
    ('ai_research', 'Evaluate AI retrieval and research reasoning',
     ('review_ai_research','review_discriminating_probes'),
     'Revision-bound tasks, required source identifiers, measured trials and host-reviewed verdicts.',
     'Required evidence recall, judged retrieval precision, reported reasoning and context costs; no autonomous certification.'),
    ('orient', 'Understand what the learner needs and choose a representation',
     ('review_learning_object','representation_candidates','review_instructional_alignment'),
     'A learner objective, concept inventory and context; uncertainty may remain open.',
     'Declared relations and candidate visual grammars, not a generated lesson.'),
    ('review', 'Evaluate a design or compare alternatives',
     ('review_dimensions','review_population','compare_design','recommend_design','compare_outcome_intervals'),
     'Selected dimensions, observations, evidence bases and optional protections.',
     'Coverage or relative outcomes, not unconditional quality or permission to deploy.'),
    ('colour', 'Generate or evaluate colour relationships',
     ('regular_hues','offset_hues','srgb_to_oklab','srgb_to_oklch','oklch_candidate',
      'perceptual_distance','palette_report','contrast_ratio','contrast_assessment',
      'composite_srgb','review_palette_roles','review_palette_collection',
      'sample_gradient_contrast','bound_gradient_contrast'),
     'Declared swatches, colour roles, background, rendering model or gradient stops.',
     'Numerical candidates and checks; harmony, rendered accessibility and meaning remain distinct.'),
    ('task', 'Run applicable checks and account for missing evidence',
     ('review_task',), 'Task kind, current evidence basis and optional host evidence provider.',
     'Native results, coverage and unresolved evidence; no autonomous certification.'),
    ('svg', 'Inspect a diagram and its measured geometry',
     ('inspect_svg','review_svg_layout','review_svg_revision'),
     'SVG source or measured bounds on a common viewport.',
     'Structural or geometric observations; no rendering, sanitization or semantic certification.'),
    ('connect', 'Connect learning objects and identify what changes affect',
     ('review_learning_collection','review_representation_bridges','affected_learning_objects',
      'review_learning_journey','review_visual_distinctions'),
     'Stable objects, concept relations, revision identities and explicit dependency edges.',
     'Declared relation coverage and affected objects, not demonstrated comprehension.'),
)


def capability_guide(task=None):
    """Discover optional native functions by instructional job, not a mandatory route.

    Each call returns a fresh report. A selected group is not a prescription
    that every function in it needs to run. The guide itself is the entry point.
    """
    rows = {key:{'purpose':purpose,'functions':names,'inputs':inputs,'interpretation':output}
            for key,purpose,names,inputs,output in _CAPABILITY_GROUPS}
    if task is None:
        return rows
    if not isinstance(task,str) or task not in rows:
        raise ValueError('UNKNOWN_PEDAGOGY_TASK')
    return rows[task]


def review_instructional_alignment(*, basis, objectives, activities, evidence=()):
    """Inspect declared teaching, practice and assessment alignment per objective.

    Objectives map IDs to the intended learner performance. Activities map IDs
    to a role and objective IDs. Evidence links an objective to an assessment
    activity, records a claim and a tri-state observed result. Alignment of the
    declared labels is not proof that the activity tests the stated performance.
    """
    if not _nonblank(basis) or not isinstance(objectives,dict) or not objectives:
        raise ValueError('OBJECTIVE_INVENTORY_REQUIRED')
    if not all(_nonblank(k) and _nonblank(v) for k,v in objectives.items()):
        raise ValueError('INVALID_OBJECTIVE')
    if not isinstance(activities,dict):
        raise ValueError('ACTIVITY_MAPPING_REQUIRED')
    roles=('explanation','practice','assessment')
    admitted={}
    coverage={key:{role:[] for role in roles} for key in objectives}
    for key,row in activities.items():
        if (not _nonblank(key) or not isinstance(row,dict) or row.get('role') not in roles
                or not isinstance(row.get('objectives'),(tuple,list))):
            raise ValueError('INVALID_ACTIVITY')
        ids=tuple(row['objectives'])
        if not ids or not all(_nonblank(x) and x in objectives for x in ids) or len(set(ids))!=len(ids):
            raise ValueError('INVALID_ACTIVITY_OBJECTIVES')
        role=row['role']
        admitted[key]=(role,ids)
        for objective in ids:
            coverage[objective][role].append(key)
    current={key:[] for key in objectives}
    stale={key:[] for key in objectives}
    for row in evidence:
        if (not isinstance(row,dict) or not all(_nonblank(row.get(k)) for k in
                ('objective','activity','basis','source','claim'))
                or row.get('result') not in ('met','not_met','open')):
            raise ValueError('INVALID_ALIGNMENT_EVIDENCE')
        objective,activity=row['objective'],row['activity']
        if (objective not in objectives or activity not in admitted
                or admitted[activity][0]!='assessment' or objective not in admitted[activity][1]):
            raise ValueError('EVIDENCE_OUTSIDE_DECLARED_ASSESSMENT')
        witness={k:row[k] for k in ('activity','basis','source','claim','result')}
        (current if row['basis']==basis else stale)[objective].append(witness)
    output={}
    for key,objective in objectives.items():
        results={w['result'] for w in current[key]}
        state=('MIXED' if {'met','not_met'}<=results else 'NOT_MET_REPORTED' if 'not_met' in results
               else 'MET_REPORTED' if results=={'met'} else 'OPEN')
        output[key]={'performance':objective,
                     'activities':{k:tuple(v) for k,v in coverage[key].items()},
                     'unrepresented_roles':tuple(k for k,v in coverage[key].items() if not v),
                     'reported_result':state,'current_evidence':tuple(current[key]),'stale_evidence':tuple(stale[key])}
    return {'basis':basis,'objectives':output,
            'limitation':'declared alignment and reported evidence only; task validity, mastery and causal effects remain host-reviewed'}


def review_ai_research(*, basis, tasks, trials=()):
    """Evaluate declared evidence retrieval and host-reviewed AI reasoning trials.

    A basis identifies corpus revision, task definitions and evaluation protocol.
    Required evidence IDs are task-local, stable source/section identifiers.
    Trial claims are independently reviewed by the host, not inferred here.
    """
    if not _nonblank(basis) or not isinstance(tasks, dict) or not tasks:
        raise ValueError('AI_TASK_INVENTORY_REQUIRED')

    def ids(value):
        if not isinstance(value, (list, tuple)) or not all(_nonblank(x) for x in value):
            raise ValueError('AI_ID_COLLECTION_REQUIRED')
        if len(value) != len(set(value)):
            raise ValueError('AI_DUPLICATE_ID')
        return set(value)

    expected = {}
    for key, task in tasks.items():
        if not _nonblank(key) or not isinstance(task, dict) or not _nonblank(task.get('objective')):
            raise ValueError('AI_INVALID_TASK')
        required = ids(task.get('required_evidence'))
        if not required:
            raise ValueError('AI_REQUIRED_EVIDENCE_EMPTY')
        expected[key] = required
    reports = {key: [] for key in tasks}
    seen = set()
    for trial in trials:
        if not isinstance(trial, dict) or not all(_nonblank(trial.get(k)) for k in
                ('id', 'task', 'basis', 'system', 'source')):
            raise ValueError('AI_INVALID_TRIAL')
        key = trial['task']
        if key not in expected or trial['id'] in seen:
            raise ValueError('AI_UNKNOWN_TASK_OR_DUPLICATE_TRIAL')
        seen.add(trial['id'])
        retrieved = ids(trial.get('retrieved_evidence'))
        relevant = ids(trial.get('relevant_evidence'))
        if not relevant <= retrieved:
            raise ValueError('AI_RELEVANCE_OUTSIDE_RETRIEVAL')
        current = trial['basis'] == basis
        if current and (retrieved & expected[key]) - relevant:
            raise ValueError('AI_REQUIRED_EVIDENCE_MARKED_IRRELEVANT')
        verdicts = trial.get('verdicts')
        dimensions = ('fidelity', 'inference', 'scope', 'uncertainty', 'provenance')
        if not isinstance(verdicts, dict) or set(verdicts) - set(dimensions) or any(
                v not in ('met', 'not_met', 'open') for v in verdicts.values()):
            raise ValueError('AI_INVALID_VERDICTS')
        tokens = trial.get('context_tokens')
        if tokens is not None and (type(tokens) is not int or tokens < 0):
            raise ValueError('AI_INVALID_TOKEN_COUNT')
        token_basis = trial.get('token_basis')
        if tokens is not None and not _nonblank(token_basis):
            raise ValueError('AI_TOKEN_BASIS_REQUIRED')
        missing = expected[key] - retrieved if current else None
        row = {d: verdicts.get(d, 'open') for d in dimensions}
        status = ('STALE' if not current else 'NOT_MET_REPORTED'
                  if missing or 'not_met' in row.values() else 'OPEN'
                  if 'open' in row.values() else 'MET_REPORTED')
        reports[key].append({'id': trial['id'], 'system': trial['system'],
            'source': trial['source'], 'basis': trial['basis'], 'status': status,
            'required_recall': len(expected[key] & retrieved) / len(expected[key]) if current else None,
            'retrieval_precision': len(relevant) / len(retrieved) if retrieved else None,
            'missing_evidence': tuple(sorted(missing)) if current else None, 'verdicts': row,
            'context_tokens': tokens, 'token_basis': token_basis})
    return {'basis': basis, 'tasks': {key: {'objective': tasks[key]['objective'],
        'required_evidence': tuple(sorted(expected[key])), 'trials': tuple(reports[key]),
        'current_trial_count': sum(r['status'] != 'STALE' for r in reports[key])}
        for key in tasks},
        'limitation': 'host-declared evidence and verdicts; no autonomous semantic certification, universal model ranking or automatic rewrite authority'}


def review_discriminating_probes(*, models, probes, erasures=0, errors=0):
    """Exact finite probe selection for target-distinct model pairs.

    Models map stable IDs to target labels. Probes map IDs to complete
    predicted observations by model, plus nonnegative integer cost.
    Erasures are identified missing coordinates; errors are arbitrary changed
    coordinates. This is a stipulated observation model, not native evidence.
    """
    from itertools import combinations
    def label(x):
        return isinstance(x, str) and bool(x.strip())
    if not isinstance(models, dict) or len(models) < 2 or not all(
            label(k) and label(v) for k, v in models.items()):
        raise ValueError('INVALID_MODELS')
    if any(type(x) is not int or x < 0 for x in (erasures, errors)):
        raise ValueError('INVALID_FAULT_BUDGET')
    if not isinstance(probes, dict) or len(probes) > 16 or len(models) > 64:
        raise ValueError('FINITE_SEARCH_LIMIT')
    keys = tuple(sorted(models))
    pairs = tuple((a,b) for a,b in combinations(keys,2) if models[a] != models[b])
    if not pairs:
        raise ValueError('NO_TARGET_DISTINCTION')
    ids = tuple(sorted(probes)) if all(label(k) for k in probes) else ()
    if len(ids) != len(probes):
        raise ValueError('INVALID_PROBE_ID')
    for k in ids:
        p = probes[k]
        if not isinstance(p, dict) or type(p.get('cost')) is not int or p['cost'] < 0:
            raise ValueError('INVALID_PROBE_COST')
        obs = p.get('observations')
        if not isinstance(obs, dict) or set(obs) != set(models) or not all(label(v) for v in obs.values()):
            raise ValueError('INCOMPLETE_OBSERVATIONS')
    required = 2*errors + erasures + 1
    masks = {pair: sum(1 << i for i,k in enumerate(ids)
                       if probes[k]['observations'][pair[0]] != probes[k]['observations'][pair[1]])
             for pair in pairs}
    blocked = tuple(pair for pair,mask in masks.items() if mask.bit_count() < required)
    best = None
    winners = []
    if not blocked:
        distinct_masks = set(masks.values())
        for mask in range(1 << len(ids)):
            if any((mask & m).bit_count() < required for m in distinct_masks):
                continue
            chosen = tuple(k for i,k in enumerate(ids) if mask & (1 << i))
            score = (sum(probes[k]['cost'] for k in chosen), len(chosen))
            if best is None or score < best:
                best, winners = score, [chosen]
            elif score == best:
                winners.append(chosen)
    return {'status': 'FEASIBLE_IN_MODEL' if best is not None else 'IMPOSSIBLE_IN_MODEL',
            'required_pair_distance': required, 'target_distinct_pairs': len(pairs),
            'pair_distances': tuple((a,b,masks[(a,b)].bit_count()) for a,b in pairs),
            'blocked_pairs': blocked, 'minimum_cost': None if best is None else best[0],
            'minimum_count_at_cost': None if best is None else best[1],
            'optimal_probe_sets': tuple(sorted(winners)),
            'limitation': 'complete finite predictions and stipulated coordinate faults only; no historical truth, independent source errors, probability, native transfer or scholarly novelty established'}


# Operational review: bounded evidence collection and task-sensitive native dispatch.
def review_svg_revision(*, source, basis, baseline=None, protected=(), roles=None,
                        frames=None, expected_frames=(), alignments=(), tolerance=1):
    """Review exact SVG source and revision-bound measured render frames.

    Roles map stable element IDs to 'transparent_background' or 'white_content'.
    Explicit white is a candidate, never a blanket defect. Frames are supplied
    by a renderer, in common CSS-pixel coordinates; missing evidence stays OPEN.
    """
    import hashlib
    from xml.etree import ElementTree as ET
    structure = inspect_svg(source)
    if not _nonblank(basis) or not _finite_number(tolerance) or tolerance < 0:
        raise ValueError('INVALID_SVG_REVIEW_BASIS_OR_TOLERANCE')
    if structure['duplicate_ids']:
        raise ValueError('AMBIGUOUS_SVG_ELEMENT_IDENTITY')
    root = ET.fromstring(source)
    elements = {e.get('id'): e for e in root.iter() if e.get('id')}
    digest = hashlib.sha256(source.encode('utf-8')).hexdigest()
    roles = {} if roles is None else roles
    if not isinstance(roles, dict) or any(not _nonblank(k) or v not in
            ('transparent_background', 'white_content') for k,v in roles.items()):
        raise ValueError('INVALID_PAINT_ROLES')
    def white(value):
        return ''.join(str(value).lower().split()) in (
            'white','#fff','#ffffff','#ffffffff','rgb(255,255,255)','rgba(255,255,255,1)')
    paint = []
    for e in root.iter():
        style = dict(part.split(':',1) for part in e.get('style','').split(';') if ':' in part)
        value = next((v.strip() for k,v in style.items() if k.strip() == 'fill'),e.get('fill'))
        if white(value):
            eid = e.get('id')
            role = roles.get(eid)
            paint.append({'element':eid,'tag':e.tag.rsplit('}',1)[-1], 'fill':value,
                          'disposition':('REPLACE_FILL_ONLY' if role=='transparent_background'
                            else 'PRESERVE_WHITE' if role=='white_content' else 'REVIEW_ROLE')})
    protected = tuple(protected)
    if len(set(protected)) != len(protected) or any(not _nonblank(k) for k in protected):
        raise ValueError('INVALID_PROTECTED_ELEMENTS')
    prior = {}
    if baseline is not None:
        prior_structure = inspect_svg(baseline)
        if prior_structure['duplicate_ids']:
            raise ValueError('AMBIGUOUS_BASELINE_ELEMENT_IDENTITY')
        prior = {e.get('id'):e for e in ET.fromstring(baseline).iter() if e.get('id')}
    def fingerprint(e):
        return (e.tag, tuple(sorted(e.attrib.items())), e.text or '',
                tuple((fingerprint(c),c.tail or '') for c in e))
    preservation = {k:('OPEN' if k not in prior else 'FAIL' if k not in elements
                      or fingerprint(prior[k]) != fingerprint(elements[k]) else 'PASS_RELATIVE')
                    for k in protected}
    alignments = tuple(alignments)
    axes = {'left':(0,0),'centre_x':(0,.5),'right':(0,1),
            'top':(1,0),'centre_y':(1,.5),'bottom':(1,1)}
    for row in alignments:
        if (not isinstance(row,(tuple,list)) or len(row)!=2 or row[0] not in axes
                or not isinstance(row[1],(tuple,list)) or len(row[1])<2
                or any(not _nonblank(k) for k in row[1]) or len(set(row[1]))!=len(row[1])):
            raise ValueError('INVALID_ALIGNMENT_GROUP')
    frames = {} if frames is None else frames
    expected = tuple(expected_frames)
    if (not isinstance(frames,dict) or len(set(expected))!=len(expected)
            or any(not _nonblank(k) for k in expected) or set(frames)-set(expected)):
        raise ValueError('INVALID_RENDER_FRAME_SCOPE')
    reports, trace = {}, {}
    for mode in expected:
        frame=frames.get(mode,{})
        if not isinstance(frame,dict) or frame.get('basis')!=basis or frame.get('source_sha256')!=digest:
            reports[mode]={'status':'OPEN','reason':'Missing or stale render evidence'}
            continue
        boxes=frame.get('boxes',{})
        if not boxes or 'viewport' not in frame:
            reports[mode]={'status':'OPEN','reason':'Missing measured geometry'}
            continue
        layout=review_svg_layout(basis=basis,viewport=frame['viewport'],boxes=boxes,
                                 check_pairs=frame.get('check_pairs',()))
        errors=[]
        for axis,ids in alignments:
            index,weight=axes[axis]
            positions=[boxes[k][index]+weight*boxes[k][index+2] for k in ids if k in boxes]
            errors.append({'axis':axis,'elements':tuple(ids),
                           'spread':max(positions)-min(positions) if len(positions)==len(ids) else None})
        metrics={'overflow':max((max(v) for v in layout['outside_viewport'].values()),default=0)}
        if all(r['spread'] is not None for r in errors):
            metrics['alignment']=max((r['spread'] for r in errors),default=0)
        pairs=layout['pair_intersections']
        if all(r['intersection_area'] is not None for r in pairs):
            metrics['unwanted_overlap']=max((r['intersection_area'] for r in pairs),default=0)
        trace[mode]={'basis':basis,'metrics':metrics}
        computed=frame.get('paints',{})
        if not isinstance(computed,dict):
            raise ValueError('INVALID_COMPUTED_PAINTS')
        paint_roles={}
        for eid,role in roles.items():
            value=computed.get(eid)
            if not isinstance(value,str) or not value.strip():
                paint_roles[eid]='OPEN'
            elif role=='transparent_background':
                paint_roles[eid]='PASS_RELATIVE' if value.strip().lower() in ('none','transparent','rgba(0, 0, 0, 0)') else 'FAIL'
            else:
                paint_roles[eid]='PASS_RELATIVE' if white(value) else 'FAIL'
        reports[mode]={'layout':layout,'alignments':tuple(errors),'metrics':metrics,
                       'paint_roles':paint_roles}
    math_report=None
    if expected:
        from Tools.show_me_the_math import assess_render_trace
        math_report=assess_render_trace(basis=basis,expected=expected,observations=trace,
                         upper_bounds={'overflow':tolerance,'alignment':tolerance,'unwanted_overlap':0})
    open_items=[]
    if not expected:
        open_items.append('render_modes_not_declared')
    if any(r['disposition']=='REVIEW_ROLE' for r in paint):
        open_items.append('unclassified_white_fill')
    if any(k not in elements for k in roles):
        open_items.append('missing_role_element')
    states=list(preservation.values())
    states.extend(s for r in reports.values() for s in r.get('paint_roles',{}).values())
    if math_report:
        states.append(math_report['status'])
    if any(r.get('status')=='OPEN' for r in reports.values()):
        states.append('OPEN')
    if structure['unresolved_references'] or not structure['viewbox_valid'] or any(
            r['disposition']=='REPLACE_FILL_ONLY' for r in paint):
        states.append('FAIL')
    status='FAIL' if 'FAIL' in states else 'OPEN' if open_items or 'OPEN' in states else 'PASS_RELATIVE'
    return {'basis':basis,'source_sha256':digest,'status':status,'structure':structure,
            'white_fill_review':tuple(paint),'preservation':preservation,'frames':reports,
            'mathematics':math_report,'open_items':tuple(open_items),
            'limitation':'Explicit source and supplied render evidence only; inherited CSS, glyph visibility, aesthetic and semantic review remain separate.'}


def review_task(*, basis, kind, full=True, reviews=None, svg=None,
                text=None, prose_options=None, names=None, name_options=None,
                palette=None, learning=None, collection=None, evidence_provider=None,
                journey=None, distinctions=None, scene=None):
    """Task-oriented entry point; dispatch applicable native checks, not just a guide.

    Full mode exposes the entire atlas for dispositions. A host can provide
    missing revision-bound inputs through evidence_provider(needs, basis).
    Missing measurements, labels or semantic decisions are never fabricated.
    """
    if not _nonblank(basis) or kind not in ('svg','prose','lesson','collection','mixed','rendered_scene') or type(full) is not bool:
        raise ValueError('INVALID_PEDAGOGY_TASK')
    visual=kind in ('svg','mixed') or svg is not None
    rendered=kind == 'rendered_scene'
    language=kind in ('prose','lesson','mixed') or text is not None or visual
    needs=[]
    if visual:
        needs.extend(('svg_source','render_frames','palette_roles','protected_elements'))
    if rendered:
        needs.extend(('scene_frames','scene_metrics','scene_identity'))
    if language:
        needs.extend(('reader_text','concept_names'))
    if kind in ('lesson','mixed'):
        needs.append('learning_object')
    if kind in ('collection','mixed'):
        needs.append('learning_collection')
    supplied={}
    if evidence_provider is not None:
        if not callable(evidence_provider):
            raise ValueError('INVALID_EVIDENCE_PROVIDER')
        supplied=evidence_provider(tuple(needs),basis)
        if not isinstance(supplied,dict) or supplied.get('basis')!=basis:
            raise ValueError('STALE_OR_INVALID_TASK_EVIDENCE')
    svg=svg if svg is not None else supplied.get('svg')
    text=text if text is not None else supplied.get('text')
    names=names if names is not None else supplied.get('names')
    palette=palette if palette is not None else supplied.get('palette')
    prose_options=prose_options if prose_options is not None else supplied.get('prose_options')
    name_options=name_options if name_options is not None else supplied.get('name_options')
    learning=learning if learning is not None else supplied.get('learning')
    collection=collection if collection is not None else supplied.get('collection')
    journey=journey if journey is not None else supplied.get('journey')
    distinctions=distinctions if distinctions is not None else supplied.get('distinctions')
    scene=scene if scene is not None else supplied.get('scene')
    results={}
    missing=[]
    if journey is not None:
        results['journey']=review_learning_journey(basis=basis,**journey)
    if distinctions is not None:
        results['distinctions']=review_visual_distinctions(basis=basis,**distinctions)
    if kind in ('lesson','mixed'):
        if learning is None:
            missing.append('learning_object')
        else:
            results['learning']=review_learning_object(basis=basis,**learning)
    if kind in ('collection','mixed'):
        if collection is None:
            missing.append('learning_collection')
        else:
            results['collection']=review_learning_collection(**collection)
    if rendered:
        # Metrics alone cannot establish scene identity or pedagogical meaning.
        missing.extend(('scene_identity', 'scene_semantic_review'))
        if scene is None:
            missing.append('scene_frames')
        else:
            from Tools.show_me_the_math import assess_render_trace
            if not isinstance(scene, dict) or not all(k in scene for k in ('expected','observations','upper_bounds')):
                raise ValueError('INVALID_SCENE_EVIDENCE')
            results['scene_trace']=assess_render_trace(basis=basis, **scene)
            if results['scene_trace']['status']=='OPEN':
                missing.append('scene_measurements')
    if visual:
        if svg is None:
            missing.append('svg_source')
        else:
            results['svg']=review_svg_revision(basis=basis,**svg)
            if not svg.get('expected_frames') or not svg.get('frames'):
                missing.append('render_frames')
            if text is None:
                from xml.etree import ElementTree as ET
                labels=[''.join(e.itertext()).strip() for e in ET.fromstring(svg['source']).iter()
                        if e.tag.rsplit('}',1)[-1] == 'text']
                text='\n'.join(x for x in labels if x) or None
            if 'protected' not in svg:
                missing.append('protected_elements')
        if palette is None:
            missing.append('palette_roles')
        else:
            results['palette']=review_palette_roles(**palette)
    if language:
        if text is None:
            missing.append('reader_text')
        else:
            from Tools.prose import assess
            results['prose']=assess(text,**(prose_options or {}))
        if names is None:
            missing.append('concept_names')
        else:
            from Tools.name import NameCandidate, select_name
            results['name']=select_name(tuple(NameCandidate(**r) for r in names),**(name_options or {}))
    reviews={} if reviews is None else reviews
    scope=None if full else tuple(reviews) or ('instructional.objective',)
    coverage=review_dimensions(reviews,scope=scope)
    return {'basis':basis,'kind':kind,'full':full,'coverage':coverage,
            'results':results,'missing_evidence':tuple(missing),
            'collaboration_needs':tuple(n for n,active in (
                ('mathematics',visual or rendered),('language',language),('naming',language),
                ('structure',visual or rendered or kind in ('lesson','collection','mixed')),
                ('repair',any(r.get('status')=='FAIL' for r in results.values() if isinstance(r,dict))),
                ('proof',full),('improvement',full)) if active),
            'status':'OPEN' if missing or coverage['pending'] or any(
                r.get('status') in ('OPEN','FAIL','BLOCKED','CONFLICT') or r.get('missing_concepts') or any(r.get('missing_mode_roles',{}).values())
                for r in results.values() if isinstance(r,dict)) else 'REVIEWED_RELATIVE',
            'limitation':'Native scoped results and declared coverage; no autonomous semantic or learner certification.'}
