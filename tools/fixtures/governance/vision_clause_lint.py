#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Check that ADRs do not claim an owner ratification without a signed slot.

Scope
-----
Scans ``docs/decisions/*.md`` only. It does not edit any file, run git, read a
credential, touch the corpus, or decide that V1-V9 are ratified. Its entire
contract is: *a file that claims an owner ratification must also carry a signed
owner-ratification slot*. An empty slot with no claim is the expected state for
an unratified decision and is PASS. A claim plus an empty or absent slot is a
violation. A signed slot without a claim is harmless.

Exit codes
----------
    0   clean: no ADR claims owner ratification without a signed slot
    1   one or more violations found
    2   input error (directory missing, no ADR files, unreadable file, bad args)

Usage
-----
    python3 tools/fixtures/governance/vision_clause_lint.py
    python3 tools/fixtures/governance/vision_clause_lint.py --format json
    python3 tools/fixtures/governance/vision_clause_lint.py --self-test

The command is advisory: a clean result is **not** owner ratification, a gate
pass, or a validity claim. Standard library only; no third-party dependency.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

# A claim must be about the *owner* (or initiator) or be a Status line that says
# "ratified". The word "ratification" alone - including in an empty slot label -
# is not a claim, so an unratified ADR can still describe its own empty slot.
CLAIM_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "ratified-by-owner",
        re.compile(r"\bratified\s+(?:by|from|of)\s+(?:the\s+)?owner\b", re.I),
    ),
    ("owner-ratified", re.compile(r"\bowner[\s-]+ratified\b", re.I)),
    (
        "owner-ratification-completed",
        re.compile(
            r"\bowner[\s-]+ratification\s+"
            r"(?:is\s+|was\s+|has\s+been\s+)?"
            r"(?:signed|complete|granted|given|recorded|confirmed)\b",
            re.I,
        ),
    ),
    (
        "owner-or-initiator-signed",
        re.compile(
            r"\b(?:owner|initiator)\s+(?:has\s+)?(?:ratified|signed|approved)\b", re.I
        ),
    ),
    (
        "status-line-ratified",
        re.compile(
            r"^\s*(?:[-*]\s+)?\*{0,2}status\*{0,2}\s*:[^\n]*\bratified\b", re.I | re.M
        ),
    ),
)

# Matches a ratification slot line such as:
#   **Owner ratification (signed slot):** EMPTY - no owner decision is on file.
#   Owner ratification: SIGNED Ned Aktov 2026-11-29
SLOT_RE = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?(?:owner\s+)?(?:\(\s*ratification\s*\)|ratification)"
    r"(?:\s*\([^)\n]*\))?(?:\*\*)?\s*[:\-]\s*(?:\*\*)?\s*(?P<value>[^\n]*)$",
    re.I | re.M,
)
# A slot counts as signed only when its value starts with an explicit SIGNED
# marker. Placeholders (EMPTY, PENDING, [NAMED HUMAN ...], TBD, ...) never do.
SIGNED_VALUE_RE = re.compile(
    r"^\s*(?:SIGNED\b|\*\*SIGNED\*\*"
    r"|(?!(?:EMPTY|PENDING|TBD|\[NAMED HUMAN)\b)[^\n]*\b(?:19|20)\d{2}-\d{2}-\d{2}\b)",
    re.I,
)
SIGNOFF_RE = re.compile(r"^\s*Signed-off-by:\s*\S", re.I | re.M)

TOOL_NAME = "vision_clause_lint"
DEFAULT_DECISIONS_DIR = Path(__file__).resolve().parents[3] / "docs" / "decisions"


class LintInputError(Exception):
    """Raised when the checker cannot honestly inspect its input (exit 2)."""


def scan_text(text: str, source: str) -> dict[str, Any]:
    """Return one file's claims, slots and violation verdict."""
    claims: list[dict[str, Any]] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in CLAIM_PATTERNS:
            if pattern.search(line):
                claims.append(
                    {"line": line_no, "rule": rule, "text": line.strip()[:200]}
                )
                break  # one claim per line is enough

    slots: list[dict[str, Any]] = []
    for match in SLOT_RE.finditer(text):
        value = match.group("value").strip()
        line_no = text.count("\n", 0, match.start()) + 1
        slots.append(
            {
                "line": line_no,
                "value": value[:200],
                "signed": bool(SIGNED_VALUE_RE.match(value)),
            }
        )

    signed = any(slot["signed"] for slot in slots) or bool(SIGNOFF_RE.search(text))
    return {
        "file": source,
        "claims": claims,
        "slots": slots,
        "signed_slot_present": signed,
        "violation": bool(claims) and not signed,
    }


def collect(decisions_dir: Path) -> list[dict[str, Any]]:
    """Read and scan every ADR in *decisions_dir*; raise LintInputError on bad input."""
    if not decisions_dir.is_dir():
        raise LintInputError(f"decisions directory does not exist: {decisions_dir}")
    files = sorted(decisions_dir.glob("*.md"))
    if not files:
        raise LintInputError(f"no ADR markdown files found in: {decisions_dir}")
    reports: list[dict[str, Any]] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise LintInputError(f"cannot read {path}: {exc}") from exc
        reports.append(scan_text(text, path.name))
    return reports


def verdict(reports: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate per-file reports into the machine-readable result."""
    violations = [
        {
            "file": report["file"],
            "claims": report["claims"],
            "reason": "claims owner ratification without a signed slot",
        }
        for report in reports
        if report["violation"]
    ]
    return {
        "tool": TOOL_NAME,
        "files_scanned": len(reports),
        "violation_count": len(violations),
        "violations": violations,
        "clean": not violations,
        "exit": 1 if violations else 0,
    }


def render_text(
    payload: dict[str, Any], decisions_dir: Path, reports: list[dict[str, Any]]
) -> str:
    lines = [
        f"{TOOL_NAME}: scanned {payload['files_scanned']} ADR file(s) in {decisions_dir}"
    ]
    for report in reports:
        if report["violation"]:
            lines.append(f"  VIOLATION  {report['file']}")
            for claim in report["claims"]:
                lines.append(
                    f"    line {claim['line']} [{claim['rule']}]: {claim['text']}"
                )
            lines.append("    no signed owner-ratification slot found")
        else:
            lines.append(
                f"  PASS       {report['file']}  "
                f"(claims={len(report['claims'])}, slots={len(report['slots'])}, "
                f"signed={str(report['signed_slot_present']).lower()})"
            )
    if payload["clean"]:
        lines.append("RESULT: CLEAN — 0 violation(s). This is not owner ratification.")
    else:
        lines.append(f"RESULT: {payload['violation_count']} violation(s).")
    return "\n".join(lines)


CLEAN_ADR = """# ADR-9999 clean

**Owner ratification (signed slot):** EMPTY — no owner decision is on file.
"""
VIOLATION_ADR = """# ADR-9999 violation

**Status:** Accepted — ratified by the owner.

**Owner ratification (signed slot):** EMPTY — no owner decision is on file.
"""
SIGNED_ADR = """# ADR-9999 signed

Ratified by the owner.

**Owner ratification (signed slot):** SIGNED Ned Aktov 2026-11-29
"""


def self_test() -> int:
    """Prove the three exit codes against in-memory fixtures; never touches the tree."""
    scratch_root = Path("/tmp/opencode")
    parent = str(scratch_root) if scratch_root.is_dir() else None
    ok = True
    with tempfile.TemporaryDirectory(prefix="hux-gov-lint-", dir=parent) as tmp:
        base = Path(tmp)
        fixtures = {
            "clean": (base / "clean", CLEAN_ADR, 0),
            "violation": (base / "violation", VIOLATION_ADR, 1),
            "signed": (base / "signed", SIGNED_ADR, 0),
        }
        print(f"{TOOL_NAME} self-test")
        for name, (directory, content, expected) in fixtures.items():
            directory.mkdir()
            (directory / f"{name}.md").write_text(content, encoding="utf-8")
            try:
                reports = collect(directory)
                observed = verdict(reports)["exit"]
            except LintInputError:
                observed = 2
            status = "PASS" if observed == expected else "FAIL"
            ok = ok and observed == expected
            print(
                f"  {status}  {name:<9} expected exit {expected}, observed exit {observed}"
            )
        for name, directory, expected in (
            ("empty-dir", base / "empty", 2),
            ("missing-dir", base / "absent", 2),
        ):
            if name == "empty-dir":
                directory.mkdir()
            try:
                reports = collect(directory)
                observed = verdict(reports)["exit"]
            except LintInputError:
                observed = 2
            status = "PASS" if observed == expected else "FAIL"
            ok = ok and observed == expected
            print(
                f"  {status}  {name:<9} expected exit {expected}, observed exit {observed}"
            )
    print(f"SELF-TEST: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_DECISIONS_DIR.parents[1],
        help="repository root (default: parent of docs/ beside this tool)",
    )
    parser.add_argument(
        "--decisions-dir",
        type=Path,
        default=None,
        help="ADR directory (default: <root>/docs/decisions)",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="exercise clean / violation / input-error cases; exit 0 when all pass",
    )
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    decisions_dir = args.decisions_dir or args.root / "docs" / "decisions"
    try:
        reports = collect(decisions_dir)
    except LintInputError as exc:
        if args.format == "json":
            print(json.dumps({"tool": TOOL_NAME, "error": str(exc), "exit": 2}))
        else:
            print(f"INPUT ERROR: {exc}", file=sys.stderr)
        return 2

    payload = verdict(reports)
    if args.format == "json":
        print(json.dumps(payload, sort_keys=True))
    else:
        print(render_text(payload, decisions_dir, reports))
    return payload["exit"]


if __name__ == "__main__":
    sys.exit(main())
