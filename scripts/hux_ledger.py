#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_ledger.py -- count human decisions without collecting humans.

Source component (superior mechanism): https://github.com/electerious/Ackee
The adopted idea is Ackee's data minimisation *by construction*: no cookies,
no unique visitor tracking, no fingerprint. This tool keeps only the smallest
possible trace of a human decision -- an event name from a fixed allowlist, a
count integer and a schema version -- and nothing else. Ackee's hashed-UA
with a daily salt is deliberately NOT copied: a salt is an identifier-shaped
secret, and this project collects no device or network data at all.

Interface:
    hux ledger <event> [--root ROOT] [--report FILE]
    hux ledger [--root ROOT] [--report]

One allowed event appends exactly one line to ``evidence/ledger.jsonl`` with
``count=1``. With no event (or a bare ``--report``) the tool prints aggregated
counts. The optional ``--report FILE`` also writes the aggregate as JSON.

Hard rules, enforced by construction:
  * fixed allowlist -- any other event, case or spelling is refused before I/O;
  * no identifier, no free text, no timestamp -- the only permitted line keys
    are ``event``, ``count`` and ``schema``; a ledger carrying any other key,
    an unknown event, a count other than 1 or a different schema fails closed;
  * no network, no credentials, no subprocess, no environment read (only
    argparse, json, pathlib, sys are imported);
  * no cache -- every run re-reads and revalidates the whole ledger;
  * no measurement claim -- every output carries LABEL and claim=none.
  * this is advisory bookkeeping, not a gate, a test result or a human study.

Exit codes: 0 success, 2 bad event or bad input (including a poisoned ledger).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Iterable, Sequence

LABEL = "NOT PROVEN — advisory, not a measurement"
VERSION = "0.1.0"
SCHEMA = "1.0"

# The fixed, closed set of countable human decisions. Nothing outside it is
# ever written, and nothing in it describes a person.
EVENTS: tuple[str, ...] = (
    "opt_out",
    "consent_withdrawn",
    "disclosure_shown",
    "setting_changed",
    "cancellation",
)
ALLOWED_EVENTS = frozenset(EVENTS)
LINE_KEYS = frozenset(("event", "count", "schema"))
LEDGER_REL = Path("evidence") / "ledger.jsonl"
STDOUT_REPORT = "-"


class LedgerError(Exception):
    """Bad event or bad input; the caller maps this to exit code 2."""


def default_root() -> Path:
    """The project root is the parent of scripts/ -- never the network."""
    return Path(__file__).resolve().parent.parent


def resolve_root(raw: str | None) -> Path:
    root = Path(raw) if raw is not None else default_root()
    root = root.resolve()
    if not root.is_dir():
        raise LedgerError(f"not a directory: {root}")
    return root


def ledger_path(root: Path) -> Path:
    return root / LEDGER_REL


def validate_event(event: str) -> str:
    """Accept only an exact allowlisted event; echo no arbitrary input."""
    if not isinstance(event, str) or event not in ALLOWED_EVENTS:
        raise LedgerError(
            f"event is not in the fixed allowlist ({', '.join(sorted(ALLOWED_EVENTS))})"
        )
    return event


def read_records(path: Path) -> list[dict[str, object]]:
    """Re-read and revalidate every line; a poisoned ledger fails closed."""
    if path.is_symlink():
        raise LedgerError(f"ledger path is a symlink: {path}")
    if not path.exists():
        return []
    if not path.is_file():
        raise LedgerError(f"ledger path is not a regular file: {path}")
    records: list[dict[str, object]] = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise LedgerError(f"cannot read ledger: {exc}") from exc
    for lineno, raw in enumerate(text.splitlines(), start=1):
        try:
            record = json.loads(raw)
        except (TypeError, ValueError) as exc:
            raise LedgerError(f"ledger line {lineno} is not JSON") from exc
        if not isinstance(record, dict):
            raise LedgerError(f"ledger line {lineno} is not an object")
        if frozenset(record) != LINE_KEYS:
            raise LedgerError(
                f"ledger line {lineno} has disallowed keys "
                "(only event, count, schema are permitted)"
            )
        event = record["event"]
        if not isinstance(event, str) or event not in ALLOWED_EVENTS:
            raise LedgerError(f"ledger line {lineno} has a disallowed event")
        count = record["count"]
        if isinstance(count, bool) or not isinstance(count, int) or count != 1:
            raise LedgerError(f"ledger line {lineno} has count != 1")
        if record["schema"] != SCHEMA:
            raise LedgerError(f"ledger line {lineno} has an unsupported schema")
        records.append(record)
    return records


