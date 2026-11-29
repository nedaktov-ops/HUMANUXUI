# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# X-4 gate for scripts/hux_sbom.py (CycloneDX-lite licence inventory).
# Offline, deterministic, stdlib only. Sandbox roots live in a temporary
# directory; the real repository is only ever read, never written.

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "scripts"
TOOL = SCRIPTS / "hux_sbom.py"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import hux_sbom as sbom  # noqa: E402  (path set up above, stdlib only)

STAMP = "NOT PROVEN — advisory, not a certification"
HEADER = (
    "owner_repo,asset_class,licence,spdx_status,blocked,ship,"
    "source_url,evidence_note,verification_date"
)
VALID_DEP5 = (
    "Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/\n"
    "Upstream-Name: HUMANUXUI\n"
    "Source: https://github.com/nedaktov-ops/HUMANUXUI\n"
    "\n"
    "Files: *.pyc\n"
    "Copyright: 2026 HUMANUXUI Project Contributors\n"
    "License: CC0-1.0\n"
)
_TMP_PARENT = "/tmp/opencode" if Path("/tmp/opencode").is_dir() else None


def _cli(root: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(TOOL), "sbom", "--root", str(root), *extra],
        capture_output=True,
        text=True,
        timeout=60,
    )


def _fixture(
    tmp: str,
    rows: list[str],
    *,
    header: str = HEADER,
    license_texts: tuple[str, ...] = ("MIT.txt",),
    dep5: str = VALID_DEP5,
) -> Path:
    root = Path(tmp)
    licenses = root / "LICENSES"
    licenses.mkdir()
    for name in license_texts:
        (licenses / name).write_text("canonical licence text\n", encoding="utf-8")
    evidence = root / "evidence"
    evidence.mkdir()
    (evidence / "licence-inventory.csv").write_text(
        "# skeleton fixture\n" + header + "\n" + "\n".join(rows) + "\n",
        encoding="utf-8",
    )
    reuse = root / ".reuse"
    reuse.mkdir()
    (reuse / "dep5").write_text(dep5, encoding="utf-8")
    return root


def _row(
    name: str,
    *,
    asset_class: str = "code",
    licence: str = "MIT",
    status: str = "VERIFIED",
    blocked: str = "NO",
    ship: str = "no",
    note: str = "fixture row",
) -> str:
    return (
        f"{name},{asset_class},{licence},{status},{blocked},{ship},"
        f"https://github.com/{name},{note},2026-11-29"
    )


