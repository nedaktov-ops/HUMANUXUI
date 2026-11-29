#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_challenge.py — source-bound dogma challenge over the §7 folklore register.

CUSTOM RECIPE: source-based dogma challenger. A claim may only be challenged
from a registered, evidence-backed correction; this module never fabricates a
source, never upgrades a status and never asserts more than the cited source
does. Every printed field is copied verbatim from either
``psychology-research/PSYCHOLOGY-FINAL-REPORT.md`` §7 (the folklore register) or
a canon row in ``canon/data/findings.jsonl`` (via ``hux_engine``, read-only).
IDs written as ``f17`` in §7 are mapped to zero-padded ``P19-F17`` and are kept
only when they actually resolve in canon; an unresolved id is never printed as
if it were real.

Hard rules, enforced by construction:

* no network, no DOI resolution, no registry call, no clock, no randomness;
* no corpus/canon/baseline write — every canon access goes through the
  read-only ``hux_engine`` query API;
* ``--upgrade`` is always refused with exit 2: no agent may promote a finding;
* an unknown claim or id exits 2 — there is no fail-open path;
* the verbatim staple ``NOT PROVEN — advisory evidence, not a gate`` is the
  only verdict this module ever issues. It is not a measurement and not a gate.

Version 0.1.0. Trace: HUX-BUILD-M-02-20261129.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VERSION = "0.1.0"
LABEL = "NOT PROVEN — advisory evidence, not a gate"
TRACE = "HUX-BUILD-M-02-20261129"
CORRECTION_SOURCE = "psychology-research/PSYCHOLOGY-FINAL-REPORT.md §7"
REPORT_REL = "psychology-research/PSYCHOLOGY-FINAL-REPORT.md"

# Tokens this tool must never assert in its own voice. They are not looked for
# in a §7 correction: that text is a verbatim source quote, and quoting a
# source is not the same as making a claim (one correction, colour psychology,
# legitimately says "accessible contrast").
FORBIDDEN_ASSERTIONS = ("validated", "certified", "wow", "100×", "disproven")

_FILE_TOKEN = re.compile(r"(P\d+)-[a-z0-9-]+\.md")
_RANGE = re.compile(r"f(\d+)\s*[–—-]\s*f?(\d+)")
_SINGLE = re.compile(r"f(\d+)")


def _default_root() -> Path:
    """scripts/hux_challenge.py -> project root; no I/O, no environment read."""
    return Path(__file__).resolve().parent.parent


def _load_engine(root: Path) -> Any:
    """Import the local read-only canon query library from ``engine/python``.

    No third-party dependency: ``hux_engine`` is the project's own stdlib API,
    and importing it has no side effects (no canon file is opened until a
    query is made).
    """
    engine_py = root / "engine" / "python"
    if str(engine_py) not in sys.path:
        sys.path.insert(0, str(engine_py))
    import hux_engine as h  # noqa: WPS433 - local stdlib package, not a dep

    return h


def _finding_ids_from_refs(refs: str) -> list[str]:
    """Expand ``P19-*.md f17`` / ``f1–f3`` into zero-padded canon ids.

    Only the third column of a §7 row is parsed. A file token scopes the
    following ``f`` numbers until the next file token, so a row that mixes
    files (e.g. ``P10-… f1–f2``) cannot misattribute an id to the wrong file.
    """
    spans = list(_FILE_TOKEN.finditer(refs))
    found: set[str] = set()
    for index, match in enumerate(spans):
        prefix = match.group(1)
        end = spans[index + 1].start() if index + 1 < len(spans) else len(refs)
        segment = refs[match.end() : end]
        for range_match in _RANGE.finditer(segment):
            low, high = int(range_match.group(1)), int(range_match.group(2))
            if low <= high:
                found.update(
                    f"{prefix}-F{number:02d}" for number in range(low, high + 1)
                )
        # Remove ranges before scanning singletons so "f1–f2" cannot also
        # contribute a spurious f2 twice; de-duplication makes order moot.
        remainder = _RANGE.sub("", segment)
        for single in _SINGLE.finditer(remainder):
            found.add(f"{prefix}-F{int(single.group(1)):02d}")
    return sorted(found)


