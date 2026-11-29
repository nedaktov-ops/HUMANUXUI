#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_prereg.py — preregistration skeleton generator (M-05, refusal-first).

CUSTOM RECIPE: refusal-first measurement readiness builder. This emits a
preregistration skeleton in which **every** measurement field is present and
**empty**. It never fills a baseline, an after value, an n, an instrument, a
formula result, a ceiling, a re-audit verdict or an unsampled-component list.
Numbers are compiled from raw logs by a human at measurement time under a
green GATE-1 and a named non-author sign-off — not by this tool.

The two labels below are copied verbatim from ``scripts/hux_ledger.py:44`` and
``scripts/hux_outcome.py:43``. Both are denials of measurement, not results.

Hard rules, enforced by construction:

* stdlib only; no network, no clock, no randomness, no credential, no git;
* no write of any kind — output goes to stdout only;
* every required 100x field is emitted with an empty value, never a placeholder
  number (even ``0`` is a value and is therefore forbidden);
* an unknown pattern is refused (exit 2), never silently defaulted.

Exit codes: 0 skeleton emitted; 2 input/refusal. Version 0.1.0.
Trace: HUX-BUILD-M-05-20261129.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

VERSION = "0.1.0"
TRACE = "HUX-BUILD-M-05-20261129"

#: scripts/hux_ledger.py:44 — copied verbatim.
LABEL = "NOT PROVEN — advisory, not a measurement"
#: scripts/hux_outcome.py:43 — copied verbatim.
BANNER = "NOT PROVEN — advisory evidence, not a measurement and not a gate"

EXIT_OK = 0
EXIT_INPUT = 2

#: Pattern names fixed by the build plan / N05 §3. No sixth pattern is invented.
PATTERNS: tuple[tuple[str, str], ...] = (
    ("p1", "calm-completion"),
    ("p2", "honest-wait"),
    ("p3", "consent-symmetry"),
    ("p4", "blameless-error-recovery"),
    ("p5", "competence-adaptive-depth-dial"),
)
PATTERN_MAP = dict(PATTERNS)

#: The mandatory publication fields from calm-completion.md §11 (verbatim line),
#: expressed as dotted paths. Every one is emitted EMPTY by this generator and
#: every one is checked as mandatory by hux_claim_gate.py.
MEASUREMENT_FIELDS: tuple[str, ...] = (
    "named_metric",
    "baseline.value",
    "baseline.n",
    "baseline.observation_window",
    "baseline.instrument",
    "after.value",
    "after.n",
    "formula_applied",
    "ceiling",
    "independent_re_audit.verdict",
    "independent_re_audit.date",
    "unsampled_unmeasured_components",
)

#: N05 §4 families. The formula/condition text is a rule, not a result; the
#: `evidence_from_raw_logs` member is deliberately empty.
ELIGIBILITY_GATES = (
    (
        "family_1_natural_zero_defect_counts",
        "after ≤ baseline ÷ 100",
        "≥100 counted events OR ≥30-day observation window in baseline",
    ),
    (
        "family_2_unexplained_dead_time",
        "after ≤ baseline ÷ 100 (unexplained dead time only; real work stays honest)",
        "≥60 s blind waiting in baseline",
    ),
    (
        "family_3_bounded_0_100_score",
        "gap closed ≥0.99 AND after ≥ ceiling − 1",
        "≥40-point baseline headroom",
    ),
)

#: Seats stay NOT RUN (docs/user-test/round-1-record.md:17).
SEATS = ("S1", "S2", "S3", "S4", "S5")


def _skeleton(pattern: str) -> dict:
    """Build a fresh skeleton; no argument is ever a measurement value."""
    gates = {
        name: {
            "formula_rule": rule,
            "eligibility_condition": condition,
            "evidence_from_raw_logs": "",
        }
        for name, rule, condition in ELIGIBILITY_GATES
    }
    return {
        "tool": "hux_prereg",
        "version": VERSION,
        "trace": TRACE,
        "pattern": pattern,
        "pattern_name": PATTERN_MAP[pattern],
        "label": LABEL,
        "stamp": BANNER,
        "status": "NOT PROVEN",
        "measurement_field_paths": list(MEASUREMENT_FIELDS),
        "measurement": {
            "named_metric": "",
            "baseline": {
                "value": "",
                "n": "",
                "observation_window": "",
                "instrument": "",
            },
            "after": {"value": "", "n": ""},
            "formula_applied": "",
            "ceiling": "",
            "independent_re_audit": {"verdict": "", "date": ""},
            "unsampled_unmeasured_components": [],
        },
        "eligibility_gates": gates,
        "readiness": {
            "seats": {seat: "NOT RUN" for seat in SEATS},
            "note": "No seat is RUN. No number is filled. Measurement may not "
            "begin while GATE-1 is NOT GREEN.",
        },
        "source_of_required_fields": "invention/preregistrations/calm-completion.md §11",
    }


def _print_text(skeleton: dict) -> None:
    print(f"hux prereg {VERSION} | {LABEL}")
    print(f"stamp: {BANNER}")
    print(f"trace: {TRACE}")
    print(f"pattern: {skeleton['pattern']} — {skeleton['pattern_name']}")
    print("measurement fields (every field present, every field EMPTY):")
    for path in MEASUREMENT_FIELDS:
        print(f"  {path}: (EMPTY)")
    print("eligibility gates (rules only, no evidence row):")
    for name, rule, condition in ELIGIBILITY_GATES:
        print(f"  {name}: rule={rule!r}; requires={condition!r}; evidence=(EMPTY)")
    print("seats: " + ", ".join(f"{s}=NOT RUN" for s in SEATS))
    print("status: NOT PROVEN — no baseline, after value, count or outcome emitted")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux prereg",
        description="Emit an all-empty preregistration skeleton; never a result.",
    )
    parser.add_argument("--pattern", required=True, help="one of p1..p5")
    parser.add_argument("--format", choices=("json", "text"), default="text")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))
    pattern = args.pattern.strip().lower()
    if pattern not in PATTERN_MAP:
        print(
            "FAIL-INPUT: unknown pattern "
            f"{args.pattern!r}; choose one of {', '.join(name for name, _ in PATTERNS)}",
            file=sys.stderr,
        )
        print(f"stamp: {BANNER}", file=sys.stderr)
        return EXIT_INPUT

    skeleton = _skeleton(pattern)
    if args.format == "json":
        print(json.dumps(skeleton, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        _print_text(skeleton)
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
