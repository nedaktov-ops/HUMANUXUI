# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-09-20261129
# NOT PROVEN — advisory evidence, not a gate.
#
# M-09 gate for `hux foundry` (M-01). Offline, deterministic, stdlib only.
# Positive contracts must pass; a verbatim banned primitive name, an unresolved
# finding id and forbidden claim language must each make the SAME check exit 2.
# The corrupted fixture is copied into a private temp sandbox — canon, evidence
# map and shipped fixtures are never edited. No measurement, no outcome claim.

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
PY_ROOT = ROOT / "engine" / "python"
HUX = ROOT / "scripts" / "hux.py"
FIXTURES = ROOT / "tools" / "fixtures" / "foundry"
POSITIVE = FIXTURES / "positive.json"
NEGATIVE = FIXTURES / "negative-verbatim.json"
SEED = 20261129
STAMP = "NOT PROVEN — advisory, not a validated outcome"
BANNED_NAMES = frozenset(
    {
        "verifiedCompletion",
        "honestProgress",
        "symmetricConsent",
        "blamelessError",
        "adaptiveDepth",
    }
)
FORBIDDEN_TOKENS = (
    "wow",
    "100×",
    "100x",
    "holy shit",
    "unseen-before",
    "unseen before",
    "novel",
    "impressive",
    "certified",
    "accessible",
    "conformance",
    "validated outcome",
)
NEGATION = "not a validated outcome"
CLAIM_FIELDS = (
    "name",
    "transplant_statement",
    "mechanism",
    "anti_pattern_avoided",
    "falsifiable_control",
    "acceptance_test",
)
REQUIRED_FIELDS = (
    "id",
    "name",
    "source_domains",
    "finding_ids",
    "transplant_statement",
    "mechanism",
    "anti_pattern_avoided",
    "falsifiable_control",
    "acceptance_test",
    "guardrail_ids",
    "stamp",
)
CONTROL_ARMS = (
    "optimistic-done",
    "timer-driven",
    "asymmetric-consent",
    "person-blame",
    "fixed-depth-no-fade",
)


def _run(*args: Any) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(HUX), *[str(arg) for arg in args]],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=str(ROOT),
    )


def _engine() -> Any:
    if str(PY_ROOT) not in sys.path:
        sys.path.insert(0, str(PY_ROOT))
    import hux_engine

    return hux_engine


def _ban_free(text: str) -> bool:
    lowered = text.casefold().replace(NEGATION, "")
    return not any(token in lowered for token in FORBIDDEN_TOKENS)


class MoonshotFoundryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.engine = _engine()

    def test_generation_is_seed_deterministic_and_contract_valid(self) -> None:
        first = _run(
            "foundry",
            "--root",
            ROOT,
            "--seed",
            SEED,
            "--check-contracts",
            "--format",
            "json",
        )
        second = _run(
            "foundry",
            "--root",
            ROOT,
            "--seed",
            SEED,
            "--check-contracts",
            "--format",
            "json",
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(
            first.stdout, second.stdout, "same seed must emit identical bytes"
        )

        payload = json.loads(first.stdout)
        self.assertEqual(payload["stamp"], STAMP)
        self.assertEqual(payload["version"], "0.1.0")
        self.assertEqual(payload["seed"], SEED)
        self.assertEqual(payload["mode"], "generate")
        self.assertGreaterEqual(payload["contract_count"], 3)
        self.assertIs(payload["inputs"]["read_only"], True)
        self.assertTrue(payload["check"]["performed"])
        self.assertIn(NEGATION, payload["check"]["result"])
        self.assertGreaterEqual(payload["check"]["ids_re_resolved"], 9)

        for position, contract in enumerate(payload["contracts"]):
            with self.subTest(contract=position):
                for field in REQUIRED_FIELDS:
                    self.assertIn(field, contract, (position, field))
                self.assertNotIn(contract["name"], BANNED_NAMES)
                ids = contract["finding_ids"]
                self.assertGreaterEqual(len(ids), 3)
                resolved = {
                    row["id"] for row in self.engine.findings_for_ids(ids, root=ROOT)
                }
                self.assertEqual(resolved, set(ids), "every cited id resolves in canon")
                self.assertGreaterEqual(len(set(contract["source_domains"])), 3)
                for field in CLAIM_FIELDS:
                    self.assertTrue(contract[field].strip(), (position, field))
                    self.assertTrue(_ban_free(contract[field]), (position, field))
                self.assertIn("Negative control:", contract["falsifiable_control"])
                self.assertIn("unrun", contract["acceptance_test"])
                self.assertEqual(contract["stamp"], STAMP)
        controls = [
            "optimistic-done",
            "timer-driven",
            "asymmetric-consent",
            "person-blame",
            "fixed-depth-no-fade",
        ]
        emitted = [c["falsifiable_control"] for c in payload["contracts"]]
        self.assertTrue(
            any(any(arm in text for arm in controls) for text in emitted),
            "a seeded negative control is named in each candidate",
        )
        self.assertEqual(len(CONTROL_ARMS), 5)

    def test_positive_fixture_passes_and_verbatim_name_fails(self) -> None:
        positive = _run(
            "foundry",
            "--root",
            ROOT,
            "--seed",
            SEED,
            "--fixture",
            POSITIVE,
            "--expect-contracts",
            3,
            "--format",
            "text",
        )
        self.assertEqual(positive.returncode, 0, positive.stderr)
        self.assertIn(STAMP, positive.stdout)
        self.assertIn("contracts=3", positive.stdout)
        self.assertIn("mode=fixture", positive.stdout)

        negative = _run(
            "foundry",
            "--root",
            ROOT,
            "--seed",
            SEED,
            "--fixture",
            NEGATIVE,
            "--format",
            "text",
        )
        self.assertEqual(negative.returncode, 2)
        self.assertEqual(negative.stdout, "", "refusal emits no contract output")
        self.assertIn("REFUSED", negative.stderr)
        self.assertIn("verifiedCompletion", negative.stderr)
        self.assertIn(STAMP, negative.stderr)

    def test_corrupted_fixture_cannot_go_green(self) -> None:
        """Same path, same gate: clean passes, corruption makes it exit 2."""
        clean = json.loads(POSITIVE.read_text(encoding="utf-8"))
        self.assertEqual(clean["fixture"], "positive")

        with tempfile.TemporaryDirectory(prefix="m09-foundry-") as tmp:
            fixture = Path(tmp) / "contracts.json"

            def write(doc: dict) -> None:
                fixture.write_text(
                    json.dumps(doc, ensure_ascii=False), encoding="utf-8"
                )

            def gate() -> subprocess.CompletedProcess[str]:
                return _run(
                    "foundry",
                    "--root",
                    ROOT,
                    "--seed",
                    SEED,
                    "--fixture",
                    fixture,
                    "--format",
                    "text",
                )

            write(clean)
            baseline = gate()
            self.assertEqual(baseline.returncode, 0, baseline.stderr)  # green first

            unresolved = json.loads(json.dumps(clean))
            unresolved["contracts"][0]["finding_ids"][0] = "P99-F99"
            write(unresolved)
            bad_id = gate()
            self.assertEqual(bad_id.returncode, 2, "unresolved id must fail closed")
            self.assertEqual(bad_id.stdout, "")
            self.assertIn("unresolved", bad_id.stderr)

            claim = json.loads(json.dumps(clean))
            claim["contracts"][1]["mechanism"] += " wow"
            write(claim)
            bad_claim = gate()
            self.assertEqual(bad_claim.returncode, 2, "claim token must fail closed")
            self.assertEqual(bad_claim.stdout, "")
            self.assertIn("forbidden claim language", bad_claim.stderr)

            shutil.copyfile(POSITIVE, fixture)
            restored = gate()
            self.assertEqual(restored.returncode, 0, restored.stderr)

    def test_missing_fixture_is_refused_not_defaulted(self) -> None:
        result = _run(
            "foundry",
            "--root",
            ROOT,
            "--seed",
            SEED,
            "--fixture",
            ROOT / "tools" / "fixtures" / "foundry" / "does-not-exist.json",
            "--format",
            "json",
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("ERROR:", result.stderr)
        self.assertIn(STAMP, result.stderr)


if __name__ == "__main__":
    unittest.main()
