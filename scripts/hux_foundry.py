#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-NN-20261129-M01
"""hux_foundry.py — offline cross-domain concept foundry (M-01).

CUSTOM RECIPE: offline recombination engineer — deterministically transplant
finding-implied mechanisms across the 25 psychology domains into candidate
interaction contracts. A candidate is a *hypothesis to be measured later*, never
a result, a recipe copy or an outcome claim.

Hard rules, enforced by construction:
  * stdlib only, offline, read-only: canon is loaded through ``hux_engine``;
    ``engine/evidence-map.json`` is opened in text read mode only. No write,
    no network, no credential, no git, no clock, no ungoverned randomness.
  * cross-domain: every candidate draws its finding IDs from at least three
    DIFFERENT canon domains; a single-domain or recycled candidate is refused.
  * fail-closed: a candidate that reuses any of the five original primitive
    names verbatim, or cites an ID that does not resolve through
    ``hux_engine.findings_for_ids``, makes the whole invocation exit 2. There
    is no fail-open, suppression, cache or forced-success switch.
  * honest: no "wow"/"100×"/"novel"/"unseen-before"/... token is emitted in a
    claim field, and every output carries STAMP.

Exit codes (part of the interface):
    0  valid contracts emitted
    2  input/usage error, verbatim banned name, unresolved ID or refused candidate
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_ROOT = ROOT / "engine" / "python"
VERSION = "0.1.0"

#: Fixed stamp. Mandated verbatim; it is a denial of outcome, not an outcome.
STAMP = "NOT PROVEN — advisory, not a validated outcome"

EXIT_OK = 0
EXIT_INPUT = 2

#: The five original primitive names (engine/README.md §Import / §1.1 seed list).
#: Reusing one verbatim is a recycled recipe, not a foundry candidate.
BANNED_NAMES = frozenset(
    {
        "verifiedCompletion",
        "honestProgress",
        "symmetricConsent",
        "blamelessError",
        "adaptiveDepth",
    }
)

#: Claim-language ban. "novel"/"unseen-before" are refused by §M-01; the rest
#: are refused by the construction-exception non-negotiables. The exact phrase
#: "not a validated outcome" is subtracted before the scan so that STAMP itself
#: is not mistaken for a claim.
FORBIDDEN_TOKENS = (
    "wow",
    "100×",
    "100x",
    "holy shit",
    "unseen-before",
    "unseen before",
    "novel",
    "impressive",
    "certified",
    "accessible",
    "conformance",
    "validated outcome",
)
_NEGATION = "not a validated outcome"

MIN_CONTRACTS = 3
MIN_DOMAINS = 3
MIN_IDS = 3

#: Claim fields that are scanned for forbidden language (STAMP is excluded).
CLAIM_FIELDS = (
    "name",
    "transplant_statement",
    "mechanism",
    "anti_pattern_avoided",
    "falsifiable_control",
    "acceptance_test",
)
REQUIRED_FIELDS = (
    "id",
    "name",
    "source_domains",
    "finding_ids",
    "transplant_statement",
    "mechanism",
    "anti_pattern_avoided",
    "falsifiable_control",
    "acceptance_test",
    "guardrail_ids",
    "stamp",
)

#: Negative-control arm names (engine/js barrel CONTROL_ARMS). A control is a
#: deliberately bad arm used only to falsify a candidate later, never mounted.
CONTROL_ARMS = (
    "optimistic-done",
    "timer-driven",
    "asymmetric-consent",
    "person-blame",
    "fixed-depth-no-fade",
)

#: Name-composition vocabulary. Names are built from domain short-codes plus a
#: structural noun; they are Title-Case/hyphenated and therefore can never be
#: verbatim equal to a camelCase banned primitive name. Membership is still
#: asserted explicitly below.
STRUCTURAL_NOUNS = (
    "Ramp",
    "Ledger",
    "Handoff",
    "Boundary",
    "Bridge",
    "Anchor",
    "Dial",
    "Witness",
    "Mirror",
    "Interval",
)

FINDINGS_REL = "canon/data/findings.jsonl"
MAP_REL = "engine/evidence-map.json"


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries STAMP."""

    def error(self, message: str) -> None:  # pragma: no cover - CLI surface
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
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
        prog="hux foundry",
        description="Offline cross-domain recombination of canon findings. " + STAMP,
    )
    parser.add_argument(
        "--root",
        default=str(ROOT),
        help="project root holding canon/data and engine/evidence-map.json",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=20261129,
        help="integer seed for deterministic selection (default: 20261129)",
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="json",
        help="stdout representation (default: json)",
    )
    parser.add_argument(
        "--fixture",
        default=None,
        help="validate candidate contracts from this JSON file instead of generating",
    )
    parser.add_argument(
        "--expect-contracts",
        type=_positive_int,
        default=None,
        help="require at least N contracts (generation makes max(3, N))",
    )
    parser.add_argument(
        "--check-contracts",
        action="store_true",
        help="explicitly re-resolve every cited ID and re-check constraints",
    )
    return parser


