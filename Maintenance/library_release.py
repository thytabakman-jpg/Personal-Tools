"""Idempotent decision support for publishing versioned Personal Tools ZIPs.

Pure decision helper only: it never uploads, renames, or deletes Library files.
The ChatGPT host supplies a complete inventory and verified SHA-256 values,
then performs at most the one action the decision admits.
"""
from __future__ import annotations

from dataclasses import dataclass
import re

_CANONICAL = re.compile(r"^Personal Tools v(?P<major>[1-9]\d*)\.(?P<minor>0|[1-9]\d*)\.zip$")
_DUPLICATE = re.compile(r"^Personal Tools v(?P<major>[1-9]\d*)\.(?P<minor>0|[1-9]\d*)\((?P<copy>[1-9]\d*)\)\.zip$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ALLOWED_ATTEMPTS = {"NOT_STARTED", "ABSENCE_PROVEN", "FAILED_BEFORE_DISPATCH"}
_RECONCILE_ATTEMPTS = {"INTENT_RECORDED", "UNKNOWN_OUTCOME", "UPLOAD_RESPONSE_UNKNOWN",
                       "UPLOAD_SUCCEEDED", "READBACK_PENDING"}


@dataclass(frozen=True)
class LibraryEntry:
    name: str
    file_id: str
    library_file_id: str
    sha256: str | None
    created_at: str = ""


@dataclass(frozen=True)
class PublicationDecision:
    status: str
    action: str
    release_name: str
    candidate_sha256: str
    reuse_entry: LibraryEntry | None = None
    rename_entry: LibraryEntry | None = None
    exact_duplicate_entries: tuple[LibraryEntry, ...] = ()
    blockers: tuple[str, ...] = ()
    reason: str = ""


def _release_version(name: str) -> tuple[int, int] | None:
    match = _CANONICAL.fullmatch(name) or _DUPLICATE.fullmatch(name)
    return None if match is None else (int(match.group("major")), int(match.group("minor")))


def _entry(value) -> LibraryEntry:
    if type(value) is LibraryEntry:
        row = value
    elif isinstance(value, dict):
        row = LibraryEntry(
            name=value.get("name", ""),
            file_id=value.get("file_id", ""),
            library_file_id=value.get("library_file_id", ""),
            sha256=value.get("sha256"),
            created_at=value.get("created_at", ""),
        )
    else:
        raise ValueError("LIBRARY_ENTRY_TYPE_INVALID")
    if (type(row.name) is not str or _release_version(row.name) is None
            or type(row.file_id) is not str or not row.file_id.strip()
            or type(row.library_file_id) is not str or not row.library_file_id.strip()
            or (row.sha256 is not None and
                (type(row.sha256) is not str or not _SHA256.fullmatch(row.sha256)))
            or type(row.created_at) is not str):
        raise ValueError("LIBRARY_ENTRY_INVALID")
    return row


def decide_publication(
    release_name: str,
    candidate_sha256: str,
    entries,
    *,
    inventory_complete: bool,
    exclusive_publisher: bool,
    attempt_state: str = "NOT_STARTED",
) -> PublicationDecision:
    """Choose reuse, one upload, reconciliation, or a safe block.

    attempt_state is durable host evidence for this exact release-name/hash pair.
    After an upload may have been dispatched, reconcile until presence or
    absence is established. A fresh upload is never inferred from a timeout.
    """
    if type(release_name) is not str or _CANONICAL.fullmatch(release_name) is None:
        raise ValueError("CANONICAL_RELEASE_NAME_REQUIRED")
    if type(candidate_sha256) is not str or not _SHA256.fullmatch(candidate_sha256):
        raise ValueError("CANDIDATE_SHA256_REQUIRED")
    if type(inventory_complete) is not bool or type(exclusive_publisher) is not bool:
        raise ValueError("BOOLEAN_PUBLICATION_EVIDENCE_REQUIRED")
    if type(attempt_state) is not str:
        raise ValueError("ATTEMPT_STATE_INVALID")
    if attempt_state not in _ALLOWED_ATTEMPTS | _RECONCILE_ATTEMPTS:
        raise ValueError("UNKNOWN_ATTEMPT_STATE")
    rows = tuple(_entry(x) for x in entries)
    if len({(x.file_id, x.library_file_id) for x in rows}) != len(rows):
        raise ValueError("DUPLICATE_LIBRARY_IDENTITY")

    version = _release_version(release_name)
    same_version = tuple(x for x in rows if _release_version(x.name) == version)
    matching = tuple(x for x in rows if x.sha256 == candidate_sha256)
    canonical = next((x for x in same_version if x.name == release_name), None)

    if any(x.sha256 is None for x in same_version):
        return PublicationDecision("BLOCKED", "MATERIALIZE_AND_HASH", release_name,
            candidate_sha256, blockers=("SAME_VERSION_HASH_UNKNOWN",),
            reason="A same-version Library entry exists but its bytes have not been verified.")

    if any(x.sha256 != candidate_sha256 for x in same_version):
        return PublicationDecision("BLOCKED", "RESOLVE_VERSION_CONFLICT", release_name,
            candidate_sha256, blockers=("SAME_VERSION_DIFFERENT_CONTENT",),
            reason="The release name is occupied by different bytes; never overwrite or suffix silently.")

    if matching:
        same_version_matches = tuple(x for x in matching if _release_version(x.name) == version)
        pool = same_version_matches or matching
        chosen = canonical if canonical in pool else sorted(
            pool, key=lambda x: (x.created_at or "~", x.name, x.library_file_id)
        )[0]
        rename = chosen if (_release_version(chosen.name) == version
                            and chosen.name != release_name and not canonical) else None
        duplicates = tuple(x for x in same_version_matches if x != chosen)
        return PublicationDecision("REUSE_EXISTING", "REUSE", release_name,
            candidate_sha256, reuse_entry=chosen, rename_entry=rename,
            exact_duplicate_entries=duplicates,
            reason="An existing Library object has the exact candidate SHA-256; do not upload again.")

    if attempt_state in _RECONCILE_ATTEMPTS:
        return PublicationDecision("RECONCILE_ONLY", "RELIST_AND_VERIFY", release_name,
            candidate_sha256, blockers=("PRIOR_UPLOAD_OUTCOME_UNRESOLVED",),
            reason="An upload may already have been dispatched; a retry is not admitted.")

    if not inventory_complete:
        return PublicationDecision("BLOCKED", "COMPLETE_LIBRARY_INVENTORY", release_name,
            candidate_sha256, blockers=("LIBRARY_INVENTORY_INCOMPLETE",),
            reason="Absence cannot be established from a partial listing.")

    if not exclusive_publisher:
        return PublicationDecision("BLOCKED", "ESTABLISH_SINGLE_PUBLISHER", release_name,
            candidate_sha256, blockers=("EXCLUSIVE_PUBLISHER_NOT_ESTABLISHED",),
            reason="Concurrent publishers can create duplicate-suffix copies.")

    if attempt_state not in _ALLOWED_ATTEMPTS:
        raise ValueError("UPLOAD_NOT_ADMITTED")
    return PublicationDecision("UPLOAD_ONCE", "UPLOAD_ONCE", release_name,
        candidate_sha256,
        reason="Complete inventory proves no matching bytes or occupied version; one publisher is admitted.")
