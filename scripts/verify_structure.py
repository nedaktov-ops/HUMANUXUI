#!/usr/bin/env python3
"""Structural parser for the three HUMANUXUI evidence tables (W1-A05).

Reads the corpus as data (never edits it) and recounts:

    50  paths       — '## Path NN' headings in research/paths-*.md
                      (case-insensitive: paths 16-20 use '## Path', not '## PATH')
    25  domains     — psychology-research/Pnn-*.md domain files with a findings table
    332 tools       — data rows in the '| Tool | Verified link | ...' tables

Expected counts are read from evidence/manifest.json (the lockfile for
evidence). Drift is a hard non-zero exit: no check that cannot be proved is
reported as a pass. No network, no verification-bypass switch.

Report label: NOT PROVEN (offline fixtures).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Sequence

LABEL = "NOT PROVEN (offline fixtures)"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "evidence" / "manifest.json"

_PATH_HEADING = re.compile(r"^##\s+path\s+(\d+)\b", re.IGNORECASE | re.MULTILINE)
_DOMAIN_FILE = re.compile(r"^P(\d{2})-.+\.md$")
_TOOLS_HEADER = re.compile(r"^\|\s*Tool\s*\|", re.IGNORECASE)
_SEPARATOR = re.compile(r"^\|[\s:|-]+\|$")


def count_paths(root: Path) -> tuple[int, list[int]]:
    """Count unique path numbers across the ten research/paths-*.md tables."""
    numbers: set[int] = set()
    for source in sorted((root / "research").glob("paths-*.md")):
        text = source.read_text(encoding="utf-8")
        for match in _PATH_HEADING.finditer(text):
            numbers.add(int(match.group(1)))
    return len(numbers), sorted(numbers)


def count_domains(root: Path) -> tuple[int, list[str]]:
    """Count domain files that actually carry a findings table."""
    domains: list[str] = []
    for source in sorted((root / "psychology-research").glob("P*.md")):
        if not _DOMAIN_FILE.match(source.name):
            continue  # excludes PSYCHOLOGY-FINAL-REPORT.md and audit files
        text = source.read_text(encoding="utf-8")
        if re.search(r"^\|\s*#\s*\|", text, re.MULTILINE) and "##" in text:
            domains.append(source.stem[:3])
    return len(domains), domains


def count_tools(root: Path) -> tuple[int, dict[str, int]]:
    """Count data rows in every psychology tools table, skipping header/separator."""
    per_domain: dict[str, int] = {}
    total = 0
    for source in sorted((root / "psychology-research").glob("P*.md")):
        if not _DOMAIN_FILE.match(source.name):
            continue
        in_table = False
        rows = 0
        for line in source.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if _TOOLS_HEADER.match(stripped):
                in_table = True
                continue
            if not in_table:
                continue
            if not stripped.startswith("|"):
                if (
                    stripped
                ):  # a prose line ends the table; a blank may separate nothing
                    in_table = False
                continue
            if _SEPARATOR.match(stripped):
                continue
            rows += 1
        if rows:
            per_domain[source.stem[:3]] = rows
            total += rows
    return total, per_domain


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, default=None)
    args = parser.parse_args(argv)

    root = args.root.resolve()
    manifest_path = (args.manifest or (root / "evidence" / "manifest.json")).resolve()

    print(f"REPORT: {LABEL}")
    print("source=corpus tables (read-only) network=none verification_bypass=none")

    if not manifest_path.is_file():
        print(f"STRUCTURE-FAIL: manifest missing: {manifest_path}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL})")
        return 2
    try:
        expected = json.loads(manifest_path.read_text(encoding="utf-8"))["expected"]
    except (KeyError, json.JSONDecodeError, OSError) as exc:
        print(f"STRUCTURE-FAIL: manifest unreadable: {exc}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL})")
        return 2

    paths, path_numbers = count_paths(root)
    domains, domain_ids = count_domains(root)
    tools, per_domain = count_tools(root)

    print(
        f"paths={paths} (research/paths-*.md unique headings: {path_numbers[0]}..{path_numbers[-1]})"
    )
    print(f"domains={domains} ({', '.join(domain_ids)})")
    print(f"tools={tools} (across {len(per_domain)} findings files)")
    print(f"{paths}/{domains}/{tools}")

    wanted = (expected.get("paths"), expected.get("domains"), expected.get("tools"))
    got = (paths, domains, tools)
    ok = got == wanted and path_numbers == list(range(1, 51)) and domains == 25
    print(f"expected={wanted[0]}/{wanted[1]}/{wanted[2]}")
    if ok:
        print(f"GATE: PASS ({LABEL}) — counts match the evidence lockfile")
        return 0
    print(
        f"GATE: FAIL ({LABEL}) — {got[0]}/{got[1]}/{got[2]} != {wanted[0]}/{wanted[1]}/{wanted[2]}"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