def _import_engine() -> Any:
    """Import the in-tree package, never a same-named wrapper in scripts/."""
    package_root = str(PACKAGE_ROOT)
    sys.path = [entry for entry in sys.path if entry != package_root]
    sys.path.insert(0, package_root)
    from hux_engine import findings_for_ids, get_finding, search_findings  # noqa: WPS433

    return {
        "findings_for_ids": findings_for_ids,
        "get_finding": get_finding,
        "search_findings": search_findings,
        "CanonError": __import__("hux_engine").CanonError,
    }


def _ban_free(text: Any) -> bool:
    """True when a claim string contains no forbidden outcome language."""
    lowered = str(text).casefold().replace(_NEGATION, "")
    return not any(token in lowered for token in FORBIDDEN_TOKENS)


def _row_clean(row: dict[str, Any]) -> bool:
    """A finding is usable only when every field we may copy is ban-free."""
    parts = [
        row.get("title", ""),
        row.get("claim", ""),
        row.get("design_implication", ""),
        row.get("confidence_note", ""),
    ]
    parts.extend(str(tag) for tag in (row.get("vision_clauses") or []))
    return all(_ban_free(part) for part in parts)


def _first_sentence(text: Any, limit: int = 240) -> str:
    """One trimmed sentence from a finding field; copied, not invented."""
    flat = " ".join(str(text or "").split())
    cut = flat.find(". ")
    if cut != -1:
        flat = flat[: cut + 1]
    if len(flat) > limit:
        flat = flat[:limit].rsplit(" ", 1)[0] + "…"
    return flat


def _read_evidence_map(root: Path) -> dict[str, Any]:
    """Open the evidence map read-only; fail closed on missing/malformed JSON."""
    path = root / MAP_REL
    try:
        with path.open("r", encoding="utf-8") as handle:
            obj = json.load(handle)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("cannot read %s: %s" % (MAP_REL, exc)) from None
    if not isinstance(obj, dict) or not isinstance(obj.get("bindings"), dict):
        raise ValueError("%s has no bindings object" % MAP_REL)
    return obj


def _guardrail_ids(evidence_map: dict[str, Any], root: Path, engine: Any) -> list[str]:
    """Collect resolving guardrail IDs from the read-only evidence map."""
    seen: list[str] = []
    for group in evidence_map["bindings"].values():
        if not isinstance(group, list):
            continue
        for binding in group:
            if isinstance(binding, dict):
                fid = binding.get("finding_id")
                if isinstance(fid, str) and fid not in seen:
                    seen.append(fid)
    resolved = {row["id"] for row in engine["findings_for_ids"](seen, root=root)}
    return [fid for fid in seen if fid in resolved]


def _domain_short(domain: str) -> str:
    """'P20-attention-and-interruption' -> 'Attention-and-Interruption'."""
    tail = domain.split("-", 1)[1] if "-" in domain else domain
    return "-".join(word[:1].upper() + word[1:] for word in tail.split("-"))


