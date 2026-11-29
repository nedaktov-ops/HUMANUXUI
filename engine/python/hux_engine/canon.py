# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Read-only loader for the HUMANUXUI canon JSONL files — Python stdlib only.

CUSTOM RECIPE: stdlib canon query fundamentalist. "A query that rewrites the
canon is a rumour with a UUID."

This module never writes a file, never imports ``scripts/canon_etl.py`` as a
side effect, never opens a network socket, never reads a credential and never
mutates a canon record. It re-implements the small JSON Schema (2020-12 subset)
validator demonstrated in ``scripts/canon_etl.py`` so that no row is accepted
without its required fields. Fail-closed on missing files, malformed JSONL,
duplicate ids, schema errors and count drift.

Every accessor returns a fresh deep copy: a caller cannot rewrite the in-memory
canon. The on-disk canon is opened in text read mode only.
"""

from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

#: Frozen row counts. A drift is an Emergency, never a warning.
EXPECTED_FINDINGS = 627
EXPECTED_REPOS = 1566

#: Fixed stamp. Never upgraded to a conformance or validation claim.
LABEL = "NOT PROVEN — advisory evidence, not a gate"

# hux_engine/ -> python/ -> engine/ -> project ROOT. Deterministic, no I/O.
_DEFAULT_ROOT = Path(__file__).resolve().parents[3]


class CanonError(RuntimeError):
    """Fail-closed canon error: missing input, corruption, drift or bad schema."""


# ---------------------------------------------------------------------------
# JSON Schema 2020-12 subset (stdlib re-implementation; canon_etl.py idioms)
# ---------------------------------------------------------------------------
def _type_matches(value: Any, kind: str) -> bool:
    if kind == "object":
        return isinstance(value, dict)
    if kind == "array":
        return isinstance(value, list)
    if kind == "string":
        return isinstance(value, str)
    if kind == "boolean":
        return isinstance(value, bool)
    if kind == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if kind == "null":
        return value is None
    return True


def _check_format(value: str, fmt: str) -> bool:
    if fmt == "date":
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))
    if fmt == "date-time":
        return bool(
            re.fullmatch(
                r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})",
                value,
            )
        )
    if fmt == "uuid":
        return bool(
            re.fullmatch(
                r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
                r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
                value,
            )
        )
    # Unknown formats (e.g. "uri") are not silently tightened beyond the
    # schema's own "pattern" keyword.
    return True


def _schema_errors(value: Any, schema: dict[str, Any], path: str) -> list[str]:
    """Return all schema violations for one value (no exception, no I/O)."""
    errors: list[str] = []
    declared = schema.get("type")
    if declared is not None:
        kinds = declared if isinstance(declared, list) else [declared]
        if not any(_type_matches(value, kind) for kind in kinds):
            return [
                "%s: expected type %s, got %s" % (path, kinds, type(value).__name__)
            ]
    if "enum" in schema and value not in schema["enum"]:
        errors.append("%s: value %r not in enum" % (path, value))
    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append("%s: string shorter than minLength" % path)
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append("%s: pattern mismatch" % path)
        if "format" in schema and not _check_format(value, schema["format"]):
            errors.append("%s: format %s mismatch" % (path, schema["format"]))
    if isinstance(value, bool):
        pass
    elif (
        isinstance(value, (int, float))
        and "minimum" in schema
        and value < schema["minimum"]
    ):
        errors.append("%s: below minimum" % path)
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append("%s: array shorter than minItems" % path)
        if schema.get("uniqueItems"):
            serialised = [
                json.dumps(item, sort_keys=True, ensure_ascii=False) for item in value
            ]
            if len(set(serialised)) != len(serialised):
                errors.append("%s: uniqueItems violated" % path)
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(value):
                errors.extend(
                    _schema_errors(item, item_schema, "%s[%d]" % (path, index))
                )
    if isinstance(value, dict):
        for required in schema.get("required", []):
            if required not in value:
                errors.append("%s: missing required property %s" % (path, required))
        properties = schema.get("properties", {})
        for key, child in value.items():
            if key in properties:
                errors.extend(_schema_errors(child, properties[key], path + "." + key))
            elif schema.get("additionalProperties") is False:
                errors.append("%s: additional property %s is forbidden" % (path, key))
    return errors


# ---------------------------------------------------------------------------
# Fail-closed loading
# ---------------------------------------------------------------------------
def _root_path(root: str | Path | None) -> Path:
    return (_DEFAULT_ROOT if root is None else Path(root)).resolve()


def _paths(root: str | Path | None) -> tuple[Path, Path, Path, Path]:
    base = _root_path(root)
    data = base / "canon" / "data"
    schemas = base / "canon" / "schemas"
    return (
        data / "findings.jsonl",
        data / "repos.jsonl",
        schemas / "finding.schema.json",
        schemas / "repo-entry.schema.json",
    )


def _read_json(path: Path, label: str) -> dict[str, Any]:
    if not path.is_file():
        raise CanonError("%s: missing file %s" % (label, path))
    try:
        with path.open("r", encoding="utf-8") as handle:
            obj = json.load(handle)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CanonError("%s: malformed JSON in %s: %s" % (label, path, exc)) from None
    except OSError as exc:
        raise CanonError("%s: cannot read %s: %s" % (label, path, exc)) from None
    if not isinstance(obj, dict):
        raise CanonError("%s: %s is not a JSON object" % (label, path))
    return obj


def _read_jsonl(path: Path, expected: int, label: str) -> list[dict[str, Any]]:
    if not path.is_file():
        raise CanonError("%s: missing file %s" % (label, path))
    rows: list[dict[str, Any]] = []
    try:
        with path.open("r", encoding="utf-8") as handle:
            for lineno, line in enumerate(handle, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise CanonError(
                        "%s: malformed JSONL at %s:%d: %s"
                        % (label, path, lineno, exc.msg)
                    ) from None
                if not isinstance(row, dict):
                    raise CanonError(
                        "%s: line %d of %s is not a JSON object" % (label, lineno, path)
                    )
                rows.append(row)
    except UnicodeDecodeError as exc:
        raise CanonError("%s: non-UTF-8 data in %s: %s" % (label, path, exc)) from None
    except OSError as exc:
        raise CanonError("%s: cannot read %s: %s" % (label, path, exc)) from None

    if len(rows) != expected:
        raise CanonError(
            "%s: count drift — expected %d rows, found %d in %s"
            % (label, expected, len(rows), path)
        )

    seen: set[str] = set()
    for row in rows:
        rid = row.get("id")
        if not isinstance(rid, str) or not rid:
            raise CanonError("%s: row without a string id in %s" % (label, path))
        if rid in seen:
            raise CanonError("%s: duplicate id %r in %s" % (label, rid, path))
        seen.add(rid)
    return rows


def _check_rows(rows: list[dict[str, Any]], schema: dict[str, Any], label: str) -> None:
    errors: list[str] = []
    for index, row in enumerate(rows):
        errors.extend(_schema_errors(row, schema, "%s[%d]" % (label, index)))
    if errors:
        shown = "; ".join(errors[:3])
        raise CanonError(
            "%s: %d schema error(s); first: %s" % (label, len(errors), shown)
        )


# Cache is keyed by the resolved project root. A sandbox root is a different
# key, so a corrupted fixture can never reuse a green result.
_CACHE: dict[Path, tuple[list[dict[str, Any]], list[dict[str, Any]]]] = {}


def _dataset(
    root: str | Path | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    key = _root_path(root)
    cached = _CACHE.get(key)
    if cached is None:
        findings_path, repos_path, finding_schema, repo_schema = _paths(key)
        findings = _read_jsonl(findings_path, EXPECTED_FINDINGS, "findings")
        repos = _read_jsonl(repos_path, EXPECTED_REPOS, "repos")
        _check_rows(findings, _read_json(finding_schema, "finding schema"), "findings")
        _check_rows(repos, _read_json(repo_schema, "repo schema"), "repos")
        # Deterministic order, independent of physical line order.
        findings.sort(key=lambda row: row["id"])
        repos.sort(key=lambda row: row["id"])
        cached = (findings, repos)
        _CACHE[key] = cached
    return cached


def load_findings(root: str | Path | None = None) -> list[dict[str, Any]]:
    """Return all 627 findings, sorted by id, as fresh independent copies."""
    return copy.deepcopy(_dataset(root)[0])


def load_repos(root: str | Path | None = None) -> list[dict[str, Any]]:
    """Return all 1,566 repo rows, sorted by id, as fresh independent copies.

    ``audit_verdict=WEAK`` and ``link_status=UNVERIFIED`` are returned verbatim.
    They are never upgraded to PASS.
    """
    return copy.deepcopy(_dataset(root)[1])
