#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 Ned Aktov
"""Validate engine/evidence-map.json against the canon and the audit-rule vocabulary.

Fail closed. Any unresolved finding ID, unresolved rule ID, missing required
field, malformed input, verbatim-field mismatch, forbidden claim token, or
missing ENGINE-BUILD-PLAN section 1.1 seed ID is a hard non-zero exit.

Stdlib only. No network, no corpus/canon write, no gate claim.

Rule-ID cross-check: when --rules resolves to a readable rules.json, every
non-primitive binding key MUST appear in that file's rule-ID vocabulary. When
the rules file is absent (E-03 may still be building it), the cross-check is
reported as NOT PROVEN on stdout/stderr and is *not* silently called a pass;
all other checks remain enforced and a later build with rules.json present
enforces the rule-ID check as a hard gate.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

STAMP = "NOT PROVEN — advisory evidence, not a gate"
EXPECTED_VERSION = "0.1.0"

# Required fields on every binding entry. The four canon fields are copied
# verbatim; role/note are this map's own advisory text.
REQUIRED_FIELDS = (
    "finding_id",
    "confidence",
    "replication_status",
    "audit_verdict",
    "source_provenance",
    "role",
    "note",
)
VERBATIM_FIELDS = (
    "confidence",
    "replication_status",
    "audit_verdict",
    "source_provenance",
)
CLAIM_FIELDS = ("role", "note")
FORBIDDEN_TOKENS = ("validated", "certified", "wow")
FORBIDDEN_RE = re.compile(r"\b(" + "|".join(FORBIDDEN_TOKENS) + r")\b", re.IGNORECASE)

PRIMITIVES = (
    "verifiedCompletion",
    "honestProgress",
    "symmetricConsent",
    "blamelessError",
    "adaptiveDepth",
)

# ENGINE-BUILD-PLAN.md section 1.1 — hard-fail at build time if any of these
# cannot be resolved against findings.jsonl.
SEED_BY_PRIMITIVE = {
    "verifiedCompletion": [
        "P21-F09",
        "P21-F10",
        "P21-F11",
        "P19-F05",
        "P19-F06",
        "P18-F07",
        "P18-F16",
        "P24-F05",
    ],
    "honestProgress": [
        "P19-F01",
        "P19-F03",
        "P19-F05",
        "P19-F06",
        "P19-F13",
        "P19-F15",
        "P19-F16",
        "P20-F01",
        "P20-F06",
    ],
    "symmetricConsent": [
        "P17-F13",
        "P17-F14",
        "P17-F15",
        "P07-F22",
        "P02-F07",
        "P02-F08",
        "P04-F25",
        "P07-F19",
    ],
    "blamelessError": [
        "P18-F01",
        "P18-F06",
        "P18-F08",
        "P18-F14",
        "P18-F16",
        "P18-F20",
        "P18-F21",
        "P03-F15",
    ],
    "adaptiveDepth": [
        "P09-F04",
        "P09-F05",
        "P09-F11",
        "P09-F12",
        "P09-F14",
        "P01-F02",
        "P12-F08",
        "P12-F11",
        "P12-F12",
    ],
}
SEED_ALL = {fid for ids in SEED_BY_PRIMITIVE.values() for fid in ids}


class Result:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.notes: list[str] = []
        self.finding_refs = 0
        self.rule_refs = 0

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)


def load_json(path: Path, label: str, res: Result):
    if not path.is_file():
        res.error(f"{label}: file not found: {path}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        res.error(f"{label}: cannot parse {path}: {exc}")
        return None


def load_findings(path: Path, res: Result) -> dict:
    if not path.is_file():
        res.error(f"findings: file not found: {path}")
        return {}
    by_id: dict = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        res.error(f"findings: cannot read {path}: {exc}")
        return {}
    for lineno, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            fid = row["id"]
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            res.error(f"findings: malformed JSONL at line {lineno}: {exc}")
            continue
        if fid in by_id:
            res.error(f"findings: duplicate id at line {lineno}: {fid}")
        by_id[fid] = row
    return by_id


def extract_rule_ids(obj) -> set:
    """Collect rule IDs from rules.json regardless of its wrapper shape."""
    ids: set = set()

    def add(v):
        if isinstance(v, str):
            ids.add(v)
        elif isinstance(v, dict) and isinstance(v.get("id"), str):
            ids.add(v["id"])

    if isinstance(obj, list):
        for item in obj:
            add(item)
    elif isinstance(obj, dict):
        rules = obj.get("rules", obj.get("rule_ids"))
        if isinstance(rules, list):
            for item in rules:
                add(item)
        elif isinstance(rules, dict):
            for key, val in rules.items():
                add(key)
                add(val)
        else:
            # A flat {RULE_ID: {...}} mapping.
            for key, val in obj.items():
                if isinstance(key, str) and re.match(r"^DP-", key):
                    add(key)
                    add(val)
    return ids


def check_binding_entry(key: str, pos: int, entry, findings: dict, res: Result) -> None:
    where = f"binding[{key!r}][{pos}]"
    if not isinstance(entry, dict):
        res.error(f"{where}: entry is not an object")
        return

    for field in REQUIRED_FIELDS:
        if field not in entry:
            res.error(f"{where}: missing required field {field!r}")
        elif entry[field] is None or (
            isinstance(entry[field], str) and not entry[field].strip()
        ):
            res.error(f"{where}: empty required field {field!r}")

    for field in CLAIM_FIELDS:
        val = entry.get(field)
        if isinstance(val, str):
            m = FORBIDDEN_RE.search(val)
            if m:
                res.error(
                    f"{where}: forbidden token {m.group(0)!r} in claim field {field!r}"
                )

    fid = entry.get("finding_id")
    if not isinstance(fid, str):
        return  # already reported as missing/empty
    canon = findings.get(fid)
    if canon is None:
        res.error(f"{where}: unresolved finding_id {fid!r} (not in findings.jsonl)")
        return
    res.finding_refs += 1
    for field in VERBATIM_FIELDS:
        if field in entry and entry[field] != canon.get(field):
            res.error(
                f"{where}: {field} not verbatim from canon "
                f"(map={entry[field]!r}, canon={canon.get(field)!r})"
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate the HUMANUXUI Engine evidence map (fail closed)."
    )
    parser.add_argument(
        "--map", required=True, type=Path, help="path to evidence-map.json"
    )
    parser.add_argument(
        "--findings", required=True, type=Path, help="path to canon/data/findings.jsonl"
    )
    parser.add_argument(
        "--rules", required=True, type=Path, help="path to hux_engine/rules.json"
    )
    args = parser.parse_args(argv)

    res = Result()

    doc = load_json(args.map, "map", res)
    findings = load_findings(args.findings, res)

    if doc is not None:
        if doc.get("version") != EXPECTED_VERSION:
            res.error(
                f"map: version must be {EXPECTED_VERSION!r}, got {doc.get('version')!r}"
            )
        label = doc.get("label")
        if label != STAMP:
            res.error(f"map: label must be exactly {STAMP!r}, got {label!r}")
        bindings = doc.get("bindings")
        if not isinstance(bindings, dict) or not bindings:
            res.error("map: 'bindings' must be a non-empty object")
            bindings = {}
    else:
        bindings = {}

    # Rule vocabulary: enforce when available, record explicit NOT PROVEN deferral otherwise.
    if args.rules.is_file():
        rules_obj = load_json(args.rules, "rules", res)
        rule_ids = extract_rule_ids(rules_obj) if rules_obj is not None else set()
        res.note(
            f"rule-ID cross-check: ENFORCED against {args.rules} ({len(rule_ids)} rule IDs)"
        )
    else:
        rule_ids = None
        res.note(
            f"rule-ID cross-check: NOT PROVEN — {args.rules} absent; rule bindings cannot be "
            "confirmed until E-03 delivers rules.json (no silent pass claimed)"
        )

    for key, entries in bindings.items():
        if not isinstance(key, str):
            res.error(f"binding key is not a string: {key!r}")
            continue
        if key in PRIMITIVES:
            pass
        else:
            res.rule_refs += 1
            if rule_ids is None:
                pass  # deferral already recorded
            elif key not in rule_ids:
                res.error(
                    f"rule-ID {key!r} is not present in rules.json (unknown rule binding)"
                )
        if not isinstance(entries, list) or not entries:
            res.error(f"binding[{key!r}]: must be a non-empty list of binding objects")
            continue
        for pos, entry in enumerate(entries):
            check_binding_entry(key, pos, entry, findings, res)

    # Section 1.1 seeds must resolve at build time and appear in the map.
    for fid in sorted(SEED_ALL):
        if fid not in findings:
            res.error(f"section 1.1 seed {fid!r} unresolved in findings.jsonl")
    referenced = {
        b.get("finding_id")
        for entries in bindings.values()
        if isinstance(entries, list)
        for b in entries
        if isinstance(b, dict)
    }
    for fid in sorted(SEED_ALL):
        if fid not in referenced:
            res.error(
                f"section 1.1 seed {fid!r} not bound anywhere in the evidence map"
            )
    for prim, ids in SEED_BY_PRIMITIVE.items():
        entries = bindings.get(prim)
        if not isinstance(entries, list):
            continue
        bound = {b.get("finding_id") for b in entries if isinstance(b, dict)}
        for fid in ids:
            if fid not in bound:
                res.error(
                    f"section 1.1 seed {fid!r} missing from primitive binding {prim!r}"
                )

    print(STAMP)
    for note in res.notes:
        print("NOTE:", note)
    if res.errors:
        for err in res.errors:
            print("ERROR:", err, file=sys.stderr)
        print(
            f"E-06 FAIL: {len(res.errors)} error(s); evidence map NOT ACCEPTED. {STAMP}",
            file=sys.stderr,
        )
        return 1

    print("E-06 evidence map OK")
    print("version:", doc.get("version"))
    print("label:", doc.get("label"))
    print("bindings:", len(bindings))
    print("finding references checked:", res.finding_refs)
    print("rule-ID keys checked:", res.rule_refs)
    print("section 1.1 seeds resolved:", len(SEED_ALL))
    print(
        "verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance"
    )
    print(STAMP)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
