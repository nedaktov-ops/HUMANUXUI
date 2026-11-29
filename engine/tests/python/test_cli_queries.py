# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# G2 gate for Fleet 1's read-only canon-query CLI. Offline and deterministic:
# invokes the real scripts/hux_engine.py wrapper. Every query output must carry
# the exact NOT PROVEN stamp; audit's 0/1/2 contract must remain byte-unchanged.

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY_ROOT = ROOT / "engine" / "python"
WRAPPER = ROOT / "scripts" / "hux_engine.py"
FIXTURES = ROOT / "tools" / "fixtures" / "dark_pattern_seeded"

STAMP = "NOT PROVEN — advisory evidence, not a gate"


def _env() -> dict[str, str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(PY_ROOT) + (os.pathsep + existing if existing else "")
    return env


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(WRAPPER), *args],
        capture_output=True,
        text=True,
        env=_env(),
        timeout=120,
    )


def _json(result: subprocess.CompletedProcess[str]) -> dict:
    return json.loads(result.stdout)


class CliQueriesTest(unittest.TestCase):
    # -- stats counts -------------------------------------------------------
    def test_stats_counts_and_exact_label(self) -> None:
        result = _run("stats")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = _json(result)
        self.assertEqual(payload["findings"], 627)
        self.assertEqual(payload["repos"], 1566)
        self.assertEqual(payload["label"], STAMP)
        self.assertIn(STAMP, result.stdout)

    # -- find results -------------------------------------------------------
    def test_find_results_are_verbatim_ids_with_stamp(self) -> None:
        result = _run("find", "dark pattern")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(lines[0], STAMP)
        ids = [line.split("\t", 1)[0] for line in lines[1:] if line.strip()]
        self.assertIn("P02-F26", ids)
        self.assertIn("P07-F20", ids)
        self.assertTrue(all("-F" in rid or "-R" in rid for rid in ids))

    # -- filters ------------------------------------------------------------
    def test_findings_filter_verb_and_confidence(self) -> None:
        result = _run(
            "findings", "--verb", "act", "--confidence", "HIGH", "--limit", "5"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = _json(result)
        self.assertEqual(payload["label"], STAMP)
        self.assertGreater(payload["count"], 0)
        for row in payload["rows"]:
            self.assertIn("act", row["verb_tags"])
            self.assertEqual(row["confidence"], "HIGH")

    def test_repos_filter_practice_preserves_weak_labels(self) -> None:
        result = _run("repos", "--practice", "19.2", "--limit", "5")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = _json(result)
        self.assertEqual(payload["label"], STAMP)
        self.assertGreater(payload["count"], 0)
        weak = False
        for row in payload["rows"]:
            self.assertEqual(row["practice"], "19.2")
            if row["audit_verdict"] == "WEAK" and row["link_status"] == "UNVERIFIED":
                weak = True
        self.assertTrue(weak, "verbatim WEAK/UNVERIFIED labels must survive unchanged")

    # -- exit 2: bad input --------------------------------------------------
    def test_bad_verb_is_exit_2_with_stamp(self) -> None:
        result = _run("findings", "--verb", "notaverb")
        self.assertEqual(result.returncode, 2)
        self.assertIn("ERROR", result.stderr)
        self.assertIn(STAMP, result.stderr)

    def test_invalid_path_id_is_exit_2_with_stamp(self) -> None:
        result = _run("path", "999")
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid path id", result.stderr)
        self.assertIn(STAMP, result.stderr)

    # -- exit 3: no matches -------------------------------------------------
    def test_no_match_find_is_exit_3_with_stamp(self) -> None:
        result = _run("find", "zzzzNONEXISTENTneedle12345")
        self.assertEqual(result.returncode, 3)
        self.assertIn("no matches", result.stderr)
        self.assertIn(STAMP, result.stderr)

    def test_no_match_filters_are_exit_3_with_stamp(self) -> None:
        for args in (
            ("findings", "--domain", "NO-SUCH-DOMAIN"),
            ("repos", "--practice", "99.99"),
        ):
            with self.subTest(args=args):
                result = _run(*args)
                self.assertEqual(result.returncode, 3)
                self.assertIn(STAMP, result.stderr)

    # -- stamp on every success output --------------------------------------
    def test_every_query_output_carries_exact_stamp(self) -> None:
        cases = (
            ("stats",),
            ("findings", "--limit", "1"),
            ("repos", "--limit", "1"),
            ("find", "calm"),
            ("path", "19"),
        )
        for args in cases:
            with self.subTest(args=args):
                result = _run(*args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(STAMP, result.stdout)

    # -- audit contract guard -----------------------------------------------
    def test_audit_exit_codes_unchanged(self) -> None:
        self.assertEqual(_run("audit", str(FIXTURES / "negative")).returncode, 0)
        self.assertEqual(_run("audit", str(FIXTURES / "positive")).returncode, 1)
        self.assertEqual(_run("audit", "/nonexistent/path").returncode, 2)


if __name__ == "__main__":
    unittest.main()
