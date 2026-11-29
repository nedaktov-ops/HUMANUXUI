# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# RE-I5 incorporation checks. Offline, deterministic, stdlib-only. These tests
# drive the real CLI as a subprocess with stubbed environment and PATH, so a
# local pass cannot come from any machine-specific install. The central proof:
# cloud credentials never appear as a pass and cloud_fallback is always false.
# Nothing here is a gate or a claim.

from __future__ import annotations

import ast
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
INFER = ROOT / "scripts" / "hux_infer.py"

BANNER = "NOT PROVEN — advisory, no inference run"
SOURCE_URLS = (
    "https://github.com/huggingface/transformers.js",
    "https://github.com/alphacep/vosk-api",
)

# Stubbed only. No real credential is read, printed, or sent anywhere.
CLOUD_ENV_KEYS = (
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "GOOGLE_GENERATIVE_AI_API_KEY",
    "AI_GATEWAY_API_KEY",
    "HUGGINGFACEHUB_API_TOKEN",
    "AWS_ACCESS_KEY_ID",
    "AWS_SECRET_ACCESS_KEY",
)

ALLOWED_IMPORTS = {
    "__future__",
    "argparse",
    "json",
    "os",
    "shutil",
    "sys",
    "pathlib",
    "typing",
}


def _tmpdir() -> tempfile.TemporaryDirectory[str]:
    preferred = Path("/tmp/opencode")
    parent = str(preferred) if preferred.is_dir() else None
    return tempfile.TemporaryDirectory(prefix="hux-i5-", dir=parent)


def _fixture(tmp: str) -> tuple[Path, Path]:
    root = Path(tmp) / "root"
    root.mkdir()
    bin_dir = Path(tmp) / "bin"
    bin_dir.mkdir()
    return root, bin_dir


def _exe(bin_dir: Path, name: str) -> Path:
    path = bin_dir / name
    path.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    path.chmod(0o755)
    return path


def _env(
    bin_dir: Path,
    *,
    model: str | None = None,
    runtime: str | None = None,
    cloud: bool = False,
) -> dict[str, str]:
    env = {"PATH": str(bin_dir), "HOME": str(bin_dir)}
    if model is not None:
        env["HUX_LOCAL_MODEL"] = model
    if runtime is not None:
        env["HUX_LOCAL_RUNTIME"] = runtime
    if cloud:
        for key in CLOUD_ENV_KEYS:
            env[key] = "stub-not-a-real-credential"
    return env


def _run(args: list[str], env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(INFER), "infer", *args],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        cwd=str(ROOT),
    )


def _no_cloud_pass(
    test: unittest.TestCase, result: subprocess.CompletedProcess[str]
) -> None:
    text = result.stdout + "\n" + result.stderr
    test.assertNotIn('"cloud_fallback": true', text)
    test.assertNotIn("cloud_fallback=true", text)
    test.assertNotIn("PASS", text.upper())


def _payload(test: unittest.TestCase, result: subprocess.CompletedProcess[str]) -> dict:
    test.assertIn(result.returncode, (0, 1), result.stderr)
    data = json.loads(result.stdout)
    test.assertIsInstance(data, dict)
    return data


class ProvenanceTest(unittest.TestCase):
    def test_both_source_urls_and_stamp_are_in_the_header(self) -> None:
        header = INFER.read_text(encoding="utf-8")[:4000]
        for url in SOURCE_URLS:
            with self.subTest(url=url):
                self.assertIn(url, header)
        self.assertIn(BANNER, header)

    def test_stdlib_only_no_network_or_subprocess_imports(self) -> None:
        tree = ast.parse(INFER.read_text(encoding="utf-8"))
        roots: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                roots.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                roots.add(node.module.split(".")[0])
        self.assertTrue(roots)
        self.assertLessEqual(roots, ALLOWED_IMPORTS)
        for banned in ("socket", "urllib", "http", "requests", "httpx", "subprocess"):
            self.assertNotIn(banned, roots)