def append_event(root: Path, event: str) -> dict[str, object]:
    """Append one identifier-free line; validate the existing ledger first."""
    validate_event(event)
    path = ledger_path(root)
    read_records(path)  # never append to a ledger that fails the invariant
    path.parent.mkdir(parents=True, exist_ok=True)
    record: dict[str, object] = {"event": event, "count": 1, "schema": SCHEMA}
    line = json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return record


def aggregate(records: Iterable[dict[str, object]]) -> dict[str, int]:
    """Sum counts into a deterministic, fixed-key mapping."""
    totals = {name: 0 for name in EVENTS}
    for record in records:
        totals[str(record["event"])] += int(record["count"])
    return {name: totals[name] for name in sorted(totals)}


def build_report(root: Path, records: Iterable[dict[str, object]]) -> dict[str, object]:
    totals = aggregate(records)
    return {
        "tool": "hux_ledger",
        "version": VERSION,
        "label": LABEL,
        "advisory": True,
        "gate": False,
        "claim": "none",
        "network": False,
        "credentials": False,
        "cache": False,
        "schema": SCHEMA,
        "mode": "append-only-identifier-free-counts",
        "source_component": "electerious/Ackee (URL in module header and "
        "evidence/component-analysis/incorporated-X5.md)",
        "root": str(root),
        "ledger": LEDGER_REL.as_posix(),
        "allowed_events": sorted(ALLOWED_EVENTS),
        "line_keys": sorted(LINE_KEYS),
        "totals": totals,
        "total_decisions": sum(totals.values()),
        "note": "counts of decisions, not of people; no identifier, no timestamp, "
        "no free text, no measurement claim",
    }


def render_text(report: dict[str, object]) -> str:
    totals = report["totals"]
    rendered = [
        f"[hux_ledger] {LABEL}",
        "[hux_ledger] mode=append-only-identifier-free-counts network=no "
        "credentials=no cache=no claim=none",
        f"[hux_ledger] ledger={report['ledger']} schema={report['schema']}",
        f"[hux_ledger] root={report['root']}",
    ]
    for name in sorted(totals):
        rendered.append(f"[hux_ledger] {name}={totals[name]}")
    rendered.append(
        f"[hux_ledger] total_decisions={report['total_decisions']} | {LABEL}"
    )
    return "\n".join(rendered)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux",
        description="Count human decisions without collecting humans. " + LABEL,
    )
    sub = parser.add_subparsers(dest="command", required=True)
    led = sub.add_parser(
        "ledger", help="append an allowlisted decision or print aggregated counts"
    )
    led.add_argument(
        "event",
        nargs="?",
        default=None,
        help=f"one of: {', '.join(EVENTS)} (omit to print counts)",
    )
    led.add_argument(
        "--root",
        default=None,
        help="project root (default: parent of this script's directory)",
    )
    led.add_argument(
        "--report",
        nargs="?",
        const=STDOUT_REPORT,
        default=None,
        metavar="FILE",
        help="write the JSON aggregate to FILE; bare --report prints counts",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        event = args.event
        if event is not None:
            validate_event(event)  # reject before any filesystem write
        root = resolve_root(args.root)
        report_path: Path | None = None
        if args.report is not None and args.report != STDOUT_REPORT:
            report_path = Path(args.report).resolve()
            if report_path.is_symlink() or (
                report_path.exists() and not report_path.is_file()
            ):
                raise LedgerError(f"report path is not a regular file: {report_path}")
            if not report_path.parent.is_dir():
                raise LedgerError(f"report parent missing: {report_path.parent}")
            if report_path == ledger_path(root):
                raise LedgerError("report path must not be the ledger itself")

        if event is not None:
            append_event(root, event)
        report = build_report(root, read_records(ledger_path(root)))
        if report_path is not None:
            report_path.write_text(
                json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        if event is not None:
            print(f"[hux_ledger] recorded event={event} count=1 | {LABEL}")
        print(render_text(report))
        return 0
    except LedgerError as exc:
        print(f"[hux_ledger] FAIL-INPUT: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"[hux_ledger] FAIL-IO: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
