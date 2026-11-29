#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""at_transcript.py -- validate the *shape* of a claimed real-AT transcript.

Source component (superior mechanism): https://github.com/guidepup/guidepup
Guidepup drives real screen readers (NVDA / VoiceOver / Orca) through their
actual speech output, so a session produces an inspectable, verbatim transcript
rather than a story. The adopted idea is strictly "inspectable output shape":
a record is refused unless it carries the fixed fields, role-only seats and
two independent confirmations. Guidepup itself is NOT installed, imported or
run here; no assistive technology is executed by this tool.

Interface (stdlib only):
    hux at-transcript --file <json> [--report <file>]
    python3 scripts/at_transcript.py --file <json> [--report <file>]

Hard rules, enforced by construction:
  * fixed closed schema -- ten keys, no missing and no extra key; every field
    has an exact type and, where applicable, a closed allowlist;
  * no invented names -- seats are role codes S1..S5, reviewers are role labels
    R1..R99, session_id is an opaque token; person names, emails and any
    name-shaped extra field are refused before a verdict is issued;
  * no timestamps-as-evidence -- any ISO date/time value anywhere in the
    record, and any date/time or session_date-shaped field, is refused;
  * reviewer confirmation required -- at least two reviewer objects with a
    closed verdict and at least one reviewer independent of the author;
    self-certification is refused;
  * no network, no credentials, no subprocess, no environment read, no cache,
    no AT execution; only argparse, json, re, sys and pathlib are imported;
  * no measurement claim -- every output carries the literal below, and the
    JSON sidecar carries claim=none / gate=false / at_execution=false.

Exit codes (part of the interface):
    0  transcript is shape-valid
    1  transcript is shape-invalid (schema violation; errors are printed)
    2  input error (missing/unreadable/malformed JSON, symlink, bad report path,
       bad command line)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Sequence

#: Required literal. It is a denial of measurement, not a measurement claim.
LABEL = "NO MEASUREMENT — NOT PROVEN"
STAMP = "NOT PROVEN — transcript-shape validation, not AT evidence and not a gate"
SCHEMA_VERSION = "1.0"
DISPOSITION_KEY = "measurement_status"

SEATS = frozenset({"S1", "S2", "S3", "S4", "S5"})
TOOLS = frozenset({"NVDA", "VoiceOver", "Orca"})
TASKS = frozenset({"T1", "T2", "T3"})
VERDICTS = frozenset({"CONFIRMED", "NEEDS WORK"})

SESSION_ID_RE = re.compile(r"^[A-Z0-9][A-Z0-9_-]{2,63}$")
REVIEWER_ID_RE = re.compile(r"^R[1-9][0-9]{0,2}$")
EMAIL_RE = re.compile(r"[\w.+%-]+@[\w-]+\.[A-Za-z]{2,}")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
CLOCK_RE = re.compile(r"\b\d{2}:\d{2}(?::\d{2})?\b")

#: Exact key sets. An extra field is never silently ignored.
REQUIRED_KEYS = frozenset(
    {
        "session_id",
        "seat",
        "tool",
        "version",
        "task_id",
        "spoken_phrases",
        "navigation_steps",
        "result",
        "reviewer",
        DISPOSITION_KEY,
    }
)
RESULT_KEYS = frozenset({"unaided_completion", "sighted_help_needed", "verdict"})
REVIEWER_KEYS = frozenset({"reviewer_id", "independent_of_author", "verdict"})

#: Exact (casefolded) key names that would smuggle an identity or a timestamp
#: into a record. The closed schema already refuses unknown keys; this scan
#: gives a specific reason and also guards nested objects added later.
BANNED_KEYS = frozenset(
    {
        "name",
        "full_name",
        "person",
        "person_name",
        "participant",
        "participant_name",
        "author",
        "author_name",
        "email",
        "mail",
        "user",
        "username",
        "user_id",
        "ip",
        "address",
        "timestamp",
        "time",
        "date",
        "datetime",
        "session_date",
        "created_at",
        "observed_at",
        "recorded_at",
        "started_at",
        "ended_at",
        "duration",
        "duration_ms",
        "clock",
        "wall_clock",
    }
)


class InputError(Exception):
    """Bad file, bad JSON or bad output path; the caller maps this to exit 2."""


