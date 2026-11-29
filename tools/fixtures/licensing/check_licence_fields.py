#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Offline licence-field checker for HUMANUXUI.

Uses the Python standard library only. It opens local files read-only:

* the verified source — ``canon/data/licence-census.jsonl`` when the derived
  overlay is present, otherwise the corpus ``canon/data/repos.jsonl``;
* a control fixture holding a ``NOASSERTION`` control row (default
  ``tools/fixtures/licensing/control-rows.jsonl``), read-only.

The certified corpus ``canon/data/repos.jsonl`` is never edited by this tool.
No network access, no writes, no corpus edits, no gate claim. A check that
cannot run is an error (exit 2), never a pass.

Census mode (overlay present)
-----------------------------
The overlay is the verified source: counts are read from it, never inferred
from the corpus ``licence`` field. Consistency means the overlay parses, every
row has the fixed schema and a coherent ``status``/``spdx_id`` pair, and the
totals match the figures declared in ``evidence/licence-census.md``:
1,566 rows, 1,250 RESOLVED and 316 UNKNOWN. A 404/403/NOASSERTION/no-licence
result is UNKNOWN — recorded, never filled in by inference. UNKNOWN rows are
evidence gaps, not checker findings: they do not by themselves fail the run.
The NOASSERTION control row is still executed and must classify as expected.

Exit codes
----------
0  the census overlay exists and is consistent (and all control rows, including
   NOASSERTION, classify as expected); or, with no overlay, the corpus is
   non-empty, every row carries a resolved expression and controls pass.
1  inconsistency: census schema/status/spdx_id or declared totals wrong, a
   corpus row missing/null/empty/NOASSERTION/LicenseRef-/non-string, the corpus
   is empty, or a control row was not classified as expected.
2  usage, I/O or JSON parse error.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

# tools/fixtures/licensing/check_licence_fields.py -> repository root
ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CORPUS = ROOT / "canon" / "data" / "repos.jsonl"
DEFAULT_CENSUS = ROOT / "canon" / "data" / "licence-census.jsonl"
DEFAULT_CONTROL = Path(__file__).resolve().parent / "control-rows.jsonl"

MISSING = "missing"
NULL = "null"
EMPTY = "empty"
NOASSERTION = "NOASSERTION"
LICENSEREF = "LicenseRef-"
NON_STRING = "non_string"
EXPRESSION = "expression"

ORDER = (EXPRESSION, MISSING, NULL, EMPTY, NOASSERTION, LICENSEREF, NON_STRING)
FINDINGS = frozenset({MISSING, NULL, EMPTY, NOASSERTION, LICENSEREF, NON_STRING})

LABELS = {
    EXPRESSION: "resolved SPDX expression",
    MISSING: "missing licence key",
    NULL: "null licence",
    EMPTY: "empty-string licence",
    NOASSERTION: "NOASSERTION (unknown)",
    LICENSEREF: "LicenseRef- (manual review)",
    NON_STRING: "non-string licence",
}

# Declared in evidence/licence-census.md (derived data, 2026-11-29). These are
# comparison constants, not values copied from the corpus licence field.
DECLARED_ROWS = 1566
DECLARED_RESOLVED = 1250
DECLARED_UNKNOWN = 316
CENSUS_RESOLVED = "RESOLVED"
CENSUS_UNKNOWN = "UNKNOWN"
CENSUS_STATUSES = (CENSUS_RESOLVED, CENSUS_UNKNOWN)
CENSUS_SCHEMA = (
    "checked_at",
    "evidence_key",
    "repo",
    "source_api",
    "spdx_id",
    "status",
    "url",
)


def classify(row: dict[str, Any]) -> str:
    """Return exactly one licence-field class for a canonical row."""
    if "licence" not in row:
        return MISSING
    value = row["licence"]
    if value is None:
        return NULL
    if not isinstance(value, str):
        return NON_STRING
    text = value.strip()
    if not text:
        return EMPTY
    if text.upper() == NOASSERTION:
        return NOASSERTION
    if LICENSEREF in text:
        return LICENSEREF
    return EXPRESSION


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    """Read a local JSONL file into a list of objects. Never writes or fetches."""
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: invalid JSON: {exc.msg}") from exc
            if not isinstance(obj, dict):
                raise ValueError(f"{path}:{line_no}: row is not a JSON object")
            rows.append(obj)
    return rows


def check_controls(path: Path) -> tuple[bool, list[dict[str, str]]]:
    """Prove the classifier can detect NOASSERTION and other failure classes."""
    results: list[dict[str, str]] = []
    noassertion_seen = False
    for index, row in enumerate(load_jsonl(path), 1):
        got = classify(row)
        expected = str(row.get("expected", ""))
        if got == NOASSERTION:
            noassertion_seen = True
        results.append(
            {
                "id": str(row.get("id", f"control-row-{index}")),
                "expected": expected,
                "got": got,
                "ok": "OK" if got == expected else "MISMATCH",
            }
        )
    passed = (
        bool(results) and noassertion_seen and all(r["ok"] == "OK" for r in results)
    )
    return passed, results


