"""Optional JSON evidence indexing; exact bytes are retained, not summarized away."""
import hashlib
import json

class EvidenceStore:
    """In-process content-addressed JSON store. Persistence belongs to the host."""
    def __init__(self):
        self._payloads = {}

    def put(self, value):
        def validate(x):
            if x is None or type(x) in (str, bool, int, float):
                return
            if type(x) is list:
                for v in x: validate(v)
            elif type(x) is dict and all(type(k) is str for k in x):
                for v in x.values(): validate(v)
            else:
                raise ValueError('JSON_EVIDENCE_REQUIRED')
        validate(value)
        payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')
        digest = hashlib.sha256(payload).hexdigest()
        self._payloads[digest] = payload
        return {'sha256': digest, 'bytes': len(payload), 'keys': sorted(value) if type(value) is dict else []}

    def get(self, digest, *, key=None):
        payload = self._payloads[digest]
        if hashlib.sha256(payload).hexdigest() != digest:
            raise ValueError('EVIDENCE_DIGEST_MISMATCH')
        value = json.loads(payload)
        return value if key is None else value[key]
