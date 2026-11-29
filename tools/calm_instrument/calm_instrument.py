#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Deterministic 0-100 calm-composite scorer — PROJECT-DEFINED PROXY, NOT A VALIDATED SCALE.

UNVALIDATED — NOT A CLAIM. No psychometric validity is asserted anywhere in
this program. It wires a documented arithmetic formula (see README.md) onto
operator-supplied numbers. It collects no data, opens no network connection,
imports no external package, and ships no participant data file.

Standard library only: argparse, json, sys, decimal, pathlib.
Formula version 0.1.0 — fixed before any run; do not re-fit to results.
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

VERSION = "0.1.0"

# Every emitted line set carries these. They are not decorated, conditional,
# or suppressible — there is no --quiet path that drops a stamp.
STAMP = "UNVALIDATED — NOT A CLAIM"
SENTINEL_STAMP = "SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN"
PROXY_NOTE = "project-defined proxy, NOT a validated calm scale"

# Fixed weights (v0.1). These are project-defined bookkeeping choices, NOT
# empirically derived factor weights. They are constants so the output is
# reproducible and cannot be tuned after seeing a result.
W_NA = Decimal("0.50")
W_RUSHED = Decimal("0.30")
W_KNEW = Decimal("0.20")

_CENT = Decimal("0.01")
_TENTH = Decimal("0.1")


# ── Formula (v0.1) ────────────────────────────────────────────────────────────
# C_na     = (50 - NA_sum) / 40 * 100        NA_sum in [10, 50]
# C_rushed = (7 - felt_rushed) * (100 / 7)   7-pt item, reversed
# C_knew   = (7 - knew_what_was_happening) * (100 / 7)
# composite = 0.50*C_na + 0.30*C_rushed + 0.20*C_knew, rounded to 0.1,
#             clamped to [0, 100].
# See README.md §"Formula" for the ceiling/resolution table this implements.


def _na_calm_subscore(na_sum: int) -> Decimal:
    """Map a 10..50 negative-affect sum to a 0..100 'calmer' subscore."""
    return (Decimal(50) - Decimal(na_sum)) * (Decimal(100) / Decimal(40))


def _situation_subscore(category: int) -> Decimal:
    """Map a 1..7 situation item to 0..100, reversed (7 -> 0, 1 -> 600/7)."""
    return Decimal(7 - category) * (Decimal(100) / Decimal(7))


def _fmt(value: Decimal, quantum: Decimal = _CENT) -> str:
    return str(value.quantize(quantum, rounding=ROUND_HALF_UP))


def _require_int(value: object, name: str, low: int, high: int) -> int:
    # type(...) is int excludes bool even though bool subclasses int.
    if type(value) is not int:
        raise ValueError(
            f"{name}: expected an integer in [{low}, {high}], got {type(value).__name__}"
        )
    if not (low <= value <= high):
        raise ValueError(f"{name}: expected an integer in [{low}, {high}], got {value}")
    return value


def score_record(record: dict) -> dict:
    """Validate an operator-supplied record and return the composite breakdown.

    Accepted JSON keys:
      panas_na             list of exactly 10 ints in [1, 5] (project-defined
                           negative-affect ratings; PANAS item text is NOT used)
      felt_rushed          int in [1, 7]
      knew_what_was_happening  int in [1, 7]
      case_id              optional free-form string (echoed only)
    Unknown keys are rejected: a schema contract must fail loud, not drift.
    """
    if not isinstance(record, dict):
        raise ValueError("input must be a JSON object")

    allowed = {"panas_na", "felt_rushed", "knew_what_was_happening", "case_id"}
    unknown = sorted(set(record) - allowed)
    if unknown:
        raise ValueError("unknown key(s): " + ", ".join(unknown))
    for required in ("panas_na", "felt_rushed", "knew_what_was_happening"):
        if required not in record:
            raise ValueError(f"missing required key: {required}")

    items = record["panas_na"]
    if not isinstance(items, list) or len(items) != 10:
        raise ValueError("panas_na: expected a list of exactly 10 integers")
    na_values = [_require_int(v, f"panas_na[{i}]", 1, 5) for i, v in enumerate(items)]

    rushed = _require_int(record["felt_rushed"], "felt_rushed", 1, 7)
    knew = _require_int(
        record["knew_what_was_happening"], "knew_what_was_happening", 1, 7
    )

    na_sum = sum(na_values)
    c_na = _na_calm_subscore(na_sum)
    c_rushed = _situation_subscore(rushed)
    c_knew = _situation_subscore(knew)

    raw = W_NA * c_na + W_RUSHED * c_rushed + W_KNEW * c_knew
    composite = raw.quantize(_TENTH, rounding=ROUND_HALF_UP)
    if composite < Decimal(0):
        composite = Decimal("0.0")
    elif composite > Decimal(100):
        composite = Decimal("100.0")

    return {
        "case_id": record.get("case_id"),
        "na_sum": na_sum,
        "c_na": c_na,
        "c_rushed": c_rushed,
        "c_knew": c_knew,
        "raw": raw,
        "composite": composite,
    }