class _Parser(argparse.ArgumentParser):
    """argparse parser whose usage errors still carry the required literal."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print(f"ERROR: {message}", file=sys.stderr)
        print(LABEL, file=sys.stderr)
        raise SystemExit(2)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux at-transcript",
        description="Validate the shape of a claimed AT transcript. " + LABEL,
    )
    parser.add_argument(
        "command",
        nargs="?",
        choices=("at-transcript",),
        default="at-transcript",
        help="subcommand token (accepted for hux dispatch; optional standalone)",
    )
    parser.add_argument(
        "--file", required=True, help="JSON transcript file to validate"
    )
    parser.add_argument(
        "--report", default=None, metavar="FILE", help="write a JSON report sidecar"
    )
    return parser


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Fail closed on duplicate JSON keys instead of silently keeping the last."""
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load(path: Path) -> Any:
    """Read and parse one local file; every failure here is an input error."""
    if path.is_symlink():
        raise InputError(f"input path is a symlink: {path}")
    if not path.is_file():
        raise InputError(f"missing transcript file: {path}")
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise InputError(f"cannot read transcript: {exc}") from exc
    try:
        return json.loads(text, object_pairs_hook=_no_duplicate_keys)
    except (ValueError, TypeError) as exc:
        raise InputError(f"file is not valid JSON: {exc}") from exc


def _scan_values(data: Any) -> list[str]:
    """Refuse identity-shaped keys and timestamp-as-evidence values anywhere."""
    errors: list[str] = []

    def walk(node: Any, at: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                name = str(key)
                here = f"{at}.{name}"
                if name.casefold() in BANNED_KEYS:
                    errors.append(
                        f"{here}: forbidden field (invented name or timestamp-as-evidence)"
                    )
                walk(value, here)
        elif isinstance(node, list):
            for index, value in enumerate(node):
                walk(value, f"{at}[{index}]")
        elif isinstance(node, str):
            if EMAIL_RE.search(node):
                errors.append(f"{at}: identity-shaped value (email) is refused")
            if DATE_RE.search(node) or CLOCK_RE.search(node):
                errors.append(f"{at}: timestamp-as-evidence is refused")

    walk(data, "$")
    return errors


def _check_keys(value: dict[str, Any], allowed: frozenset[str], at: str) -> list[str]:
    errors: list[str] = []
    missing = sorted(allowed - set(value))
    extra = sorted(set(value) - allowed)
    if missing:
        errors.append(f"{at}: missing field(s) {', '.join(missing)}")
    if extra:
        errors.append(f"{at}: unexpected field(s) {', '.join(extra)} (closed schema)")
    return errors


def _check_string_list(value: Any, at: str) -> list[str]:
    if not isinstance(value, list) or not value:
        return [f"{at}: must be a non-empty array of non-empty strings"]
    errors: list[str] = []
    for index, item in enumerate(value):
        if not isinstance(item, str) or not item.strip():
            errors.append(f"{at}[{index}]: must be a non-empty string")
    return errors


def _check_result(value: Any) -> list[str]:
    if not isinstance(value, dict):
        return ["result: must be an object"]
    errors = _check_keys(value, RESULT_KEYS, "result")
    for field in ("unaided_completion", "sighted_help_needed"):
        if field in value and not isinstance(value[field], bool):
            errors.append(f"result.{field}: must be a boolean, not an assumption")
    if "verdict" in value:
        verdict = value["verdict"]
        if not isinstance(verdict, str) or verdict not in VERDICTS:
            errors.append("result.verdict: must be one of CONFIRMED, NEEDS WORK")
    return errors


def _check_reviewers(value: Any) -> list[str]:
    if not isinstance(value, list):
        return ["reviewer: must be an array of reviewer confirmations"]
    errors: list[str] = []
    if len(value) < 2:
        errors.append("reviewer: fewer than two confirmations; two-reviewer rule fails")
    seen: set[str] = set()
    independent = False
    for index, item in enumerate(value):
        at = f"reviewer[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{at}: must be an object")
            continue
        errors.extend(_check_keys(item, REVIEWER_KEYS, at))
        rid = item.get("reviewer_id")
        if not isinstance(rid, str) or not REVIEWER_ID_RE.fullmatch(rid):
            errors.append(
                f"{at}.reviewer_id: must be a role label R1..R99, never a name"
            )
        elif rid in seen:
            errors.append(f"{at}.reviewer_id: duplicate reviewer label {rid}")
        else:
            seen.add(rid)
        flag = item.get("independent_of_author")
        if not isinstance(flag, bool):
            errors.append(f"{at}.independent_of_author: must be a boolean")
        elif flag:
            independent = True
        verdict = item.get("verdict")
        if not isinstance(verdict, str) or verdict not in VERDICTS:
            errors.append(
                f"{at}.verdict: missing confirmation (CONFIRMED / NEEDS WORK)"
            )
    if value and not independent:
        errors.append(
            "reviewer: no reviewer is independent of the author; self-certification refused"
        )
    return errors


