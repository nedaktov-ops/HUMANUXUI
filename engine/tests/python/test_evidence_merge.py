# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# E-07 gate for the consolidated evidence map. The seven binding files are
# advisory residue, not a canon: this test proves the merge is complete and
# that drift between a binding file and the merged map fails closed. Mutated
# maps and binding files are written only to isolated temporary sandboxes;
# the canon, the real map and the real binding files are never edited.
#
# Updated 2026-11-29 (X-7): consent-effect.json (9 entries) and
# mergeable-state.json (5 entries) were merged into the map. The earlier
# "23 keys / 130 entries" expectations were stale; the real surface became
# 25 keys / 144 entries and the drift cross-check covered 78 source entries.
# Updated again 2026-11-29 (RE-I7): consent-gate-dnt.json (10 entries) and
# delta-pairing.json (7 entries) joined the map; the real surface is now
# 29 keys / 161 entries and the drift cross-check covers 95 source entries.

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

STAMP = "NOT PROVEN — advisory evidence, not a gate"
SOURCE_FILES = (
    "attention-sound.json",
    "wait-recovery.json",
    "wayfinding-locale.json",
    "consent-effect.json",
    "mergeable-state.json",
    # RE-I7 (2026-11-29).
    "consent-gate-dnt.json",
    "delta-pairing.json",
)
SOURCE_KEYS = {
    "attention-sound.json": {"protectedAttention": 9, "soundBudget": 9},
    "wait-recovery.json": {"waitQuality": 14, "recoveryGuarantee": 12},
    "wayfinding-locale.json": {"informationScent": 7, "localeReadiness": 13},
    "consent-effect.json": {"consentEffect": 9},
    "mergeable-state.json": {"mergeableState": 5},
    "consent-gate-dnt.json": {"consentGate": 5, "dntSignal": 5},
    "delta-pairing.json": {"encodeDelta": 3, "trustedPairing": 4},
}
ORIGINAL_KEY_COUNTS = {
    "verifiedCompletion": 8,
    "honestProgress": 9,
    "symmetricConsent": 8,
    "blamelessError": 8,
    "adaptiveDepth": 9,
    "DP-NAG-001": 2,
    "DP-NAG-002": 2,
    "DP-OBS-001": 2,
    "DP-OBS-002": 2,
    "DP-SNEAK-001": 2,
    "DP-SNEAK-002": 2,
    "DP-SNEAK-003": 2,
    "DP-HUSTLE-001": 2,
    "DP-HUSTLE-002": 2,
    "DP-HUSTLE-003": 2,
    "DP-AD-001": 2,
    "DP-AD-002": 2,
}


def _flatten(doc: dict):
    """Yield (key, entry) for both flat and nested-subgroup binding files."""
    for key, val in doc["bindings"].items():
        groups = [val] if isinstance(val, list) else list(val.values())
        for group in groups:
            for entry in group:
                yield key, entry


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


class EvidenceMergeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.doc = json.loads(MAP.read_text(encoding="utf-8"))
        cls.sources = {
            name: json.loads((BINDINGS_DIR / name).read_text(encoding="utf-8"))
            for name in SOURCE_FILES
        }

    def test_merged_count_and_labels(self) -> None:
        """29 keys / 161 entries; all 25 earlier keys preserved; labels unchanged."""
        bindings = self.doc["bindings"]
        expected_new = {
            key for doc in self.sources.values() for key in SOURCE_KEYS_FALLBACK(doc)
        }
        self.assertEqual(len(bindings), 29)
        self.assertEqual(sum(len(v) for v in bindings.values()), 161)
        self.assertEqual(expected_new | set(ORIGINAL_KEY_COUNTS), set(bindings))
        for key, count in ORIGINAL_KEY_COUNTS.items():
            self.assertEqual(len(bindings[key]), count, key)
        for name, counts in SOURCE_KEYS.items():
            found = dict(_count_by_key(self.sources[name]))
            self.assertEqual(found, counts, name)
            for key, count in counts.items():
                self.assertEqual(len(bindings[key]), count, key)
        self.assertEqual(self.doc["version"], "0.1.0")
        self.assertEqual(self.doc["label"], STAMP)
        self.assertEqual(
            self.doc["sources"],
            [f"engine/evidence-bindings/{name}" for name in SOURCE_FILES],
        )
        self.assertEqual(
            set(self.doc["source_labels"]),
            set(SOURCE_FILES)
            | {
                "wait-recovery.json:stamp",
                "consent-effect.json:stamp",
                "mergeable-state.json:stamp",
                # RE-I7 (2026-11-29): both new files carry a stamp label too.
                "consent-gate-dnt.json:stamp",
                "delta-pairing.json:stamp",
            },
        )
        self.assertEqual(
            self.doc["source_labels"]["wait-recovery.json:stamp"],
            self.sources["wait-recovery.json"]["stamp"],
        )
        for name, src in self.sources.items():
            self.assertEqual(self.doc["source_labels"][name], src["label"], name)
            if "stamp" in src:
                self.assertEqual(
                    self.doc["source_labels"][f"{name}:stamp"], src["stamp"]
                )

    def test_every_source_entry_is_verbatim_in_merged_map(self) -> None:
        bindings = self.doc["bindings"]
        for name, src in self.sources.items():
            for key, entry in _flatten(src):
                self.assertIn(entry, bindings[key], (name, key, entry["finding_id"]))

    def test_real_merged_map_passes_with_drift_crosscheck_enforced(self) -> None:
        result = _validate(MAP)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("E-06 evidence map OK", result.stdout)
        self.assertIn("bindings: 29", result.stdout)
        self.assertIn("source entries cross-checked: 95", result.stdout)
        self.assertIn("binding-file drift cross-check: ENFORCED", result.stdout)
        self.assertIn("rule-ID cross-check: ENFORCED", result.stdout)

    def test_map_side_drift_is_rejected(self) -> None:
        """Editing a merged binding entry after consolidation fails closed."""
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["protectedAttention"][0]["note"] = "Altered advisory note."
        with tempfile.TemporaryDirectory(prefix="e07-merge-map-drift-") as tmp:
            result = _validate(_write_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("drift:", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_source_side_drift_is_rejected(self) -> None:
        """Editing a binding file after consolidation fails closed."""
        with tempfile.TemporaryDirectory(prefix="e07-merge-src-drift-") as tmp:
            tmpdir = Path(tmp)
            shutil.copytree(BINDINGS_DIR, tmpdir / "bindings")
            target = tmpdir / "bindings" / "wayfinding-locale.json"
            src = json.loads(target.read_text(encoding="utf-8"))
            src["bindings"]["informationScent"][0]["note"] = "Altered advisory note."
            target.write_text(
                json.dumps(src, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            result = _validate(MAP, tmpdir / "bindings")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("drift:", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_unknown_finding_id_in_merged_binding_is_rejected(self) -> None:
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["soundBudget"][0]["finding_id"] = "P99-F99"
        with tempfile.TemporaryDirectory(prefix="e07-merge-unknown-") as tmp:
            result = _validate(_write_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unresolved finding_id 'P99-F99'", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_unknown_primitive_key_is_rejected(self) -> None:
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["inventedPrimitive"] = copy.deepcopy(
            doc["bindings"]["protectedAttention"]
        )
        with tempfile.TemporaryDirectory(prefix="e07-merge-rule-") as tmp:
            result = _validate(_write_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not present in rules.json", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)


def SOURCE_KEYS_FALLBACK(doc: dict):
    return doc["bindings"].keys()


def _count_by_key(doc: dict):
    counts: dict = {}
    for key, entry in _flatten(doc):
        counts[key] = counts.get(key, 0) + 1
    return counts.items()


if __name__ == "__main__":
    unittest.main()
