# Personal Tools

## Goal
Make personal reasoning and analysis tools genuinely executable in ordinary ChatGPT Python, without requiring GitHub Actions, Codex, Work Mode, network access, or a personal computer for bounded, compatible tasks.

## Structure
- [Core](Documentation/Core.md): shared functionality, initially one Python module.
- [Tools](Tools/): independently callable modules; a tool may import another tool directly when necessary.
- [Documentation](Documentation/): purpose, mathematical and semantic contract, inputs, outputs, dependencies and migration status.
- [Tests](Tests/): executable verification.

## Initial scope
GOAL, Architect, MultiObject, PD/PDAudit and Show Me The Math are initial tool families. Show Me The Math has bounded exact mathematical discovery and a separate provisional structural checker. Their existing native reference candidates derive from public Take-5 code; PD and PDAudit share one module with separate entry points. These candidates are evidence for greenfield design, not a requirement to preserve old code. Full configured execution, semantic adapters and mandatory prerequisites are not yet certified. This is not a replacement authority for Take-5. No existing tool is retired or represented as fully migrated.

The additional independent candidate families are Raise the Ceiling, Root Cause and Integrity. Consolidate and Repair now expose bounded exact consolidation and predicate-based candidate repair operations. Full semantic synthesis, source recovery and system qualification remain OPEN. PD/PDAudit remains present but is excluded from the recursive-development pass.

## Design standard
The [Tool Documentation Standard](Documentation/Tool%20Documentation%20Standard.md) establishes the aligned thirteen-section tool and Core specification outlines, ten Python responsibilities, information ownership and verification sequence.

## Development and use
1. Develop recursively from the existing architecture: establish a bounded, explicitly specified and tested execution baseline, use it to improve the mathematics and specifications, then extend and reverify. Full recovery is not a prerequisite for a narrower justified implementation; it remains required for full qualification.
2. Rewrite or simplify freely when protected functionality is demonstrably preserved or a change is explicitly authorized.
3. Keep shared behavior in one owner; do not create speculative abstractions. Keep development machinery out of the ordinary execution package.
4. Run focused tests from the repository root with `python -m unittest discover -s Tests -v`. Python 3.10+ is the initial target; the initial native modules use only standard-library imports and each other. Show Me The Math's predecessor reference defaults to Python 3.12+; compatibility with the 3.10+ target remains open.
5. Validate each tool against representative real tasks in ordinary ChatGPT, including missing-input and failure cases. Distinguish core execution from full configured execution; do not fabricate provider evidence or bypass gates.
6. Distribute only verified versions to the ChatGPT Library, with version and provenance. Verify fresh-chat retrieval and execution before claiming portability. Use GitHub for source maintenance, not routine execution.
7. Keep external file access in a separately authorized local service. No GitHub Actions or external execution workflows are introduced; the ChatGPT synchronization task is governed below.

## Status
Historical integrated receipt (source commit c15a1f7f9c32f9168c354f2b162d6e20fbd5b483): recursive bootstrap: all nine in-scope tool families have callable bounded operations. On CPython 3.13.5, all 28 in-scope unit and cross-tool tests passed, including the actual declared import graph and a deliberately damaged inventory. PD/PDAudit is deferred; full semantic qualification and fresh-chat retrieval remain OPEN. See [migration status](Documentation/README.md).

## Bounded execution and integration

No installation, external package or central controller is required for the current native functions. Run from the repository/package root. For the current scope (excluding PD/PDAudit), run:

```python
import unittest
suite = unittest.TestSuite()
loader = unittest.TestLoader()
from pathlib import Path
for path in sorted(Path("Tests").glob("test_*.py")):
    if path.name != "test_pd.py":
        suite.addTests(loader.discover("Tests", pattern=path.name))
assert unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
```

The [cross-tool tests](Tests/test_integration.py) demonstrate two real execution paths on the local Python source inventory. Host-supplied semantic evidence, candidates and predicates remain explicit; direct native calls do not establish configured legacy execution. The repository is the authoritative source for specifications and research. A runtime distribution contains the scoped Python modules and tests, with provenance; it is a bounded bootstrap, not a full specification migration or qualified semantic release.


## Portable release synchronization

