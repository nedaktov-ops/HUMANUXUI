# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# RE-I6 incorporation checks. Offline, deterministic, stdlib-only. These tests
# drive the real scripts as subprocesses against /tmp fixtures and assert on
# their bytes and exit codes. Nothing here is a gate and nothing is claimed as
# proven: the tests check the local-only shape and the advisory vocabulary.

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_ID = ROOT / "scripts" / "hux_content_id.py"
OFFLINE_AUDIT = ROOT / "scripts" / "hux_offline_audit.py"
PWA = ROOT / "scripts" / "hux_pwa.py"

CID_STAMP = "NOT PROVEN — advisory, not an archival guarantee"
AUDIT_STAMP = "NOT PROVEN — static offline-shell audit, not an observed offline reload"
PWA_STAMP = "NOT PROVEN — generated offline shell, not a verified PWA"

SOURCE_URLS = (
    "https://github.com/ipfs/kubo",
    "https://github.com/vite-pwa/vite-plugin-pwa",
)


def _tmpdir() -> tempfile.TemporaryDirectory[str]:
    preferred = Path("/tmp/opencode")
    parent = str(preferred) if preferred.is_dir() else None
    return tempfile.TemporaryDirectory(prefix="hux-rei6-", dir=parent)


def _run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        timeout=120,
    )


def _site(tmp: str) -> Path:
    site = Path(tmp) / "site"
    (site / "docs").mkdir(parents=True)
    (site / "index.html").write_text("<html>home</html>\n", encoding="utf-8")
    (site / "docs" / "start-here" / "index.html").parent.mkdir(parents=True)
    (site / "docs" / "start-here" / "index.html").write_text(
        "<html>start</html>\n", encoding="utf-8"
    )
    (site / "notes.txt").write_text("not a page\n", encoding="utf-8")
    return site


def _generated_shell(tmp: str) -> Path:
    """Build the artifact pair with the sibling generator, then return the out dir."""
    out = Path(tmp) / "out"
    result = _run(PWA, "pwa", "--site-dir", str(_site(tmp)), "--out", str(out))
    if result.returncode != 0:
        raise AssertionError("fixture generation failed: %s" % result.stderr)
    return out


class ProvenanceTest(unittest.TestCase):
    def test_both_source_urls_cited_in_both_script_headers(self) -> None:
        for script in (CONTENT_ID, OFFLINE_AUDIT):
            with self.subTest(script=script.name):
                header = script.read_text(encoding="utf-8")[:4000]
                for url in SOURCE_URLS:
                    self.assertIn(url, header)

    def test_neither_script_imports_a_network_or_git_surface(self) -> None:
        banned = ("socket", "urllib", "http.client", "requests", "subprocess", "ftplib")
        for script in (CONTENT_ID, OFFLINE_AUDIT):
            with self.subTest(script=script.name):
                text = script.read_text(encoding="utf-8")
                for token in banned:
                    self.assertNotIn("import " + token, text)
                for invocation in (
                    "import git",
                    "git.Repo",
                    "git init",
                    "git add",
                    "git commit",
                ):
                    self.assertNotIn(invocation, text)


class ContentIdTest(unittest.TestCase):
    def test_known_sha256_vector_and_exact_envelope(self) -> None:
        with _tmpdir() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            (root / "abc.bin").write_bytes(b"abc")  # no trailing newline
            result = _run(CONTENT_ID, "content-id", "abc.bin", "--root", str(root))
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(
                payload,
                {
                    "file": "abc.bin",
                    "bytes": 3,
                    "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
                    "cid_scheme": "hux-sha256-v1",
                    "stamp": CID_STAMP,
                },
            )
            self.assertNotIn(str(root), result.stdout)  # no host path leaks

    def test_streams_large_file_and_counts_bytes(self) -> None:
        with _tmpdir() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            blob = bytes(range(256)) * 6000  # 1.53 MiB, larger than one chunk
            (root / "big.bin").write_bytes(blob)
            result = _run(CONTENT_ID, "big.bin", "--root", str(root))
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["bytes"], len(blob))
            self.assertEqual(payload["sha256"], hashlib.sha256(blob).hexdigest())

    def test_report_matches_stdout_and_runs_are_byte_identical(self) -> None:
        with _tmpdir() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            (root / "note.md").write_text("deterministic bytes\n", encoding="utf-8")
            report = Path(tmp) / "report.json"
            first = _run(
                CONTENT_ID,
                "content-id",
                "note.md",
                "--root",
                str(root),
                "--report",
                str(report),
            )
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(report.read_bytes(), first.stdout.encode("utf-8"))
            second = _run(
                CONTENT_ID,
                "content-id",
                "note.md",
                "--root",
                str(root),
                "--report",
                str(report),
            )
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(second.stdout, first.stdout)
            self.assertEqual(report.read_bytes(), first.stdout.encode("utf-8"))

    def test_rejects_outside_root_and_symlink_escape(self) -> None:
        with _tmpdir() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            outside = Path(tmp) / "outside.txt"
            outside.write_text("secret\n", encoding="utf-8")
            (root / "escape.txt").symlink_to(outside)
            for label, target in (
                ("outside", "../outside.txt"),
                ("symlink", "escape.txt"),
            ):
                with self.subTest(case=label):
                    result = _run(CONTENT_ID, "content-id", target, "--root", str(root))
                    self.assertEqual(result.returncode, 2, result.stdout)
                    self.assertIn("ERROR:", result.stderr)
                    self.assertIn(CID_STAMP, result.stderr)

    def test_input_errors_exit_2_with_stamp(self) -> None:
        with _tmpdir() as tmp:
            root = Path(tmp) / "root"
            root.mkdir()
            (root / "one.txt").write_text("one\n", encoding="utf-8")
            cases = (
                ("missing file", ("content-id", "nope.txt", "--root", str(root))),
                ("directory", ("content-id", ".", "--root", str(root))),
                (
                    "bad root",
                    ("content-id", "one.txt", "--root", str(Path(tmp) / "nope")),
                ),
                (
                    "self overwrite",
                    (
                        "content-id",
                        "one.txt",
                        "--root",
                        str(root),
                        "--report",
                        str(root / "one.txt"),
                    ),
                ),
                ("bad flags", ("content-id", "one.txt", "--no-such-flag")),
            )
            for label, args in cases:
                with self.subTest(case=label):
                    result = _run(CONTENT_ID, *args)
                    self.assertEqual(result.returncode, 2, result.stdout)
                    self.assertIn("ERROR:", result.stderr)
                    self.assertIn(CID_STAMP, result.stderr)


