#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_energy.py — a parameterised, documented energy *estimate*, not a measurement.

CUSTOM RECIPE: durable-offline packager (energy half). This ports a mechanism,
not code:

  * https://github.com/green-software-foundation/if
    superior mechanism: transparent energy estimation vocabulary. A number is
    only meaningful with its model name, model version and named parameters
    travelling alongside it, so two figures are comparable only within the
    same model. We keep that vocabulary; we do not run `if-run`, we do not read
    a YAML manifest and we do not call a hosted API.

  * https://github.com/vite-pwa/vite-plugin-pwa
    cited here as the sibling incorporation in X-6: the same rule applies to
    the offline artifacts — a generated claim must carry its own status rather
    than assert one.

The model is a deliberately first-order proxy:

    E_j   = bytes * J_PER_BYTE
    E_wh  = E_j / 3600
    M_g   = E_wh / 1000 * G_CO2E_PER_KWH

J_PER_BYTE and G_CO2E_PER_KWH are DECLARED ASSUMPTIONS with illustrative
defaults, overridable on the command line. They are not calibrated for this
project, not derived from a meter, and not an observation of anything. A byte
count alone cannot tell you the energy a device actually used: device class,
network path, render cost and caching all matter. The output therefore carries
the stamp below and an explicit ``estimate_not_measurement`` field. Nothing
here is a pass/fail gate and nothing here may be reported as measured.

Stdlib only; no file read, no file write, no socket, no credential, no git.

Exit codes: 0 estimate produced; 2 bad input (negative or non-integer bytes,
non-positive intensity, bad --format, bad flags). An optional leading "energy"
token is accepted so the command reads as ``hux energy ...`` without editing
hux.py (another agent's file, left untouched here).
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

STAMP = "NOT PROVEN — estimate, not measurement; advisory, not a gate"
GENERATOR = "hux_energy.py"

MODEL_NAME = "hux.byte-energy.linear"
MODEL_VERSION = "1.0.0"

#: Illustrative declared assumptions, NOT measurements. Units are part of the
#: name so a reader cannot mistake the scale.
DEFAULT_J_PER_BYTE = 5e-9  # joules per transferred byte (proxy, uncalibrated)
DEFAULT_G_CO2E_PER_KWH = 494.0  # grams CO2e per kWh (proxy, uncalibrated)
JOULES_PER_WATT_HOUR = 3600.0
WATT_HOURS_PER_KILOWATT_HOUR = 1000.0

EXIT_OK = 0
EXIT_INPUT = 2


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries the stamp."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def _nonnegative_int(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a non-negative integer") from None
    if value < 0:
        raise argparse.ArgumentTypeError("must be a non-negative integer")
    return value


def _positive_float(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a positive number") from None
    if value <= 0 or value != value or value == float("inf"):
        raise argparse.ArgumentTypeError("must be a finite positive number")
    return value


def _nonnegative_float(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a non-negative number") from None
    if value < 0 or value != value or value == float("inf"):
        raise argparse.ArgumentTypeError("must be a finite non-negative number")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux energy",
        description=(
            "Estimate energy from a byte count using a declared model. " + STAMP
        ),
    )
    parser.add_argument(
        "--bytes",
        type=_nonnegative_int,
        required=True,
        help="byte count to feed the declared linear model (non-negative integer)",
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="text",
        help="stdout representation (default: text)",
    )
    parser.add_argument(
        "--j-per-byte",
        type=_positive_float,
        default=DEFAULT_J_PER_BYTE,
        help="declared joules-per-byte assumption (default: %g)" % DEFAULT_J_PER_BYTE,
    )
    parser.add_argument(
        "--g-co2e-per-kwh",
        type=_nonnegative_float,
        default=DEFAULT_G_CO2E_PER_KWH,
        help=(
            "declared grid-intensity assumption in grams CO2e per kWh "
            "(default: %g)" % DEFAULT_G_CO2E_PER_KWH
        ),
    )
    return parser


def estimate(
    byte_count: int,
    j_per_byte: float = DEFAULT_J_PER_BYTE,
    g_co2e_per_kwh: float = DEFAULT_G_CO2E_PER_KWH,
) -> dict[str, object]:
    """Return the envelope; deterministic, no I/O, no hidden state."""
    energy_j = byte_count * j_per_byte
    energy_wh = energy_j / JOULES_PER_WATT_HOUR
    co2e_g = energy_wh / WATT_HOURS_PER_KILOWATT_HOUR * g_co2e_per_kwh
    return {
        "banner": STAMP,
        "command": "hux energy",
        "estimate_not_measurement": True,
        "model": {
            "name": MODEL_NAME,
            "version": MODEL_VERSION,
            "form": "E_j = bytes * J_PER_BYTE; E_wh = E_j / 3600; "
            "M_g = E_wh / 1000 * G_CO2E_PER_KWH",
            "status": "first-order proxy, uncalibrated for this project",
        },
        "parameters": {
            "J_PER_BYTE_joules_per_byte": j_per_byte,
            "G_CO2E_PER_KWH_grams_per_kwh": g_co2e_per_kwh,
        },
        "input": {"bytes": byte_count},
        "result": {
            "energy_j": round(energy_j, 12),
            "energy_wh": round(energy_wh, 12),
            "co2e_g": round(co2e_g, 12),
        },
        "note": (
            "A declared calculation over a byte count, not a meter reading. "
            "Comparable only within the same model name and version. Not a gate."
        ),
    }


def _emit_json(payload: dict[str, object]) -> None:
    # sort_keys keeps the envelope byte-stable; no timestamp, no path, no host.
    sys.stdout.write(json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False))
    sys.stdout.write("\n")


def _emit_text(payload: dict[str, object]) -> None:
    model = payload["model"]
    parameters = payload["parameters"]
    result = payload["result"]
    assert isinstance(model, dict) and isinstance(parameters, dict)
    assert isinstance(result, dict)
    print(STAMP)
    print("[hux energy] estimate, not measurement; no meter was read")
    print("[hux energy] model=%s version=%s" % (model["name"], model["version"]))
    print("[hux energy] bytes=%s" % payload["input"]["bytes"])
    print(
        "[hux energy] J_PER_BYTE=%g G_CO2E_PER_KWH=%g"
        % (
            parameters["J_PER_BYTE_joules_per_byte"],
            parameters["G_CO2E_PER_KWH_grams_per_kwh"],
        )
    )
    print(
        "[hux energy] energy_j=%s energy_wh=%s co2e_g=%s"
        % (result["energy_j"], result["energy_wh"], result["co2e_g"])
    )
    print("[hux energy] comparable only within this model name and version")
    print(STAMP)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    # Read as "hux energy ..." without modifying another agent's hux.py.
    if args_list and args_list[0] == "energy":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    if args.bytes < 0:
        return _error("bytes must be non-negative")
    if args.j_per_byte <= 0:
        return _error("j-per-byte must be positive")

    payload = estimate(args.bytes, args.j_per_byte, args.g_co2e_per_kwh)
    if args.format == "json":
        _emit_json(payload)
    else:
        _emit_text(payload)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
