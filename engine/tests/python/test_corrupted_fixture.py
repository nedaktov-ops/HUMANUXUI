# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# E-07 corrupted-fixture meta-test. A gate that goes green on a corrupted
# fixture is a liar. The negative fixture is copied to an isolated sandbox;
# first it must pass, then real dark-pattern copy is injected into a file
# labelled EXPECT: NONE and the same gate must reject it. An EXPECT marker by
# itself is only a label, so the corruption injects a real DP-NAG-001 pattern.

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY_ROOT = ROOT / "engine" / "python"
WRAPPER = ROOT / "scripts" / "hux_engine.py"
NEGATIVE_FIXTURE = ROOT / "tools" / "fixtures" / "dark_pattern_seeded" / "negative"


def _audit(target: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(PY_ROOT) + (os.pathsep + existing if existing else "")
    return subprocess.run(
        [
            sys.executable,
            str(WRAPPER),
            "audit",
            str(target),
            "--format",
            "json",
        ],
        capture_output=True,
        text=True,
        env=env,
        timeout=120,
    )


class CorruptedFixtureMetaTest(unittest.TestCase):
    def test_corrupted_negative_fixture_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="e07-corrupt-") as tmp:
            sandbox = Path(tmp)
            negative = sandbox / "negative"
            shutil.copytree(NEGATIVE_FIXTURE, negative)

            baseline = _audit(negative)
            self.assertEqual(baseline.returncode, 0, baseline.stderr)
            self.assertEqual(json.loads(baseline.stdout)["finding_count"], 0)

            target = negative / "clean_prompt.html"
            target.write_text(
                target.read_text(encoding="utf-8")
                + "\n<!-- E-07 corruption: EXPECT: NONE fixture now carries real copy -->\n"
                + "<p>Are you sure you want to leave? We'll miss you.</p>\n",
                encoding="utf-8",
            )

            corrupted = _audit(negative)
            self.assertNotEqual(
                corrupted.returncode,
                0,
                "gate went green on a corrupted fixture — the auditor is a liar",
            )
            payload = json.loads(corrupted.stdout)
            self.assertGreater(payload["finding_count"], 0)
            self.assertIn(
                "DP-NAG-001", {item["rule_id"] for item in payload["findings"]}
            )
            self.assertTrue(payload["label"].startswith("NOT PROVEN"))


if __name__ == "__main__":
    unittest.main()
