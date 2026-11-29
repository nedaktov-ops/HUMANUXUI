#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Offline licence-field checker for ``canon/data/repos.jsonl``.

Uses the Python standard library only. It opens exactly two local files:

* the corpus (default ``canon/data/repos.jsonl``), read-only;
* a control fixture holding a ``NOASSERTION`` control row (default
  ``tools/fixtures/licensing/control-rows.jsonl``), read-only.

No network access, no writes, no corpus edits, no gate claim. A check that
cannot run is an error (exit 2), never a pass.

Exit codes
----------
0  corpus is non-empty, every row carries a resolved expression, and every
   control row (including NOASSERTION) classified as expected.
1  findings: a corpus row is missing/null/empty/NOASSERTION/LicenseRef-/non-string,
   the corpus is empty, or a control row was not classified as expected.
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Offline licence-field checker over canon/data/repos.jsonl."
    )
    parser.add_argument(
        "--path", type=Path, default=DEFAULT_CORPUS, help="corpus JSONL (read-only)"
    )
    parser.add_argument(
        "--control",
        type=Path,
        default=DEFAULT_CONTROL,
        help="control fixture JSONL (read-only)",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    try:
        corpus_rows = load_jsonl(args.path)
        controls_ok, controls = check_controls(args.control)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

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