def check_census(
    rows: list[dict[str, Any]],
) -> tuple[bool, Counter[str], list[str]]:
    """Validate the derived census overlay against its declared figures.

    Returns (consistent, counts, issues). UNKNOWN is a valid recorded status;
    it is never converted into a resolved identifier or a checker finding.
    """
    issues: list[str] = []
    counts: Counter[str] = Counter()
    for index, row in enumerate(rows, 1):
        missing_keys = [key for key in CENSUS_SCHEMA if key not in row]
        if missing_keys:
            issues.append(f"row {index}: missing keys {', '.join(missing_keys)}")
        status = row.get("status")
        spdx_id = row.get("spdx_id")
        if status not in CENSUS_STATUSES:
            issues.append(f"row {index}: status {status!r} not in {CENSUS_STATUSES}")
            continue
        if not isinstance(spdx_id, str):
            issues.append(f"row {index}: spdx_id is not a string")
            continue
        if status == CENSUS_RESOLVED:
            text = spdx_id.strip()
            if (
                not text
                or text.upper() in (NOASSERTION, CENSUS_UNKNOWN)
                or LICENSEREF in text
            ):
                issues.append(
                    f"row {index}: RESOLVED has unresolved spdx_id {spdx_id!r}"
                )
            else:
                counts[CENSUS_RESOLVED] += 1
        else:
            if spdx_id != CENSUS_UNKNOWN:
                issues.append(f"row {index}: UNKNOWN has spdx_id {spdx_id!r}")
            else:
                counts[CENSUS_UNKNOWN] += 1
        for key in ("evidence_key", "repo", "url"):
            if not isinstance(row.get(key), str) or not str(row.get(key, "")).strip():
                issues.append(f"row {index}: empty or non-string {key}")
    if len(rows) != DECLARED_ROWS:
        issues.append(f"row count {len(rows)} != declared {DECLARED_ROWS}")
    if counts[CENSUS_RESOLVED] != DECLARED_RESOLVED:
        issues.append(
            f"RESOLVED {counts[CENSUS_RESOLVED]} != declared {DECLARED_RESOLVED}"
        )
    if counts[CENSUS_UNKNOWN] != DECLARED_UNKNOWN:
        issues.append(
            f"UNKNOWN {counts[CENSUS_UNKNOWN]} != declared {DECLARED_UNKNOWN}"
        )
    return not issues, counts, issues


def render_text(
    corpus_path: Path,
    total: int,
    counts: Counter[str],
    findings: int,
    control_path: Path,
    controls_ok: bool,
    controls: list[dict[str, str]],
    verdict: str,
    exit_code: int,
) -> str:
    lines = [
        "HUMANUXUI licence-field check (offline, stdlib only, no network, no corpus edit)",
        f"corpus: {corpus_path}",
        f"rows:   {total}",
        "",
        "Corpus licence-field counts:",
    ]
    for key in ORDER:
        lines.append(f"  {LABELS[key]:<32} {counts.get(key, 0):>6}")
    lines += [
        "",
        f"Control fixture: {control_path}",
    ]
    for row in controls:
        lines.append(
            f"  {row['id']:<28} expected={row['expected']:<12} "
            f"got={row['got']:<12} {row['ok']}"
        )
    lines += [
        f"CONTROL: {'PASS' if controls_ok else 'FAIL'} "
        f"({sum(1 for r in controls if r['ok'] == 'OK')}/{len(controls)} "
        "rows classified as expected; NOASSERTION control present)",
        "",
        f"FINDINGS: {findings} row(s) without a resolved licence expression",
        f"VERDICT: {verdict} — this is a diagnostic check, not a gate claim",
        f"EXIT={exit_code}",
    ]
    return "\n".join(lines)


