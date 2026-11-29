# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# E-07 gate for E-03 (offline CLI audit). Offline, deterministic; invokes the
# real scripts/hux_engine.py wrapper. Root overrides exist only as isolated
# sandbox inputs for the unresolved-citation negative control.

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY_ROOT = ROOT / "engine" / "python"
WRAPPER = ROOT / "scripts" / "hux_engine.py"
FIXTURES = ROOT / "tools" / "fixtures" / "dark_pattern_seeded"
RULES = PY_ROOT / "hux_engine" / "rules.json"


def _env() -> dict[str, str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(PY_ROOT) + (os.pathsep + existing if existing else "")
    return env


def _audit(target: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(WRAPPER), "audit", str(target), *extra],
        capture_output=True,
        text=True,
        env=_env(),
        timeout=120,
    )


class CliAuditTest(unittest.TestCase):
    def test_positive_fixture_exit_1_with_cited_dp_rules_and_stamp(self) -> None:
        result = _audit(FIXTURES / "positive", "--format", "json")
        self.assertEqual(result.returncode, 1, result.stderr)
        payload = json.loads(result.stdout)
        self.assertGreater(payload["finding_count"], 0)
        self.assertEqual(payload["status"], "findings present")
        self.assertTrue(payload["label"].startswith("NOT PROVEN"))
        self.assertIn("NOT PROVEN", result.stdout)
        self.assertTrue(payload["advisory_resolution"])
        self.assertTrue(
            all(item["rule_id"].startswith("DP-") for item in payload["findings"])
        )
        self.assertTrue(all(item["advisory_findings"] for item in payload["findings"]))

    def test_negative_fixture_exit_0_with_zero_findings(self) -> None:
        result = _audit(FIXTURES / "negative", "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["finding_count"], 0)
        self.assertEqual(payload["status"], "no findings")
        self.assertIn("NOT PROVEN", result.stdout)

    def test_missing_path_exit_2(self) -> None:
        result = _audit(Path("/nonexistent/path"), "--format", "json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("ERROR", result.stderr)

    def test_unresolved_advisory_token_is_a_hard_error_exit_2(self) -> None:
        # Isolated sandbox rules file: a bogus citation must fail closed.
        with tempfile.TemporaryDirectory(prefix="e07-rules-") as tmp:
            bad_rules = Path(tmp) / "rules.json"
            data = json.loads(RULES.read_text(encoding="utf-8"))
            data["rules"][0]["source_tokens"] = ["P99-F99"]
            bad_rules.write_text(
                json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            result = _audit(FIXTURES / "negative", "--rules", str(bad_rules))
            self.assertEqual(result.returncode, 2)
            self.assertIn("unresolved advisory finding ID", result.stderr)


if __name__ == "__main__":
    unittest.main()
