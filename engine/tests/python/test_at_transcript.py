# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# RE-I2 acceptance tests: a real-AT session without a structured transcript is
# a story, not evidence. These tests exercise scripts/at_transcript.py only.
# Everything is confined to a fresh /tmp sandbox; no AT is run, no network is
# opened, no corpus or other agent's file is touched and no claim is made.

from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import at_transcript as at  # noqa: E402

LABEL = "NO MEASUREMENT — NOT PROVEN"


def valid_transcript() -> dict:
    """A shape-valid *fixture*. It records no session and proves no outcome."""
    return {
        "session_id": "AT-SESSION-0001",
        "seat": "S3",
        "tool": "NVDA",
        "version": "1.0",
        "task_id": "T1",
        "spoken_phrases": [
            "Catalogue, heading level one",
            "Find a catalogued entry and two findings",
        ],
        "navigation_steps": ["focus moved to search", "activated results link"],
        "result": {
            "unaided_completion": True,
            "sighted_help_needed": False,
            "verdict": "CONFIRMED",
        },
        "reviewer": [
            {
                "reviewer_id": "R1",
                "independent_of_author": True,
                "verdict": "CONFIRMED",
            },
            {
                "reviewer_id": "R2",
                "independent_of_author": False,
                "verdict": "CONFIRMED",
            },
        ],
        "measurement_status": LABEL,
    }


