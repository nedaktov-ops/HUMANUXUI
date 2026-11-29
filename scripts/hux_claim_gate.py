#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_claim_gate.py — claim gatekeeper (M-05, refusal-first).

CUSTOM RECIPE: refusal-first measurement readiness builder. This tool is a
gate, not a pipeline. It never fills a field, never infers a value, never
accepts a synthetic row as a seat, never renders a before/after comparison
while GATE-1 is not green, and never computes or presents a positive result.
Its only verdict is NOT PROVEN; every refusal exits 2 and states exactly which
required field is missing or which condition blocks admission.

The two labels below are copied verbatim from ``scripts/hux_outcome.py:43`` and
``scripts/hux_ledger.py:44``. Both are denials of measurement, not results.

Hard rules, enforced by construction:

* stdlib only; no network, no clock, no randomness, no credential, no git;
* no write of any kind; the claim file is read and never modified;
* refusal output prints field **names** and reasons only — never a claim
  value, a numeric result, a ratio, a count or a human outcome;
* the GATE-1 verdict is quoted from GATE-STATUS.md and fails closed if absent
  or ambiguous; a missing record is never treated as green.

Exit codes: 2 on every path (admission is not implemented by this tool).
Version 0.1.0. Trace: HUX-BUILD-M-05-20261129.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Sequence

VERSION = "0.1.0"
TRACE = "HUX-BUILD-M-05-20261129"

#: scripts/hux_outcome.py:43 — copied verbatim.
BANNER = "NOT PROVEN — advisory evidence, not a measurement and not a gate"
#: scripts/hux_ledger.py:44 — copied verbatim.
LABEL = "NOT PROVEN — advisory, not a measurement"

EXIT_REFUSED = 2

GATE_STATUS_REL = Path("HUMANUXUI Vault") / "40-OPERATIONS" / "GATE-STATUS.md"

