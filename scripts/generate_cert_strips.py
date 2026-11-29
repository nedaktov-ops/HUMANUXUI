#!/usr/bin/env python3
"""Emit the HUMANUXUI certification strip into the four generated views.

Generated-artifact purist rule: the strip is DERIVED at generation time from the
certified audit reports. No score, date, sample, or failed-gate number is typed
by a human into a generated page, and none is stored as a gate result in config.

Inputs
    evidence/config.json -> "audit_strips"  : policy only (paths, regexes,
        labels, joins, caveat, markers). Contains no score/date/sample number.
    certified reports named by that policy : the sole source of every number.

Determinism
    stdlib only; no network, no clock, no random ids, no locale-dependent sort.
    Views are processed in sorted order. Re-running is byte-identical.

Usage
    python3 scripts/generate_cert_strips.py           # write (default)
    python3 scripts/generate_cert_strips.py --write   # write (explicit)
    python3 scripts/generate_cert_strips.py --check   # read-only drift gate
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "evidence" / "config.json"


class StripError(Exception):
    """Fail closed: an input is missing, ambiguous or malformed."""


def read_text(path: Path) -> str:
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            return handle.read()
    except OSError as exc:
        raise StripError(f"cannot read {path}: {exc}") from exc


def load_spec() -> dict:
    try:
        cfg = json.loads(read_text(CONFIG))
    except json.JSONDecodeError as exc:
        raise StripError(f"invalid JSON in {CONFIG}: {exc}") from exc
    spec = cfg.get("audit_strips")
    if not isinstance(spec, dict):
        raise StripError(f"{CONFIG}: missing 'audit_strips' policy object")
    for key in ("title", "caveat", "begin", "end", "failed_gates", "views"):
        if key not in spec:
            raise StripError(f"{CONFIG}: audit_strips.{key} is missing (fail closed)")
    if not isinstance(spec["views"], dict) or not spec["views"]:
        raise StripError(f"{CONFIG}: audit_strips.views must be a non-empty object")
    if len(spec["begin"]) == 0 or len(spec["end"]) == 0 or spec["begin"] == spec["end"]:
        raise StripError(f"{CONFIG}: strip markers are missing or identical")
    return spec


def field(text: str, patterns: list, join: str, source: str, name: str) -> str:
    """Extract one field via regex; a missing pattern is a hard error."""
    if not isinstance(patterns, list) or not patterns:
        raise StripError(f"{source}: {name} must be a non-empty list of regexes")
    values = []
    for pattern in patterns:
        try:
            match = re.search(pattern, text, re.MULTILINE)
        except re.error as exc:
            raise StripError(f"{source}: bad {name} regex {pattern!r}: {exc}") from exc
        if match is None or match.lastindex is None:
            raise StripError(
                f"{source}: {name} pattern not found (fail closed): {pattern}"
            )
        values.append(" ".join(match.group(1).split()))
    return join.join(values)


def report(rel: str) -> str:
    return read_text(ROOT / rel)


def build_strips(spec: dict) -> dict:
    """Return {relative page path: full marker-delimited strip}."""
    title, caveat = spec["title"], spec["caveat"]
    begin, end = spec["begin"], spec["end"]

    # The two historical failed gates are shared by every view. Both are
    # extracted independently from their own certified report; neither is
    # hard-coded here or in config.
    failed_values, failed_labels = [], []
    for gate in spec["failed_gates"]:
        src = gate["audit"]
        failed_values.append(
            field(report(src), gate["patterns"], "", src, "failed gate")
        )
        failed_labels.append(gate["label"])
    failed = (
        " / ".join(value + "%" for value in failed_values)
        + " — "
        + "; ".join(failed_labels)
        + "."
    )

    strips = {}
    for rel in sorted(spec["views"]):
        view = spec["views"][rel]
        src = view["audit"]
        text = report(src)
        score = field(text, view["score"]["patterns"], "", src, "score")
        score += view["score"].get("suffix", "")
        date = field(text, view["date"]["patterns"], "", src, "date")
        sample = field(
            text,
            view["sample"]["patterns"],
            view["sample"].get("join", ""),
            src,
            "sample",
        )
        body = [
            f'!!! warning "{title}"',
            f"    - **Score:** {score}",
            f"    - **Date:** {date}",
            f"    - **Sample size:** {sample}",
            f"    - **Caveat:** {caveat}",
            f"    - **Failed historical gates (kept visible):** {failed}",
        ]
        strips[rel] = begin + "\n" + "\n".join(body) + "\n" + end
    return strips


def apply(current: str, block: str, begin: str, end: str) -> str:
    """Insert the strip if absent, or replace its contents if present."""
    n_begin, n_end = current.count(begin), current.count(end)
    if n_begin or n_end:
        if n_begin != 1 or n_end != 1:
            raise StripError(
                "strip markers are not exactly one begin and one end (fail closed)"
            )
        before, rest = current.split(begin, 1)
        _old_body, after = rest.split(end, 1)
        return before + block + after

    # No markers yet: insert before the first '## ' section heading so the
    # strip sits directly under the GENERATED provenance block.
    lines = current.splitlines(keepends=True)
    index = next((i for i, line in enumerate(lines) if line.startswith("## ")), None)
    if index is None:
        raise StripError("no '## ' heading to anchor strip insertion (fail closed)")
    prefix = "".join(lines[:index])
    if prefix and not prefix.endswith("\n\n"):
        prefix = prefix.rstrip("\n") + "\n\n"
    return prefix + block + "\n\n" + "".join(lines[index:])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--write", action="store_true", help="rewrite the pages (default)"
    )
    group.add_argument(
        "--check",
        action="store_true",
        help="read-only: exit non-zero if any strip is missing/stale",
    )
    args = parser.parse_args()

    spec = load_spec()
    begin, end = spec["begin"], spec["end"]
    strips = build_strips(spec)

    clean, affected = [], []
    for rel in sorted(strips):
        path = ROOT / rel
        current = read_text(path)
        updated = apply(current, strips[rel], begin, end)
        if current == updated:
            clean.append(rel)
            print(f"OK       {rel}")
            continue
        affected.append(rel)
        if args.check:
            state = "MISSING" if begin not in current or end not in current else "STALE"
            print(f"{state:<8} {rel}", file=sys.stderr)
        else:
            with path.open("w", encoding="utf-8", newline="\n") as handle:
                handle.write(updated)
            print(f"UPDATED  {rel}")

    if args.check and affected:
        print(
            f"CERT-STRIP CHECK FAIL: {len(affected)} of {len(strips)} pages "
            "have a missing or stale strip.",
            file=sys.stderr,
        )
        return 1
    mode = "check" if args.check else "write"
    print(
        f"cert-strip {mode}: clean={len(clean)} affected={len(affected)} "
        f"total={len(strips)} (numbers extracted from certified reports)"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except StripError as exc:
        print(f"CERT-STRIP FAIL-CLOSED: {exc}", file=sys.stderr)
        raise SystemExit(2)
