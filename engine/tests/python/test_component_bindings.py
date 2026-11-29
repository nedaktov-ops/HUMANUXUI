# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# X-7 gate (2026-11-29) for the two component binding files added by X-2/X-3.
# They must be reachable from the one consolidated evidence map, cross-checked
# by the same fail-closed validator, and must not weaken the 23 keys that
# preceded them. Mutated maps and binding files are written only to isolated
# temporary sandboxes; the canon, the real map and the real bindings are never
# edited. Stdlib only, offline, no gate claim.

from __future__ import annotations

import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ENGINE = ROOT / "engine"
VALIDATOR = ENGINE / "validate_evidence_map.py"
MAP = ENGINE / "evidence-map.json"
FINDINGS = ROOT / "canon" / "data" / "findings.jsonl"
RULES = ENGINE / "python" / "hux_engine" / "rules.json"
BINDINGS_DIR = ENGINE / "evidence-bindings"

COMPONENT_FILES = ("consent-effect.json", "mergeable-state.json")
ALL_FILES = (
    "attention-sound.json",
    "wait-recovery.json",
    "wayfinding-locale.json",
    *COMPONENT_FILES,
)
EXPECTED_COUNTS = {"consentEffect": 9, "mergeableState": 5}
ORIGINAL_23 = (
    "verifiedCompletion",
    "honestProgress",
    "symmetricConsent",
    "blamelessError",
    "adaptiveDepth",
    "DP-NAG-001",
    "DP-NAG-002",
    "DP-OBS-001",
    "DP-OBS-002",
    "DP-SNEAK-001",
    "DP-SNEAK-002",
    "DP-SNEAK-003",
    "DP-HUSTLE-001",
    "DP-HUSTLE-002",
    "DP-HUSTLE-003",
    "DP-AD-001",
    "DP-AD-002",
    "protectedAttention",
    "soundBudget",
    "waitQuality",
    "recoveryGuarantee",
    "informationScent",
    "localeReadiness",
)
VERBATIM = ("confidence", "replication_status", "audit_verdict", "source_provenance")
REQUIRED = ("finding_id", *VERBATIM, "role", "note")
STAMP = "NOT PROVEN — advisory evidence, not a gate"


def _load_findings() -> dict:
    out: dict = {}
    for line in FINDINGS.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            out[row["id"]] = row
    return out


def _validate(
    map_path: Path, bindings_dir: Path = BINDINGS_DIR
) -> subprocess.CompletedProcess[str]:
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
            "--bindings-dir",
            str(bindings_dir),
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )


def _write_map(tmp: Path, doc: dict) -> Path:
    path = tmp / "evidence-map.json"
    path.write_text(
        json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return path


class ComponentBindingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.doc = json.loads(MAP.read_text(encoding="utf-8"))
        cls.sources = {
            name: json.loads((BINDINGS_DIR / name).read_text(encoding="utf-8"))
            for name in COMPONENT_FILES
        }
        cls.findings = _load_findings()

    def test_component_files_are_well_formed_and_import_safe(self) -> None:
        for name, src in self.sources.items():
            with self.subTest(name=name):
                self.assertEqual(src.get("version"), "0.1.0")
                self.assertIn("NOT PROVEN", src.get("label", ""))
                self.assertIn("NOT PROVEN", src.get("stamp", ""))
                self.assertEqual(src.get("advisory", {}).get("no_gate_authority"), True)
                for key, spec in src["primitives"].items():
                    self.assertTrue((ROOT / spec["file"]).is_file(), spec["file"])
                    self.assertEqual(spec["export"], key)
                    self.assertTrue(spec["control_export"].endswith("Control"))

    def test_every_component_finding_is_verbatim_canon(self) -> None:
        for name, src in self.sources.items():
            entries = [e for group in src["bindings"].values() for e in group]
            self.assertEqual(len(entries), EXPECTED_COUNTS[next(iter(src["bindings"]))])
            for entry in entries:
                with self.subTest(name=name, fid=entry.get("finding_id")):
                    for field in REQUIRED:
                        self.assertIn(field, entry)
                    canon = self.findings.get(entry["finding_id"])
                    self.assertIsNotNone(canon, entry["finding_id"])
                    for field in VERBATIM:
                        self.assertEqual(entry[field], canon.get(field), (name, field))

    def test_merged_map_preserves_23_originals_and_adds_two(self) -> None:
        bindings = self.doc["bindings"]
        # Count amendment 2026-11-29 (RE-I7): 25 -> 29 keys, 144 -> 161
        # entries after the four reverse-engineering bindings were merged.
        self.assertEqual(len(ORIGINAL_23), 23)
        self.assertEqual(len(bindings), 29)
        self.assertEqual(sum(len(v) for v in bindings.values()), 161)
        for key in ORIGINAL_23:
            self.assertIn(key, bindings, key)
        for key, count in EXPECTED_COUNTS.items():
            self.assertEqual(len(bindings[key]), count, key)
        for name, src in self.sources.items():
            for key, entries in src["bindings"].items():
                for entry in entries:
                    self.assertIn(
                        entry, bindings[key], (name, key, entry["finding_id"])
                    )

    def test_sources_and_source_labels_are_preserved_verbatim(self) -> None:
        self.assertEqual(self.doc["label"], STAMP)
        for name, src in self.sources.items():
            rel = f"engine/evidence-bindings/{name}"
            self.assertIn(rel, self.doc["sources"], rel)
            self.assertEqual(self.doc["source_labels"][name], src["label"], name)
            self.assertEqual(
                self.doc["source_labels"][f"{name}:stamp"], src["stamp"], name
            )

    def test_validator_crosschecks_all_binding_files(self) -> None:
        # Updated 2026-11-29 (RE-I7): the validator now cross-checks seven
        # binding files / 95 source entries / 29 map keys. Dated expectation
        # fix, not a gate change; the X-2/X-3 keys stay present.
        result = _validate(MAP)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("E-06 evidence map OK", result.stdout)
        self.assertIn("against 7 files", result.stdout)
        self.assertIn("source entries cross-checked: 95", result.stdout)
        self.assertIn("bindings: 29", result.stdout)
        self.assertIn("consentEffect", result.stdout)
        self.assertIn("mergeableState", result.stdout)
        self.assertIn("binding-file drift cross-check: ENFORCED", result.stdout)

    def test_component_source_drift_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="x7-component-src-drift-") as tmp:
            tmpdir = Path(tmp)
            shutil.copytree(BINDINGS_DIR, tmpdir / "bindings")
            target = tmpdir / "bindings" / "consent-effect.json"
            src = json.loads(target.read_text(encoding="utf-8"))
            src["bindings"]["consentEffect"][0]["note"] = "Altered advisory note."
            target.write_text(
                json.dumps(src, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            result = _validate(MAP, tmpdir / "bindings")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("drift:", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_component_map_drift_is_rejected(self) -> None:
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["mergeableState"][0]["note"] = "Altered advisory note."
        with tempfile.TemporaryDirectory(prefix="x7-component-map-drift-") as tmp:
            result = _validate(_write_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("drift:", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_forbidden_claim_in_a_component_binding_is_rejected(self) -> None:
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["consentEffect"][0]["note"] = "certified by review"
        with tempfile.TemporaryDirectory(prefix="x7-component-claim-") as tmp:
            result = _validate(_write_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("forbidden token", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)


if __name__ == "__main__":
    unittest.main()
