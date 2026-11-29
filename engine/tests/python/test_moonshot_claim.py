# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-09-20261129
# NOT PROVEN — advisory evidence, not a gate.
#
# M-09 gate for `hux prereg` / `hux claim-gate` (M-05). Offline, deterministic,
# stdlib only. Every preregistration field must be present and EMPTY, all seats
# NOT RUN. The gatekeeper must refuse on missing fields, on a synthetic row and
# even on a fabricated complete claim under a fabricated GREEN gate record: no
# score, no ratio, no before/after value is ever computed or printed. No human
# participant is constructed by this test.

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
HUX = ROOT / "scripts" / "hux.py"
INCOMPLETE = ROOT / "evidence" / "claims" / "sample-incomplete.json"
SYNTHETIC = ROOT / "evidence" / "claims" / "sample-complete-synthetic.json"
LABEL = "NOT PROVEN — advisory, not a measurement"
BANNER = "NOT PROVEN — advisory evidence, not a measurement and not a gate"
PATTERNS = {
    "p1": "calm-completion",
    "p2": "honest-wait",
    "p3": "consent-symmetry",
    "p4": "blameless-error-recovery",
    "p5": "competence-adaptive-depth-dial",
}
MEASUREMENT_FIELDS = (
    "named_metric",
    "baseline.value",
    "baseline.n",
    "baseline.observation_window",
    "baseline.instrument",
    "after.value",
    "after.n",
    "formula_applied",
    "ceiling",
    "independent_re_audit.verdict",
    "independent_re_audit.date",
    "unsampled_unmeasured_components",
)
SEATS = ("S1", "S2", "S3", "S4", "S5")
# The refusal text itself says "no numeric result, ratio, count or outcome
# emitted", so those words are not usable as absence checks. These tokens are
# never emitted by the gatekeeper in any voice.
RESULT_TOKENS = (
    "score",
    "effect size",
    "100\u00d7",
    "wow",
    "validated",
    "certified",
    "participant",
    "baseline value =",
    "after value =",
    "delta",
)
_MISSING = object()


def _run(*args: Any) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(HUX), *[str(arg) for arg in args]],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=str(ROOT),
    )


def _get(obj: Any, dotted: str) -> Any:
    cur = obj
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return _MISSING
        cur = cur[part]
    return cur


def _assert_no_score(test: unittest.TestCase, text: str) -> None:
    low = text.casefold()
    for token in RESULT_TOKENS:
        test.assertNotIn(token, low, "gatekeeper emitted a result token: " + token)
    test.assertIsNone(re.search(r"\b\d+(?:\.\d+)?\s*%", text), "no percentage result")
    test.assertIsNone(re.search(r"\bn\s*=\s*\d+", text), "no sample count result")


