#!/usr/bin/env python3
"""Seeded, reproducible finding spot-check sampler (W1-A05).

Recipe: "two silent misses are an incident, not a shrug." The reviewer samples
at least 3 findings per file and at least 36 findings per cycle.

    PR mode       — a FIXED seed so a pull request is byte-for-byte reproducible.
    scheduled mode — a rotating ISO-week seed so successive scheduled cycles
                     inspect different findings; --date makes any cycle replayable.

Sampling is deterministic (random.Random(seed)) and read-only over the corpus.
It never calls a resolver or the network, and has no skip switch.

Report label: NOT PROVEN (offline fixtures).
"""

from __future__ import annotations

import argparse
import json
import random
import re
from datetime import date
from pathlib import Path
from typing import Sequence

LABEL = "NOT PROVEN (offline fixtures)"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "evidence" / "manifest.json"

FIXED_PR_SEED = "HUX-PR-FIXED-2026-11-28"
MIN_PER_FILE = 3
MIN_PER_CYCLE = 36

_DOMAIN_FILE = re.compile(r"^P(\d{2})-.+\.md$")
_FINDINGS_HEADER = re.compile(r"^\|\s*#\s*\|")
_ROW_NUMBER = re.compile(r"^\|\s*(\d+)\s*\|")
_SEPARATOR = re.compile(r"^\|[\s:|-]+\|$")


def iso_week_seed(day: date) -> str:
    iso = day.isocalendar()
    return f"HUX-ISO-{iso.year}-W{iso.week:02d}"


def finding_ids(path: Path) -> list[str]:
    """Extract finding IDs from a domain file's findings table (not tools table)."""
    domain = path.stem[:3]
    ids: list[str] = []
    in_table = False
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if _FINDINGS_HEADER.match(stripped):
            in_table = True
            continue
        if not in_table:
            continue
        if not stripped.startswith("|"):
            if stripped:
                in_table = False
            continue
        if _SEPARATOR.match(stripped):
            continue
        match = _ROW_NUMBER.match(stripped)
        if match:
            ids.append(f"{domain}-f{int(match.group(1)):02d}")
    # de-duplicate while keeping document order
    return list(dict.fromkeys(ids))


def sample(
    seed: str, files: Sequence[Path], per_file: int = MIN_PER_FILE
) -> dict[str, list[str]]:
    rng = random.Random(seed)  # deterministic across Python versions for str seeds
    drawn: dict[str, list[str]] = {}
    for path in files:
        ids = finding_ids(path)
        if len(ids) < per_file:
            raise ValueError(
                f"{path.name}: only {len(ids)} findings, need >= {per_file}"
            )
        drawn[path.stem[:3]] = rng.sample(ids, per_file)
    return drawn


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--mode", choices=("pr", "scheduled"), default="pr")
    parser.add_argument(
        "--date",
        dest="as_of",
        type=str,
        default=None,
        help="YYYY-MM-DD for replaying a scheduled ISO-week cycle",
    )
    parser.add_argument("--manifest", type=Path, default=None)
    args = parser.parse_args(argv)

    root = args.root.resolve()
    manifest_path = (args.manifest or (root / "evidence" / "manifest.json")).resolve()

    print(f"REPORT: {LABEL}")
    print("sampler=seeded-random network=none resolver=none verification_bypass=none")

    if not manifest_path.is_file():
        print(f"SPOTCHECK-FAIL: manifest missing: {manifest_path}")
        print(f"GATE: FAIL ({LABEL})")
        return 2
    try:
        doc = json.loads(manifest_path.read_text(encoding="utf-8"))
        expected_domains = int(doc["expected"]["domains"])
    except (KeyError, ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"SPOTCHECK-FAIL: manifest unreadable: {exc}")
        print(f"GATE: FAIL ({LABEL})")
        return 2

    if args.mode == "pr":
        seed = FIXED_PR_SEED
    else:
        if args.as_of:
            try:
                day = date.fromisoformat(args.as_of)
            except ValueError as exc:
                print(f"SPOTCHECK-FAIL: bad --date {args.as_of!r}: {exc}")
                print(f"GATE: FAIL ({LABEL})")
                return 2
        else:
            day = date.today()
        seed = iso_week_seed(day)

    files = [
        p
        for p in sorted((root / "psychology-research").glob("P*.md"))
        if _DOMAIN_FILE.match(p.name)
    ]
    if len(files) != expected_domains:
        print(
            f"SPOTCHECK-FAIL: {len(files)} domain files != expected {expected_domains}"
        )
        print(f"GATE: FAIL ({LABEL})")
        return 1

    print(f"mode={args.mode} seed={seed} files={len(files)} per_file>={MIN_PER_FILE}")
    try:
        drawn = sample(seed, files)
    except (ValueError, OSError) as exc:
        print(f"SPOTCHECK-FAIL: {exc}")
        print(f"GATE: FAIL ({LABEL})")
        return 1

    total = 0
    for domain in sorted(drawn):
        ids = drawn[domain]
        total += len(ids)
        if len(ids) < MIN_PER_FILE:
            print(f"SPOTCHECK-FAIL: {domain} has {len(ids)} < {MIN_PER_FILE}")
            print(f"GATE: FAIL ({LABEL})")
            return 1
        print(f"{domain}: {len(ids)} -> {','.join(ids)}")

    print(f"cycle_findings={total} (minimum {MIN_PER_CYCLE}; {len(drawn)} files)")
    if total < MIN_PER_CYCLE:
        print(f"SPOTCHECK-FAIL: {total} < {MIN_PER_CYCLE} findings per cycle")
        print(f"GATE: FAIL ({LABEL})")
        return 1

    # Two runs with the same seed must draw the identical set (no silent drift).
    replay = sample(seed, files)
    if replay != drawn:
        print("SPOTCHECK-FAIL: replay with same seed produced a different sample")
        print(f"GATE: FAIL ({LABEL})")
        return 1
    print(f"replay=identical seed_reproducible=yes")
    print(
        f"GATE: PASS ({LABEL}) — {len(drawn)} files x {MIN_PER_FILE}, {total} findings/cycle"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
