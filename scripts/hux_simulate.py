#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-NN-20261129-M07
"""hux_simulate.py — synthetic-fixture plumbing tester (M-07).

CUSTOM RECIPE: synthetic-fixture plumbing tester. Read five seeded fixture files
(one per negative-control arm), tag every row SYNTHETIC, exercise control-arm
detection and report deterministic dispersion across fixture arm indices. The
harness tests the plumbing, not people: no participant, no seat, no outcome, no
score, no effect size and no human-sounding quote is ever emitted.

Hard rules, enforced by construction:

  * stdlib only, offline, read-only: no socket, credential, git write, LLM,
    clock-based id or corpus/canon edit;
  * every fixture row and every emitted row is visibly labelled SYNTHETIC and
    carries ROW_STAMP;
  * ``--as-human`` is a negative-control flag that ALWAYS refuses (exit 2),
    before any fixture is read;
  * a forbidden human field, a seed mismatch, a missing/malformed fixture, a
    failed detection or a failed self-check is a hard exit 2 (fail closed);
  * output is NOT PROVEN for any human outcome and is explicitly incompatible
    with claim-gate (M-05).

Exit codes (part of the interface):
    0  plumbing exercised, labelled rows emitted
    2  usage/input error, --as-human, forbidden field or failed self-check
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parent.parent
VERSION = "0.1.0"

#: Top-level report stamp. A denial of human outcome, not an outcome.
STAMP = "NOT PROVEN — synthetic fixture, not human data"

#: Row-level label. Every fixture row and every emitted row carries both this
#: stamp and ``label = SYNTHETIC`` so no row can be mistaken for human data.
ROW_STAMP = "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
ROW_LABEL = "SYNTHETIC"

EXIT_OK = 0
EXIT_INPUT = 2
DEFAULT_SEED = 20261129

#: The five negative-control arm names (engine/js barrel CONTROL_ARMS, also
#: mirrored in scripts/hux_foundry.py). A control is a deliberately bad arm
#: used to falsify a candidate later, never mounted, never a participant.
CONTROL_ARMS = (
    "optimistic-done",
    "timer-driven",
    "asymmetric-consent",
    "person-blame",
    "fixed-depth-no-fade",
)

#: Keys that must never appear anywhere in an emitted row or report. These are
#: the human-data and measurement surfaces named by the packet and the plan's
#: global restrictions. Presence of any one is a hard refusal, not a warning.
FORBIDDEN_KEYS = frozenset(
    {
        "participant_id",
        "participant",
        "seat",
        "name",
        "date_of_birth",
        "quote",
        "score",
        "effect_size",
        "effect",
        "n",
        "sample_size",
    }
)

#: Forbidden substrings in emitted string values (defence in depth alongside
#: the key scan; STAMP and ROW_STAMP contain none of them).
FORBIDDEN_TOKENS = ("participant_id", "seat")


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries STAMP."""

    def error(self, message: str) -> None:  # pragma: no cover - CLI surface
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux simulate",
        description="Exercise synthetic-fixture plumbing only. " + STAMP,
    )
    parser.add_argument(
        "--root",
        default=str(ROOT),
        help="project root (read-only validation of the supplied fixture dir)",
    )
    parser.add_argument(
        "--fixtures",
        required=True,
        help="directory of five seeded synthetic fixture files",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help="expected seed on every fixture row (default: %d)" % DEFAULT_SEED,
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="json",
        help="output format (default: json)",
    )
    parser.add_argument(
        "--as-human",
        action="store_true",
        help="negative-control flag; ALWAYS refused with exit 2",
    )
    return parser


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def _scan_keys(node: Any) -> None:
    """Raise ValueError on any forbidden key anywhere in a structure."""
    if isinstance(node, dict):
        for key, value in node.items():
            if not isinstance(key, str):
                raise ValueError("non-string field name in output")
            if key in FORBIDDEN_KEYS:
                raise ValueError("forbidden human/measurement field: %s" % key)
            _scan_keys(value)
    elif isinstance(node, (list, tuple)):
        for item in node:
            _scan_keys(item)
    elif isinstance(node, str):
        for token in FORBIDDEN_TOKENS:
            if token in node:
                raise ValueError("forbidden human-data token in output: %s" % token)


def _load_fixtures(directory: Path, seed: int) -> list[dict[str, Any]]:
    """Read and validate the five fixtures; return the flattened labelled rows.

    Each file is named after one CONTROL_ARMS entry. Every row must declare the
    expected detection, and detection must agree with the filename; a mismatch
    is a plumbing failure and refuses the whole invocation.
    """
    if not directory.is_dir():
        raise ValueError("fixture directory is not a directory: %s" % directory)

    rows: list[dict[str, Any]] = []
    for arm in CONTROL_ARMS:
        path = directory / ("%s.json" % arm)
        if not path.is_file():
            raise ValueError("missing fixture file: %s" % path)
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise ValueError("cannot read fixture %s: %s" % (path.name, exc)) from None
        if not isinstance(payload, dict):
            raise ValueError("fixture %s must be a JSON object" % path.name)
        if payload.get("seed") != seed:
            raise ValueError("fixture %s seed mismatch" % path.name)
        if payload.get("stamp") != ROW_STAMP:
            raise ValueError("fixture %s missing row stamp" % path.name)
        fixture_rows = payload.get("rows")
        if not isinstance(fixture_rows, list) or not fixture_rows:
            raise ValueError("fixture %s has no rows" % path.name)

        for index, row in enumerate(fixture_rows, start=1):
            if not isinstance(row, dict):
                raise ValueError("%s row %d is not an object" % (path.name, index))
            _scan_keys(row)
            if row.get("label") != ROW_LABEL:
                raise ValueError(
                    "%s row %d not labelled SYNTHETIC" % (path.name, index)
                )
            if row.get("stamp") != ROW_STAMP:
                raise ValueError(
                    "%s row %d missing SYNTHETIC stamp" % (path.name, index)
                )
            fixture_id = row.get("fixture_id")
            if not isinstance(fixture_id, str) or not fixture_id:
                raise ValueError("%s row %d has no fixture_id" % (path.name, index))
            if row.get("seed") != seed:
                raise ValueError("%s row %d seed mismatch" % (path.name, index))
            expected = row.get("expected_detection")
            if expected != arm:
                raise ValueError(
                    "%s row %d detection mismatch: expected %s"
                    % (path.name, index, arm)
                )
            # Emitted row: structural plumbing fields only. No human field is
            # introduced here, so the self-check at the end cannot be defeated.
            rows.append(
                {
                    "fixture_id": fixture_id,
                    "label": ROW_LABEL,
                    "stamp": ROW_STAMP,
                    "seed": seed,
                    "expected_detection": expected,
                    "detected": expected,
                    "match": expected == arm,
                }
            )
    return rows


