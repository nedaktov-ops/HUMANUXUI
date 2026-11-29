#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Compare the DTCG-shaped token projection against the engine source of truth.

Standard library only. Opens exactly two local files, read-only:

* the projection (default ``tokens/primary/tokens.json``);
* the engine source (default ``engine/tokens/tokens.json``).

No network, no writes, no engine/corpus edit, no gate claim. A check that
cannot run is an input error (exit 2), never a pass. "Match" means the
projection carries the same ``$value``, ``$type`` and ``source`` at the same
token path as the engine — structural parity only. It is not a conformance,
accessibility, validity or human-outcome claim, and DTCG 2025.10 remains a
Final Community Group Report, not a W3C Recommendation.

Exit codes
----------
0  every token path matches by value, type and provenance, and the projection
   shape/status note checks pass.
1  drift: missing/extra token path, differing $value/$type/source, a missing
   $description, or a missing/incorrect DTCG status note.
2  usage, I/O or JSON parse error.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

STAMP = "NOT PROVEN — advisory projection drift check, not a gate or conformance claim"
TOOL = "dtcg_drift.py"

# tools/fixtures/tokens/dtcg_drift.py -> repository root
ROOT = Path(__file__).resolve().parents[3]
DEFAULT_PROJECTION = ROOT / "tokens" / "primary" / "tokens.json"
DEFAULT_ENGINE = ROOT / "engine" / "tokens" / "tokens.json"

COMPARED_FIELDS = ("$value", "$type", "source")
REQUIRED_FIELDS = ("$type", "$value", "$description", "source")


class InputError(Exception):
    """Unreadable or malformed input — exit 2, never a drift failure."""


class StampParser(argparse.ArgumentParser):
    """Keep the stamp on the argparse error path too."""

    def error(self, message: str) -> None:
        sys.stderr.write(STAMP + "\n")
        super().error(message)


