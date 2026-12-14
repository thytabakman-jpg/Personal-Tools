"""Receipt-relative accountability; semantic completeness and truth remain host judgments."""
from dataclasses import dataclass, fields, is_dataclass


@dataclass(frozen=True)
class Finding:
    id: str
    path: tuple
    description: str
    disposition: str  # APPLIED, REJECTED, DEFERRED, UNRESOLVED
    reason: str
    evidence: str = ''
    evidence_spans: tuple = ()  # Core.semantic.Span, validated at grounded closure


@dataclass(frozen=True)
class ReceiptReview:
    session_id: str
    call_id: int
    basis: str
    artifact_basis: str
    reviewer: str
    note: str  # Explicit review rationale, including why no findings are material.
    findings: tuple = ()


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _resolve(receipt, path):
    if not isinstance(path, tuple) or not path or path[0] not in ('result', 'error', 'status'):
        raise ValueError('INVALID_FINDING_PATH')
    value = getattr(receipt, path[0])
    for key in path[1:]:
        if type(value) is dict and type(key) in (str, int) and key in value:
            value = value[key]
        elif type(value) in (tuple, list) and type(key) is int and 0 <= key < len(value):
            value = value[key]
        elif is_dataclass(value) and not isinstance(value, type) and isinstance(key, str) and key in {f.name for f in fields(value)}:
            value = getattr(value, key)
        else:
            raise ValueError('INVALID_FINDING_PATH')
    return value


def assess_findings(session, reviews, *, artifact_basis, producer=None, prior=()):
    """Account for all actual session receipts and declared material findings.

    Reviews bind to the exact session, receipt basis and current artifact basis.
    A valid evidence reference is not proof that the cited effect occurred.
    A host must inspect the full results and actual artifacts independently;
    omitted semantic findings and fabricated evidence cannot be detected here.
    """
    if not _text(artifact_basis):
        raise ValueError('ARTIFACT_BASIS_REQUIRED')
    packet = session.delivery_packet()
    receipts = {r.call_id: r for r in packet['receipts']}
    admitted, pending, known = {}, [], {}
    for review in prior:
        if review.session_id == session.metrics.run_id:
            for finding in review.findings:
                known[(review.call_id, finding.id)] = (finding.path, finding.description)
    for review in reviews:
        if (type(review) is not ReceiptReview or type(review.call_id) is not int
                or review.call_id not in receipts or review.call_id in admitted):
            raise ValueError('INVALID_OR_DUPLICATE_RECEIPT_REVIEW')
        r = receipts[review.call_id]
        if (review.session_id != session.metrics.run_id or review.basis != r.basis
                or review.artifact_basis != artifact_basis or not _text(review.reviewer)
                or review.reviewer == producer or not _text(review.note)
                or not isinstance(review.findings, tuple)):
            raise ValueError('INVALID_OR_STALE_REVIEW_BASIS')
        ids = set()
        for finding in review.findings:
            if (type(finding) is not Finding or not _text(finding.id) or finding.id in ids
                    or not _text(finding.description) or not _text(finding.reason)
                    or finding.disposition not in ('APPLIED', 'REJECTED', 'DEFERRED', 'UNRESOLVED')):
                raise ValueError('INVALID_OR_DUPLICATE_FINDING')
            ids.add(finding.id)
            _resolve(r, finding.path)
            key = (r.call_id, finding.id)
            if key in known and known[key] != (finding.path, finding.description):
                raise ValueError('FINDING_IDENTITY_CHANGED')
            known[key] = (finding.path, finding.description)
            if finding.disposition in ('APPLIED', 'REJECTED'):
                if not _text(finding.evidence):
                    raise ValueError('FINDING_EVIDENCE_REQUIRED')
            else:
                pending.append((r.call_id, finding.id, finding.disposition))
        if r.status != 'RETURNED' and not any(f.path[0] in ('error', 'status') for f in review.findings):
            pending.append((r.call_id, '', 'NONRETURNED_CALL_NOT_ACCOUNTED'))
        admitted[r.call_id] = review
    missing = tuple(sorted(set(receipts) - set(admitted)))
    present = {(r.call_id, f.id) for r in admitted.values() for f in r.findings}
    disappeared = tuple(sorted(set(known) - present))
    return {'status': 'OPEN' if missing or pending or disappeared or not receipts else 'ACCOUNTED_RELATIVE',
            'session_id': session.metrics.run_id, 'artifact_basis': artifact_basis,
            'missing_receipt_ids': missing, 'pending_findings': tuple(pending),
            'missing_prior_findings': disappeared, 'reviews': tuple(admitted.values()),
            'semantic_completeness': 'HOST_JUDGMENT', 'outcome_verification': 'SEPARATE'}


@dataclass(frozen=True)
class FindingInventory:
    session_id: str
    call_id: int
    basis: str
    artifact_basis: str
    reviewer: str
    note: str
    paths: tuple = ()


# Explicit native diagnostic fields are candidate obligations, not automatically
# true or material. Each nonempty entry needs an attributed disposition.
_DIAGNOSTIC_FIELDS = frozenset(('violations', 'findings', 'issues', 'recommendations',
                                'missing', 'errors', 'blockers', 'unresolved'))