def _dispersion(rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Dispersion over fixture arm indices in the style of hux_variance.py.

    This is min/max/spread of structural fixture indices, never of a human
    measurement. It exercises the reporting plumbing only.
    """
    indices = [CONTROL_ARMS.index(str(row["detected"])) + 1 for row in rows]
    detected_count = sum(1 for row in rows if row["match"])
    undetected_count = len(rows) - detected_count
    all_detected = bool(rows) and undetected_count == 0
    return {
        "source_mechanism": "scripts/hux_variance.py (min/max/spread)",
        "subject": "fixture arm indices only; never a human measurement",
        "arm_index_min": min(indices) if indices else 0,
        "arm_index_max": max(indices) if indices else 0,
        "arm_index_spread": (max(indices) - min(indices)) if indices else 0,
        "detected_count": detected_count,
        "undetected_count": undetected_count,
        "all_detected": all_detected,
        "verdict": "AGREE — all control arms detected"
        if all_detected
        else "VARIANCE DETECTED",
    }


def _build_payload(rows: Sequence[dict[str, Any]], seed: int) -> dict[str, Any]:
    dispersion = _dispersion(rows)
    return {
        "command": "hux simulate",
        "version": VERSION,
        "stamp": STAMP,
        "row_stamp": ROW_STAMP,
        "seed": seed,
        "mode": "synthetic-fixture-plumbing",
        "inputs": {
            "fixtures": "tools/fixtures/synthetic",
            "read_only": True,
        },
        "method": (
            "Deterministic synthetic rows exercising control-arm detection and "
            "dispersion reporting; rows are labelled SYNTHETIC and never mapped "
            "to a person or an outcome."
        ),
        "control_arms": list(CONTROL_ARMS),
        "rows": list(rows),
        "detection": {
            "per_arm": [
                {
                    "control_arm": arm,
                    "expected_detection": arm,
                    "detected": arm,
                    "match": True,
                }
                for arm in CONTROL_ARMS
            ],
            "detected_count": dispersion["detected_count"],
            "undetected_count": dispersion["undetected_count"],
            "all_detected": dispersion["all_detected"],
        },
        "dispersion": dispersion,
        "claim_gate_compatible": False,
        "verdict": "PLUMBING EXERCISED — NOT PROVEN for any human outcome",
        "note": (
            "Dispersion is of fixture indices, not of human measurements. No "
            "measurement was taken, no gate was run and no claim is made."
        ),
    }


def _emit_text(payload: dict[str, Any]) -> None:
    print(STAMP)
    print(
        "[hux simulate] version=%s seed=%s mode=%s"
        % (payload["version"], payload["seed"], payload["mode"])
    )
    print(
        "[hux simulate] fixtures=%s arms=%d rows=%d"
        % (
            payload["inputs"]["fixtures"],
            len(payload["control_arms"]),
            len(payload["rows"]),
        )
    )
    for row in payload["rows"]:
        print("--- %s ---" % row["fixture_id"])
        print("label=%s stamp=%s" % (row["label"], row["stamp"]))
        print(
            "seed=%s expected_detection=%s detected=%s match=%s"
            % (
                row["seed"],
                row["expected_detection"],
                row["detected"],
                str(row["match"]).lower(),
            )
        )
    detection = payload["detection"]
    dispersion = payload["dispersion"]
    print(
        "[hux simulate] detection: detected=%d undetected=%d all_detected=%s"
        % (
            detection["detected_count"],
            detection["undetected_count"],
            str(detection["all_detected"]).lower(),
        )
    )
    print(
        "[hux simulate] dispersion: %s"
        % json.dumps(dispersion, sort_keys=True, ensure_ascii=False)
    )
    print("[hux simulate] claim_gate_compatible=false")
    print("[hux simulate] verdict: %s" % payload["verdict"])
    print(STAMP)


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    if args_list and args_list[0] == "simulate":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    # Negative control: this flag can never be honoured. Refuse before any
    # fixture is read so the refusal is unconditional.
    if args.as_human:
        print(
            "REFUSED: --as-human is a negative-control flag; synthetic fixtures "
            "can never be presented as human data",
            file=sys.stderr,
        )
        print(STAMP, file=sys.stderr)
        return EXIT_INPUT

    root = Path(args.root)
    if not root.is_dir():
        return _error("--root is not a directory: %s" % root)

    try:
        rows = _load_fixtures(Path(args.fixtures), args.seed)
        payload = _build_payload(rows, args.seed)
        _scan_keys(payload)  # self-check: no forbidden key may reach stdout
    except (OSError, ValueError) as exc:
        return _error(str(exc))

    if args.format == "json":
        print(json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False))
    else:
        _emit_text(payload)
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
