# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# RE-I4 incorporation checks for scripts/hux_variance.py. Offline, deterministic,
# stdlib only. The mechanism comes from Lighthouse's run-to-run variability
# documentation: one green run proves nothing, report min/max/spread.
#
#   https://github.com/GoogleChrome/lighthouse
#   https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md
#
# No network, credential, git operation, corpus edit or gate claim.

from __future__ import annotations

import json
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "scripts"
TOOL = SCRIPTS / "hux_variance.py"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import hux_variance as variance  # noqa: E402  (path set up above, stdlib only)

STAMP = "NOT PROVEN — advisory, no certification from volatility"
SOURCE_URL = "https://github.com/GoogleChrome/lighthouse"
SOURCE_DOC_URL = (
    "https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md"
)
TMP_PARENT = "/tmp/opencode" if Path("/tmp/opencode").is_dir() else None


def _tmpdir() -> tempfile.TemporaryDirectory[str]:
    return tempfile.TemporaryDirectory(prefix="hux-re-i4-", dir=TMP_PARENT)


def _cli(*extra: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(TOOL), *extra],
        capture_output=True,
        text=True,
        timeout=120,
    )


def _harmless_command() -> str:
    """A read-only check: print one integer, no files, no network."""
    return shlex.quote(sys.executable) + " -c 'print(1)'"


def _stub(
    codes: list[int], durations: list[float]
) -> tuple[variance.Runner, list[list[str]]]:
    """Deterministic runner: canned exits and durations, never a real clock."""
    calls: list[list[str]] = []

    def runner(tokens: list[str]) -> tuple[int, float]:
        index = len(calls)
        calls.append(list(tokens))
        return codes[index], durations[index]

    return runner, calls


class ProvenanceTest(unittest.TestCase):
    def test_source_urls_and_stamp_are_in_the_script_header(self) -> None:
        header = TOOL.read_text(encoding="utf-8")[:4000]
        self.assertIn(SOURCE_URL, header)
        self.assertIn(SOURCE_DOC_URL, header)
        self.assertIn(STAMP, header)

    def test_no_shell_is_used_and_no_network_module_is_imported(self) -> None:
        source = TOOL.read_text(encoding="utf-8")
        self.assertIn("shell=False", source)
        for module in ("import socket", "import urllib", "import requests"):
            self.assertNotIn(module, source)


class CommandGuardTest(unittest.TestCase):
    def test_destructive_and_network_commands_are_refused(self) -> None:
        refused = (
            "rm -rf /tmp/opencode/victim",
            "git push origin main",
            "curl https://example.com",
            "python3 -c 'import urllib.request; urllib.request.urlopen(\"http://x\")'",
        )
        for command in refused:
            with self.subTest(command=command):
                with self.assertRaises(variance.CommandRefused):
                    variance.validate_command(command)

    def test_read_only_command_tokenises_without_a_shell(self) -> None:
        tokens = variance.validate_command("python3 /tmp/tool.py --root /tmp/opencode")
        self.assertEqual(tokens, ["python3", "/tmp/tool.py", "--root", "/tmp/opencode"])

    def test_write_git_subcommands_are_refused_but_read_only_ones_pass(self) -> None:
        with self.assertRaises(variance.CommandRefused):
            variance.validate_command("git commit -m test")
        self.assertEqual(
            variance.validate_command("git status --short"),
            ["git", "status", "--short"],
        )

    def test_cli_denial_exits_2_with_stamp(self) -> None:
        result = _cli("variance", "--command", "curl https://example.com")
        self.assertEqual(result.returncode, variance.EXIT_INPUT)
        self.assertIn(STAMP, result.stderr)
        self.assertIn("refused", result.stderr)

    def test_bad_run_count_exits_2(self) -> None:
        for runs in ("1", "0", "not-a-number"):
            with self.subTest(runs=runs):
                result = _cli(
                    "variance", "--command", _harmless_command(), "--runs", runs
                )
                self.assertEqual(result.returncode, variance.EXIT_INPUT)
                self.assertIn(STAMP, result.stderr)

    def test_report_into_corpus_is_refused(self) -> None:
        result = _cli(
            "variance",
            "--command",
            _harmless_command(),
            "--report",
            str(ROOT / "research" / "hux-variance.json"),
        )
        self.assertEqual(result.returncode, variance.EXIT_INPUT)
        self.assertIn("--report refuses to write into corpus", result.stderr)