def diagnostic_paths(receipt):
    """Conservative field discovery across nested native result containers."""
    found = []
    def children(value):
        if type(value) is dict:
            return tuple((k, v) for k, v in value.items() if type(k) in (str, int))
        if type(value) in (list, tuple):
            return tuple(enumerate(value))
        if is_dataclass(value) and not isinstance(value, type):
            return tuple((f.name, getattr(value, f.name)) for f in fields(value))
        return ()
    def walk(value, path, ancestors):
        if id(value) in ancestors:
            return
        items = children(value)
        for key, item in items:
            here = path + (key,)
            if type(key) is str and key in _DIAGNOSTIC_FIELDS and item:
                # Preserve distinct list/mapping entries, not just their parent.
                entries = children(item)
                found.extend(here + (k,) for k, v in entries if v)
                if not entries:
                    found.append(here)
            walk(item, here, ancestors | {id(value)})
    walk(receipt.result, ('result',), set())
    if receipt.status != 'RETURNED':
        found.append(('error',) if receipt.error else ('status',))
    return tuple(dict.fromkeys(found))


def assess_grounded_findings(session, reviews, inventories, artifacts, *,
                             artifact_basis, producer, prior=(), governing_sources=(),
                             prior_inventories=()):
    """Validate exact evidence and a separately supplied finding inventory.

    All artifact and governing source bytes come from the existing grounded
    host boundary, not from disposition reviewers. Reviewer identities and
    exact spans are necessary checks, not proof of independent thought or truth.
    """
    from Core.semantic import source_basis, valid_span
    reviews, inventories, artifacts = tuple(reviews), tuple(inventories), tuple(artifacts)
    governing_sources = tuple(governing_sources)
    if not artifacts or source_basis(artifacts) != artifact_basis:
        raise ValueError('STALE_FINDING_ARTIFACTS')
    if governing_sources:
        source_basis(governing_sources)
    artifact_sources = {s.id: s for s in artifacts}
    original_sources = {s.id: s for s in governing_sources}
    # Reject ambiguous source IDs unless the actual source objects agree.
    if any(artifact_sources[k] != original_sources[k] for k in artifact_sources.keys() & original_sources.keys()):
        raise ValueError('AMBIGUOUS_FINDING_EVIDENCE_SOURCE')
    result = assess_findings(session, reviews, artifact_basis=artifact_basis,
                             producer=producer, prior=prior)
    receipts = {r.call_id: r for r in session.receipts()}
    dispositions = {r.call_id: r for r in result['reviews']}
    admitted, invalid_evidence, disagreements, missing_candidates = {}, [], [], []
    def norm(value):
        return value.strip().casefold()
    for row in inventories:
        if (type(row) is not FindingInventory or type(row.call_id) is not int
                or row.call_id not in receipts or row.call_id in admitted
                or row.session_id != session.metrics.run_id
                or row.basis != receipts[row.call_id].basis or row.artifact_basis != artifact_basis
                or not _text(row.reviewer) or norm(row.reviewer) == norm(producer)
                or not _text(row.note) or type(row.paths) is not tuple):
            raise ValueError('INVALID_FINDING_INVENTORY')
        primary = dispositions.get(row.call_id)
        if primary and norm(row.reviewer) == norm(primary.reviewer):
            raise ValueError('FINDING_REVIEWER_NOT_DISTINCT')
        for path in row.paths:
            _resolve(receipts[row.call_id], path)
        if len(set(row.paths)) != len(row.paths):
            raise ValueError('DUPLICATE_FINDING_INVENTORY_PATH')
        admitted[row.call_id] = row
    for call_id, receipt in receipts.items():
        primary = dispositions.get(call_id)
        primary_paths = {f.path for f in primary.findings} if primary else set()
        independent_paths = set(admitted[call_id].paths) if call_id in admitted else set()
        # Agreement is the intersection; disagreement is the symmetric difference.
        agreed_paths = primary_paths & independent_paths
        disputed_paths = primary_paths ^ independent_paths
        for path in sorted(disputed_paths, key=repr):
            disagreements.append((call_id, path))
        # Every native diagnostic must be in both inventories. Preserve discovery order.
        for path in diagnostic_paths(receipt):
            if path not in agreed_paths:
                missing_candidates.append((call_id, path))
        if not primary:
            continue
        if norm(primary.reviewer) == norm(producer):
            raise ValueError('FINDING_REVIEWER_NOT_DISTINCT')
        for finding in primary.findings:
            if finding.disposition not in ('APPLIED', 'REJECTED'):
                continue
            sources = artifact_sources if finding.disposition == 'APPLIED' else {**original_sources, **artifact_sources}
            if (type(finding.evidence_spans) is not tuple or not finding.evidence_spans
                    or not all(valid_span(span, sources) for span in finding.evidence_spans)):
                invalid_evidence.append((call_id, finding.id))
    missing = tuple(sorted(set(receipts) - set(admitted)))
    known_inventory = {(row.call_id, path) for row in prior_inventories
                       if row.session_id == session.metrics.run_id for path in row.paths}
    current_inventory = {(row.call_id, path) for row in admitted.values() for path in row.paths}
    disappeared = tuple(sorted(known_inventory - current_inventory, key=repr))
    result.update(missing_prior_inventory_paths=disappeared, missing_inventory_ids=missing, inventory_disagreements=tuple(disagreements),
                  missing_diagnostic_paths=tuple(missing_candidates), invalid_evidence=tuple(invalid_evidence),
                  inventories=tuple(admitted.values()), independence='HOST_ATTESTED_NOT_PROVED',
                  evidence_authentication='EXACT_SOURCE_SPANS_RELATIVE')
    if missing or disagreements or missing_candidates or invalid_evidence or disappeared:
        result['status'] = 'OPEN'
    return result