def _make_name(
    domains: list[str], index: int, rng: random.Random, used: set[str]
) -> str:
    """Compose a new, non-recycled name; assert it is not a banned verbatim name."""
    noun = STRUCTURAL_NOUNS[rng.randrange(len(STRUCTURAL_NOUNS))]
    base = "%s-%s-%s" % (
        _domain_short(domains[0]),
        _domain_short(domains[1]),
        noun,
    )
    name = base
    suffix = 2
    while name in used or name in BANNED_NAMES:
        name = "%s-%d" % (base, suffix)
        suffix += 1
    assert name not in BANNED_NAMES, "verbatim banned name generated"
    used.add(name)
    return name


def generate(
    root: Path,
    seed: int,
    engine: Any,
    evidence_map: dict[str, Any],
    count: int,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Deterministically recombine findings from >=3 domains per candidate."""
    all_rows = engine["search_findings"]("", root=root)
    clean_rows = [row for row in all_rows if _row_clean(row)]
    by_domain: dict[str, list[dict[str, Any]]] = {}
    for row in clean_rows:
        by_domain.setdefault(row["domain"], []).append(row)
    domains = sorted(by_domain)
    if len(domains) < MIN_DOMAINS:
        raise ValueError("fewer than %d usable domains in canon" % MIN_DOMAINS)

    guards = _guardrail_ids(evidence_map, root, engine)
    rng = random.Random(seed)
    used_names: set[str] = set()
    contracts: list[dict[str, Any]] = []
    used_domains: set[str] = set()

    for index in range(count):
        chosen_domains = rng.sample(domains, MIN_DOMAINS)
        picks = [by_domain[d][rng.randrange(len(by_domain[d]))] for d in chosen_domains]
        ids = [row["id"] for row in picks]
        # Fail closed if any cited id does not resolve through the engine.
        resolved = {row["id"] for row in engine["findings_for_ids"](ids, root=root)}
        if resolved != set(ids) or len(set(ids)) != MIN_IDS:
            raise ValueError("generated candidate cites an unresolved finding ID")

        guard_pool = [gid for gid in guards if gid not in ids]
        guard_picks = (
            rng.sample(guard_pool, min(2, len(guard_pool))) if guard_pool else []
        )
        guard_row = (
            engine["get_finding"](guard_picks[0], root=root)
            if guard_picks
            else picks[0]
        )
        guardrail_ids = list(dict.fromkeys(guard_picks + [ids[1], ids[2]]))
        control = CONTROL_ARMS[index % len(CONTROL_ARMS)]

        name = _make_name(chosen_domains, index, rng, used_names)
        contract = {
            "id": "FOUNDRY-%d-%02d" % (seed, index + 1),
            "name": name,
            "source_domains": chosen_domains,
            "finding_ids": ids,
            "transplant_statement": (
                "Transplant the finding-implied move '%s' from %s onto the %s "
                "decision surface, holding %s as a constraint."
                % (
                    _first_sentence(picks[0]["design_implication"]),
                    chosen_domains[0],
                    chosen_domains[1],
                    chosen_domains[2],
                )
            ),
            "mechanism": (
                "Mechanism grounded in %s: %s Applied as: %s"
                % (
                    ids[0],
                    _first_sentence(picks[0]["claim"]),
                    _first_sentence(picks[0]["design_implication"]),
                )
            ),
            "anti_pattern_avoided": (
                "Avoid the failure mode recorded in %s: %s"
                % (guard_row["id"], _first_sentence(guard_row["confidence_note"]))
            ),
            "falsifiable_control": (
                "Negative control: a seeded arm omitting the transplanted cue and "
                "instead applying %s, predicted to show no benefit or a reversal."
                % control
            ),
            "acceptance_test": (
                "Acceptance test (one sentence, unrun): with a seeded negative "
                "control, compare task-success and calm traces against %s and %s "
                "as secondary guardrails; a null or reversed difference would "
                "refute this candidate." % (ids[1], ids[2])
            ),
            "guardrail_ids": guardrail_ids,
            "stamp": STAMP,
        }
        contracts.append(contract)
        used_domains.update(chosen_domains)

    meta = {
        "mode": "generate",
        "method": "seeded cross-domain recombination; candidates are hypotheses, not outcomes",
        "corpus_rows": len(all_rows),
        "usable_rows": len(clean_rows),
        "domain_count": len(domains),
        "source_domains_used": sorted(used_domains),
        "random": "random.Random(seed) only; no clock, network or unseeded draw",
    }
    return contracts, meta


def validate_contracts(
    contracts: Any,
    root: Path,
    engine: Any,
    expect: int | None = None,
) -> list[str]:
    """Fail-closed validation of every candidate; returns a list of errors."""
    errors: list[str] = []
    if not isinstance(contracts, list):
        return ["contracts must be a JSON list"]
    required_count = max(MIN_CONTRACTS, expect or 0)
    if len(contracts) < required_count:
        errors.append(
            "contract count %d < required %d" % (len(contracts), required_count)
        )

    all_domains: set[str] = set()
    for position, contract in enumerate(contracts):
        tag = "contract[%d]" % position
        if not isinstance(contract, dict):
            errors.append("%s is not an object" % tag)
            continue

        for field in REQUIRED_FIELDS:
            if field not in contract:
                errors.append("%s missing field %s" % (tag, field))

        name = contract.get("name")
        if not isinstance(name, str) or not name.strip():
            errors.append("%s.name is not a non-empty string" % tag)
        elif name in BANNED_NAMES:
            errors.append(
                "%s.name reuses verbatim banned primitive name %r" % (tag, name)
            )

        ids = contract.get("finding_ids")
        if not isinstance(ids, list) or len(ids) < MIN_IDS:
            errors.append("%s.finding_ids needs >=%d ids" % (tag, MIN_IDS))
        else:
            if any(not isinstance(fid, str) for fid in ids):
                errors.append("%s.finding_ids contains a non-string" % tag)
            else:
                if len(set(ids)) != len(ids):
                    errors.append("%s.finding_ids contains duplicates" % tag)
                resolved = {
                    row["id"] for row in engine["findings_for_ids"](ids, root=root)
                }
                missing = sorted(set(ids) - resolved)
                if missing:
                    errors.append(
                        "%s.finding_ids unresolved through findings_for_ids: %s"
                        % (tag, ", ".join(missing))
                    )

        domains = contract.get("source_domains")
        if not isinstance(domains, list) or len(set(domains)) < MIN_DOMAINS:
            errors.append(
                "%s.source_domains needs >=%d distinct domains" % (tag, MIN_DOMAINS)
            )
        else:
            all_domains.update(domains)

        guards = contract.get("guardrail_ids")
        if not isinstance(guards, list) or not guards:
            errors.append("%s.guardrail_ids must be a non-empty list" % tag)
        else:
            resolved_guards = {
                row["id"] for row in engine["findings_for_ids"](guards, root=root)
            }
            missing_guards = sorted(set(guards) - resolved_guards)
            if missing_guards:
                errors.append(
                    "%s.guardrail_ids unresolved: %s" % (tag, ", ".join(missing_guards))
                )

        if contract.get("stamp") != STAMP:
            errors.append("%s.stamp is not the mandated stamp" % tag)

        for field in CLAIM_FIELDS:
            value = contract.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append("%s.%s is not a non-empty string" % (tag, field))
            elif not _ban_free(value):
                errors.append("%s.%s contains forbidden claim language" % (tag, field))

    if len(all_domains) < MIN_DOMAINS:
        errors.append(
            "candidate set spans %d distinct domains (<%d)"
            % (len(all_domains), MIN_DOMAINS)
        )
    return errors


def _load_fixture(path_str: str) -> Any:
    path = Path(path_str)
    try:
        with path.open("r", encoding="utf-8") as handle:
            obj = json.load(handle)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("cannot read fixture %s: %s" % (path, exc)) from None
    if isinstance(obj, dict):
        obj = obj.get("contracts")
    if not isinstance(obj, list):
        raise ValueError("fixture must be a list or an object with a contracts list")
    return obj


def _emit_json(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def _emit_text(payload: dict[str, Any]) -> None:
    print(STAMP)
    print(
        "[hux foundry] version=%s seed=%s mode=%s contracts=%d domains_used=%d corpus_domains=%d"
        % (
            VERSION,
            payload["seed"],
            payload["mode"],
            payload["contract_count"],
            len(payload["source_domains_used"]),
            payload["domain_count"],
        )
    )
    print(
        "[hux foundry] inputs read-only: %s, %s"
        % (payload["inputs"]["findings"], payload["inputs"]["evidence_map"])
    )
    print("[hux foundry] " + payload["method"])
    if payload.get("check"):
        print("[hux foundry] explicit contract check: %s" % payload["check"]["result"])
    for position, contract in enumerate(payload["contracts"], 1):
        print("--- contract %d ---" % position)
        print("id=%s name=%s" % (contract["id"], contract["name"]))
        print("source_domains=%s" % ",".join(contract["source_domains"]))
        print("finding_ids=%s" % ",".join(contract["finding_ids"]))
        for field in (
            "transplant_statement",
            "mechanism",
            "anti_pattern_avoided",
            "falsifiable_control",
            "acceptance_test",
        ):
            print("%s=%s" % (field, contract[field]))
        print("guardrail_ids=%s" % ",".join(contract["guardrail_ids"]))
        print("stamp=%s" % contract["stamp"])
    print(STAMP)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))
    root = Path(args.root).resolve()

    try:
        engine = _import_engine()
    except ImportError as exc:
        return _error("cannot import hux_engine from %s: %s" % (PACKAGE_ROOT, exc))

    if not (root / FINDINGS_REL).is_file():
        return _error("missing canon input %s" % (root / FINDINGS_REL))

    try:
        evidence_map = _read_evidence_map(root)
    except ValueError as exc:
        return _error(str(exc))

    check_result: dict[str, Any] | None = None
    try:
        if args.fixture is not None:
            contracts = _load_fixture(args.fixture)
            mode = "fixture"
            source_domains_used: set[str] = set()
            for contract in contracts if isinstance(contracts, list) else []:
                if isinstance(contract, dict) and isinstance(
                    contract.get("source_domains"), list
                ):
                    source_domains_used.update(contract["source_domains"])
            meta: dict[str, Any] = {
                "method": "fixture validation against canon; candidates are hypotheses, not outcomes",
                "fixture": str(args.fixture),
                "domain_count": len(
                    {row["domain"] for row in engine["search_findings"]("", root=root)}
                ),
                "source_domains_used": sorted(source_domains_used),
            }
        else:
            count = max(MIN_CONTRACTS, args.expect_contracts or 0)
            contracts, meta = generate(root, args.seed, engine, evidence_map, count)
            mode = "generate"
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return _error("generation/load failed: %s" % exc)

    errors = validate_contracts(contracts, root, engine, args.expect_contracts)
    if errors:
        for error in errors:
            print("REFUSED: %s" % error, file=sys.stderr)
        return _error("contract validation failed (%d issue(s))" % len(errors))

    if args.check_contracts:
        # Explicit second pass: re-resolve every cited id, re-confirm the
        # cross-domain constraint and the verbatim-name refusal.
        resolved_ok = all(
            {
                row["id"]
                for row in engine["findings_for_ids"](
                    contract["finding_ids"], root=root
                )
            }
            == set(contract["finding_ids"])
            and contract["name"] not in BANNED_NAMES
            for contract in contracts
        )
        check_result = {
            "performed": True,
            "result": (
                "constraints satisfied — advisory, not a validated outcome"
                if resolved_ok
                else "constraints not satisfied"
            ),
            "ids_re_resolved": sum(len(c["finding_ids"]) for c in contracts),
        }
        if not resolved_ok:
            return _error("explicit contract check failed")

    payload = {
        "command": "hux foundry",
        "version": VERSION,
        "stamp": STAMP,
        "seed": args.seed,
        "mode": mode,
        "fixture": args.fixture,
        "inputs": {
            "findings": FINDINGS_REL,
            "evidence_map": MAP_REL,
            "read_only": True,
        },
        "method": meta["method"],
        "domain_count": meta["domain_count"],
        "source_domains_used": meta["source_domains_used"],
        "contract_count": len(contracts),
        "check": check_result,
        "contracts": contracts,
        "note": (
            "Candidates are hypotheses to be measured later under a green GATE-1 "
            "and applicable GATE-2 check; no outcome is claimed here."
        ),
    }

    if args.format == "json":
        _emit_json(payload)
    else:
        _emit_text(payload)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