def render(result: dict, source_label: str) -> str:
    """Render output. The stamp is always the first line; it cannot be disabled."""
    lines = [
        STAMP,
        f"calm_instrument {VERSION} — {PROXY_NOTE}",
        "No psychometric validity is claimed. Nothing here is a measurement.",
        "Cost: 0. No network, no external package, no data collection.",
        "",
        f"Source: {source_label}",
        "GATE-1 NOT GREEN / GATE-2 blocked: this output is NOT gate evidence.",
        "",
        "Formula (v0.1): calm = 0.50*C_na + 0.30*C_rushed + 0.20*C_knew",
        f"  NA sum {result['na_sum']} (of 10..50)  -> C_na = (50 - {result['na_sum']})/40*100 = {_fmt(result['c_na'])}",
        f"  felt_rushed                        -> C_rushed = (7 - r)*100/7     = {_fmt(result['c_rushed'])}",
        f"  knew_what_was_happening            -> C_knew   = (7 - k)*100/7     = {_fmt(result['c_knew'])}",
        f"  weighted sum {_fmt(result['raw'], _TENTH)} -> rounded 0.1, clamped [0,100]",
        "",
        f"Calm composite (0-100): {result['composite']}",
        "",
        "Ceiling 100. Resolution: 1 of 7 categories ~= 14.3 points;",
        "PANAS-NA mean 0.1 unit (sum 1.0) -> 2.5 composite points at weight 0.50.",
        "",
        STAMP,
    ]
    return "\n".join(lines)


# ── Embedded synthetic sentinels (wiring checks only) ─────────────────────────
# These are hand-written vectors, not observations. Expected values come from
# the formula above and are pinned here so a wiring change is caught.

SENTINELS = [
    (
        "S1-best-case",
        {"panas_na": [1] * 10, "felt_rushed": 1, "knew_what_was_happening": 7},
        Decimal("75.7"),
    ),
    (
        "S2-worst-case",
        {"panas_na": [5] * 10, "felt_rushed": 7, "knew_what_was_happening": 1},
        Decimal("17.1"),
    ),
    (
        "S3-mid-case",
        {"panas_na": [3] * 10, "felt_rushed": 4, "knew_what_was_happening": 4},
        Decimal("46.4"),
    ),
]


def run_self_test() -> int:
    lines = [
        SENTINEL_STAMP,
        STAMP,
        f"calm_instrument {VERSION} — self-test on embedded SYNTHETIC sentinels only",
        "No file is read. No participant-derived value is produced.",
        "",
    ]
    passed = 0
    for name, record, expected in SENTINELS:
        result = score_record(record)
        got = result["composite"]
        ok = got == expected
        passed += int(ok)
        lines.append(
            f"{name}: expected {expected} | got {got} | " + ("PASS" if ok else "FAIL")
        )
    lines += [
        "",
        f"{passed}/{len(SENTINELS)} sentinel wiring checks passed.",
        "These are arithmetic wiring checks, NOT validation of the instrument.",
        SENTINEL_STAMP,
        STAMP,
    ]
    print("\n".join(lines))
    return 0 if passed == len(SENTINELS) else 1


def run_score(path_text: str) -> int:
    """Read one operator-supplied file. No writes, no network, no discovery."""
    path = Path(path_text)
    tool_dir = Path(__file__).resolve().parent
    try:
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        print(STAMP)
        print(f"ERROR: cannot read input file: {exc}", file=sys.stderr)
        return 2
    if not resolved.is_file():
        print(STAMP)
        print("ERROR: --score requires a regular file.", file=sys.stderr)
        return 2
    # Integrity guard: no data file may live inside the instrument directory.
    if resolved.parent == tool_dir or tool_dir in resolved.parents:
        print(STAMP)
        print(
            "ERROR: refusing to score a file inside the instrument directory.",
            file=sys.stderr,
        )
        return 2
    try:
        record = json.loads(resolved.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(STAMP)
        print(f"ERROR: invalid JSON input: {exc}", file=sys.stderr)
        return 2
    try:
        result = score_record(record)
    except ValueError as exc:
        print(STAMP)
        print(f"ERROR: schema violation: {exc}", file=sys.stderr)
        return 2
    print(render(result, f"operator-supplied file: {path_text}"))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="calm_instrument.py",
        description=(
            "Deterministic calm-composite scorer. PROJECT-DEFINED PROXY, NOT A "
            "VALIDATED SCALE. Every output is stamped UNVALIDATED — NOT A CLAIM."
        ),
        epilog="No network. No data collection. Standard library only. Cost: 0.",
    )
    parser.add_argument(
        "--score",
        metavar="FILE",
        help="score one operator-supplied JSON file (required for a run)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run embedded synthetic sentinel wiring checks; reads no file",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if bool(args.score) == bool(args.self_test):
        # Neither mode, or both modes: refuse. --score without a value is
        # already rejected by argparse itself (exit 2).
        parser.print_usage(sys.stderr)
        print(
            "ERROR: pass exactly one of --score FILE or --self-test.", file=sys.stderr
        )
        return 2
    if args.self_test:
        return run_self_test()
    return run_score(args.score)


if __name__ == "__main__":
    sys.exit(main())
