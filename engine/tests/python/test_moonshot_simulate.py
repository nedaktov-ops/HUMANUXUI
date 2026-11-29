# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-09-20261129
# NOT PROVEN — advisory evidence, not a gate.
#
# M-09 gate for `hux simulate` (M-07). Offline, deterministic, stdlib only.
# Every emitted row must be labelled SYNTHETIC with the row stamp, no human or
# measurement field may appear, and --as-human must always refuse. A clean
# fixture copy passes; injected human fields, a detection mismatch, a seed
# mismatch and a missing fixture each fail the SAME check. No human is invented.

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
HUX = ROOT / "scripts" / "hux.py"
FIXTURES = ROOT / "tools" / "fixtures" / "synthetic"
SEED = 20261129
STAMP = "NOT PROVEN — synthetic fixture, not human data"
ROW_STAMP = "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
ROW_LABEL = "SYNTHETIC"
CONTROL_ARMS = (
    "optimistic-done",
    "timer-driven",
    "asymmetric-consent",
    "person-blame",
    "fixed-depth-no-fade",
)
FORBIDDEN_KEYS = frozenset(
    {
        "participant_id",
        "participant",
        "seat",
        "name",
        "date_of_birth",
        "quote",
        "score",
        "effect_size",
        "effect",
        "n",
        "sample_size",
    }
)
EMITTED_ROW_KEYS = {
    "fixture_id",
    "label",
    "stamp",
    "seed",
    "expected_detection",
    "detected",
    "match",
}
FORBIDDEN_TEXT = ("participant_id", "date_of_birth", "effect size", "score=", "seat=")


def _run(*args: Any) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(HUX), *[str(arg) for arg in args]],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=str(ROOT),
    )


def _simulate(fixtures: Path, *args: Any) -> subprocess.CompletedProcess[str]:
    return _run(
        "simulate",
        "--root",
        ROOT,
        "--fixtures",
        fixtures,
        "--seed",
        SEED,
        *[str(arg) for arg in args],
    )


def _walk_keys(node: Any) -> set[str]:
    keys: set[str] = set()
    if isinstance(node, dict):
        for key, value in node.items():
            keys.add(str(key))
            keys.update(_walk_keys(value))
    elif isinstance(node, list):
        for item in node:
            keys.update(_walk_keys(item))
    return keys


class MoonshotSimulateTest(unittest.TestCase):
    def test_json_run_labels_every_row_and_emits_no_human_field(self) -> None:
        result = _simulate(FIXTURES, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["stamp"], STAMP)
        self.assertEqual(payload["row_stamp"], ROW_STAMP)
        self.assertEqual(payload["seed"], SEED)
        self.assertEqual(payload["command"], "hux simulate")
        self.assertEqual(payload["mode"], "synthetic-fixture-plumbing")
        self.assertEqual(payload["control_arms"], list(CONTROL_ARMS))
        self.assertEqual(list(payload["inputs"]), ["fixtures", "read_only"])
        self.assertIs(payload["inputs"]["read_only"], True)
        self.assertGreater(len(payload["rows"]), 0)
        for row in payload["rows"]:
            with self.subTest(fixture_id=row["fixture_id"]):
                self.assertEqual(row["label"], ROW_LABEL)
                self.assertEqual(row["stamp"], ROW_STAMP)
                self.assertEqual(row["seed"], SEED)
                self.assertEqual(set(row), EMITTED_ROW_KEYS)
                self.assertIs(row["match"], True)
        detected = {row["detected"] for row in payload["rows"]}
        self.assertEqual(detected, set(CONTROL_ARMS))
        self.assertTrue(payload["detection"]["all_detected"])
        self.assertEqual(payload["detection"]["undetected_count"], 0)
        self.assertIn("fixture arm indices", payload["dispersion"]["subject"])
        self.assertIs(payload["claim_gate_compatible"], False)
        self.assertIn("NOT PROVEN for any human outcome", payload["verdict"])
        all_keys = _walk_keys(payload)
        self.assertFalse(all_keys & FORBIDDEN_KEYS, sorted(all_keys & FORBIDDEN_KEYS))

    def test_run_is_seed_deterministic(self) -> None:
        first = _simulate(FIXTURES, "--format", "json")
        second = _simulate(FIXTURES, "--format", "json")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(
            first.stdout, second.stdout, "same fixture + seed = same bytes"
        )

    def test_text_run_keeps_label_and_never_prints_human_fields(self) -> None:
        result = _simulate(FIXTURES, "--format", "text")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(STAMP, result.stdout)
        self.assertIn("label=SYNTHETIC", result.stdout)
        self.assertIn("stamp=" + ROW_STAMP, result.stdout)
        self.assertIn("claim_gate_compatible=false", result.stdout)
        self.assertIn("NOT PROVEN for any human outcome", result.stdout)
        for token in FORBIDDEN_TEXT:
            self.assertNotIn(token, result.stdout.casefold(), token)
        self.assertNotIn("n =", result.stdout)

    def test_as_human_is_refused_before_any_fixture_read(self) -> None:
        for fixtures in (FIXTURES, ROOT / "tools" / "fixtures" / "does-not-exist"):
            with self.subTest(fixtures=fixtures.name):
                result = _simulate(fixtures, "--as-human", "--format", "text")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "", "no human-facing output")
                self.assertIn("REFUSED", result.stderr)
                self.assertIn("--as-human", result.stderr)
                self.assertIn(STAMP, result.stderr)

    def test_corrupted_fixture_cannot_go_green(self) -> None:
        """Clean copy passes; four independent corruptions fail the same gate."""
        with tempfile.TemporaryDirectory(prefix="m09-simulate-") as tmp:
            base = Path(tmp)

            def fresh() -> Path:
                target = base / ("case-%d" % len(list(base.iterdir())))
                shutil.copytree(FIXTURES, target)
                return target

            clean = fresh()
            baseline = _simulate(clean, "--format", "json")
            self.assertEqual(baseline.returncode, 0, baseline.stderr)  # green first

            def mutate(name: str, change: Any) -> Path:
                target = fresh()
                fixture = target / (name + ".json")
                doc = json.loads(fixture.read_text(encoding="utf-8"))
                change(doc)
                fixture.write_text(
                    json.dumps(doc, ensure_ascii=False), encoding="utf-8"
                )
                return target

            def add_human_key(doc: dict) -> None:
                doc["rows"][0]["participant_id"] = "M09-NEGATIVE-CONTROL"

            def mismatch_detection(doc: dict) -> None:
                doc["rows"][0]["expected_detection"] = "person-blame"

            def mismatch_seed(doc: dict) -> None:
                doc["seed"] = SEED + 1

            cases = (
                ("optimistic-done", add_human_key, "forbidden human/measurement field"),
                ("timer-driven", mismatch_detection, "detection mismatch"),
                ("asymmetric-consent", mismatch_seed, "seed mismatch"),
            )
            for name, change, expected in cases:
                with self.subTest(corruption=expected):
                    result = _simulate(mutate(name, change), "--format", "text")
                    self.assertEqual(result.returncode, 2, expected)
                    self.assertEqual(result.stdout, "", "no partial output on refusal")
                    self.assertIn(expected, result.stderr)
                    self.assertIn(STAMP, result.stderr)

            missing = fresh()
            (missing / "fixed-depth-no-fade.json").unlink()
            absent = _simulate(missing, "--format", "text")
            self.assertEqual(absent.returncode, 2)
            self.assertIn("missing fixture file", absent.stderr)
            self.assertEqual(absent.stdout, "")


if __name__ == "__main__":
    unittest.main()
