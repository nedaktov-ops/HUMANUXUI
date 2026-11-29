#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_capture.py — unrun capture harness (M-05, refusal-first).

CUSTOM RECIPE: refusal-first measurement readiness builder. A capture harness
that can be tricked into producing a claim is worse than no harness. This tool
therefore refuses every invocation: it has no mechanism to verify a real,
human-supplied session record, no authority to mark a seat RUN, and no
permission to run a comparison while GATE-1 is not green. It writes nothing,
fabricates no row and invents no participant.

Admission would require all of the following, none of which an agent may
supply: an explicit human consent record, a named non-author recorder, a raw
log path, a human-supplied session record, and a green GATE-1. Even with all of
those present, only a named non-author human at a real gate may mark a seat.

The two labels below are copied verbatim from ``scripts/hux_ledger.py:44`` and
``scripts/hux_outcome.py:43``. Both are denials of measurement, not results.

Hard rules, enforced by construction:

* stdlib only; no network, no clock, no randomness, no credential, no git;
* read-only — no file is created, appended or modified; no seat is marked RUN;
* a missing/unreadable row, a synthetic row or a row without the required human
  evidence is refused (exit 2) with the exact reason;
* the GATE-1 verdict is quoted from GATE-STATUS.md and fails closed.

Exit codes: 2 on every path (capture is not performed by an agent).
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

#: scripts/hux_ledger.py:44 — copied verbatim.
LABEL = "NOT PROVEN — advisory, not a measurement"
#: scripts/hux_outcome.py:43 — copied verbatim.
BANNER = "NOT PROVEN — advisory evidence, not a measurement and not a gate"

EXIT_REFUSED = 2

GATE_STATUS_REL = Path("HUMANUXUI Vault") / "40-OPERATIONS" / "GATE-STATUS.md"
SEATS = ("S1", "S2", "S3", "S4", "S5")

#: Human evidence that only a real volunteer session can supply. No agent may
#: fill any of these; they are reported by name only, never with a value.
REQUIRED_HUMAN_EVIDENCE = (
    "human_supplied_session_record",
    "explicit_consent_recorded",
    "named_non_author_recorder",
    "raw_log_path",
)

SYNTHETIC_MARKERS = ("SYNTHETIC", "NOT HUMAN DATA")
FIXTURE_MARKER_KEYS = frozenset(("fixture_id", "expected_detection", "seed"))


def _default_root() -> Path:
    """scripts/hux_capture.py -> project root; no environment read."""
    return Path(__file__).resolve().parent.parent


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
    contradiction = re.search(r"GATE-1[^\n]{0,120}?NOT GREEN", text, re.IGNORECASE)
    if current is not None and contradiction is None:
        return True, "GATE-1 GREEN (quoted from GATE-STATUS.md CURRENT line)"
    return False, "GATE-1 verdict unproven or contradicted in GATE-STATUS.md"


def _row_flags(row: Any) -> tuple[bool, bool]:
    """Return (synthetic_marker, fixture_marker) without echoing any value."""
    synthetic = False
    fixture = False

    def walk(node: Any) -> None:
        nonlocal synthetic, fixture
        if isinstance(node, dict):
            if FIXTURE_MARKER_KEYS & set(node):
                fixture = True
            for key, value in node.items():
                if isinstance(value, str) and any(
                    m in value.upper() for m in SYNTHETIC_MARKERS
                ):
                    synthetic = True
                else:
                    walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
        elif isinstance(node, str) and any(
            m in node.upper() for m in SYNTHETIC_MARKERS
        ):
            synthetic = True

    walk(row)
    return synthetic, fixture


def _refuse(reasons: list[str], source: str, absent: bool) -> dict:
    return {
        "tool": "hux_capture",
        "version": VERSION,
        "trace": TRACE,
        "label": LABEL,
        "stamp": BANNER,
        "verdict": "NOT PROVEN",
        "captured": False,
        "row_present": not absent,
        "source": source,
        "reasons": reasons,
        "seats": {seat: "NOT RUN" for seat in SEATS},
        "note": "No row fabricated, no seat RUN, no measurement attempted.",
    }


def _print_text(report: dict) -> None:
    print(f"hux capture {VERSION} | {LABEL}")
    print(f"stamp: {BANNER}")
    print(f"trace: {TRACE}")
    print(f"source: {report['source']}")
    print("REFUSED: no session captured; no seat marked RUN; no row fabricated")
    for index, reason in enumerate(report["reasons"], 1):
        print(f"reason {index}: {reason}")
    print("seats: " + ", ".join(f"{s}=NOT RUN" for s in SEATS))
    print("verdict: NOT PROVEN")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux capture",
        description="Refuse capture; only a real human session may mark a seat.",
    )
    parser.add_argument(
        "--row", required=True, help="path to a human-supplied session record"
    )
    parser.add_argument(
        "--root", default=None, help="project root (defaults to parent of scripts/)"
    )
    parser.add_argument("--format", choices=("json", "text"), default="text")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))
    root = Path(args.root).resolve() if args.root else _default_root()
    source = Path(args.row).name
    row_path = Path(args.row)

    reasons: list[str] = []
    absent = False

    if not row_path.is_file():
        absent = True
        reasons.append(
            "no human-supplied session record present (row is absent or unreadable)"
        )
    else:
        try:
            row = json.loads(row_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, UnicodeDecodeError):
            absent = True
            reasons.append("row is not a readable JSON session record")
            row = None
        if row is not None:
            synthetic, fixture = _row_flags(row)
            if synthetic:
                reasons.append(
                    "row carries a SYNTHETIC / NOT HUMAN DATA stamp — no fabricated row may be a seat"
                )
            if fixture:
                reasons.append(
                    "row is a lab fixture (fixture_id/seed/expected_detection) — not a session record"
                )
            if not synthetic and not fixture:
                missing = [
                    name
                    for name in REQUIRED_HUMAN_EVIDENCE
                    if not any(_has_key(node, name) for node in _walk_nodes(row))
                ]
                if missing:
                    reasons.append("human evidence absent: " + ", ".join(missing))

    green, gate_reason = _gate1(root)
    if not green:
        reasons.append(gate_reason)
        reasons.append("no seat may be RUN while GATE-1 is NOT GREEN")

    reasons.append("only a named non-author human at a real gate may mark a seat RUN")
    reasons.append("this harness never computes, infers or presents a result")

    report = _refuse(reasons, source, absent)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True))
    else:
        _print_text(report)
    return EXIT_REFUSED


def _walk_nodes(node: Any) -> list[dict]:
    """Yield every mapping in a nested row, for key-presence checks only."""
    out: list[dict] = []
    if isinstance(node, dict):
        out.append(node)
        for value in node.values():
            out.extend(_walk_nodes(value))
    elif isinstance(node, list):
        for value in node:
            out.extend(_walk_nodes(value))
    return out


def _has_key(node: dict, key: str) -> bool:
    return key in node and node[key] not in (None, "", [], {})


if __name__ == "__main__":
    raise SystemExit(main())