class MoonshotClaimTest(unittest.TestCase):
    def test_prereg_emits_every_field_empty_for_all_five_patterns(self) -> None:
        for pattern, name in PATTERNS.items():
            with self.subTest(pattern=pattern):
                result = _run("prereg", "--pattern", pattern, "--format", "json")
                self.assertEqual(result.returncode, 0, result.stderr)
                payload = json.loads(result.stdout)
                self.assertEqual(payload["tool"], "hux_prereg")
                self.assertEqual(payload["version"], "0.1.0")
                self.assertEqual(payload["pattern"], pattern)
                self.assertEqual(payload["pattern_name"], name)
                self.assertEqual(payload["label"], LABEL)
                self.assertEqual(payload["stamp"], BANNER)
                self.assertEqual(payload["status"], "NOT PROVEN")
                self.assertEqual(
                    list(payload["measurement_field_paths"]), list(MEASUREMENT_FIELDS)
                )
                for path in MEASUREMENT_FIELDS:
                    value = _get(payload["measurement"], path)
                    self.assertIn(value, ("", []), (pattern, path, value))
                for gate in payload["eligibility_gates"].values():
                    self.assertEqual(gate["evidence_from_raw_logs"], "")
                    self.assertTrue(gate["formula_rule"])
                    self.assertTrue(gate["eligibility_condition"])
                self.assertEqual(
                    payload["readiness"]["seats"], {seat: "NOT RUN" for seat in SEATS}
                )
                self.assertIn("GATE-1", payload["readiness"]["note"])

    def test_prereg_text_is_empty_not_placeholder(self) -> None:
        result = _run("prereg", "--pattern", "p1", "--format", "text")
        self.assertEqual(result.returncode, 0, result.stderr)
        for path in MEASUREMENT_FIELDS:
            self.assertIn(f"{path}: (EMPTY)", result.stdout)
        self.assertIn("S1=NOT RUN", result.stdout)
        self.assertIn(BANNER, result.stdout)
        for token in ("effect size", "100\u00d7", "wow", "validated", "certified"):
            self.assertNotIn(token, result.stdout.casefold())

    def test_unknown_pattern_is_refused(self) -> None:
        result = _run("prereg", "--pattern", "p6", "--format", "json")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("FAIL-INPUT", result.stderr)
        self.assertIn(BANNER, result.stderr)

    def test_incomplete_claim_refuses_and_names_every_missing_field(self) -> None:
        for fmt in ("text", "json"):
            with self.subTest(format=fmt):
                result = _run("claim-gate", "--claim", INCOMPLETE, "--format", fmt)
                self.assertEqual(result.returncode, 2)
                _assert_no_score(self, result.stdout)
                if fmt == "text":
                    for path in MEASUREMENT_FIELDS:
                        self.assertIn(path, result.stdout)
                    self.assertIn("verdict: NOT PROVEN", result.stdout)
                    for seat in SEATS:
                        self.assertIn(f"{seat}=NOT RUN", result.stdout)
                    self.assertIn(BANNER, result.stdout)
                else:
                    payload = json.loads(result.stdout)
                    self.assertEqual(payload["verdict"], "NOT PROVEN")
                    self.assertIs(payload["admitted"], False)
                    self.assertEqual(
                        payload["missing_fields"], list(MEASUREMENT_FIELDS)
                    )
                    self.assertEqual(
                        payload["seats"], {seat: "NOT RUN" for seat in SEATS}
                    )
                    self.assertEqual(payload["stamp"], BANNER)

    def test_complete_synthetic_claim_is_refused_not_admitted(self) -> None:
        result = _run("claim-gate", "--claim", SYNTHETIC, "--format", "json")
        self.assertEqual(result.returncode, 2)
        _assert_no_score(self, result.stdout)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["verdict"], "NOT PROVEN")
        self.assertIs(payload["admitted"], False)
        self.assertEqual(payload["seats"], {seat: "NOT RUN" for seat in SEATS})
        joined = " ".join(payload["reasons"]).casefold()
        self.assertIn("synthetic", joined)
        self.assertIn("fixture", joined)
        self.assertIn("not human data", joined)
        self.assertIn("gate-1 not green", joined)
        self.assertNotIn("M09-FILLED-METRIC", result.stdout)

    def test_absent_claim_file_refuses(self) -> None:
        result = _run(
            "claim-gate",
            "--claim",
            ROOT / "evidence" / "claims" / "does-not-exist.json",
            "--format",
            "text",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("claim file absent", result.stdout)
        self.assertIn("verdict: NOT PROVEN", result.stdout)
        _assert_no_score(self, result.stdout)

    def test_fabricated_complete_claim_under_fake_green_gate_still_refuses(
        self,
    ) -> None:
        """Negative control: neither a filled claim nor a fake gate record admits."""
        marker = "M09-FILLED-METRIC"
        record: dict[str, Any] = {
            "claim": {
                "named_metric": marker,
                "baseline": {
                    "value": "filled",
                    "n": "filled",
                    "observation_window": "filled",
                    "instrument": "filled",
                },
                "after": {"value": "filled", "n": "filled"},
                "formula_applied": "filled",
                "ceiling": "filled",
                "independent_re_audit": {"verdict": "filled", "date": "filled"},
                "unsampled_unmeasured_components": ["filled"],
            }
        }
        with tempfile.TemporaryDirectory(prefix="m09-claim-") as tmp:
            sandbox = Path(tmp)
            claim_path = sandbox / "claim.json"
            claim_path.write_text(json.dumps(record), encoding="utf-8")
            gate_root = sandbox / "root"
            gate_root.mkdir()
            status = gate_root / "HUMANUXUI Vault" / "40-OPERATIONS"
            status.mkdir(parents=True)
            (status / "GATE-STATUS.md").write_text(
                "# Local gate record fixture\nCURRENT: GATE-1 GREEN (fabricated for negative control)\n",
                encoding="utf-8",
            )

            result = _run(
                "claim-gate",
                "--claim",
                claim_path,
                "--root",
                gate_root,
                "--format",
                "json",
            )
            self.assertEqual(result.returncode, 2, "no fail-open path exists")
            payload = json.loads(result.stdout)
            self.assertEqual(payload["verdict"], "NOT PROVEN")
            self.assertIs(payload["admitted"], False)
            self.assertEqual(payload["missing_fields"], [])
            joined = " ".join(payload["reasons"])
            self.assertIn("raw logs", joined)
            self.assertIn("non-author human sign-off", joined)
            self.assertNotIn(marker, result.stdout, "claim values are never echoed")
            _assert_no_score(self, result.stdout)


if __name__ == "__main__":
    unittest.main()
