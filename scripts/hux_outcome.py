#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_outcome.py — query the canon through a named human-outcome lens.

CUSTOM RECIPE: human-outcome lens builder. This makes "outcomes designed for
humans" *queryable* from the 627-finding canon; it does not measure them.

A lens is a fixed, documented list of case-insensitive substrings applied to
``claim``, ``design_implication`` and ``vision_clauses`` only. Whole canon rows
are selected; five fields are then copied out verbatim (no normalisation, no
score, no metric, no ranking by confidence, no gate). Selection is advisory
evidence a human can read and trace to a source cell — nothing more.

Hard rules, enforced by construction:
  * read-only: canon is loaded through ``hux_engine.canon.load_findings``,
    which fails closed on missing files, drift and schema errors; no write,
    no network, no credential, no git;
  * verbatim: id, confidence, replication_status, audit_verdict and
    source_provenance are copied exactly as the canon records them;
  * honest: every success, no-match and error output carries the banner
    below. No calm/dignity measurement is computed or implied; no row is
    upgraded, and no outcome is claimed to be proven or validated.

Exit codes (part of the interface):
    0  results printed
    2  bad outcome / bad input (unknown outcome, bad flag, canon error)
    3  no matches
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_ROOT = ROOT / "engine" / "python"

#: Required banner. It is a denial of measurement, not a measurement claim.
BANNER = "NOT PROVEN — advisory evidence, not a measurement and not a gate"

EXIT_OK = 0
EXIT_INPUT = 2
EXIT_NO_MATCH = 3

#: The seven ratified human-outcome lenses. Each value is a static keyword
#: vocabulary, NOT a scoring rubric. Terms are deliberately conservative: a
#: hit means "this canon row talks about the named outcome", nothing else.
OUTCOME_LENSES: dict[str, tuple[str, ...]] = {
    "calm": ("calm", "stress", "anxiety", "anxious", "overwhelm", "fatigue"),
    "dignity": (
        "dignity",
        "respect",
        "manipulat",
        "exploit",
        "coerc",
        "informed consent",
        "fairness",
    ),
    "task-success": (
        "task success",
        "task completion",
        "error",
        "usability",
        "learnability",
        "accuracy",
        "effectiveness",
        "mistake",
        "success",
    ),
    "autonomy": (
        "autonomy",
        "user control",
        "user choice",
        "agency",
        "opt-out",
        "opt out",
        "freedom",
        "local-first",
        "consent",
    ),
    "no-surveillance": (
        "surveillance",
        "privacy",
        "local-first",
        "tracking",
        "telemetry",
        "anonymous",
    ),
    "reversibility": (
        "reversib",
        "undo",
        "recover",
        "error recovery",
        "mistake",
        "resilien",
    ),
    "attention": (
        "attention",
        "attentional",
        "distraction",
        "interruption",
        "focus",
        "working memory",
        "salience",
        "selective",
        "notice",
        "attend",
    ),
}

#: Text fields searched, in the order documented by the task. vision tags are
#: the canonical ``vision_clauses`` list. Title and confidence_note are NOT
#: searched — this is a narrow, inspectable lens.
SEARCH_FIELDS: tuple[str, ...] = ("claim", "design_implication")
VISION_FIELD = "vision_clauses"

#: Exactly the fields copied out, in output order. Values are never rewritten.
PROVEN_FIELDS: tuple[str, ...] = (
    "id",
    "confidence",
    "replication_status",
    "audit_verdict",
    "source_provenance",
)


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries the banner."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(BANNER, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def _positive_int(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a positive integer") from None
    if value < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux outcome",
        description=(
            "Select canon findings by a named human-outcome keyword lens. " + BANNER
        ),
    )
    parser.add_argument(
        "outcome",
        help="one of: %s" % ", ".join(OUTCOME_LENSES),
    )
    parser.add_argument(
        "--root",
        default=None,
        help="project root holding canon/data (default: this project root)",
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="text",
        help="stdout representation (default: text)",
    )
    parser.add_argument(
        "--limit",
        type=_positive_int,
        default=None,
        help="max rows to print (positive integer)",
    )
    return parser


