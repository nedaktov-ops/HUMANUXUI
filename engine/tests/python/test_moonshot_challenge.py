# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Trace: HUX-BUILD-M-09-20261129
# NOT PROVEN — advisory evidence, not a gate.
#
# M-09 gate for `hux challenge` (M-02). Offline, deterministic, stdlib only.
# A registered §7 claim must resolve only canon rows with verbatim fields; an
# unregistered claim, an unresolved id and ANY --upgrade must exit 2 with no
# stdout. A corrupted register (refs replaced by an invented id) must fail the
# same claim that passed before. No measurement, no status promotion.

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
REGISTERED = ROOT / "tools" / "fixtures" / "challenge" / "registered.json"
LABEL = "NOT PROVEN — advisory evidence, not a gate"
REPORT_REL = Path("psychology-research") / "PSYCHOLOGY-FINAL-REPORT.md"
CORRECTION_SOURCE = "psychology-research/PSYCHOLOGY-FINAL-REPORT.md §7"
CLAIM = "7±2"
FORBIDDEN_ASSERTIONS = ("validated", "certified", "wow", "100×", "disproven")
VERBATIM_FIELDS = (
    "claim",
    "confidence",
    "confidence_note",
    "replication_status",
    "audit_verdict",
    "last_verified",
    "source_provenance",
    "content_hash",
)


def _run(*args: Any) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(HUX), *[str(arg) for arg in args]],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=str(ROOT),
    )


def _challenge(*args: Any) -> subprocess.CompletedProcess[str]:
    return _run("challenge", "--root", ROOT, *[str(arg) for arg in args])


def _canon() -> dict[str, dict[str, Any]]:
    if str(PY_ROOT) not in sys.path:
        sys.path.insert(0, str(PY_ROOT))
    import hux_engine

    return {row["id"]: row for row in hux_engine.canon.load_findings(ROOT)}


def _assert_tool_voice_clean(test: unittest.TestCase, record: dict[str, Any]) -> None:
    """Forbidden assertions are checked in tool-owned fields, not verbatim quotes."""
    for field in ("label", "stamp", "correction_source", "tool", "version", "trace"):
        low = str(record.get(field, "")).casefold()
        for token in FORBIDDEN_ASSERTIONS:
            test.assertNotIn(token, low, (field, token))
    test.assertNotIn("score", record)
    test.assertNotIn("effect_size", record)
    test.assertIs(record.get("upgrade_refused"), False)


class MoonshotChallengeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.canon = _canon()
        cls.fixture = json.loads(REGISTERED.read_text(encoding="utf-8"))

    def test_registered_claim_resolves_only_canon_rows_verbatim(self) -> None:
        result = _challenge("--claim", CLAIM, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        _assert_tool_voice_clean(self, payload)
        self.assertEqual(payload["correction_source"], CORRECTION_SOURCE)
        self.assertEqual(payload["label"], LABEL)
        self.assertEqual(payload["stamp"], LABEL)
        self.assertEqual(payload["query"], {"kind": "claim", "value": CLAIM})
        self.assertTrue(payload["finding_ids"])
        self.assertEqual(payload["finding_ids"], [f["id"] for f in payload["findings"]])
        for finding in payload["findings"]:
            with self.subTest(fid=finding["id"]):
                row = self.canon.get(finding["id"])
                self.assertIsNotNone(row, "no invented id may be printed as real")
                for field in VERBATIM_FIELDS:
                    self.assertEqual(
                        finding[field], row.get(field), (finding["id"], field)
                    )

    def test_text_render_keeps_source_verbatim_and_no_score_field(self) -> None:
        result = _challenge("--claim", "dopamine = pleasure", "--format", "text")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Dopamine = pleasure; design for a dopamine hit", result.stdout)
        self.assertIn("Berridge & Robinson", result.stdout)
        self.assertIn(CORRECTION_SOURCE, result.stdout)
        self.assertIn(
            "finding ids (canon-resolved only): P10-F01, P10-F02", result.stdout
        )
        self.assertIn(LABEL, result.stdout)
        self.assertNotIn("score:", result.stdout)
        self.assertNotIn("effect size:", result.stdout)
        self.assertNotIn("validated", result.stdout.casefold())
        self.assertNotIn("100\u00d7", result.stdout)

    def test_registered_id_resolves_without_upgrade(self) -> None:
        result = _challenge("--id", "P19-F17", "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertIn("P19-F17", payload["finding_ids"])
        self.assertEqual(payload["query"]["kind"], "id")
        self.assertEqual(payload["query"]["value"], "P19-F17")
        _assert_tool_voice_clean(self, payload)

    def test_unregistered_claim_and_unresolved_id_refuse(self) -> None:
        for label, args in (
            ("unregistered claim", ("--claim", "NOT IN REGISTER")),
            ("unresolved id", ("--id", "P99-F99")),
        ):
            with self.subTest(case=label):
                result = _challenge(*args, "--format", "text")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "", "no claim output on refusal")
                self.assertIn("FAIL-INPUT", result.stderr)
                self.assertIn(LABEL, result.stderr)

    def test_upgrade_is_refused_unconditionally(self) -> None:
        for label, source in (
            ("registered id", ("--id", "P19-F17")),
            ("registered claim", ("--claim", CLAIM)),
            ("unregistered claim", ("--claim", "NOT IN REGISTER")),
        ):
            with self.subTest(case=label):
                result = _challenge(*source, "--upgrade", "--format", "text")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "", "no finding is promoted")
                self.assertIn("REFUSED", result.stderr)
                self.assertIn("promote", result.stderr)
                self.assertIn(LABEL, result.stderr)
                self.assertNotIn("P19-F17", result.stdout)

    def test_corrupted_register_cannot_go_green(self) -> None:
        """Same tool/root path: clean register passes, invented refs fail it."""
        report = (ROOT / REPORT_REL).read_text(encoding="utf-8")
        target = '"Interfaces must show no more than 7±2 items"'
        rows = [line for line in report.splitlines() if target in line]
        self.assertEqual(len(rows), 1, "exactly one §7 row for the 7±2 claim")
        original = rows[0]
        self.assertIn("P01-cognitive-architecture.md", original)
        self.assertNotIn("P99-nonexistent.md", original)

        with tempfile.TemporaryDirectory(prefix="m09-challenge-") as tmp:
            sandbox = Path(tmp)
            root = sandbox / "root"
            (root / "psychology-research").mkdir(parents=True)
            shutil.copytree(ROOT / "engine" / "python", root / "engine" / "python")
            shutil.copytree(ROOT / "canon" / "data", root / "canon" / "data")
            shutil.copytree(ROOT / "canon" / "schemas", root / "canon" / "schemas")
            report_path = root / REPORT_REL
            report_path.write_text(report, encoding="utf-8")

            def gate() -> subprocess.CompletedProcess[str]:
                return _run(
                    "challenge",
                    "--root",
                    root,
                    "--claim",
                    CLAIM,
                    "--format",
                    "json",
                )

            clean = gate()
            self.assertEqual(clean.returncode, 0, clean.stderr)  # green first
            self.assertIn("P01-F01", clean.stdout)

            head, middle, _last = original.rpartition("|")
            self.assertTrue(head and middle.strip())
            corrupted_row = head.rpartition("|")[0] + " | `P99-nonexistent.md` f99 |"
            self.assertNotIn("P01-cognitive-architecture.md", corrupted_row)
            corrupted = report.replace(original, corrupted_row)
            self.assertNotEqual(corrupted, report)
            report_path.write_text(corrupted, encoding="utf-8")

            bad = gate()
            self.assertEqual(bad.returncode, 2, "corrupted register must fail closed")
            self.assertEqual(bad.stdout, "", "no invented row may be printed")
            self.assertIn("FAIL-INPUT", bad.stderr)
            self.assertIn(LABEL, bad.stderr)


if __name__ == "__main__":
    unittest.main()