def load_doc(path: Path) -> dict[str, Any]:
    """Read one local UTF-8 JSON object. Never writes or fetches."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(f"cannot read {path}: {exc}") from exc
    except UnicodeDecodeError as exc:
        raise InputError(f"{path} is not valid UTF-8: {exc}") from exc
    try:
        doc = json.loads(text)
    except ValueError as exc:
        raise InputError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(doc, dict):
        raise InputError(f"{path} must hold a JSON object")
    return doc


def token_paths(
    node: dict[str, Any], prefix: tuple[str, ...] = ()
) -> dict[str, dict[str, Any]]:
    """Return {dotted-path: token-dict}; skip $meta/$description group metadata."""
    out: dict[str, dict[str, Any]] = {}
    for key, value in node.items():
        if str(key).startswith("$"):
            continue
        path = prefix + (str(key),)
        if isinstance(value, dict) and "$value" in value:
            out[".".join(path)] = value
        elif isinstance(value, dict):
            out.update(token_paths(value, path))
        else:
            raise InputError(f"non-token, non-group value at {'.'.join(path)!r}")
    return out


def as_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def check_parity(
    projection: dict[str, dict[str, Any]], engine: dict[str, dict[str, Any]]
) -> list[dict[str, str]]:
    """Report every path/field difference; value comparison is by JSON value."""
    drifts: list[dict[str, str]] = []
    for name in sorted(set(engine) - set(projection)):
        drifts.append(
            {"path": name, "field": "token", "detail": "missing from projection"}
        )
    for name in sorted(set(projection) - set(engine)):
        drifts.append({"path": name, "field": "token", "detail": "extra in projection"})
    for name in sorted(set(projection) & set(engine)):
        for field in COMPARED_FIELDS:
            got = projection[name].get(field)
            want = engine[name].get(field)
            if got != want:
                drifts.append(
                    {
                        "path": name,
                        "field": field,
                        "detail": f"projection={got!r} engine={want!r}",
                    }
                )
    return drifts


def check_projection_shape(tokens: dict[str, dict[str, Any]]) -> list[dict[str, str]]:
    """Every projected token must carry the DTCG fields plus provenance."""
    drifts: list[dict[str, str]] = []
    for name in sorted(tokens):
        token = tokens[name]
        for field in REQUIRED_FIELDS:
            value = token.get(field)
            if not isinstance(value, str) or not value.strip():
                drifts.append(
                    {
                        "path": name,
                        "field": field,
                        "detail": f"missing/empty required field: {value!r}",
                    }
                )
    return drifts


def check_status_note(doc: dict[str, Any]) -> tuple[bool, str]:
    """The projection must not call a Community Group Report a W3C standard."""
    meta = doc.get("$meta")
    if not isinstance(meta, dict):
        return False, "$meta object missing"
    text = " ".join(str(v) for v in meta.values() if isinstance(v, str)).lower()
    problems = []
    if "2025.10" not in text:
        problems.append("no DTCG 2025.10 version marker")
    if "community group report" not in text:
        problems.append("no 'Community Group Report' status marker")
    if "not a w3c" not in text:
        problems.append("no explicit 'NOT a W3C ...' disclaimer")
    if problems:
        return False, "; ".join(problems)
    return True, "2025.10 + Community Group Report + NOT-a-W3C disclaimer present"


def render_text(
    projection_path: Path,
    engine_path: Path,
    proj_count: int,
    engine_count: int,
    parity: list[dict[str, str]],
    shape: list[dict[str, str]],
    status_ok: bool,
    status_detail: str,
    verdict: str,
    exit_code: int,
) -> str:
    lines = [
        STAMP,
        f"{TOOL} — offline DTCG projection drift check (stdlib only, no network, no gate claim)",
        f"projection: {as_path(projection_path)}",
        f"engine:     {as_path(engine_path)}",
        "",
        f"[{'PASS' if not parity else 'FAIL'}] parity      paths projection={proj_count} engine={engine_count}; "
        f"differences={len(parity)} (fields: {', '.join(COMPARED_FIELDS)})",
        f"[{'PASS' if not shape else 'FAIL'}] shape       tokens checked={proj_count}; "
        f"missing required fields={len(shape)} ({', '.join(REQUIRED_FIELDS)})",
        f"[{'PASS' if status_ok else 'FAIL'}] status-note {status_detail}",
        "",
    ]
    all_drifts = parity + shape
    for item in all_drifts[:20]:
        lines.append(f"  DRIFT {item['path']} [{item['field']}] {item['detail']}")
    if len(all_drifts) > 20:
        lines.append(f"  ... {len(all_drifts) - 20} more drift(s) suppressed")
    if not all_drifts:
        lines.append("  no drift found")
    lines += [
        "",
        f"VERDICT: {verdict} — structural parity only; DTCG 2025.10 is a Community Group Report, not a W3C standard",
        f"EXIT={exit_code}",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = StampParser(
        prog=TOOL,
        description="Offline drift check: DTCG projection vs engine token source of truth.",
        epilog=STAMP,
    )
    parser.add_argument(
        "--projection",
        type=Path,
        default=DEFAULT_PROJECTION,
        help="DTCG projection JSON",
    )
    parser.add_argument(
        "--engine", type=Path, default=DEFAULT_ENGINE, help="engine token source JSON"
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    try:
        projection_doc = load_doc(args.projection)
        engine_doc = load_doc(args.engine)
        projection = token_paths(projection_doc)
        engine = token_paths(engine_doc)
    except InputError as exc:
        sys.stderr.write(f"{TOOL}: INPUT ERROR: {exc}\n{STAMP}\n")
        return 2

    parity = check_parity(projection, engine)
    shape = check_projection_shape(projection)
    status_ok, status_detail = check_status_note(projection_doc)
    drifts = len(parity) + len(shape) + (0 if status_ok else 1)
    ok = drifts == 0
    exit_code = 0 if ok else 1
    verdict = "MATCH" if ok else "DRIFT"

    if args.format == "json":
        payload = {
            "stamp": STAMP,
            "tool": TOOL,
            "offline": True,
            "network_access": False,
            "no_gate_claim": True,
            "projection": as_path(args.projection),
            "engine": as_path(args.engine),
            "counts": {"projection": len(projection), "engine": len(engine)},
            "compared_fields": list(COMPARED_FIELDS),
            "parity_drifts": parity,
            "shape_drifts": shape,
            "status_note": {"pass": status_ok, "detail": status_detail},
            "drift_count": drifts,
            "verdict": verdict,
            "exit": exit_code,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(
            render_text(
                args.projection,
                args.engine,
                len(projection),
                len(engine),
                parity,
                shape,
                status_ok,
                status_detail,
                verdict,
                exit_code,
            )
        )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
