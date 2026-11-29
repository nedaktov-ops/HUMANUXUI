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

Binding-file drift cross-check: the seven files in engine/evidence-bindings/
(three Fleet 2 files plus consent-effect.json and mergeable-state.json, added by
X-7 on 2026-11-29, plus consent-gate-dnt.json and delta-pairing.json, added by
RE-I7 on 2026-11-29) are validated on their own terms, then every one of their entries (nested
subgroup lists are flattened) MUST appear verbatim under the same key in the
merged map. Missing, altered or relabelled entries, a missing `sources` field,
or a changed source label is a hard non-zero exit. No label is upgraded.

Moonshot-patterns cross-check: `moonshot-patterns.json` is merged into a
dedicated top-level `moonshot` section (label/stamp/sources/advisory/patterns/
bindings). The core `bindings` object keeps its 29 keys and 161 entries and
`sources` stays the seven-file list; no primitive key is widened to smuggle a
claim. The merged section MUST equal the source file field for field, every
entry MUST resolve verbatim against canon, no pattern-role entry may leak into
the core bindings, and the pattern index must agree. A drifted entry or fixture
is a hard non-zero exit. No label is upgraded.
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

# A forbidden token inside an explicit negation ("not a validated outcome",
# "do not present them as validated laws") is a disclaimer, not a gate claim.
# Such text is preserved verbatim; positive claims still fail closed.
DISCLAIMER_RE = re.compile(
    r"\b(?:not|never|no|without|cannot|ban|banned|avoid|reject)\b", re.IGNORECASE
)
DISCLAIMER_WINDOW = 60


def forbidden_claim_token(text: str) -> str | None:
    """Return the first un-negated forbidden token in ``text``, else None."""
    for match in FORBIDDEN_RE.finditer(text):
        before = text[max(0, match.start() - DISCLAIMER_WINDOW) : match.start()]
        if DISCLAIMER_RE.search(before):
            continue
        return match.group(0)
    return None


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

# The twelve primitive bindings consolidated from engine/evidence-bindings/. They
# are primitives, not DP- rule IDs, so the rules.json vocabulary check does not
# apply to them (canon resolution and every other check still do).
BINDING_PRIMITIVES = (
    "protectedAttention",
    "soundBudget",
    "waitQuality",
    "recoveryGuarantee",
    "informationScent",
    "localeReadiness",
    # X-7 (2026-11-29): the two component primitives are primitives, not DP-
    # rule IDs, so the rules.json vocabulary check does not apply to them.
    "mergeableState",
    "consentEffect",
    # RE-I7 (2026-11-29): four incorporated reverse-engineering primitives.
    "consentGate",
    "dntSignal",
    "encodeDelta",
    "trustedPairing",
)
BINDING_FILES = (
    "attention-sound.json",
    "wait-recovery.json",
    "wayfinding-locale.json",
    "consent-effect.json",
    "mergeable-state.json",
    # RE-I7 (2026-11-29): the two new binding files merged into the map.
    "consent-gate-dnt.json",
    "delta-pairing.json",
)
DEFAULT_BINDINGS_DIR = Path(__file__).resolve().parent / "evidence-bindings"
EXPECTED_SOURCES = [f"engine/evidence-bindings/{name}" for name in BINDING_FILES]

# M-10 (2026-11-29): the moonshot file is merged into the five fixed section 1.1
# primitive keys. It is cross-checked separately so the seven-file `sources`
# list and the 29-key map stay unchanged. No new primitive key is smuggled in.
MOONSHOT_FILE = "moonshot-patterns.json"
MOONSHOT_PRIMITIVES = tuple(PRIMITIVES)
MOONSHOT_PATTERNS = ("p1", "p2", "p3", "p4", "p5")
MOONSHOT_ENTRY_COUNT = 23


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


def check_entry(where: str, entry, findings: dict, res: Result) -> None:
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
            token = forbidden_claim_token(val)
            if token:
                res.error(
                    f"{where}: forbidden token {token!r} in claim field {field!r}"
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
                f"(entry={entry[field]!r}, canon={canon.get(field)!r})"
            )


def check_binding_entry(key: str, pos: int, entry, findings: dict, res: Result) -> None:
    check_entry(f"binding[{key!r}][{pos}]", entry, findings, res)


def iter_source_entries(doc, label: str, res: Result):
    """Flatten a binding file into (key, where, entry) triples.

    A binding may be a flat list (attention-sound, wayfinding-locale) or an
    object of subgroup lists (wait-recovery). Subgroup names are provenance,
    not fields of an entry, so flattening preserves each entry verbatim.
    """
    bindings = doc.get("bindings")
    if not isinstance(bindings, dict) or not bindings:
        res.error(f"{label}: 'bindings' must be a non-empty object")
        return []
    out = []
    for key, val in bindings.items():
        if not isinstance(key, str):
            res.error(f"{label}: binding key is not a string: {key!r}")
            continue
        if isinstance(val, list):
            groups = [("", val)]
        elif isinstance(val, dict) and val:
            groups = [(f"{group}/", sub) for group, sub in val.items()]
        else:
            res.error(
                f"{label}: binding[{key!r}] must be a non-empty list or object of lists"
            )
            continue
        for prefix, entries in groups:
            if not isinstance(entries, list) or not entries:
                res.error(f"{label}: binding[{key!r}]{prefix} must be a non-empty list")
                continue
            for pos, entry in enumerate(entries):
                out.append((key, f"{label}: binding[{key!r}][{prefix}{pos}]", entry))
    return out


