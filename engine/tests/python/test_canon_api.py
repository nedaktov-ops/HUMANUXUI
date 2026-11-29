# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# E-07 gate for E-02 (stdlib canon query API). Offline, deterministic.
# The only root override below is an isolated temporary sandbox that tests
# fail-closed behaviour; it never relaxes a check on the real canon.

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY_ROOT = ROOT / "engine" / "python"
if str(PY_ROOT) not in sys.path:
    sys.path.insert(0, str(PY_ROOT))

import hux_engine as h  # noqa: E402  (path set up above, stdlib only)
from hux_engine.canon import CanonError  # noqa: E402


class CanonApiTest(unittest.TestCase):
    def test_frozen_counts_and_not_proven_label(self) -> None:
        stats = h.stats()
        self.assertEqual(stats["findings"], 627)
        self.assertEqual(stats["repos"], 1566)
        self.assertEqual(h.canon_counts(), {"findings": 627, "repos": 1566})
        self.assertTrue(stats["label"].startswith("NOT PROVEN"))
        self.assertEqual(h.__version__, "0.1.0")

    def test_deterministic_id_order_and_fresh_copies(self) -> None:
        findings = h.load_findings()
        repos = h.load_repos()
        ids = [row["id"] for row in findings]
        self.assertEqual(ids, sorted(ids))
        self.assertEqual(len(ids), 627)
        self.assertEqual(
            [row["id"] for row in repos], sorted(row["id"] for row in repos)
        )
        self.assertEqual(len(repos), 1566)

        hits = h.search_findings(verb="act", confidence="HIGH")
        self.assertEqual(hits, sorted(hits, key=lambda row: row["id"]))
        self.assertTrue(hits)
        # Callers receive fresh copies: mutating one result cannot rewrite the canon.
        findings[0]["id"] = "MUTATED"
        self.assertNotEqual(h.load_findings()[0]["id"], "MUTATED")

    def test_unknown_id_is_omitted_never_invented(self) -> None:
        self.assertIsNone(h.get_finding("missing-id"))
        self.assertEqual(h.get_finding("P18-F01")["id"], "P18-F01")
        resolved = h.findings_for_ids(["P01-F01", "missing-id"])
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["id"], "P01-F01")
        self.assertEqual(h.findings_for_ids(["missing-id"]), [])
        with self.assertRaises(CanonError):
            h.search_findings(verb="not-a-ratified-verb")

    def test_sandbox_count_drift_fails_closed(self) -> None:
        # Isolated sandbox only: proves the gate rejects a corrupted canon
        # fixture instead of reusing a cached green result (cache is keyed by root).
        with tempfile.TemporaryDirectory(prefix="e07-canon-") as tmp:
            sandbox = Path(tmp)
            shutil.copytree(ROOT / "canon" / "data", sandbox / "canon" / "data")
            shutil.copytree(ROOT / "canon" / "schemas", sandbox / "canon" / "schemas")
            findings_path = sandbox / "canon" / "data" / "findings.jsonl"
            lines = findings_path.read_text(encoding="utf-8").splitlines()
            findings_path.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
            with self.assertRaises(CanonError):
                h.load_findings(sandbox)


if __name__ == "__main__":
    unittest.main()
