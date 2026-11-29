# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# X-5 acceptance tests for the zero-identifiers ledger. Every write goes to a
# fresh /tmp sandbox root; the project's evidence/ledger.jsonl is never created,
# no network is opened and no measurement claim is made.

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

import hux_ledger as ledger  # noqa: E402

TMP_PARENT = Path("/tmp/opencode")
EVENTS = (
    "opt_out",
    "consent_withdrawn",
    "disclosure_shown",
    "setting_changed",
    "cancellation",
)
FORBIDDEN_KEYS = (
    "ip",
    "user_id",
    "session_id",
    "timestamp",
    "date",
    "time",
    "ua",
    "referrer",
    "visitor",
    "email",
    "free_text",
    "name",
)


class LedgerAcceptance(unittest.TestCase):
    """Allowlist, identifier invariant, deterministic aggregation, exit 2."""

    def setUp(self) -> None:
        parent = TMP_PARENT if TMP_PARENT.is_dir() else None
        self.tmp = Path(tempfile.mkdtemp(prefix="hux-ledger-test-", dir=parent))
        self.ledger = self.tmp / "evidence" / "ledger.jsonl"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def invoke(self, *args: str) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ledger.main(["ledger", "--root", str(self.tmp), *args])
        return code, out.getvalue(), err.getvalue()

    def lines(self) -> list[str]:
        return self.ledger.read_text(encoding="utf-8").splitlines()

    def test_allowlist_enforced_before_any_write(self) -> None:
        # Bad event: no ledger file at all.
        for bad in ("not_an_event", "Opt_Out", "", "opt_out ", "consent-withdrawn"):
            code, out, err = self.invoke(bad)
            self.assertEqual(code, 2, bad)
            self.assertIn("FAIL-INPUT", err)
            self.assertFalse(self.ledger.exists(), bad)
            self.assertEqual(out, "")

        # Every listed event is accepted, exactly once per invocation.
        for event in EVENTS:
            code, out, err = self.invoke(event)
            self.assertEqual(code, 0, event)
            self.assertEqual(err, "")
            self.assertIn(ledger.LABEL, out)
        self.assertEqual(len(self.lines()), len(EVENTS))
        for line in self.lines():
            self.assertEqual(json.loads(line)["count"], 1)

        # A bad event after a valid ledger appends nothing.
        before = self.ledger.read_bytes()
        code, _, _ = self.invoke("bogus")
        self.assertEqual(code, 2)
        self.assertEqual(self.ledger.read_bytes(), before)

    def test_no_identifier_invariant_on_written_lines_and_poisoned_input(self) -> None:
        for event in ("opt_out", "consent_withdrawn", "opt_out"):
            self.assertEqual(self.invoke(event)[0], 0)
        raw = self.ledger.read_text(encoding="utf-8")
        self.assertEqual(len(raw.splitlines()), 3)

        for line in raw.splitlines():
            record = json.loads(line)
            self.assertEqual(frozenset(record), frozenset(("event", "count", "schema")))
            self.assertIn(record["event"], EVENTS)
            self.assertEqual(record["count"], 1)
            self.assertEqual(record["schema"], ledger.SCHEMA)
            for key in FORBIDDEN_KEYS:
                self.assertNotIn(key, record)

        for token in (
            "user_id",
            "session_id",
            "timestamp",
            "visitor",
            "fingerprint",
            "alice@example.com",
            "192.0.2.1",
            "2026-",
        ):
            self.assertNotIn(token, raw.lower())

        # A ledger smuggled in with an identifier is refused; its value is not
        # echoed to stdout or stderr.
        secret = "alice@example.com"
        self.ledger.write_text(
            json.dumps(
                {
                    "event": "opt_out",
                    "count": 1,
                    "schema": ledger.SCHEMA,
                    "user_id": secret,
                },
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        code, out, err = self.invoke("--report")
        self.assertEqual(code, 2)
        self.assertIn("FAIL-INPUT", err)
        self.assertNotIn(secret, out + err)

    def test_deterministic_aggregation_and_report_sidecar(self) -> None:
        for event in ("cancellation", "opt_out", "opt_out", "disclosure_shown"):
            self.assertEqual(self.invoke(event)[0], 0)

        code1, out1, err1 = self.invoke("--report")
        code2, out2, err2 = self.invoke("--report")
        self.assertEqual((code1, err1), (0, ""))
        self.assertEqual((code2, err2), (0, ""))
        self.assertEqual(out1, out2)
        self.assertIn(ledger.LABEL, out1)
        self.assertIn("total_decisions=4", out1)

        report_file = self.tmp / "summary.json"
        code, out, err = self.invoke("--report", str(report_file))
        self.assertEqual((code, err), (0, ""))
        report = json.loads(report_file.read_text(encoding="utf-8"))
        self.assertEqual(report["label"], ledger.LABEL)
        self.assertEqual(report["claim"], "none")
        self.assertFalse(report["gate"])
        self.assertEqual(
            report["totals"],
            {
                "cancellation": 1,
                "consent_withdrawn": 0,
                "disclosure_shown": 1,
                "opt_out": 2,
                "setting_changed": 0,
            },
        )
        self.assertEqual(report["total_decisions"], 4)
        self.assertIn(ledger.LABEL, out)

        self.assertEqual(self.invoke("setting_changed")[0], 0)
        again = json.loads(report_file.read_text(encoding="utf-8"))
        self.assertEqual(again["totals"]["setting_changed"], 0)  # sidecar is a snapshot
        self.assertIn("setting_changed=1", self.invoke("--report")[1])

    def test_bad_input_exits_two(self) -> None:
        missing_root = self.tmp / "does-not-exist"
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ledger.main(["ledger", "--root", str(missing_root), "opt_out"])
        self.assertEqual(code, 2)
        self.assertIn("FAIL-INPUT", err.getvalue())
        self.assertFalse((missing_root / "evidence" / "ledger.jsonl").exists())

        # Report path validation happens before the append.
        for bad_report in (str(self.tmp), str(self.tmp / "missing" / "r.json")):
            code, _, err = self.invoke("opt_out", "--report", bad_report)
            self.assertEqual(code, 2)
            self.assertIn("FAIL-INPUT", err)
        self.assertFalse(self.ledger.exists())

        # Corrupt, off-schema and non-integer-count ledgers fail closed.
        poisoned = (
            '{"event":"opt_out","count":1,"schema":"1.0"}\n',  # control: valid
            '{"event":"opt_out","count":99,"schema":"1.0"}\n',
            '{"event":"opt_out","count":"one","schema":"1.0"}\n',
            '{"event":"opt_out","count":1,"schema":"2.0"}\n',
            '{"event":"unknown","count":1,"schema":"1.0"}\n',
            '{"event":"opt_out","count":1,"schema":"1.0"}\n\n',
            "not json at all\n",
        )
        self.ledger.parent.mkdir(parents=True, exist_ok=True)
        for content in poisoned[1:]:
            self.ledger.write_text(content, encoding="utf-8")
            code, out, err = self.invoke("--report")
            self.assertEqual(code, 2, content)
            self.assertIn("FAIL-INPUT", err)
            self.assertEqual(out, "")

        # A symlinked ledger is refused (no indirection to an identifier store).
        self.ledger.unlink()
        outside = self.tmp / "outside.jsonl"
        outside.write_text("", encoding="utf-8")
        self.ledger.symlink_to(outside)
        code, _, err = self.invoke("--report")
        self.assertEqual(code, 2)
        self.assertIn("symlink", err)


if __name__ == "__main__":
    unittest.main()