class SbomCountsTest(unittest.TestCase):
    def test_real_inventory_counts_and_component_fields(self) -> None:
        result = _cli(ROOT, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(
            payload["counts"],
            {
                "components": 1566,  # 2026-11-29: licence census labels all 1,566 catalogue rows
                "license_texts": 4,
                "dep5_stanzas": 1,
                "violations": 0,
            },
        )
        self.assertEqual(len(payload["components"]), 1566)
        self.assertEqual(
            payload["license_texts"],
            ["Apache-2.0", "CC-BY-SA-4.0", "CC0-1.0", "MIT"],
        )
        for component in payload["components"]:
            for key in ("name", "licence_id", "source_lane"):
                self.assertIn(key, component)
            self.assertTrue(component["name"])
            self.assertTrue(component["source_lane"])
        by_name = {item["name"]: item for item in payload["components"]}
        self.assertEqual(by_name["jspsych/jsPsych"]["licence_id"], "MIT")
        # 2026-11-29: licence census (derived overlay) records the verified SPDX ID.
        self.assertEqual(by_name["tauri-apps/tauri"]["licence_id"], "Apache-2.0")
        self.assertEqual(by_name["open-webui/open-webui"]["licence_id"], "NOASSERTION")
        self.assertEqual(by_name["open-webui/open-webui"]["source_lane"], "code")
        # 2026-11-29: derived census classifies this repo in the code lane.
        self.assertEqual(by_name["uswds/uswds"]["source_lane"], "code")

    def test_module_counts_match_cli(self) -> None:
        payload, code = sbom.build_report(ROOT)
        self.assertEqual(code, 0)
        self.assertEqual(payload["counts"]["components"], 1566)


class SbomViolationTest(unittest.TestCase):
    def test_blocked_row_marked_ship_yes_exits_1(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-blocked-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(
                tmp,
                [
                    _row(
                        "fixture/blocked",
                        status="NOASSERTION",
                        blocked="BLOCKED",
                        ship="yes",
                    ),
                    _row("fixture/clean", ship="yes"),
                ],
            )
            result = _cli(root, "--format", "json")
            self.assertEqual(result.returncode, 1, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["counts"]["violations"], 1)
            self.assertEqual(payload["violations"][0]["name"], "fixture/blocked")
            self.assertEqual(
                payload["status"], "BLOCKED/source-available row marked ship=yes"
            )

    def test_source_available_row_without_blocked_flag_exits_1(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-fauxpen-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(
                tmp,
                [
                    _row(
                        "fixture/fauxpen",
                        licence="LicenseRef-Faux (SSPL source-available)",
                        status="DECLARED_UNVERIFIED",
                        blocked="NO",
                        ship="yes",
                    )
                ],
            )
            result = _cli(root, "--format", "json")
            self.assertEqual(result.returncode, 1, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["counts"]["violations"], 1)
            self.assertEqual(payload["components"][0]["licence_id"], "NOASSERTION")

    def test_clean_inventory_exits_0(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-clean-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(
                tmp,
                [
                    _row("fixture/cleared", ship="yes"),
                    _row(
                        "fixture/review", status="DECLARED_UNVERIFIED", blocked="REVIEW"
                    ),
                    _row("fixture/study", status="NOASSERTION", blocked="BLOCKED"),
                ],
            )
            result = _cli(root, "--format", "json")
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["counts"]["violations"], 0)


class SbomStampTest(unittest.TestCase):
    def test_stamp_in_text_json_and_report_file(self) -> None:
        text_result = _cli(ROOT, "--format", "text")
        self.assertEqual(text_result.returncode, 0, text_result.stderr)
        self.assertEqual(text_result.stdout.count(STAMP), 2)
        self.assertIn("COMPONENT | name=jspsych/jsPsych", text_result.stdout)

        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-report-", dir=_TMP_PARENT
        ) as tmp:
            report = Path(tmp) / "sbom.json"
            json_result = _cli(ROOT, "--format", "json", "--report", str(report))
            self.assertEqual(json_result.returncode, 0, json_result.stderr)
            payload = json.loads(json_result.stdout)
            self.assertEqual(payload["label"], STAMP)
            self.assertEqual(payload["stamp"], STAMP)
            self.assertEqual(report.read_text(encoding="utf-8"), json_result.stdout)

    def test_source_urls_are_cited_in_report_metadata(self) -> None:
        payload, _ = sbom.build_report(ROOT)
        urls = [tool["url"] for tool in payload["metadata"]["tools"]]
        self.assertIn("https://github.com/aboutcode-org/scancode-toolkit", urls)
        self.assertIn("https://github.com/licensee/licensee", urls)


class SbomBadInputTest(unittest.TestCase):
    def test_missing_root_exits_2(self) -> None:
        result = _cli(Path("/nonexistent/x4-sbom-root"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("ERROR", result.stderr)
        self.assertNotIn("COMPONENT", result.stdout)

    def test_invalid_blocked_domain_exits_2(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-badrow-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(tmp, [_row("fixture/bad", blocked="MAYBE")])
            result = _cli(root)
            self.assertEqual(result.returncode, 2)
            self.assertIn("ERROR", result.stderr)
            self.assertIn("blocked=", result.stderr)

    def test_missing_header_column_exits_2(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-badhdr-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(
                tmp,
                ["fixture/row,code,MIT,VERIFIED,NO,no,https://x,fixture,2026-11-29"],
                header=HEADER.replace(",ship,", ","),
            )
            result = _cli(root)
            self.assertEqual(result.returncode, 2)
            self.assertIn("missing columns: ship", result.stderr)

    def test_malformed_dep5_exits_2(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-baddep5-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(
                tmp,
                [_row("fixture/ok")],
                dep5=VALID_DEP5.replace("License: CC0-1.0\n", ""),
            )
            result = _cli(root)
            self.assertEqual(result.returncode, 2)
            self.assertIn("missing field: License", result.stderr)

    def test_no_license_texts_exits_2(self) -> None:
        with tempfile.TemporaryDirectory(
            prefix="x4-sbom-nolic-", dir=_TMP_PARENT
        ) as tmp:
            root = _fixture(tmp, [_row("fixture/ok")], license_texts=())
            result = _cli(root)
            self.assertEqual(result.returncode, 2)
            self.assertIn("no LICENSES/*.txt", result.stderr)


if __name__ == "__main__":
    unittest.main()
