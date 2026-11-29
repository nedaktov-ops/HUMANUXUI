# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# E-07 gate for E-06 (evidence map). Offline, deterministic. Mutated maps are
# written only to isolated temporary sandboxes; the canon and the real map are
# never edited. The rules.json cross-check is asserted as ENFORCED.

from __future__ import annotations

import copy
import json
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


def _write_sandbox_map(tmp: Path, doc: dict) -> Path:
    path = tmp / "evidence-map.json"
    path.write_text(
        json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return path


class EvidenceMapTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.doc = json.loads(MAP.read_text(encoding="utf-8"))

    def test_real_map_passes_with_enforced_rules_crosscheck(self) -> None:
        result = _validate(MAP)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ENFORCED", result.stdout)
        self.assertIn("rule-ID keys checked:", result.stdout)
        self.assertIn("E-06 evidence map OK", result.stdout)
        self.assertIn("NOT PROVEN", result.stdout)

    def test_unresolved_finding_id_is_rejected(self) -> None:
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["verifiedCompletion"][0]["finding_id"] = "P99-F99"
        with tempfile.TemporaryDirectory(prefix="e07-map-unresolved-") as tmp:
            result = _validate(_write_sandbox_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unresolved finding_id", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_unknown_rule_binding_rejected_against_rules_json(self) -> None:
        doc = copy.deepcopy(self.doc)
        rule_key = next(key for key in doc["bindings"] if key.startswith("DP-"))
        doc["bindings"]["DP-E07-UNKNOWN"] = copy.deepcopy(doc["bindings"][rule_key])
        with tempfile.TemporaryDirectory(prefix="e07-map-rule-") as tmp:
            result = _validate(_write_sandbox_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not present in rules.json", result.stderr)
        self.assertIn("E-06 FAIL", result.stderr)

    def test_forbidden_claim_token_in_a_binding_is_rejected(self) -> None:
        doc = copy.deepcopy(self.doc)
        doc["bindings"]["verifiedCompletion"][0]["note"] = "certified by review"
        with tempfile.TemporaryDirectory(prefix="e07-map-claim-") as tmp:
            result = _validate(_write_sandbox_map(Path(tmp), doc))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("forbidden token", result.stderr)


if __name__ == "__main__":
    unittest.main()
