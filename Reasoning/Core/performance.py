"""Bounded receipt projection and private aggregate timing; no semantic authority."""
from collections import Counter
from contextlib import contextmanager, closing
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter_ns
import os
import sqlite3
import uuid


def brief_receipts(receipts, *, max_signals=24, max_chars=240):
    """One compact index; exact payloads remain in the owning session.

    No semantic conclusion is inferred. Every non-returned call remains addressable.
    """
    if type(max_signals) is not int or max_signals < 0 or type(max_chars) is not int or max_chars < 1:
        raise ValueError('INVALID_BRIEF_LIMIT')
    rows = tuple(receipts)
    groups = Counter((r.tool_id, r.status) for r in rows)
    signals = {}
    omitted = 0
    unprojected = []
    for r in rows:
        projected = False
        result = r.result
        candidates = [('transport_error', r.error)] if r.error else []
        if isinstance(result, dict):
            for name in ('status', 'semantic_status', 'reason', 'findings', 'issues', 'violations', 'missing'):
                value = result.get(name)
                if isinstance(value, str):
                    candidates.append((name, value))
                elif isinstance(value, (list, tuple)):
                    candidates.extend((name, x) for x in value if isinstance(x, str))
        for name, value in candidates:
            if not value:
                continue
            projected = True
            key = (name, value)
            if key in signals:
                if r.call_id not in signals[key]:
                    signals[key].append(r.call_id)
            elif len(value) <= max_chars and len(signals) < max_signals:
                signals[key] = [r.call_id]
            else:
                omitted += 1
        if result is not None and not projected:
            unprojected.append(r.call_id)
    return {'call_count': len(rows), 'groups': tuple((family, status, n)
                for (family, status), n in sorted(groups.items())),
            'attention_ids': tuple(r.call_id for r in rows if r.status != 'RETURNED'),
            'primary_ids': tuple(r.call_id for r in rows if r.parent_id is None),
            'signals': tuple((name, value, tuple(ids)) for (name, value), ids in signals.items()),
            'omitted_signals': omitted, 'unprojected_ids': tuple(unprojected),
            'detail_required_ids': tuple(sorted(r.call_id for r in rows)),
            'detail': ('Partial exact-field index only; even projected calls can hide findings. '
                       'Use session.delivery_packet() or session.receipt(call_id) for full evidence. '
                       'Account for relevant receipts before making decisions or claiming completion.')}


@dataclass
class _TimingFrame:
    started_ns: int
    child_elapsed_ns: int = 0


class Metrics:
    """Exclusive-duration aggregates. No prompts, file names, arguments or results.

    Persist only to an explicitly configured absolute private state directory.
    Missing/unavailable storage never creates a fallback file or blocks work.
    """
    PHASES = frozenset(('registered_callback', 'support_review', 'outcome_review',
                        'action_review', 'selection', 'integration', 'retrieval',
                        'activation', 'build', 'test', 'publish', 'other'))

    def __init__(self):
        self.run_id = uuid.uuid4().hex
        self.totals = {}
        self._stack = []

    @contextmanager
    def span(self, phase):
        if phase not in self.PHASES:
            raise ValueError('UNKNOWN_METRIC_PHASE')
        frame = _TimingFrame(perf_counter_ns())
        self._stack.append(frame)
        try:
            yield
        finally:
            elapsed_ns = perf_counter_ns() - frame.started_ns
            self._stack.pop()
            if self._stack:
                self._stack[-1].child_elapsed_ns += elapsed_ns
            # Exclusive time is elapsed time minus the inclusive time of direct children.
            exclusive_ns = max(0, elapsed_ns - frame.child_elapsed_ns)
            count, total_exclusive_ns = self.totals.get(phase, (0, 0))
            self.totals[phase] = (count + 1, total_exclusive_ns + exclusive_ns)

    def call(self, phase, callback, /, *args, **kwargs):
        with self.span(phase):
            return callback(*args, **kwargs)

    def flush(self):
        """Idempotent snapshot to the single host-configured SQLite database."""
        raw = os.environ.get('PERSONAL_TOOLS_STATE_DIR')
        if not raw or not Path(raw).is_absolute() or self._stack:
            return False
        root = Path(raw)
        try:
            root.mkdir(mode=0o700, parents=True, exist_ok=True)
            db = root / 'performance.sqlite3'
            if db.is_symlink():
                return False
            with closing(sqlite3.connect(db, timeout=0.2)) as conn, conn:
                conn.execute('CREATE TABLE IF NOT EXISTS timing (run_id TEXT, phase TEXT, calls INTEGER, exclusive_ns INTEGER, PRIMARY KEY(run_id,phase))')
                conn.executemany('INSERT OR REPLACE INTO timing VALUES (?,?,?,?)',
                                 ((self.run_id, phase, n, ns) for phase, (n, ns) in self.totals.items()))
            return True
        except (OSError, sqlite3.Error):
            return False