def _import_canon() -> Any:
    """Import the in-tree package, never the same-named wrapper in scripts/."""
    package_root = str(PACKAGE_ROOT)
    sys.path = [entry for entry in sys.path if entry != package_root]
    sys.path.insert(0, package_root)
    from hux_engine import canon  # noqa: WPS433 (late import is intentional)

    return canon


def _searchable_text(row: dict[str, Any]) -> str:
    """Flatten only the three lens fields; no other field can cause a hit."""
    parts = [str(row.get(field, "") or "") for field in SEARCH_FIELDS]
    parts.extend(str(tag) for tag in (row.get(VISION_FIELD) or []))
    return "\n".join(parts).casefold()


def _select(rows: list[dict[str, Any]], outcome: str) -> list[dict[str, Any]]:
    """Deterministic subset: whole rows whose lens fields contain a needle."""
    needles = OUTCOME_LENSES[outcome]
    return [
        row
        for row in rows
        if any(needle in _searchable_text(row) for needle in needles)
    ]


def _verbatim(row: dict[str, Any]) -> dict[str, Any]:
    """Copy exactly the five reported fields; add nothing, derive nothing."""
    return {field: row[field] for field in PROVEN_FIELDS}


def _envelope(
    outcome: str,
    rows: list[dict[str, Any]],
    total: int,
    limit: int | None,
) -> dict[str, Any]:
    return {
        "banner": BANNER,
        "command": "hux outcome",
        "outcome": outcome,
        "selection": {
            "method": "advisory-keyword-lens",
            "fields": [*SEARCH_FIELDS, VISION_FIELD],
            "needles": list(OUTCOME_LENSES[outcome]),
            "note": (
                "Case-insensitive substring selection over canon text. "
                "No score, no metric, no outcome assessment."
            ),
        },
        "total_matches": total,
        "count": len(rows),
        "limit": limit,
        "rows": rows,
    }


def _emit_json(payload: dict[str, Any]) -> None:
    # No sort_keys: dict insertion order is the canon's own field order.
    sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def _emit_text(
    outcome: str,
    rows: list[dict[str, Any]],
    total: int,
    limit: int | None,
) -> None:
    print(BANNER)
    print(
        "[hux outcome] outcome=%s total_matches=%d shown=%d limit=%s"
        % (outcome, total, len(rows), "none" if limit is None else limit)
    )
    print(
        "[hux outcome] method: advisory keyword lens over claim / "
        "design_implication / vision_clauses; no score, no metric, "
        "no outcome assessment"
    )
    for row in rows:
        print(
            "id=%s confidence=%s replication_status=%s audit_verdict=%s "
            "source_provenance=%s"
            % (
                row["id"],
                row["confidence"],
                row["replication_status"],
                row["audit_verdict"],
                json.dumps(row["source_provenance"], ensure_ascii=False),
            )
        )
    print(BANNER)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(BANNER, file=sys.stderr)
    return EXIT_INPUT


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))

    if args.outcome not in OUTCOME_LENSES:
        return _error(
            "unknown outcome %r; choose one of: %s"
            % (args.outcome, ", ".join(OUTCOME_LENSES))
        )

    try:
        canon = _import_canon()
    except ImportError as exc:
        return _error("cannot import hux_engine from %s: %s" % (PACKAGE_ROOT, exc))

    try:
        all_rows = canon.load_findings(args.root)
    except (canon.CanonError, OSError) as exc:
        return _error("cannot load canon: %s" % exc)

    matches = _select(all_rows, args.outcome)
    shown = matches if args.limit is None else matches[: args.limit]
    projected = [_verbatim(row) for row in shown]

    if args.format == "json":
        _emit_json(_envelope(args.outcome, projected, len(matches), args.limit))
    elif projected:
        _emit_text(args.outcome, projected, len(matches), args.limit)
    else:
        print(BANNER)
        print("no matches")
        return EXIT_NO_MATCH

    return EXIT_OK if projected else EXIT_NO_MATCH


if __name__ == "__main__":
    sys.exit(main())