class AtTranscriptAcceptance(unittest.TestCase):
    """Closed schema, role-only identity, timestamp refusal, exit 0/1/2."""

    def setUp(self) -> None:
        parent = Path("/tmp/opencode")
        root = parent if parent.is_dir() else None
        self.tmp = Path(tempfile.mkdtemp(prefix="hux-at-test-", dir=root))
        self.source = self.tmp / "transcript.json"
        self.report = self.tmp / "report.json"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, data: dict) -> Path:
        self.source.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return self.source

    def invoke(self, *args: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = at.main(["at-transcript", "--file", str(self.source), *args])
        return code, out.getvalue(), err.getvalue()

    # -- valid fixture ------------------------------------------------------
    def test_valid_fixture_passes_and_writes_report(self) -> None:
        self.write(valid_transcript())
        code, out, err = self.invoke("--report", str(self.report))
        self.assertEqual((code, err), (0, ""))
        self.assertIn(LABEL, out)
        self.assertIn("VERDICT: VALID", out)
        payload = json.loads(self.report.read_text(encoding="utf-8"))
        self.assertTrue(payload["valid"])
        self.assertEqual(payload["error_count"], 0)
        self.assertFalse(payload["gate"])
        self.assertFalse(payload["at_execution"])
        self.assertEqual(payload["claim"], "none")
        self.assertEqual(payload["label"], LABEL)
        self.assertEqual(payload["counts"]["reviewers"], 2)
        self.assertEqual(payload["counts"]["independent_reviewers"], 1)

    # -- invalid: missing field ---------------------------------------------
    def test_missing_field_fails(self) -> None:
        for field in ("reviewer", "result", "spoken_phrases", "measurement_status"):
            with self.subTest(field=field):
                data = valid_transcript()
                del data[field]
                self.write(data)
                code, out, err = self.invoke()
                self.assertEqual(code, 1)
                self.assertIn("INVALID", err)
                self.assertIn(field, err)
                self.assertIn(LABEL, out)

    # -- invalid: fabricated names ------------------------------------------
    def test_fabricated_name_rejected(self) -> None:
        data = valid_transcript()
        data["seat"] = "Alice Example"  # a person is not a seat
        self.write(data)
        code, _, err = self.invoke()
        self.assertEqual(code, 1)
        self.assertIn("seat", err)
        self.assertIn("person name", err)

        data = valid_transcript()
        data["participant_name"] = "Bob"  # extra name-shaped field
        self.write(data)
        code, _, err = self.invoke()
        self.assertEqual(code, 1)
        self.assertIn("unexpected field", err)

        data = valid_transcript()
        data["reviewer"][0]["reviewer_id"] = "Carol"  # reviewers are role labels
        self.write(data)
        code, _, err = self.invoke()
        self.assertEqual(code, 1)
        self.assertIn("reviewer_id", err)

    # -- invalid: timestamps-as-evidence ------------------------------------
    def test_timestamp_as_evidence_rejected(self) -> None:
        data = valid_transcript()
        data["recorded_at"] = "2026-11-29T10:04:00Z"
        self.write(data)
        code, _, err = self.invoke()
        self.assertEqual(code, 1)
        self.assertIn("timestamp-as-evidence", err)

        data = valid_transcript()
        data["spoken_phrases"][0] = "At 10:04 the link was announced"
        self.write(data)
        code, _, err = self.invoke()
        self.assertEqual(code, 1)
        self.assertIn("timestamp-as-evidence", err)

    # -- invalid: reviewer confirmation -------------------------------------
    def test_reviewer_confirmation_required(self) -> None:
        cases = {
            "none": [],
            "one": [valid_transcript()["reviewer"][0]],
            "no independent": [
                {
                    "reviewer_id": "R1",
                    "independent_of_author": False,
                    "verdict": "CONFIRMED",
                },
                {
                    "reviewer_id": "R2",
                    "independent_of_author": False,
                    "verdict": "CONFIRMED",
                },
            ],
            "blank verdict": [
                {
                    "reviewer_id": "R1",
                    "independent_of_author": True,
                    "verdict": "",
                },
                valid_transcript()["reviewer"][1],
            ],
        }
        for name, reviewers in cases.items():
            with self.subTest(case=name):
                data = valid_transcript()
                data["reviewer"] = reviewers
                self.write(data)
                code, _, err = self.invoke()
                self.assertEqual(code, 1)
                self.assertIn("reviewer", err)

    # -- invalid: closed schema on scalars ----------------------------------
    def test_allowlists_and_literal_enforced(self) -> None:
        changes = (
            ("tool", "Magic AT"),
            ("seat", "S6"),
            ("task_id", "T9"),
            ("version", "2026-11-29"),
            ("measurement_status", "MEASURED — PROVEN"),
            ("session_id", "alice@example.com"),
        )
        for field, value in changes:
            with self.subTest(field=field):
                data = valid_transcript()
                data[field] = value
                self.write(data)
                code, _, err = self.invoke()
                self.assertEqual(code, 1, field)
                self.assertIn(field, err)

    # -- input errors: exit 2 -----------------------------------------------
    def test_bad_input_exits_two(self) -> None:
        missing = self.tmp / "absent.json"
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = at.main(["at-transcript", "--file", str(missing)])
        self.assertEqual(code, 2)
        self.assertIn("FAIL-INPUT", err.getvalue())
        self.assertIn(LABEL, err.getvalue())

        self.source.write_text("not json at all", encoding="utf-8")
        self.assertEqual(self.invoke()[0], 2)

        self.source.write_text(
            '{"session_id":"A1","session_id":"A2"}', encoding="utf-8"
        )
        self.assertEqual(self.invoke()[0], 2)

        self.write(valid_transcript())
        bad_report = self.tmp / "missing-dir" / "report.json"
        self.assertEqual(self.invoke("--report", str(bad_report))[0], 2)
        self.assertEqual(self.invoke("--report", str(self.source))[0], 2)

        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            with self.assertRaises(SystemExit) as caught:
                at.main(["at-transcript"])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn(LABEL, err.getvalue())

    # -- both CLI forms agree -----------------------------------------------
    def test_cli_token_and_bare_form_agree(self) -> None:
        self.write(valid_transcript())
        codes = []
        for args in (
            ["at-transcript", "--file", str(self.source)],
            ["--file", str(self.source)],
        ):
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                codes.append(at.main(args))
            self.assertIn(LABEL, out.getvalue())
        self.assertEqual(codes, [0, 0])


if __name__ == "__main__":
    unittest.main()