class DeterministicVarianceTest(unittest.TestCase):
    def test_collect_uses_the_stub_N_times_and_forwards_tokens(self) -> None:
        runner, calls = _stub([0] * 5, [0.010] * 5)
        tokens = ["python3", "-c", "print(1)"]
        records = variance.collect(tokens, 5, runner=runner)
        self.assertEqual(len(records), 5)
        self.assertEqual(len(calls), 5)
        self.assertEqual(calls[0], tokens)
        self.assertEqual([record.index for record in records], [1, 2, 3, 4, 5])

    def test_agreement_gives_exit_0_and_reportable_spread(self) -> None:
        records = variance.collect(
            ["python3", "-c", "print(1)"], 5, runner=_stub([0] * 5, [0.010] * 5)[0]
        )
        payload = variance.summarize(records)
        self.assertEqual(payload["cli_exit"], variance.EXIT_AGREE)
        self.assertEqual(payload["verdict"], "AGREE")
        self.assertEqual(payload["agreement"]["all_agree"], True)
        codes = payload["exit_code_summary"]
        durations = payload["duration_summary"]
        assert isinstance(codes, dict) and isinstance(durations, dict)
        self.assertEqual(codes["min"], 0)
        self.assertEqual(codes["max"], 0)
        self.assertEqual(codes["spread"], 0)
        self.assertEqual(durations["min_s"], 0.010)
        self.assertEqual(durations["max_s"], 0.010)
        self.assertEqual(durations["spread_s"], 0.0)
        self.assertEqual(payload["banner"], STAMP)

    def test_exit_code_variance_gives_exit_1(self) -> None:
        records = variance.collect(
            ["python3", "-c", "print(1)"],
            5,
            runner=_stub([0, 0, 1, 0, 0], [0.01] * 5)[0],
        )
        payload = variance.summarize(records)
        self.assertEqual(payload["cli_exit"], variance.EXIT_VARIANCE)
        self.assertEqual(payload["verdict"], "VARIANCE DETECTED")
        codes = payload["exit_code_summary"]
        assert isinstance(codes, dict)
        self.assertEqual(codes["spread"], 1)

    def test_timing_outlier_above_declared_tolerance_gives_exit_1(self) -> None:
        runner, _ = _stub([0] * 5, [0.010, 0.012, 0.011, 0.009, 2.000])
        records = variance.collect(["python3", "-c", "print(1)"], 5, runner=runner)
        payload = variance.summarize(records)
        self.assertEqual(payload["cli_exit"], variance.EXIT_VARIANCE)
        durations = payload["duration_summary"]
        assert isinstance(durations, dict)
        self.assertEqual(durations["spread_s"], 1.991)
        self.assertIn("max(", durations["tolerance_rule"])


class CliTest(unittest.TestCase):
    def test_real_harmless_command_is_repeated_and_report_is_stamped(self) -> None:
        with _tmpdir() as tmp:
            report = Path(tmp) / "variance.json"
            result = _cli(
                "variance",
                "--command",
                _harmless_command(),
                "--runs",
                "3",
                "--report",
                str(report),
            )
            self.assertEqual(result.returncode, variance.EXIT_AGREE, result.stderr)
            self.assertGreaterEqual(result.stdout.count(STAMP), 2)
            self.assertIn("verdict: AGREE", result.stdout)
            self.assertTrue(report.is_file())
            payload = json.loads(report.read_text(encoding="utf-8"))
            self.assertEqual(payload["banner"], STAMP)
            self.assertEqual(payload["source_url"], SOURCE_URL)
            self.assertEqual(payload["runs"], 3)
            self.assertEqual(payload["exit_code_summary"]["distinct"], [0])
            self.assertEqual(len(payload["records"]), 3)
            for record in payload["records"]:
                self.assertIn("duration_s", record)
                self.assertIn("exit_code", record)


if __name__ == "__main__":
    unittest.main()