def _parse_register(root: Path, h: Any) -> list[dict[str, Any]]:
    """Build the register from §7 rows whose cited findings resolve in canon.

    A row is registered only if at least one of its §7-referenced ids resolves.
    Unresolved ids are dropped, never printed; this is the fail-closed filter
    that keeps an invented id out of the output.
    """
    report = root / REPORT_REL
    if not report.is_file():
        raise FileNotFoundError(f"missing folklore register source: {report}")
    text = report.read_text(encoding="utf-8")
    if "## 7. Folklore dismantled" not in text:
        raise ValueError("§7 folklore register not found in " + REPORT_REL)
    section = text.split("## 7. Folklore dismantled", 1)[1].split("\n## 8.", 1)[0]

    by_id = {row["id"]: row for row in h.canon.load_findings(root)}
    register: list[dict[str, Any]] = []
    for line in section.splitlines():
        if not line.lstrip().startswith("|") or "---" in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        popular, correction, refs = cells[0], cells[1], cells[2]
        if popular.startswith("Popular claim") or not refs:
            continue  # table header / separator, not a folklore row
        resolved = [fid for fid in _finding_ids_from_refs(refs) if fid in by_id]
        if not resolved:
            continue
        register.append(
            {
                "popular_claim": popular,
                "verified_correction": correction,
                "correction_source": CORRECTION_SOURCE,
                "finding_ids": resolved,
            }
        )
    if not register:
        raise ValueError("no registered folklore row resolved to a canon finding")
    return register


def _normalise(text: str) -> str:
    """Case-fold, drop wrapping quotes and collapse whitespace for matching."""
    value = text.strip().strip('"').strip().casefold()
    return " ".join(value.split())


def _assert_no_invented_assertion(text: str) -> None:
    """Refuse a generated field that carries a forbidden assertion token."""
    lowered = text.casefold()
    for token in FORBIDDEN_ASSERTIONS:
        if token in lowered:
            raise ValueError(f"generated field carries forbidden token: {token}")


def _match_claim(register: list[dict[str, Any]], claim: str) -> dict[str, Any]:
    """Match one registered folklore claim; refuse no-match and ambiguity."""
    needle = _normalise(claim)
    if not needle:
        raise LookupError("empty --claim")
    hits = [row for row in register if needle in _normalise(row["popular_claim"])]
    if not hits:
        raise LookupError("claim is not in the §7 register: " + claim)
    if len(hits) > 1:
        raise LookupError("ambiguous --claim; refusing to pick one: " + claim)
    _assert_no_invented_assertion(hits[0]["popular_claim"])
    return hits[0]


def _match_id(register: list[dict[str, Any]], finding_id: str) -> dict[str, Any]:
    """Resolve a canon id through a registered §7 row; refuse otherwise."""
    wanted = finding_id.strip().upper()
    if not re.fullmatch(r"P\d+-F\d{2}", wanted):
        raise LookupError("malformed finding id (expected Pnn-Fnn): " + finding_id)
    hits = [row for row in register if wanted in row["finding_ids"]]
    if not hits:
        raise LookupError("finding id is not in the §7 register: " + finding_id)
    if len(hits) > 1:
        raise LookupError("ambiguous --id; refusing to pick one: " + finding_id)
    _assert_no_invented_assertion(hits[0]["popular_claim"])
    return hits[0]


def _evidence_locators(row: dict[str, Any], kind: str) -> list[str]:
    """Copy verbatim evidence locators of one kind; never synthesise a URL."""
    return [
        str(item["locator"])
        for item in row.get("evidence", [])
        if isinstance(item, dict)
        and item.get("kind") == kind
        and isinstance(item.get("locator"), str)
        and item["locator"]
    ]


def _build_record(
    row: dict[str, Any],
    register: list[dict[str, Any]],
    h: Any,
    root: Path,
    query_kind: str,
    query_value: str,
) -> dict[str, Any]:
    """Produce the output record; every research field is a verbatim copy."""
    findings: list[dict[str, Any]] = []
    for canon_row in h.findings_for_ids(row["finding_ids"], root=root):
        findings.append(
            {
                "id": canon_row["id"],
                "title": canon_row.get("title"),
                "claim": canon_row.get("claim"),
                "confidence": canon_row.get("confidence"),
                "confidence_note": canon_row.get("confidence_note"),
                "replication_status": canon_row.get("replication_status"),
                "audit_verdict": canon_row.get("audit_verdict"),
                "source_confidence_label": canon_row.get("source_confidence_label"),
                "last_verified": canon_row.get("last_verified"),
                "source_provenance": canon_row.get("source_provenance"),
                "source_urls": _evidence_locators(canon_row, "URL"),
                "source_dois": _evidence_locators(canon_row, "DOI"),
                "content_hash": canon_row.get("content_hash"),
            }
        )
    if not findings:
        raise LookupError("registered row has no canon-resolvable finding")
    urls = sorted({url for finding in findings for url in finding["source_urls"]})
    return {
        "tool": "hux_challenge",
        "version": VERSION,
        "trace": TRACE,
        "label": LABEL,
        "stamp": LABEL,
        "correction_source": CORRECTION_SOURCE,
        "query": {"kind": query_kind, "value": query_value},
        "popular_claim": row["popular_claim"],
        "verified_correction": row["verified_correction"],
        "finding_ids": [finding["id"] for finding in findings],
        "findings": findings,
        "source_urls": urls,
        "upgrade_refused": False,
    }


