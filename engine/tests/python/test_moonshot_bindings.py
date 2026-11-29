# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-06-20261129
#
# M-06 gate for the moonshot advisory bindings. Offline, deterministic, stdlib
# only. The canon, the merged map and the binding files are read, never edited.
# The drift fixture is a negative control: it MUST be rejected by the same
# fail-closed validator. No measurement, no gate claim.

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ENGINE = ROOT / "engine"
VALIDATOR = ENGINE / "validate_evidence_map.py"
MAP = ENGINE / "evidence-map.json"
FINDINGS = ROOT / "canon" / "data" / "findings.jsonl"
RULES = ENGINE / "python" / "hux_engine" / "rules.json"
BINDING = ENGINE / "evidence-bindings" / "moonshot-patterns.json"
DRIFT = ROOT / "tools" / "fixtures" / "evidence" / "drift-binding.json"

STAMP = "NOT PROVEN — advisory evidence, not a gate"
VERBATIM = ("confidence", "replication_status", "audit_verdict", "source_provenance")
REQUIRED = ("finding_id", *VERBATIM, "role", "note")
FIXED_PRIMITIVES = {
    "verifiedCompletion",
    "honestProgress",
    "symmetricConsent",
    "blamelessError",
    "adaptiveDepth",
}
PATTERN_IDS = {"p1", "p2", "p3", "p4", "p5"}


def _load_findings() -> dict:
    out: dict = {}
    for line in FINDINGS.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            out[row["id"]] = row
    return out


def _validate(map_path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            str(VALIDATOR),
            "--map",
            str(map_path),
            "--findings",
            str(FINDINGS),
            "--rules",
            str(RULES),
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )


def _leaf_diffs(a, b, path: str = "") -> list[str]:
    """List paths whose leaf values differ between a and b."""
    if isinstance(a, dict) and isinstance(b, dict):
        out: list[str] = []
        for key in sorted(set(a) | set(b)):
            out.extend(_leaf_diffs(a.get(key), b.get(key), f"{path}.{key}"))
        return out
    if isinstance(a, list) and isinstance(b, list):
        out = []
        for i in range(max(len(a), len(b))):
            av = a[i] if i < len(a) else None
            bv = b[i] if i < len(b) else None
            out.extend(_leaf_diffs(av, bv, f"{path}[{i}]"))
        return out
    return [path] if a != b else []


class MoonshotBindingsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.doc = json.loads(BINDING.read_text(encoding="utf-8"))
        cls.findings = _load_findings()

    def test_every_cited_id_resolves_and_verbatim_fields_match_canon(self) -> None:
        total = 0
        for key, entries in self.doc["bindings"].items():
            self.assertIn(key, FIXED_PRIMITIVES, key)
            for entry in entries:
                fid = entry["finding_id"]
                with self.subTest(key=key, fid=fid):
                    for field in REQUIRED:
                        self.assertIn(field, entry, (fid, field))
                    canon = self.findings.get(fid)
                    self.assertIsNotNone(canon, fid)
                    for field in VERBATIM:
                        self.assertEqual(entry[field], canon.get(field), (fid, field))
                    total += 1
        self.assertEqual(total, 23)

    def test_no_new_primitive_keys_or_status_promotion(self) -> None:
        self.assertEqual(set(self.doc["bindings"]), FIXED_PRIMITIVES)
        # No cited finding carries a LOW/DOWNGRADED canon label today; the
        # generator flags rather than promotes any such label if one appears.
        for entries in self.doc["bindings"].values():
            for entry in entries:
                canon = self.findings[entry["finding_id"]]
                self.assertEqual(entry["confidence"], canon["confidence"])
                self.assertEqual(entry["audit_verdict"], canon["audit_verdict"])

    def test_five_patterns_indexed_with_sources_and_stamp(self) -> None:
        self.assertEqual(self.doc["version"], "0.1.0")
        self.assertEqual(self.doc["label"], STAMP)
        self.assertIn("NOT PROVEN", self.doc["stamp"])
        self.assertIn("sources", self.doc)
        self.assertIn("canon/data/findings.jsonl", self.doc["sources"])
        self.assertEqual(set(self.doc["patterns"]), PATTERN_IDS)
        for pid in PATTERN_IDS:
            self.assertTrue((ROOT / self.doc["patterns"][pid]["doc"]).is_file(), pid)

    def test_role_and_note_carry_no_forbidden_claim_tokens(self) -> None:
        forbidden = ("validated", "certified", "wow")
        for entries in self.doc["bindings"].values():
            for entry in entries:
                for field in ("role", "note"):
                    low = entry[field].lower()
                    for token in forbidden:
                        self.assertNotIn(
                            token, low, (entry["finding_id"], field, token)
                        )

    def test_real_map_still_validates(self) -> None:
        result = _validate(MAP)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("E-06 evidence map OK", result.stdout)

    def test_drift_fixture_is_rejected_by_validator(self) -> None:
        result = _validate(DRIFT)
        self.assertNotEqual(result.returncode, 0, "drift fixture must fail closed")
        self.assertIn("not verbatim from canon", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_drift_fixture_drifts_exactly_one_canon_field(self) -> None:
        real = json.loads(MAP.read_text(encoding="utf-8"))
        drifted = json.loads(DRIFT.read_text(encoding="utf-8"))
        # Remove the fixture's own descriptive metadata before diffing.
        drifted.pop("Trace", None)
        drifted.pop("negative_control", None)
        diffs = _leaf_diffs(real, drifted)
        self.assertEqual(diffs, [".bindings.verifiedCompletion[0].confidence"], diffs)
        self.assertEqual(
            real["bindings"]["verifiedCompletion"][0]["confidence"], "HIGH"
        )
        self.assertEqual(
            drifted["bindings"]["verifiedCompletion"][0]["confidence"], "LOW"
        )


if __name__ == "__main__":
    unittest.main()