def validate(data: Any) -> list[str]:
    """Return all schema violations in a fixed order; empty list means valid."""
    if not isinstance(data, dict):
        return ["$: transcript must be a JSON object"]
    errors = _check_keys(data, REQUIRED_KEYS, "$")
    errors.extend(_scan_values(data))

    session_id = data.get("session_id")
    if not isinstance(session_id, str) or not SESSION_ID_RE.fullmatch(session_id):
        errors.append(
            "session_id: must be an opaque token (uppercase letters/digits, 3-64 chars)"
        )

    if "seat" in data:
        seat = data["seat"]
        if not isinstance(seat, str) or seat not in SEATS:
            errors.append("seat: must be a role code S1..S5, never a person name")
    if "tool" in data:
        tool = data["tool"]
        if not isinstance(tool, str) or tool not in TOOLS:
            errors.append("tool: must be one of NVDA, VoiceOver, Orca")
    if "version" in data and data["version"] != SCHEMA_VERSION:
        errors.append(
            f"version: must be exactly {SCHEMA_VERSION!r} (no dates or drifting labels)"
        )
    if "task_id" in data:
        task = data["task_id"]
        if not isinstance(task, str) or task not in TASKS:
            errors.append("task_id: must be one of T1, T2, T3")
    if "spoken_phrases" in data:
        errors.extend(_check_string_list(data["spoken_phrases"], "spoken_phrases"))
    if "navigation_steps" in data:
        errors.extend(_check_string_list(data["navigation_steps"], "navigation_steps"))
    if "result" in data:
        errors.extend(_check_result(data["result"]))
    if "reviewer" in data:
        errors.extend(_check_reviewers(data["reviewer"]))
    if DISPOSITION_KEY in data and data[DISPOSITION_KEY] != LABEL:
        errors.append(f"{DISPOSITION_KEY}: must be exactly {LABEL!r}")

    # De-duplicate while preserving order so a repeated shared check is legible.
    return list(dict.fromkeys(errors))


def build_report(path: Path, errors: list[str], data: Any) -> dict[str, Any]:
    """Deterministic, claim-free sidecar describing one validation run."""
    valid = not errors
    reviewers = data.get("reviewer") if isinstance(data, dict) else None
    independent = 0
    if isinstance(reviewers, list):
        independent = sum(
            1
            for item in reviewers
            if isinstance(item, dict) and item.get("independent_of_author") is True
        )
    return {
        "tool": "at_transcript",
        "command": "hux at-transcript",
        "version": SCHEMA_VERSION,
        "label": LABEL,
        "stamp": STAMP,
        "advisory": True,
        "gate": False,
        "claim": "none",
        "measurement": "none",
        "at_execution": False,
        "network": False,
        "credentials": False,
        "cache": False,
        "source_component": (
            "guidepup/guidepup (URL in module header and "
            "evidence/reverse-engineering/incorporated-RE-I2.md)"
        ),
        "file": str(path),
        "valid": valid,
        "error_count": len(errors),
        "errors": errors,
        "counts": {
            "spoken_phrases": len(data.get("spoken_phrases", []))
            if isinstance(data, dict) and isinstance(data.get("spoken_phrases"), list)
            else 0,
            "navigation_steps": len(data.get("navigation_steps", []))
            if isinstance(data, dict) and isinstance(data.get("navigation_steps"), list)
            else 0,
            "reviewers": len(reviewers) if isinstance(reviewers, list) else 0,
            "independent_reviewers": independent,
        },
        "note": (
            "Shape validation of a claimed transcript only; no assistive "
            "technology was run and no measurement or conformance is implied."
        ),
    }


def _resolve_report(raw: str, source: Path) -> Path:
    path = Path(raw).resolve()
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise InputError(f"report path is not a regular file: {path}")
    if not path.parent.is_dir():
        raise InputError(f"report parent missing: {path.parent}")
    if path == source.resolve():
        raise InputError("report path must not be the transcript itself")
    return path


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))
    print(f"[hux at-transcript] {LABEL}")
    source = Path(args.file).expanduser().resolve()
    try:
        data = load(source)
        report_path = _resolve_report(args.report, source) if args.report else None
    except (InputError, OSError) as exc:
        print(f"[hux at-transcript] FAIL-INPUT: {exc}", file=sys.stderr)
        print(LABEL, file=sys.stderr)
        return 2

    errors = validate(data)
    report = build_report(source, errors, data)
    if report_path is not None:
        try:
            report_path.write_text(
                json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError as exc:
            print(f"[hux at-transcript] FAIL-IO: {exc}", file=sys.stderr)
            print(LABEL, file=sys.stderr)
            return 2

    counts = report["counts"]
    print(
        "[hux at-transcript] file=%s phrases=%d steps=%d reviewers=%d independent=%d"
        % (
            source,
            counts["spoken_phrases"],
            counts["navigation_steps"],
            counts["reviewers"],
            counts["independent_reviewers"],
        )
    )
    if errors:
        for error in errors:
            print(f"[hux at-transcript] INVALID: {error}", file=sys.stderr)
        print(
            f"[hux at-transcript] VERDICT: INVALID ({len(errors)} error(s)); no claim; "
            + STAMP,
            file=sys.stderr,
        )
        print(LABEL)
        return 1
    print("[hux at-transcript] VERDICT: VALID (shape only); " + STAMP)
    print(LABEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