def check_source_label(doc, label: str, field: str, res: Result) -> None:
    value = doc.get(field)
    if not isinstance(value, str) or not value.strip():
        res.error(f"{label}: {field} must be a non-empty string")
        return
    if "NOT PROVEN" not in value:
        res.error(
            f"{label}: {field} must carry a NOT PROVEN advisory label, got {value!r}"
        )
        return
    token = forbidden_claim_token(value)
    if token:
        res.error(f"{label}: forbidden claim token {token!r} in {field}")


def validate_binding_sources(
    bindings_dir: Path, map_doc, findings: dict, res: Result
) -> dict:
    """Validate the seven binding files; reject any drift from the merged map."""
    merged = map_doc.get("bindings") if isinstance(map_doc, dict) else None
    if not isinstance(merged, dict):
        merged = {}

    docs: dict = {}
    for name in BINDING_FILES:
        label = f"source[{name}]"
        doc = load_json(bindings_dir / name, label, res)
        if doc is not None:
            docs[name] = doc

    keys: set = set()
    checked = 0
    drifted = 0
    for name, doc in docs.items():
        label = f"source[{name}]"
        if doc.get("version") != EXPECTED_VERSION:
            res.error(
                f"{label}: version must be {EXPECTED_VERSION!r}, got {doc.get('version')!r}"
            )
        check_source_label(doc, label, "label", res)
        if "stamp" in doc:
            check_source_label(doc, label, "stamp", res)
        for key, where, entry in iter_source_entries(doc, label, res):
            keys.add(key)
            checked += 1
            check_entry(where, entry, findings, res)
            target = merged.get(key)
            if not isinstance(target, list):
                res.error(
                    f"drift: merged map has no binding[{key!r}] required by {name}"
                )
                drifted += 1
                continue
            if not any(isinstance(e, dict) and e == entry for e in target):
                res.error(
                    f"drift: {where} not present verbatim in merged map binding[{key!r}]"
                )
                drifted += 1

    unexpected = keys - set(BINDING_PRIMITIVES)
    if unexpected:
        res.error(
            f"source binding keys outside the consolidated primitives: {sorted(unexpected)}"
        )
    missing = set(BINDING_PRIMITIVES) - keys
    if missing:
        res.error(
            f"consolidated primitives absent from binding files: {sorted(missing)}"
        )

    if isinstance(map_doc, dict):
        if map_doc.get("sources") != EXPECTED_SOURCES:
            res.error(
                f"map: 'sources' must name the seven binding files {EXPECTED_SOURCES!r}, "
                f"got {map_doc.get('sources')!r}"
            )
        source_labels = map_doc.get("source_labels")
        if not isinstance(source_labels, dict):
            res.error("map: 'source_labels' must be an object preserving source labels")
        else:
            for name, doc in docs.items():
                if source_labels.get(name) != doc.get("label"):
                    res.error(
                        f"drift: source_labels[{name!r}] no longer matches {name} label"
                    )
                if "stamp" in doc and source_labels.get(f"{name}:stamp") != doc.get(
                    "stamp"
                ):
                    res.error(
                        f"drift: source_labels[{name!r}:stamp] no longer matches {name} stamp"
                    )

    res.note(
        f"binding-file drift cross-check: ENFORCED against {len(BINDING_FILES)} files "
        f"({checked} source entries, {drifted} drift finding(s))"
    )
    return {"keys": keys, "checked": checked, "drifted": drifted}


