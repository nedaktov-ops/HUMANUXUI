#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Superior mechanism studied (NOT invoked; this tool never uses the network,
# copies no code and downloads no licence text):
#   https://github.com/aboutcode-org/scancode-toolkit
#   https://github.com/licensee/licensee
"""hux_sbom.py -- CycloneDX-lite licence inventory for HUMANUXUI.

Implements the ``hux sbom`` subcommand contract::

    python3 scripts/hux_sbom.py sbom [--root ROOT] [--format json|text] [--report FILE]

Reads only three inputs under ROOT:

* ``evidence/licence-inventory.csv`` -- the classification skeleton (the
  inventory is machine-checkable; the census itself is still a TODO and its
  result is NOT PROVEN);
* ``LICENSES/*.txt`` -- the canonical outbound licence texts on disk;
* ``.reuse/dep5`` -- the REUSE copyright/licence annotations.

Emits a CycloneDX-lite component list carrying ``name``, ``licence_id`` and
``source_lane`` for every inventory row, plus a fixed advisory stamp. Nothing
here certifies anything: a generated inventory is evidence of what the input
files say, not a legal opinion and not a completed census.

Exit codes:

* 0 -- all three inputs parsed and no BLOCKED/source-available row is marked
  ``ship=yes``;
* 1 -- at least one BLOCKED or source-available row is marked ``ship=yes``
  (the report is still emitted, with the offending rows listed);
* 2 -- input error (missing/unreadable/malformed input, or unwritable report).

Hard rules: standard library only, no network, no credentials, no git, no
cache and no fix/promotion mode. The tool never writes to ROOT.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Sequence

STAMP = "NOT PROVEN — advisory, not a certification"
DEFAULT_ROOT = Path(__file__).resolve().parent.parent

SCANCODE_URL = "https://github.com/aboutcode-org/scancode-toolkit"
LICENSEE_URL = "https://github.com/licensee/licensee"

REQUIRED_COLUMNS = (
    "owner_repo",
    "asset_class",
    "licence",
    "spdx_status",
    "blocked",
    "ship",
    "source_url",
    "evidence_note",
    "verification_date",
)
DOMAINS = {
    "asset_class": frozenset({"code", "prose", "data", "instrument", "dataset"}),
    "spdx_status": frozenset({"VERIFIED", "DECLARED_UNVERIFIED", "NOASSERTION"}),
    "blocked": frozenset({"BLOCKED", "REVIEW", "NO"}),
    "ship": frozenset({"yes", "no"}),
}
# Identifiers that may legitimately appear in the inventory but have no
# LICENSES/<id>.txt text in this repo (R6 review-lane licences, CC-BY-4.0,
# CDLA-Permissive-2.0). This is an allowlist of *tokens*, not a ship approval.
EXTRA_SPDX_IDS = frozenset(
    {
        "AGPL-3.0-or-later",
        "BSD-3-Clause",
        "CC-BY-4.0",
        "CDLA-Permissive-2.0",
        "GPL-3.0-or-later",
        "MPL-2.0",
    }
)
# R5: source-available / fauxpen markers. Their presence forces NOASSERTION
# for the licence id and makes a ship=yes row a hard violation.
SOURCE_AVAILABLE_MARKERS = (
    "source-available",
    "source available",
    "sspl",
    "elastic license",
    "busl",
    "fauxpen",
    "branding-preservation",
    "licenseref-openwebui",
)
OUTBOUND_LANE = {
    "code": "code",
    "prose": "prose",
    "data": "data",
    "instrument": "data",
    "dataset": "data",
}
CDX_TYPE = {
    "code": "library",
    "prose": "file",
    "data": "file",
    "instrument": "file",
    "dataset": "file",
}


class InputError(Exception):
    """Any unreadable or malformed input; mapped to exit 2."""


def source_available(text: str) -> bool:
    """True when a licence declaration/evidence note carries an R5 marker."""
    lowered = text.lower()
    return any(marker in lowered for marker in SOURCE_AVAILABLE_MARKERS)


def parse_inventory(path: Path) -> list[dict[str, str]]:
    """Parse the comment-prefixed CSV into validated string rows."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise InputError(f"cannot read inventory {path}: {exc}") from exc

    lines = [
        line
        for line in text.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if not lines:
        raise InputError(f"inventory has no data: {path}")

    reader = csv.reader(lines)
    try:
        header = [cell.strip() for cell in next(reader)]
    except StopIteration as exc:  # pragma: no cover - guarded by `if not lines`
        raise InputError(f"inventory has no header: {path}") from exc
    missing = [column for column in REQUIRED_COLUMNS if column not in header]
    if missing:
        raise InputError(f"inventory header missing columns: {','.join(missing)}")

    rows: list[dict[str, str]] = []
    for line_number, cells in enumerate(reader, start=2):
        if len(cells) != len(header):
            raise InputError(
                f"inventory line {line_number}: {len(cells)} fields, expected {len(header)}"
            )
        row = {column: cell.strip() for column, cell in zip(header, cells)}
        if not row["owner_repo"]:
            raise InputError(f"inventory line {line_number}: empty owner_repo")
        for column, allowed in DOMAINS.items():
            if row.get(column) not in allowed:
                raise InputError(
                    f"inventory line {line_number}: {column}={row.get(column)!r} "
                    f"not in {{{','.join(sorted(allowed))}}}"
                )
        rows.append(row)
    if not rows:
        raise InputError(f"inventory has no data rows: {path}")
    return rows


def read_license_texts(licenses_dir: Path) -> list[str]:
    """Return sorted SPDX ids for the on-disk LICENSES/*.txt texts."""
    if not licenses_dir.is_dir():
        raise InputError(f"missing licence directory: {licenses_dir}")
    paths = sorted(licenses_dir.glob("*.txt"))
    if not paths:
        raise InputError(f"no LICENSES/*.txt texts found in {licenses_dir}")
    ids: list[str] = []
    for path in paths:
        try:
            body = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise InputError(f"cannot read licence text {path}: {exc}") from exc
        if not body.strip():
            raise InputError(f"empty licence text: {path}")
        ids.append(path.stem)
    return ids


def _close_stanza(
    stanza: dict[str, str], out: list[dict[str, str]], path: Path
) -> None:
    for field in ("Files", "Copyright", "License"):
        if not stanza.get(field):
            raise InputError(f"dep5 stanza in {path} is missing field: {field}")
    out.append(dict(stanza))


def read_dep5(path: Path) -> list[dict[str, str]]:
    """Parse the Debian copyright 1.0 / REUSE dep5 stanzas (no dependency)."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise InputError(f"cannot read dep5 file {path}: {exc}") from exc

    stanzas: list[dict[str, str]] = []
    current: dict[str, str] = {}
    last_field: str | None = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            if current:
                _close_stanza(current, stanzas, path)
                current = {}
            last_field = None
            continue
        if line[:1].isspace():
            if last_field is None or last_field not in current:
                raise InputError(f"dep5 orphan continuation line in {path}: {raw!r}")
            current[last_field] += " " + line.strip()
            continue
        if ":" not in line:
            raise InputError(f"dep5 malformed line in {path}: {raw!r}")
        key, value = (part.strip() for part in line.split(":", 1))
        if key == "Files":
            if current:
                _close_stanza(current, stanzas, path)
            current = {"Files": value}
        elif key in ("Copyright", "License"):
            if not current:
                raise InputError(f"dep5 {key} outside a Files stanza in {path}")
            current[key] = value
        else:
            # Global header fields (Format, Upstream-Name, Source) are metadata,
            # not stanzas; preserve them rather than reject a valid dep5.
            continue
        last_field = key
    if current:
        _close_stanza(current, stanzas, path)
    if not stanzas:
        raise InputError(f"dep5 has no Files stanzas: {path}")
    return stanzas


def licence_id(row: dict[str, str], known_ids: frozenset[str]) -> str:
    """Derive a conservative SPDX id token from a declared licence cell."""
    if row["spdx_status"] == "NOASSERTION" or source_available(row["licence"]):
        return "NOASSERTION"
    head = row["licence"].split("(", 1)[0].strip()
    parts = [part.strip() for part in head.split(" OR ") if part.strip()]
    if parts and all(part in known_ids for part in parts):
        return " OR ".join(parts)
    return "NOASSERTION"


def blocked_ship_violations(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """R4/R5: a BLOCKED or source-available row must never carry ship=yes."""
    return [
        row
        for row in rows
        if row["ship"] == "yes"
        and (
            row["blocked"] == "BLOCKED"
            or source_available(row["licence"] + " " + row["evidence_note"])
        )
    ]


def to_component(row: dict[str, str], known_ids: frozenset[str]) -> dict[str, object]:
    """Build one CycloneDX-lite component from one inventory row."""
    identifier = licence_id(row, known_ids)
    return {
        "type": CDX_TYPE[row["asset_class"]],
        "name": row["owner_repo"],
        "licence_id": identifier,
        "source_lane": row["asset_class"],
        "outbound_lane": OUTBOUND_LANE[row["asset_class"]],
        "licenses": [{"license": {"id": identifier}}],
        "properties": [
            {"name": "hux:declared_licence", "value": row["licence"]},
            {"name": "hux:spdx_status", "value": row["spdx_status"]},
            {"name": "hux:blocked", "value": row["blocked"]},
            {"name": "hux:ship", "value": row["ship"]},
            {"name": "hux:verification_date", "value": row["verification_date"]},
        ],
        "externalReferences": [
            {"type": "vcs", "url": row["source_url"]},
        ],
    }


def build_report(root: Path) -> tuple[dict[str, object], int]:
    """Assemble the report and its exit code from the three input files."""
    rows = parse_inventory(root / "evidence" / "licence-inventory.csv")
    license_texts = read_license_texts(root / "LICENSES")
    dep5 = read_dep5(root / ".reuse" / "dep5")
    known_ids = frozenset(license_texts) | EXTRA_SPDX_IDS
    violations = blocked_ship_violations(rows)
    components = [to_component(row, known_ids) for row in rows]
    payload: dict[str, object] = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5-lite",
        "schema": "CycloneDX-lite advisory subset; not a certified SBOM",
        "label": STAMP,
        "stamp": STAMP,
        "status": "BLOCKED/source-available row marked ship=yes"
        if violations
        else "inventory parsed",
        "metadata": {
            "component": {"name": "HUMANUXUI", "type": "application"},
            "tools": [
                {
                    "name": "aboutcode-org/scancode-toolkit",
                    "url": SCANCODE_URL,
                    "role": "mechanism reference only — not invoked, no network",
                },
                {
                    "name": "licensee/licensee",
                    "url": LICENSEE_URL,
                    "role": "mechanism reference only — not invoked, no network",
                },
            ],
            "properties": [
                {"name": "hux:inventory", "value": "evidence/licence-inventory.csv"},
                {
                    "name": "hux:census_status",
                    "value": "NOT PROVEN (TODO in inventory)",
                },
            ],
        },
        "counts": {
            "components": len(components),
            "license_texts": len(license_texts),
            "dep5_stanzas": len(dep5),
            "violations": len(violations),
        },
        "components": components,
        "license_texts": license_texts,
        "dep5": dep5,
        "violations": [
            {
                "name": row["owner_repo"],
                "licence": row["licence"],
                "blocked": row["blocked"],
                "ship": row["ship"],
                "reason": "BLOCKED or source-available row marked ship=yes",
            }
            for row in violations
        ],
    }
    return payload, 1 if violations else 0


def render_text(payload: dict[str, object]) -> str:
    """Human-readable rendering; carries the same stamp as the JSON form."""
    lines = [
        "[hux sbom] CycloneDX-lite component inventory (advisory)",
        f"[hux sbom] stamp: {STAMP}",
        f"[hux sbom] status: {payload['status']}",
    ]
    counts = payload["counts"]
    if isinstance(counts, dict):
        lines.append(
            "[hux sbom] counts: components={components} license_texts={license_texts} "
            "dep5_stanzas={dep5_stanzas} violations={violations}".format(**counts)
        )
    components = payload["components"]
    if isinstance(components, list):
        for component in components:
            lines.append(
                "COMPONENT | name={name} | licence_id={licence_id} | "
                "source_lane={source_lane} | spdx_status={spdx_status} | "
                "blocked={blocked} | ship={ship}".format(
                    name=component["name"],
                    licence_id=component["licence_id"],
                    source_lane=component["source_lane"],
                    spdx_status=component["properties"][1]["value"],
                    blocked=component["properties"][2]["value"],
                    ship=component["properties"][3]["value"],
                )
            )
    violations = payload["violations"]
    if isinstance(violations, list):
        for item in violations:
            lines.append(
                "VIOLATION | name={name} | blocked={blocked} | ship={ship} | {reason}".format(
                    **item
                )
            )
    lines.append(f"[hux sbom] stamp: {STAMP}")
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux sbom",
        description="Emit a CycloneDX-lite licence inventory; offline and read-only.",
    )
    # The standalone module implements the `sbom` subcommand of `hux`; accept
    # the explicit subcommand token so both `hux sbom ...` and
    # `python3 scripts/hux_sbom.py ...` invoke the same handler.
    parser.add_argument(
        "command",
        nargs="?",
        default="sbom",
        choices=["sbom"],
        help="subcommand token (default: sbom)",
    )
    parser.add_argument(
        "--root",
        default=str(DEFAULT_ROOT),
        help="repository root holding LICENSES/, evidence/ and .reuse/ (default: repo root)",
    )
    parser.add_argument("--format", choices=["json", "text"], default="text")
    parser.add_argument(
        "--report", default=None, help="also write the report to this file"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        payload, code = build_report(Path(args.root).expanduser())
        rendered = (
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
            if args.format == "json"
            else render_text(payload)
        )
    except InputError as exc:
        print(f"[hux sbom] ERROR: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"[hux sbom] ERROR: {exc}", file=sys.stderr)
        return 2

    sys.stdout.write(rendered)
    if args.report is not None:
        report_path = Path(args.report).expanduser()
        try:
            report_path.write_text(rendered, encoding="utf-8")
        except OSError as exc:
            print(
                f"[hux sbom] ERROR: cannot write report {report_path}: {exc}",
                file=sys.stderr,
            )
            return 2
        print(f"[hux sbom] report written: {report_path}", file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