Version: 1.1 | Governing source: this section on live main. The [first synchronization receipt](Documentation/README.md#first-portable-release-synchronization-receipt) records the actual tested method.

This section owns repository-to-Library distribution. The ChatGPT maintenance consumer executes it under user authorization; the documentation standard governs verification, each specification owns its tool contract, and the [documentation index](Documentation/README.md) owns release evidence. Core and native reasoning tools do not own retrieval, publishing or Library mutation. GitHub main is authoritative; a ZIP is a verified distribution, not a competing research repository. Nightly **Synchronize Personal Tools** (approximately 02:00 America/Toronto) and the manual command **Synchronize Personal Tools** invoke this same live section. No GitHub Actions, Codex, Work Mode or personal computer is required or authorized for this procedure.

### 1. Freeze the source and discover the active distribution

- Read the live main branch head using [branch metadata](https://api.github.com/repos/thytabakman-jpg/Personal-Tools/branches/main). Freeze its full commit SHA H and enumerate its [Git tree](https://api.github.com/repos/thytabakman-jpg/Personal-Tools/git/trees/main?recursive=1) using H rather than main for the actual request. Reject a truncated inventory; enumerate subtrees if necessary. Use the connected GitHub tools, not a public web-search result or cached file list.
- Runtime scope is every tracked Python file under Core/, Tools/ and Tests/, excluding Tools/pd.py and Tests/test_pd.py until PD/PDAudit is separately authorized. Derive the inventory dynamically; do not hard-code the first release's count. Include the generated runtime README and manifest; exclude caches, temporary files, research archives and development-only machinery.
- List the ChatGPT Library root (follow pagination until the relevant inventory is complete). Find Personal Tools versioned ZIPs by their actual Library metadata, not just name or modification time; materialize the exact backing file ID of the best verified prior runtime. Inspect the ZIP member list and manifest. A same-name skeleton, a filename suffix such as (1), an attachment in this chat, or a generated-file notice is not proof of a usable persistent release.
- Validate all archived Python bytes against their manifest and the historical pinned Git tree. Reject missing, duplicate, unexpected or unsafe archive paths and malformed manifests. Preserve the last usable release if validation fails; recover verified files independently from GitHub instead. Never send stale Library bytes back to GitHub.

### 2. Compare first, transfer only the necessary source

Let B be the verified prior release's path-to-Git-blob map and T the frozen target runtime map. Classify each path as unchanged (same hash), changed, added or removed. Reuse verified unchanged bytes directly from the prior ZIP, omit removed paths from the candidate only, and retrieve changed and added bytes from H. Unchanged tool source and tests are not downloaded or transcribed again. If B and T are identical and runtime instructions/scope have not materially changed, verify the persistent release and finish without creating another ZIP; a documentation-only commit or a verification receipt does not itself invalidate the runtime. Record the verified source commit and separately the current main against which equivalence was established. Never rewrite an archive's historical source identity to pretend it originated at the newer commit.

**Preferred transfer route: verified incremental reconstruction.** Direct cloning or archive downloads from the ordinary Python sandbox failed during the first run because external network access was unavailable. Do not repeatedly try that route. Use the connected GitHub API and ordinary Python as separate capabilities.

1. Read the [comparison endpoint](https://api.github.com/repos/thytabakman-jpg/Personal-Tools/compare/c15a1f7f9c32f9168c354f2b162d6e20fbd5b483...c36755ecd4dce3bab6b4a746c293378044b07980), replacing both example SHAs with the verified prior commit and H. The returned changed-file patches are compact transfer evidence, not an authoritative substitute for the target tree.
2. For a verified old text file and complete unified diff, reduce each consecutive change run into (zero-based old-file line offset, number of removed lines, exact inserted text). Transfer these compact edits to Python in small groups. Apply them to the original line array in descending offset order, preserving whitespace, UTF-8 bytes and final-newline semantics. Do not apply offsets to a progressively shifted array in ascending order. Check old hunk context when available; do not trust a truncated or missing patch. Compare every resulting file to the target blob hash.
3. For additions, missing patches, binary files, ambiguous line endings, missing old bytes, failed patch verification, or excessive change size, retrieve the exact file at H using the GitHub connector's fetch_file with repository_full_name, path, ref=H (UTF-8 or base64 as appropriate). Transfer in manageable batches; fetch exact line ranges if necessary and verify the reconstructed whole file. Never use a guess, reconstructed approximation, or mismatching file. Avoid requesting the entire repository in one connector batch: the first architectural inventory encountered a tool-call limit.
4. Work in a disposable directory. The only admission criterion for a repository source file is exact identity with T. A compact reference implementation of the byte-level check and edit method:

```python
import hashlib

def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\0" + data
    ).hexdigest()

def reconstruct(old: bytes, edits, expected_sha: str) -> bytes:
    # Edits are disjoint old-line coordinates derived from complete hunks.
    # The caller verifies the old blob and hunk context, and preserves newline semantics.
    lines = old.decode("utf-8").splitlines(keepends=True)
    limit = len(lines)
    for start, removed, inserted in sorted(edits, reverse=True):
        if not (0 <= start <= start + removed <= limit):
            raise ValueError("INVALID_OR_OVERLAPPING_EDIT")
        lines[start:start + removed] = [inserted] if inserted else []
        limit = start
    data = "".join(lines).encode("utf-8")
    if git_blob_sha1(data) != expected_sha:
        raise ValueError("TARGET_BLOB_MISMATCH")
    return data
```

Use the exact verified prior bytes and check the full final path/hash inventory, including reused files. A mismatch blocks release; recover only the mismatched file by the fallback route. Do not repeat already successful transfers.

### 3. Verify, package and verify again

Run the complete scoped unit and integration suite in a new ordinary ChatGPT Python process rooted in the clean candidate directory: `python -m unittest discover -s Tests -v`. With PD/PDAudit absent from the scoped distribution, this command discovers every included test. Record actual Python version, test count, failures/errors, exit status and source inventory. Do not count test definitions as test execution. Do not claim semantic qualification beyond the tests. If a test fails, keep the current release and report the defect; no unverified publication.

Use the stable name Personal Tools vX.Y.zip (initial v1; minor increment for compatible improvements; major increment for a breaking change). Keep only scoped source, tests, generated README and manifest; avoid nesting them in an extra directory. The README includes exact invocation/import instructions, native interfaces, links to pinned specifications and this live protocol, and scope limits. Maintain the existing manifest keys artifact, source_repository, source_commit, python, scope, python_files_git_blob_sha1, generated_readme_sha256, test_methods_passed, qualification, previous_release and source_verification. Include a concise record of prior source basis and test results, not old source copies. Compute SHA-256 of the generated archive externally; a ZIP cannot contain its own final digest without self-reference. Verify the ZIP has exactly the expected member set and no unsafe paths; extract to a different clean directory, recheck hashes and rerun all tests. Validate an actual native entry point, not a narrative substitute.

### 4. Publish once and verify persistent retrieval

- Recheck live main before publishing. If its scoped source map or runtime contract changed, reconcile against the newer snapshot and retest; if only unrelated documentation/receipt content changed, record source-equivalence without triggering a needless new release.
- List the Library again before uploading, including possible automatic copies created by file export. Reuse an existing identical archive if its bytes and persistent retrieval verify; otherwise publish one versioned ZIP. For an exported file use its exact returned backing file ID with the Library upload operation; for an unexported local artifact use its verified container path. Never guess an ID or select by filename alone. Record the returned Library file ID, backing file ID, actual path and version. Verify using a fresh Library listing; an upload response or a download link alone is insufficient.
- Materialize the persistent entry by its backing file ID into a different directory. Compare its full SHA-256 with the verified candidate, validate the manifest and every source blob, extract and rerun tests in a clean process; import and execute a real native entry point from that retrieved archive. Confirm main's source equivalence again. This establishes persistent retrieval and bounded runtime execution, not new-conversation discovery.
- A genuinely separate conversation must discover the current Library release without relying on this chat's attachment, path or Python state and execute a requested native tool with its actual inputs and result. Record that witness separately. Until it exists, report fresh-chat qualification OPEN; do not manufacture it from clean-process tests. A manual cross-chat check may be needed if the automation cannot create and verify an independent conversation.

### 5. Retire redundant distributions and record the outcome

Keep one active verified runtime release after the successor's persistent and fresh-chat retrieval are verified. Inventory all relevant prior Library copies, including exact duplicate names and obsolete skeletons. Inspect content and prove that unique information is preserved in GitHub history, current authoritative files or the successor. Match whole-file bytes for exact duplicates. Delete only explicitly authorized superseded distribution copies by their verified Library IDs, then relist to confirm removal. Preserve unrelated files, original research, Git history, and the last usable runtime on failure. A name or older version alone does not establish redundancy. Do not add ZIPs to GitHub main merely to distribute them.

Record source commit, current main at final check, scoped hash map, transfer counts (reused/changed/added/removed), Python version, actual tests and failures, archive name and SHA-256, persistent Library identity and retrieval evidence, native invocation result, fresh-chat witness or OPEN reason, retired IDs and remaining blockers in the documentation index or a concise run receipt. A receipt-only commit must not trigger another release. Distinguish NO_CHANGE_VERIFIED, RUNTIME_PUBLISHED_FRESH_CHAT_OPEN, SYNCHRONIZED, and BLOCKED with evidence. If the saved nightly task cannot be inspected or invoked through a particular automation action, report that action's failure separately from the release result; do not create a duplicate schedule to compensate for an unverified status lookup.

For explicit requests to run a Personal-Tools tool, retrieve the current verified release and invoke the actual Python entry point with a recorded source basis, inputs, output and limits. ChatGPT owns semantic reasoning and candidate generation; Python owns admitted formal computations; Core owns demonstrably shared operations. Repository inspection and semantic reasoning alone are not native execution receipts.