def validate_moonshot_binding(
    bindings_dir: Path, map_doc, findings: dict, res: Result
) -> dict:
    """Cross-check the merged `moonshot` section against moonshot-patterns.json.

    The 23 pattern entries are merged into a dedicated top-level `moonshot`
    section. The existing `bindings` object keeps its 29 keys and 161 entries
    and `sources` stays the seven-file list, so no primitive key is widened to
    smuggle a claim. The merged section MUST equal the source file field for
    field, and no pattern-role entry may leak into the core bindings. A drifted
    map or a drift fixture is rejected for the intended reason; no upgrade.
    """
    label = f"source[{MOONSHOT_FILE}]"
    doc = load_json(bindings_dir / MOONSHOT_FILE, label, res)
    merged = map_doc.get("moonshot") if isinstance(map_doc, dict) else None
    if not isinstance(merged, dict):
        res.error("map: missing required top-level 'moonshot' merged section")
        merged = {}
    if doc is None:
        res.error(f"{label}: required moonshot binding file could not be loaded")
        return {"checked": 0, "drifted": 1}

    drifted = 0
    if doc.get("version") != EXPECTED_VERSION:
        res.error(
            f"{label}: version must be {EXPECTED_VERSION!r}, got {doc.get('version')!r}"
        )
    check_source_label(doc, label, "label", res)
    if "stamp" in doc:
        check_source_label(doc, label, "stamp", res)

    # The merged section must be the source file, field for field. Comparing
    # each field separately gives a precise drift message, not one opaque blob.
    for field in ("label", "stamp", "sources", "advisory", "patterns", "bindings"):
        if merged.get(field) != doc.get(field):
            res.error(
                f"drift: map moonshot.{field} no longer matches "
                f"{MOONSHOT_FILE} verbatim"
            )
            drifted += 1

    entries = list(iter_source_entries(doc, label, res))
    keys = {key for key, _, _ in entries}
    if keys != set(MOONSHOT_PRIMITIVES):
        res.error(
            f"{label}: binding keys must be exactly the five section 1.1 primitives "
            f"{set(MOONSHOT_PRIMITIVES)!r}, got {sorted(keys)!r}"
        )
    if len(entries) != MOONSHOT_ENTRY_COUNT:
        res.error(
            f"{label}: expected {MOONSHOT_ENTRY_COUNT} pattern entries, got {len(entries)}"
        )

    merged_bindings = merged.get("bindings")
    if not isinstance(merged_bindings, dict):
        merged_bindings = {}
    for key, where, entry in entries:
        check_entry(where, entry, findings, res)
        target = merged_bindings.get(key)
        if not isinstance(target, list) or not any(
            isinstance(e, dict) and e == entry for e in target
        ):
            res.error(
                f"drift: {where} not present verbatim in map moonshot.bindings[{key!r}]"
            )
            drifted += 1

    # No pattern-role entry may leak into the 29-key core `bindings` object.
    role_re = re.compile(r"^p[1-5]-")
    core = map_doc.get("bindings") if isinstance(map_doc, dict) else {}
    if isinstance(core, dict):
        for key, target in core.items():
            if not isinstance(target, list):
                continue
            for pos, entry in enumerate(target):
                role = entry.get("role", "") if isinstance(entry, dict) else ""
                if isinstance(role, str) and role_re.match(role):
                    res.error(
                        f"drift: moonshot entry leaked into core map "
                        f"bindings[{key!r}][{pos}] (role={role!r})"
                    )
                    drifted += 1

    patterns = doc.get("patterns")
    if not isinstance(patterns, dict) or set(patterns) != set(MOONSHOT_PATTERNS):
        res.error(f"{label}: 'patterns' must index exactly {set(MOONSHOT_PATTERNS)!r}")
    else:
        for pid, meta in patterns.items():
            where = f"{label}: patterns[{pid!r}]"
            if not isinstance(meta, dict):
                res.error(f"{where}: not an object")
                continue
            primitive = meta.get("primitive")
            if primitive not in MOONSHOT_PRIMITIVES:
                res.error(f"{where}: primitive {primitive!r} is not a fixed key")
            cited = meta.get("finding_ids")
            if not isinstance(cited, list) or not cited:
                res.error(f"{where}: finding_ids must be a non-empty list")
                cited = []
            actual = sorted(
                {
                    e.get("finding_id")
                    for k, _, e in entries
                    if k == primitive
                    and isinstance(e.get("role"), str)
                    and e["role"].startswith(f"{pid}-")
                }
            )
            if sorted(set(cited)) != actual:
                res.error(
                    f"{where}: finding_ids do not match that primitive's bindings "
                    f"(index={sorted(set(cited))}, bindings={actual})"
                )
            status = meta.get("status")
            if not isinstance(status, str) or "NOT A CLAIM" not in status:
                res.error(f"{where}: status must carry the prototype stamp NOT A CLAIM")
            doc_path = meta.get("doc")
            if not isinstance(doc_path, str) or not doc_path.endswith(".md"):
                res.error(f"{where}: doc must be a pattern document path")

    res.note(
        f"moonshot binding cross-check: ENFORCED against {MOONSHOT_FILE} "
        f"({len(entries)} entries, {drifted} drift finding(s)); merged section "
        "field-for-field, no pattern-role leak into the 29-key core"
    )
    return {"checked": len(entries), "drifted": drifted}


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
    parser.add_argument(
        "--bindings-dir",
        type=Path,
        default=DEFAULT_BINDINGS_DIR,
        help="directory containing the seven evidence binding files (drift cross-check)",
    )
    args = parser.parse_args(argv)

    res = Result()

    doc = load_json(args.map, "map", res)
    findings = load_findings(args.findings, res)
    src_stats = validate_binding_sources(args.bindings_dir, doc, findings, res)
    source_keys = src_stats["keys"]
    moon_stats = validate_moonshot_binding(args.bindings_dir, doc, findings, res)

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
        if key in PRIMITIVES or key in source_keys:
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
    print("binding files cross-checked:", ", ".join(BINDING_FILES))
    print("source entries cross-checked:", src_stats["checked"])
    print("moonshot entries cross-checked:", moon_stats["checked"])
    print("consolidated primitive keys:", ", ".join(sorted(source_keys)))
    print("section 1.1 seeds resolved:", len(SEED_ALL))
    print(
        "verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance"
    )
    print(STAMP)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