def render_census_text(
    census_path: Path,
    total: int,
    counts: Counter[str],
    consistent: bool,
    issues: list[str],
    control_path: Path,
    controls_ok: bool,
    controls: list[dict[str, str]],
    verdict: str,
    exit_code: int,
) -> str:
    """Render the census-overlay result (derived, verified source)."""
    lines = [
        "HUMANUXUI licence-field check (offline, stdlib only, no network, no corpus edit)",
        f"verified source: {census_path} (derived overlay; corpus byte-unchanged)",
        f"rows: {total}",
        "",
        "Census status counts (read from the verified source):",
        f"  RESOLVED (SPDX identifier recorded)       {counts.get(CENSUS_RESOLVED, 0):>6}",
        f"  UNKNOWN  (not verified; never inferred)   {counts.get(CENSUS_UNKNOWN, 0):>6}",
        "",
        f"Control fixture: {control_path}",
    ]
    for row in controls:
        lines.append(
            f"  {row['id']:<28} expected={row['expected']:<12} "
            f"got={row['got']:<12} {row['ok']}"
        )
    lines += [
        f"CONTROL: {'PASS' if controls_ok else 'FAIL'} "
        f"({sum(1 for r in controls if r['ok'] == 'OK')}/{len(controls)} "
        "rows classified as expected; NOASSERTION control present)",
        "",
        f"CONSISTENCY: {'PASS' if consistent else 'FAIL'} "
        f"(declared {DECLARED_RESOLVED} RESOLVED / {DECLARED_UNKNOWN} UNKNOWN "
        f"over {DECLARED_ROWS} rows)",
    ]
    for issue in issues:
        lines.append(f"  - {issue}")
    lines += [
        f"UNKNOWN rows: {counts.get(CENSUS_UNKNOWN, 0)} recorded as UNKNOWN — "
        "not filled by inference, precedent or the corpus licence field",
        f"VERDICT: {verdict} — diagnostic check under amended rules; not a gate "
        "claim; NO-HUMAN-EVIDENCE limitation intact",
        f"EXIT={exit_code}",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Offline licence-field checker. Uses the census overlay as "
        "the verified source when present, else canon/data/repos.jsonl."
    )
    parser.add_argument(
        "--path", type=Path, default=DEFAULT_CORPUS, help="corpus JSONL (read-only)"
    )
    parser.add_argument(
        "--census",
        type=Path,
        default=DEFAULT_CENSUS,
        help="verified census overlay JSONL (read-only); used when present",
    )
    parser.add_argument(
        "--control",
        type=Path,
        default=DEFAULT_CONTROL,
        help="control fixture JSONL (read-only)",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    census_mode = args.census.is_file()
    try:
        if census_mode:
            census_rows = load_jsonl(args.census)
            consistent, census_counts, census_issues = check_census(census_rows)
        else:
            corpus_rows = load_jsonl(args.path)
        controls_ok, controls = check_controls(args.control)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if census_mode:
        verdict = "PASS" if consistent and controls_ok else "FAIL"
        exit_code = 0 if verdict == "PASS" else 1
        if args.format == "json":
            payload = {
                "tool": "check_licence_fields.py",
                "offline": True,
                "network_access": False,
                "source": "census",
                "census": str(args.census),
                "total_rows": len(census_rows),
                "counts": {
                    CENSUS_RESOLVED: census_counts.get(CENSUS_RESOLVED, 0),
                    CENSUS_UNKNOWN: census_counts.get(CENSUS_UNKNOWN, 0),
                },
                "declared": {
                    "rows": DECLARED_ROWS,
                    CENSUS_RESOLVED: DECLARED_RESOLVED,
                    CENSUS_UNKNOWN: DECLARED_UNKNOWN,
                },
                "consistent": consistent,
                "issues": census_issues,
                "control": {
                    "path": str(args.control),
                    "pass": controls_ok,
                    "rows": controls,
                },
                "verdict": verdict,
                "exit": exit_code,
                "no_gate_claim": True,
                "no_human_evidence": True,
            }
            print(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2))
        else:
            print(
                render_census_text(
                    args.census,
                    len(census_rows),
                    census_counts,
                    consistent,
                    census_issues,
                    args.control,
                    controls_ok,
                    controls,
                    verdict,
                    exit_code,
                )
            )
        return exit_code

    counts: Counter[str] = Counter(classify(row) for row in corpus_rows)
    findings = sum(counts.get(key, 0) for key in FINDINGS)
    empty_corpus = not corpus_rows
    ok = (not empty_corpus) and findings == 0 and controls_ok
    verdict = "PASS" if ok else "FAIL"
    exit_code = 0 if ok else 1

    if args.format == "json":
        payload = {
            "tool": "check_licence_fields.py",
            "offline": True,
            "network_access": False,
            "source": "corpus",
            "corpus": str(args.path),
            "total_rows": len(corpus_rows),
            "counts": {key: counts.get(key, 0) for key in ORDER},
            "findings": findings,
            "empty_corpus": empty_corpus,
            "control": {
                "path": str(args.control),
                "pass": controls_ok,
                "rows": controls,
            },
            "verdict": verdict,
            "exit": exit_code,
            "no_gate_claim": True,
        }
        print(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print(
            render_text(
                args.path,
                len(corpus_rows),
                counts,
                findings,
                args.control,
                controls_ok,
                controls,
                verdict,
                exit_code,
            )
        )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
