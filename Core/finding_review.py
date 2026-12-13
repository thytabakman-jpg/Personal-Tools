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
