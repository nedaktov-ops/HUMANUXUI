# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Deterministic, read-only query API over the HUMANUXUI canon.

CUSTOM RECIPE: stdlib canon query fundamentalist. A query never rewrites the
canon; it only selects whole, verbatim rows. No accessors claim that a finding
or a repo has been "validated": confidence, replication status, audit verdict
and link status are copied exactly as the canon records them.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any, Iterable

from . import canon

#: The six ratified verb tags (finding.schema.json, closed set).
RATIFIED_VERBS = ("think", "feel", "act", "react", "interact", "behave")
#: The three-value confidence enum (finding.schema.json, closed set).
CONFIDENCE_LEVELS = ("HIGH", "MEDIUM", "LOW")

_TEXT_FIELDS = ("id", "domain", "title", "claim", "design_implication")


def _as_filter_set(value: Any, label: str) -> set[str] | None:
    """Normalise an optional filter to a set of strings (None == no filter)."""
    if value is None:
        return None
    if isinstance(value, str):
        return {value}
    if isinstance(value, Iterable):
        return set(value)
    raise TypeError("%s filter must be a string or an iterable of strings" % label)


def get_finding(
    finding_id: str, root: str | Path | None = None
) -> dict[str, Any] | None:
    """Return one finding by exact id, or ``None`` when the id is not in canon.

    A lookup miss is not a canon failure: the files were still loaded,
    counted and schema-checked before the lookup.
    """
    if not isinstance(finding_id, str):
        raise TypeError("finding id must be a string")
    by_id = {row["id"]: row for row in canon.load_findings(root)}
    return by_id.get(finding_id)


def search_findings(
    query: str = "",
    verb: str | Iterable[str] | None = None,
    domain: str | Iterable[str] | None = None,
    confidence: str | Iterable[str] | None = None,
    root: str | Path | None = None,
) -> list[dict[str, Any]]:
    """Select whole findings by free text and/or exact metadata filters.

    * ``query`` — case-insensitive substring over id, domain, title, claim and
      design_implication. An empty string matches every row.
    * ``verb`` — one or more of the six ratified verb tags; membership test on
      ``verb_tags``.
    * ``domain`` — exact canonical domain token.
    * ``confidence`` — one or more of HIGH / MEDIUM / LOW (case-insensitive).

    Unknown filter tokens outside the two closed enums are hard errors; a
    well-formed filter that simply matches nothing returns an empty list.
    Rows are returned verbatim and sorted by id.
    """
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    needle = query.strip().casefold()

    verbs = _as_filter_set(verb, "verb")
    if verbs is not None:
        bad = sorted(verbs - set(RATIFIED_VERBS))
        if bad:
            raise canon.CanonError("unratified verb tag(s): %s" % ", ".join(bad))

    domains = _as_filter_set(domain, "domain")

    confidences = _as_filter_set(confidence, "confidence")
    if confidences is not None:
        confidences = {str(value).upper() for value in confidences}
        bad = sorted(confidences - set(CONFIDENCE_LEVELS))
        if bad:
            raise canon.CanonError("unknown confidence level(s): %s" % ", ".join(bad))

    hits: list[dict[str, Any]] = []
    for row in canon.load_findings(root):
        if needle and not any(
            needle in str(row.get(field, "")).casefold() for field in _TEXT_FIELDS
        ):
            continue
        if verbs is not None and not verbs.intersection(row["verb_tags"]):
            continue
        if domains is not None and row["domain"] not in domains:
            continue
        if confidences is not None and row["confidence"] not in confidences:
            continue
        hits.append(row)
    return sorted(hits, key=lambda row: row["id"])


def findings_for_ids(
    ids: Iterable[str], root: str | Path | None = None
) -> list[dict[str, Any]]:
    """Return the canon rows for the given ids, sorted by id, de-duplicated.

    Ids absent from the canon are omitted, never invented. This is the
    advisory citation resolver used by the CLI/evidence-map packets: an
    unresolved citation is visible as a missing row, not a softened label.
    """
    if isinstance(ids, str):
        wanted = {ids}
    elif isinstance(ids, Iterable):
        wanted = set(ids)
    else:
        raise TypeError("ids must be a string or an iterable of strings")
    by_id = {row["id"]: row for row in canon.load_findings(root)}
    return [by_id[rid] for rid in sorted(wanted) if rid in by_id]


def _counts_by(rows: list[dict[str, Any]], field: str) -> dict[str, int]:
    return dict(sorted(Counter(str(row.get(field)) for row in rows).items()))


def stats(root: str | Path | None = None) -> dict[str, Any]:
    """Return deterministic corpus statistics with labels copied verbatim.

    WEAK / UNVERIFIED counts are reported as recorded; they are never
    translated into PASS or into a conformance claim.
    """
    findings = canon.load_findings(root)
    repos = canon.load_repos(root)
    versions = sorted({str(row.get("canon_version")) for row in findings})
    verb_counts: Counter[str] = Counter()
    for row in findings:
        verb_counts.update(row["verb_tags"])
    return {
        "findings": len(findings),
        "repos": len(repos),
        "canon_version": versions[0] if versions else None,
        "confidence": _counts_by(findings, "confidence"),
        "replication_status": _counts_by(findings, "replication_status"),
        "audit_verdict": _counts_by(findings, "audit_verdict"),
        "verbs": dict(sorted(verb_counts.items())),
        "repo_audit_verdict": _counts_by(repos, "audit_verdict"),
        "repo_link_status": _counts_by(repos, "link_status"),
        "label": canon.LABEL,
    }


def canon_counts(root: str | Path | None = None) -> dict[str, int]:
    """Return the two frozen row counts after full load-time validation."""
    return {
        "findings": len(canon.load_findings(root)),
        "repos": len(canon.load_repos(root)),
    }