#: Every field of the mandatory 100x publication line
#: (calm-completion.md §11 verbatim). All are mandatory; none may be inferred.
REQUIRED_FIELDS: tuple[str, ...] = (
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

SYNTHETIC_MARKERS = ("SYNTHETIC", "NOT HUMAN DATA")
FIXTURE_MARKER_KEYS = frozenset(("fixture_id", "expected_detection", "seed"))
HUMAN_IDENTITY_KEYS = frozenset(("participant_id", "name", "date_of_birth", "quote"))
SEATS = ("S1", "S2", "S3", "S4", "S5")

_MISSING = object()


def _default_root() -> Path:
    """scripts/hux_claim_gate.py -> project root; no environment read."""
    return Path(__file__).resolve().parent.parent


def _get_path(obj: Any, dotted: str) -> Any:
    cur = obj
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return _MISSING
        cur = cur[part]
    return cur


def _is_empty(value: Any) -> bool:
    if value is _MISSING or value is None:
        return True
    if isinstance(value, str):
        return not value.strip()
    if isinstance(value, (list, tuple, dict)):
        return len(value) == 0
    return False


def _missing_fields(claim: Any) -> list[str]:
    """Return the exact dotted names of absent-or-empty mandatory fields."""
    return [path for path in REQUIRED_FIELDS if _is_empty(_get_path(claim, path))]


def _synthetic_reasons(obj: Any) -> list[str]:
    """Locate synthetic/fixture markers by flag, never echoing a value."""
    flags: set[str] = set()

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            if node.get("synthetic") is True:
                flags.add("flag")
            keys = set(node)
            if FIXTURE_MARKER_KEYS & keys:
                flags.add("fixture")
            if HUMAN_IDENTITY_KEYS & keys:
                flags.add("identity")
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
        elif isinstance(node, str) and any(
            m in node.upper() for m in SYNTHETIC_MARKERS
        ):
            flags.add("stamp")

    walk(obj)
    reasons: list[str] = []
    if "flag" in flags:
        reasons.append("claim is flagged synthetic (synthetic=true)")
    if "fixture" in flags:
        reasons.append(
            "claim carries lab-fixture markers (fixture_id/seed/expected_detection)"
        )
    if "stamp" in flags:
        reasons.append("synthetic / NOT HUMAN DATA stamp present in claim fields")
    if "identity" in flags:
        reasons.append(
            "claim carries a human-identity/free-text field; no person may be fabricated"
        )
    return reasons


def _gate1(root: Path) -> tuple[bool, str]:
    """Quote the authoritative GATE-1 verdict; fail closed on ambiguity."""
    path = root / GATE_STATUS_REL
    if not path.is_file():
        return False, "GATE-STATUS.md unreadable — GATE-1 verdict NOT PROVEN"
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False, "GATE-STATUS.md unreadable — GATE-1 verdict NOT PROVEN"

    current = next((line for line in text.splitlines() if "CURRENT" in line), None)
    scope = current if current is not None else text
    match = re.search(r"GATE-1[^\n]{0,120}?(NOT GREEN|GREEN)", scope, re.IGNORECASE)
    if match is None:
        return False, "GATE-1 verdict unproven in GATE-STATUS.md"
    verdict = match.group(1).upper()
    if verdict == "NOT GREEN":
        return False, "GATE-1 NOT GREEN (quoted from GATE-STATUS.md)"
    # A bare GREEN counts only on the authoritative CURRENT line and only when
    # no other line contradicts it. Anything else stays NOT PROVEN / NOT GREEN.
    contradiction = re.search(r"GATE-1[^\n]{0,120}?NOT GREEN", text, re.IGNORECASE)
    if current is not None and contradiction is None:
        return True, "GATE-1 GREEN (quoted from GATE-STATUS.md CURRENT line)"
    return False, "GATE-1 verdict unproven or contradicted in GATE-STATUS.md"


def _refuse(reasons: list[str], missing: list[str], source: str) -> dict:
    return {
        "tool": "hux_claim_gate",
        "version": VERSION,
        "trace": TRACE,
        "label": LABEL,
        "stamp": BANNER,
        "verdict": "NOT PROVEN",
        "admitted": False,
        "source": source,
        "reasons": reasons,
        "missing_fields": missing,
        "seats": {seat: "NOT RUN" for seat in SEATS},
        "note": "No numeric result, ratio, count or outcome emitted by this tool.",
    }


def _print_text(report: dict) -> None:
    print(f"hux claim-gate {VERSION} | {LABEL}")
    print(f"stamp: {BANNER}")
    print(f"trace: {TRACE}")
    print(f"source: {report['source']}")
    print(
        "REFUSED: claim not admitted; no numeric result, ratio, count or outcome emitted"
    )
    for index, reason in enumerate(report["reasons"], 1):
        print(f"reason {index}: {reason}")
    if report["missing_fields"]:
        print("missing required fields: " + ", ".join(report["missing_fields"]))
    print("seats: " + ", ".join(f"{s}=NOT RUN" for s in SEATS))
    print("verdict: NOT PROVEN")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux claim-gate",
        description="Refuse a claim unless every mandatory field and gate holds.",
    )
    parser.add_argument("--claim", required=True, help="path to a claim JSON file")
    parser.add_argument(
        "--root", default=None, help="project root (defaults to parent of scripts/)"
    )
    parser.add_argument("--format", choices=("json", "text"), default="text")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))
    root = Path(args.root).resolve() if args.root else _default_root()
    source = Path(args.claim).name

    reasons: list[str] = []
    missing: list[str] = []
    claim_path = Path(args.claim)

    if not claim_path.is_file():
        reasons.append(
            "claim file absent or unreadable — no human-supplied claim present"
        )
    else:
        try:
            payload = json.loads(claim_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, UnicodeDecodeError):
            reasons.append("claim file is not a readable JSON record")
            payload = None

        if payload is not None:
            synthetics = _synthetic_reasons(payload)
            if synthetics:
                reasons.append("synthetic row cannot be admitted as a seat or a claim")
                reasons.extend(synthetics)
            claim_obj = (
                payload.get("claim", payload) if isinstance(payload, dict) else payload
            )
            missing = _missing_fields(claim_obj)
            if missing and not synthetics:
                reasons.append("incomplete claim: mandatory field(s) absent or empty")

    green, gate_reason = _gate1(root)
    if not green:
        reasons.append(gate_reason)
        reasons.append(
            "no before/after comparison may be rendered while GATE-1 is NOT GREEN"
        )

    if not reasons:
        # Even a structurally complete, non-synthetic claim under a green gate
        # is not admitted: this tool never computes or presents an outcome.
        reasons.append(
            "outcome admission requires raw logs and a named non-author human sign-off"
        )
        reasons.append("this gate never computes, infers or presents a positive result")

    report = _refuse(reasons, missing, source)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        _print_text(report)
    return EXIT_REFUSED


if __name__ == "__main__":
    raise SystemExit(main())