def _render_text(record: dict[str, Any]) -> str:
    """Human-readable rendering: verbatim fields, no score, no outcome claim."""
    lines = [
        f"hux challenge {VERSION} | {LABEL}",
        f"trace: {TRACE}",
        f"query: {record['query']['kind']} {record['query']['value']!r}",
        "",
        "popular claim (§7 verbatim):",
        "  " + record["popular_claim"],
        "",
        "verified correction (§7 verbatim):",
        "  " + record["verified_correction"],
        "",
        "correction source: " + record["correction_source"],
        "",
        "finding ids (canon-resolved only): " + ", ".join(record["finding_ids"]),
        "",
        "findings (verbatim canon fields):",
    ]
    for finding in record["findings"]:
        lines.extend(
            [
                f"  [{finding['id']}]",
                f"    title: {finding['title']}",
                f"    claim: {finding['claim']}",
                f"    confidence: {finding['confidence']}",
                f"    confidence_note: {finding['confidence_note']}",
                f"    replication_status: {finding['replication_status']}",
                f"    audit_verdict: {finding['audit_verdict']}",
                f"    source_confidence_label: {finding['source_confidence_label']}",
                f"    last_verified: {finding['last_verified']}",
                "    source_provenance: "
                + json.dumps(
                    finding["source_provenance"], ensure_ascii=False, sort_keys=True
                ),
                "    source_urls: "
                + (
                    ", ".join(finding["source_urls"])
                    if finding["source_urls"]
                    else "(none)"
                ),
                "    source_dois: "
                + (
                    ", ".join(finding["source_dois"])
                    if finding["source_dois"]
                    else "(none)"
                ),
                f"    content_hash: {finding['content_hash']}",
            ]
        )
    lines.extend(
        [
            "",
            "source urls: "
            + (", ".join(record["source_urls"]) if record["source_urls"] else "(none)"),
            "",
            "stamp: " + LABEL,
        ]
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux challenge",
        description="Source-bound folklore challenge over the §7 register. " + LABEL,
    )
    parser.add_argument(
        "--root", default=str(_default_root()), help="project root (default: derived)"
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--claim", default=None, help="popular claim from §7")
    source.add_argument(
        "--id", dest="finding_id", default=None, help="canon finding id Pnn-Fnn"
    )
    parser.add_argument("--format", choices=("json", "text"), default="text")
    parser.add_argument(
        "--upgrade",
        action="store_true",
        help="always refused: no agent may promote a finding's status",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    # Accept both `hux_challenge.py challenge ...` (standalone) and a delegated
    # `... challenge ...` argv from scripts/hux.py.
    if args_list and args_list[0] == "challenge":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    # --upgrade is refused unconditionally, before any lookup or output.
    if args.upgrade:
        print(
            "REFUSED: --upgrade is not available; no agent may promote a finding's status.",
            file=sys.stderr,
        )
        print("stamp: " + LABEL, file=sys.stderr)
        return 2

    root = Path(args.root).expanduser().resolve()
    try:
        h = _load_engine(root)
        register = _parse_register(root, h)
        if args.claim is not None:
            row = _match_claim(register, args.claim)
            query_kind, query_value = "claim", args.claim
        else:
            row = _match_id(register, args.finding_id or "")
            query_kind, query_value = "id", args.finding_id or ""
        record = _build_record(row, register, h, root, query_kind, query_value)
    except LookupError as exc:
        print("FAIL-INPUT: " + str(exc), file=sys.stderr)
        print("stamp: " + LABEL, file=sys.stderr)
        return 2
    except (OSError, ValueError, TypeError) as exc:
        print("FAIL-INPUT: " + type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        print("stamp: " + LABEL, file=sys.stderr)
        return 2

    if args.format == "json":
        print(json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(_render_text(record))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