class OfflineAuditTest(unittest.TestCase):
    def test_clean_generated_shell_and_no_mutation(self) -> None:
        with _tmpdir() as tmp:
            out = _generated_shell(tmp)
            before = {p.name: p.read_bytes() for p in out.iterdir() if p.is_file()}
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(out))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(AUDIT_STAMP, result.stdout)
            self.assertIn("RESULT: CLEAN (0 violations)", result.stdout)
            self.assertIn("docs/start-here/index.html", result.stdout)
            self.assertIn("index.html", result.stdout)
            after = {p.name: p.read_bytes() for p in out.iterdir() if p.is_file()}
            self.assertEqual(before, after)  # audit is read-only

    def test_external_url_and_tracking_are_violations(self) -> None:
        with _tmpdir() as tmp:
            out = _generated_shell(tmp)
            worker = out / "sw.js"
            manifest = out / "manifest.webmanifest"
            worker.write_text(
                worker.read_text(encoding="utf-8")
                + "\n/* https://tracker.example/collect */\n",
                encoding="utf-8",
            )
            payload = json.loads(manifest.read_text(encoding="utf-8"))
            payload["x-hux-note"] = "gtag collector"
            manifest.write_text(json.dumps(payload), encoding="utf-8")
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(out))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("VIOLATION", result.stdout)
            self.assertIn("external URL", result.stdout)
            self.assertIn("tracking surface", result.stdout)
            self.assertIn("NOT CLEAN", result.stdout)
            self.assertIn(AUDIT_STAMP, result.stdout)

    def test_protocol_relative_url_is_a_violation(self) -> None:
        with _tmpdir() as tmp:
            out = _generated_shell(tmp)
            manifest = out / "manifest.webmanifest"
            payload = json.loads(manifest.read_text(encoding="utf-8"))
            payload["description"] = "load //cdn.example/a.js"
            manifest.write_text(json.dumps(payload), encoding="utf-8")
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(out))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("external URL", result.stdout)

    def test_non_local_and_non_html_precache_entries(self) -> None:
        with _tmpdir() as tmp:
            out = _generated_shell(tmp)
            worker = out / "sw.js"
            text = worker.read_text(encoding="utf-8")
            bad = [
                "../secret.html",
                "/abs.html",
                "https://cdn.example/a.html",
                "//cdn.example/b.html",
                "note.txt",
                "docs/../index.html",
            ]
            text = re.sub(
                r"var PRECACHE = \[.*?\];",
                "var PRECACHE = %s;" % json.dumps(bad),
                text,
                count=1,
                flags=re.DOTALL,
            )
            worker.write_text(text, encoding="utf-8")
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(out))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertEqual(result.stdout.count("is not a local HTML path"), len(bad))

    def test_malformed_manifest_and_missing_precache_are_violations(self) -> None:
        with _tmpdir() as tmp:
            out = _generated_shell(tmp)
            (out / "manifest.webmanifest").write_text("{not json", encoding="utf-8")
            worker = out / "sw.js"
            text = re.sub(
                r"var PRECACHE = \[.*?\];",
                "var PRECACHE = [];",
                worker.read_text(encoding="utf-8"),
                count=1,
                flags=re.DOTALL,
            )
            worker.write_text(text, encoding="utf-8")
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(out))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("malformed JSON", result.stdout)

            worker.write_text("/* generated worker with no list */\n", encoding="utf-8")
            (out / "manifest.webmanifest").write_text("{}", encoding="utf-8")
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(out))
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("no PRECACHE list found", result.stdout)

    def test_missing_artifacts_and_dir_are_input_errors(self) -> None:
        with _tmpdir() as tmp:
            missing = Path(tmp) / "no-such-dir"
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(missing))
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn(AUDIT_STAMP, result.stderr)

            partial = Path(tmp) / "partial"
            partial.mkdir()
            (partial / "sw.js").write_text("/* empty */\n", encoding="utf-8")
            result = _run(OFFLINE_AUDIT, "offline-audit", "--site-dir", str(partial))
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn("required artifact is missing", result.stderr)

            result = _run(OFFLINE_AUDIT, "offline-audit", "--bad-flag")
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn(AUDIT_STAMP, result.stderr)


if __name__ == "__main__":
    unittest.main()
