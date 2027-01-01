# Population Review v2 integration record

> **Completed integration receipt.** Retained for exact provenance and evidence-capsule recovery; this is not a live setup or release instruction. Consult current repository READMEs for operational steps.


Source archive: Personal Tools Population Review v2.zip; SHA-256 `467dc6c33cefc84fc2d09c5bbefb4d034a97b313a8ffd9d01dcdea9638af6d62`. Its common release base was Personal Tools v1.25.zip (SHA-256 `bcd0417a41b594896abc373c2a5f4d80a388f04a203b71350536080fc28956c7`), pinned to GitHub commit `1a6db05a175c129a327e03f83712c7b79c6c1557`. The GitHub integration branch was based on `117f35a7323bab45bf56eebf35feeb2c95856ae3`.

## Complete archive-member disposition

The 82 ZIP members comprise 57 identical to the previous release, 10 changed and 15 added. Against the admitted base and the complete GitHub comparison, 55 inherit unchanged source, 11 are integrated with exact original blob matches (six tool modules, three test files and two specifications), two retain newer canonical ICC implementation and test revisions, one generated README is reconciled into the canonical README with the new continuity handoff, and 13 historical execution/manifest records are preserved losslessly in the evidence capsule below. No executable capability is intentionally discarded. Generated distribution metadata is not a competing canonical source file.

Current local combined runtime: 496 tests passed, including all 14 new population tests and four concurrent ICC tests. The newer ICC selection floor and independent budget remain intact. No production website changes or paid runner dispatch were performed. This is scoped source/regression evidence, not semantic or fresh-chat certification.

## Recover exact historical evidence

[Evidence capsule](Population%20Review%20v2%20Evidence.xz.b64) preserves 12 original execution records and the original candidate manifest as a JSON path-to-original-UTF-8-content mapping, compressed with XZ and then base64 encoded. The encoded file's Git blob is `b6df84d3d94f38efc7d7000eaf0d7450e3edbcf1`; decoded XZ SHA-256 is `3d505124bd8a1efb21f8e3696d24e7cd65c8c731242896e7df22bc356387dc3f`. These are historical records, not runtime dependencies. To retrieve the original bytes into a separate directory from a repository checkout:

```python
from pathlib import Path
import base64, hashlib, json, lzma
capsule = Path("Documentation/Run Receipts/Population Review v2 Evidence.xz.b64")
packed = base64.b64decode(capsule.read_text())
assert hashlib.sha256(packed).hexdigest() == "3d505124bd8a1efb21f8e3696d24e7cd65c8c731242896e7df22bc356387dc3f"
members = json.loads(lzma.decompress(packed))
assert len(members) == 13
root = Path("recovered-population-review-evidence")
for path, content in members.items():
    rel = Path(path)
    assert not rel.is_absolute() and ".." not in rel.parts
    target = root / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content.encode("utf-8"))
```

The exact tracked [GitHub-first handoff](../Integration/README%20GitHub%20Integration.md) and the [population capability document](../Population%20Opportunity%20Extensions.md) are now included in the live refresh contract and portable source export inventory. Future portable releases can be rebuilt from GitHub, rather than relying on the old candidate ZIP.