class VerdictTest(unittest.TestCase):
    def test_ready_when_model_and_runtime_are_present(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            model = root / "models" / "tiny"
            model.mkdir(parents=True)
            runtime = _exe(bin_dir, "local-runner")
            result = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(bin_dir, model=str(model), runtime=str(runtime)),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = _payload(self, result)
            self.assertIs(payload["local_ready"], True)
            self.assertIs(payload["cloud_fallback"], False)
            self.assertIs(payload["inference_run"], False)
            self.assertIs(payload["credentials_read"], False)
            self.assertIs(payload["network_call"], False)
            self.assertIs(payload["git_access"], False)
            self.assertEqual(payload["banner"], BANNER)
            self.assertIs(payload["model"]["present"], True)
            self.assertEqual(payload["model"]["kind"], "directory")
            self.assertIs(payload["runtime"]["present"], True)
            self.assertEqual(payload["runtime"]["source"], "HUX_LOCAL_RUNTIME")
            self.assertIn('"cloud_fallback": false', result.stdout)
            _no_cloud_pass(self, result)

    def test_not_ready_when_model_path_does_not_exist(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            runtime = _exe(bin_dir, "local-runner")
            result = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(
                    bin_dir,
                    model=str(root / "models" / "absent"),
                    runtime=str(runtime),
                    cloud=True,
                ),
            )
            self.assertEqual(result.returncode, 1, result.stdout)
            payload = _payload(self, result)
            self.assertIs(payload["local_ready"], False)
            self.assertIs(payload["cloud_fallback"], False)
            self.assertIn("NOT READY", payload["verdict"])
            _no_cloud_pass(self, result)

    def test_cloud_credentials_never_make_a_pass_and_are_ignored(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            plain = _run(
                ["--check", "--root", str(root), "--format", "json"], _env(bin_dir)
            )
            with_cloud = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(bin_dir, cloud=True),
            )
            self.assertEqual(plain.returncode, 1, plain.stdout)
            self.assertEqual(with_cloud.returncode, 1, with_cloud.stdout)
            self.assertEqual(plain.stdout, with_cloud.stdout)
            payload = _payload(self, with_cloud)
            self.assertIs(payload["local_ready"], False)
            self.assertIs(payload["cloud_fallback"], False)
            self.assertIs(payload["credentials_read"], False)
            _no_cloud_pass(self, with_cloud)

    def test_not_ready_when_runtime_is_missing(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            model = root / "model.bin"
            model.write_bytes(b"stub")
            # Empty PATH stub: no allow-listed runtime can be found.
            result = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(bin_dir, model=str(model)),
            )
            self.assertEqual(result.returncode, 1, result.stdout)
            payload = _payload(self, result)
            self.assertIs(payload["local_ready"], False)
            self.assertIs(payload["runtime"]["present"], False)
            self.assertIs(payload["cloud_fallback"], False)
            _no_cloud_pass(self, result)

    def test_explicit_runtime_missing_does_not_fall_back_to_allow_list(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            model = root / "model.bin"
            model.write_bytes(b"stub")
            _exe(bin_dir, "ollama")  # allow-listed, but not the explicit choice
            result = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(bin_dir, model=str(model), runtime="does-not-exist"),
            )
            self.assertEqual(result.returncode, 1, result.stdout)
            payload = _payload(self, result)
            self.assertIs(payload["local_ready"], False)
            self.assertEqual(payload["runtime"]["source"], "HUX_LOCAL_RUNTIME")
            self.assertIs(payload["runtime"]["present"], False)
            _no_cloud_pass(self, result)

    def test_allow_list_runtime_works_without_explicit_env(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            model = root / "model.bin"
            model.write_bytes(b"stub")
            _exe(bin_dir, "vosk-transcriber")
            result = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(bin_dir, model=str(model)),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = _payload(self, result)
            self.assertIs(payload["local_ready"], True)
            self.assertEqual(payload["runtime"]["source"], "PATH allow-list")
            self.assertEqual(payload["runtime"]["candidate"], "vosk-transcriber")
            self.assertIs(payload["cloud_fallback"], False)
            _no_cloud_pass(self, result)

    def test_relative_model_path_resolves_against_root(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            model = root / "models" / "tiny"
            model.mkdir(parents=True)
            runtime = _exe(bin_dir, "local-runner")
            result = _run(
                ["--check", "--root", str(root), "--format", "json"],
                _env(bin_dir, model="models/tiny", runtime=str(runtime)),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = _payload(self, result)
            self.assertEqual(payload["model"]["path"], str(model))
            self.assertIs(payload["local_ready"], True)
            _no_cloud_pass(self, result)

    def test_text_output_carries_stamp_and_never_says_cloud_pass(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            model = root / "model.bin"
            model.write_bytes(b"stub")
            runtime = _exe(bin_dir, "local-runner")
            result = _run(
                ["--check", "--root", str(root)],
                _env(bin_dir, model=str(model), runtime=str(runtime), cloud=True),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(result.stdout.startswith(BANNER))
            self.assertTrue(result.stdout.rstrip().endswith(BANNER))
            self.assertIn("local_ready=true", result.stdout)
            self.assertIn("cloud_fallback=false", result.stdout)
            self.assertIn("credentials_read=false", result.stdout)
            _no_cloud_pass(self, result)


class InputTest(unittest.TestCase):
    def test_bad_input_exits_two_with_stamp(self) -> None:
        with _tmpdir() as tmp:
            root, bin_dir = _fixture(tmp)
            cases = (
                ["--root", str(root)],  # no --check
                ["--check", "--format", "yaml"],
                ["--check", "--root", str(root / "absent")],
                ["--check", "--unknown"],
            )
            for args in cases:
                with self.subTest(args=args):
                    result = _run(args, _env(bin_dir))
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertIn(BANNER, result.stderr)
                    _no_cloud_pass(self, result)


if __name__ == "__main__":
    unittest.main()
