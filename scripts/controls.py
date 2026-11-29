#!/usr/bin/env python3
"""Negative controls for the offline evidence gate (W1-A05).

A gate with no negative control is theatre. These three controls replay the
historic errors that the certified audits actually found:

    E1  P03 f9  — the false DOI 10.1037/0022-3514.79.1.146 (volume 79; 404 in
                  Crossref/OpenAlex) must come back NOT_FOUND.
    E2  P18 f4  — the sepsis DOI 10.1152/physrev.00037.2012 resolved with HTTP
                  200 to Iskander et al. (sepsis), not Ullsperger et al. It must
                  come back MISMATCH despite HTTP 200.
    E3  P19 f10/f11 — "Fan & Chen" is a wrong author string for DOI
                  10.1016/j.tra.2016.04.012 (Fan, Guthrie & Levinson). The
                  author-surname check must CATCH it (MISMATCH).

E4 is an extra coverage control: a row with no DOI yields NO_MACHINE_ID.
All four verdicts are therefore exercised. Corrected rows must all MATCH.

Pure offline fixtures; no network resolver; no skip flag. A tampered fixture
changes a hash, a verdict or a reason and makes this script exit non-zero.

Report label: NOT PROVEN (offline fixtures).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

# Running as `python3 <path>/controls.py` puts this dir on sys.path, but make
# the import explicit so copied scripts (Bats sandbox) behave predictably.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from compare_metadata import (  # noqa: E402
    LABEL,
    ROOT,
    Claim,
    OfflineFixtureResolver,
    check_integrity,
    compare,
    gate_decision,
    load_claims,
)

DEFAULT_EVIDENCE = ROOT / "evidence"
DEFAULT_FIXTURES = ROOT / "fixtures" / "registry-snapshots"
DEFAULT_CONTROLS = DEFAULT_EVIDENCE / "negative-controls.json"


def _load_controls(path: Path) -> list[dict]:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    controls = doc.get("controls", [])
    if not isinstance(controls, list) or not controls:
        raise ValueError(f"{path}: 'controls' must be a non-empty list")
    return controls


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--fixtures", type=Path, default=None)
    parser.add_argument("--evidence", type=Path, default=None)
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--controls", type=Path, default=None)
    args = parser.parse_args(argv)

    root = args.root.resolve()
    evidence = (args.evidence or (root / "evidence")).resolve()
    fixtures = (args.fixtures or (root / "fixtures" / "registry-snapshots")).resolve()
    manifest = (args.manifest or (evidence / "manifest.json")).resolve()
    controls_path = (args.controls or (evidence / "negative-controls.json")).resolve()

    print(f"REPORT: {LABEL}")
    print("resolver=OfflineFixtureResolver network=none verification_bypass=none")

    problems = check_integrity(manifest, root)
    if problems:
        for problem in problems:
            print(f"INTEGRITY-FAIL: {problem}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL}) — tampered or missing fixture")
        return 2

    try:
        resolver = OfflineFixtureResolver(fixtures)
        controls = _load_controls(controls_path)
        corrected = load_claims(evidence / "corrected-rows.json")
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"INPUT-FAIL: {exc}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL})")
        return 2

    print(
        f"snapshots={','.join(resolver.snapshot_files)} records={resolver.record_count}"
    )

    observed: dict[str, str] = {}
    failures: list[str] = []
    for control in controls:
        cid = str(control["id"])
        expected = str(control["expected_verdict"])
        display = str(control.get("display", expected))
        claim = Claim.from_dict(control["claim"])
        result = compare(claim, resolver)
        good = result.verdict == expected

        # Extra, control-specific proofs: fail closed on the *reason*, not only
        # on the verdict label. A tampered snapshot cannot accidentally satisfy.
        if good and "expect_reason_contains" in control:
            needle = str(control["expect_reason_contains"])
            good = needle in result.reason
            if not good:
                failures.append(f"{cid}: reason lacks {needle!r}: {result.reason}")
        if good and "expect_http_status" in control:
            want_status = int(control["expect_http_status"])
            got_status = result.details.get("http_status")
            good = got_status == want_status
            if not good:
                failures.append(f"{cid}: http_status {got_status} != {want_status}")

        shown = display if good else result.verdict
        observed[cid] = shown
        print(
            f"{cid}={shown} finding={result.finding_id} "
            f"verdict={result.verdict} gate={gate_decision(result)} :: {result.reason}"
        )
        if not good:
            failures.append(f"{cid}: expected {expected}, got {result.verdict}")

    # Canonical one-line summary so the acceptance tokens are literally present.
    canonical = " ".join(
        f"{cid}={observed[cid]}" for cid in ("E1", "E2", "E3") if cid in observed
    )
    print(canonical)

    # The corrected rows must verify cleanly: the historic errors were fixed in
    # the file text, and a live gate must be able to pass them offline.
    corrected_ok = 0
    for claim in corrected:
        result = compare(claim, resolver)
        print(f"CORRECTED {result.finding_id} {result.verdict} :: {result.reason}")
        if result.verdict != "MATCH":
            failures.append(f"corrected row {result.finding_id}: {result.verdict}")
        else:
            corrected_ok += 1

    print(f"controls={len(controls)} corrected_match={corrected_ok}/{len(corrected)}")
    if failures:
        for problem in failures:
            print(f"CONTROL-FAIL: {problem}", file=sys.stderr)
        print(f"GATE: FAIL ({LABEL}) — {len(failures)} control failure(s)")
        return 1
    print(
        f"GATE: PASS ({LABEL}) — negative controls behaved and corrected rows matched"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
