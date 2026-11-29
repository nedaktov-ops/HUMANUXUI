#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_infer.py — local-inference gatekeeper: prove local, or refuse.

CUSTOM RECIPE RE-I5. This command inspects *only the local environment* for
(1) an explicitly configured local model path and (2) a local inference
runtime executable. It reports a configuration-presence verdict; it never runs
inference, never downloads a model, never calls an API and never reads a
credential. There is no cloud fallback branch in this program, and no
environment variable can turn one on: ``cloud_fallback`` is always false.

Mechanisms incorporated from the two cited on-device runtimes (URLs cited as
required; mechanism summaries are from the repositories' public descriptions
and were NOT re-fetched in this pass — the restriction forbids network use):

  * https://github.com/huggingface/transformers.js
    Runs Transformer models in JavaScript through ONNX Runtime Web (WASM /
    WebGPU). Its durable mechanism is an explicitly configured local model
    directory plus a setting that disallows remote models, so loading fails
    rather than quietly fetching weights from a host. We keep the *rule*
    (explicit local path + refusal when absent); we do not import the library,
    run a model or touch a network backend.

  * https://github.com/alphacep/vosk-api
    Offline speech recognition: a recogniser is built from a model directory
    that must already exist on disk, and decoding happens in-process via the
    native library / the local ``vosk-transcriber`` CLI. We keep the *rule*
    (model must be present locally before any work starts); we do not import
    the library, run a recogniser or fetch a model.

Hard rules, enforced by construction:
  * stdlib only, read-only: os.environ for the two named config keys,
    pathlib for existence checks, shutil.which for executables;
  * no socket, no HTTP client, no subprocess, no git, no credential read;
  * every output path carries the stamp below; the verdict is advisory,
    is not a measurement and does not certify that inference works.

Exit codes (part of the interface):
    0  model path and runtime both configured and present (configuration only)
    1  not ready (model or runtime missing/unset) — refusal, never a fallback
    2  bad input (missing --check, bad --format, bad --root, unknown flag)

An optional leading "infer" token is accepted so the command reads as
``hux infer --check`` without editing hux.py (another agent's file).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parent.parent

#: Required banner. A denial of proof, not a claim that inference succeeded.
BANNER = "NOT PROVEN — advisory, no inference run"

SOURCE_URLS: tuple[str, ...] = (
    "https://github.com/huggingface/transformers.js",
    "https://github.com/alphacep/vosk-api",
)

MODEL_ENV = "HUX_LOCAL_MODEL"
RUNTIME_ENV = "HUX_LOCAL_RUNTIME"

#: Specific local inference executables only — a generic interpreter such as
#: `node` is deliberately NOT on this list, because finding one would not
#: establish that any inference runtime is installed.
LOCAL_RUNTIME_NAMES: tuple[str, ...] = (
    "ollama",
    "llama-cli",
    "llama-server",
    "vosk-transcriber",
)

EXIT_READY = 0
EXIT_NOT_READY = 1
EXIT_INPUT = 2


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries the banner."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(BANNER, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux infer --check",
        description=(
            "Check local model + runtime presence; refuse otherwise. " + BANNER
        ),
    )
    parser.add_argument(
        "--check",
        action="store_true",
        required=True,
        help="run the local-presence check (the only action)",
    )
    parser.add_argument(
        "--root",
        default=None,
        help=(
            "project root (default: this project root); a relative "
            "HUX_LOCAL_MODEL path resolves against it"
        ),
    )
    parser.add_argument(
        "--format",
        choices=("json", "text"),
        default="text",
        help="stdout representation (default: text)",
    )
    return parser


def _resolve_root(raw: str | None) -> Path:
    """Validate --root; a bad root is input error, never a silent default."""
    candidate = ROOT if raw is None else Path(raw)
    try:
        resolved = candidate.expanduser().resolve()
    except (OSError, RuntimeError) as exc:
        raise ValueError("cannot resolve --root %r: %s" % (raw, exc)) from None
    if not resolved.is_dir():
        raise ValueError("--root is not an existing directory: %s" % resolved)
    return resolved


def _local_model(root: Path) -> dict[str, Any]:
    """Read ONLY the HUX_LOCAL_MODEL config key; check that the path exists."""
    raw = os.environ.get(MODEL_ENV, "")
    value = raw.strip() if isinstance(raw, str) else ""
    configured = bool(value)
    path: Path | None = None
    present = False
    kind: str | None = None
    if configured:
        path = Path(value).expanduser()
        if not path.is_absolute():
            path = root / path
        present = path.exists()
        kind = "directory" if path.is_dir() else "file" if path.is_file() else None
    return {
        "env": MODEL_ENV,
        "configured": configured,
        "path": str(path) if path is not None else None,
        "present": present,
        "kind": kind,
    }


def _local_runtime() -> dict[str, Any]:
    """Find a local runtime executable; explicit config is never overridden."""
    raw = os.environ.get(RUNTIME_ENV, "")
    name = raw.strip() if isinstance(raw, str) else ""
    explicit = bool(name)
    source = RUNTIME_ENV if explicit else "PATH allow-list"
    located: str | None = None
    selected: str | None = None
    candidates = [name] if explicit else list(LOCAL_RUNTIME_NAMES)
    for candidate in candidates:
        located = shutil.which(candidate)
        if located is not None:
            selected = candidate
            break
    return {
        "env": RUNTIME_ENV,
        "source": source,
        "candidate": selected if selected is not None else (name if explicit else None),
        "allow_list": list(LOCAL_RUNTIME_NAMES),
        "present": located is not None,
        "path": located,
    }


def _verdict(root: Path) -> dict[str, Any]:
    """Assemble the envelope. No I/O beyond existence and executable lookup."""
    model = _local_model(root)
    runtime = _local_runtime()
    local_ready = bool(model["configured"] and model["present"] and runtime["present"])
    return {
        "banner": BANNER,
        "command": "hux infer --check",
        "local_ready": local_ready,
        "cloud_fallback": False,
        "inference_run": False,
        "credentials_read": False,
        "network_call": False,
        "git_access": False,
        "root": str(root),
        "model": model,
        "runtime": runtime,
        "verdict": (
            "LOCAL READY (configuration presence only)"
            if local_ready
            else "NOT READY — no local model/runtime; refuse, do not fall back"
        ),
        "note": (
            "Presence of a configured local path and a local executable is not "
            "proof that inference works. Nothing was run, fetched or measured."
        ),
        "sources": list(SOURCE_URLS),
    }


def _emit_json(payload: dict[str, Any]) -> None:
    # sort_keys keeps the envelope byte-stable; no timestamp, no host, no user.
    sys.stdout.write(json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False))
    sys.stdout.write("\n")


def _emit_text(payload: dict[str, Any]) -> None:
    model = payload["model"]
    runtime = payload["runtime"]
    print(BANNER)
    print("[hux infer] configuration-presence check; no inference was run")
    print(
        "[hux infer] local_ready=%s cloud_fallback=false"
        % str(payload["local_ready"]).lower()
    )
    print(
        "[hux infer] model: env=%s configured=%s present=%s path=%s"
        % (
            model["env"],
            str(model["configured"]).lower(),
            str(model["present"]).lower(),
            model["path"],
        )
    )
    print(
        "[hux infer] runtime: source=%s present=%s path=%s"
        % (
            runtime["source"],
            str(runtime["present"]).lower(),
            runtime["path"],
        )
    )
    print("[hux infer] verdict: %s" % payload["verdict"])
    print("[hux infer] credentials_read=false network_call=false git_access=false")
    print(BANNER)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(BANNER, file=sys.stderr)
    return EXIT_INPUT


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    # Read as "hux infer --check" without modifying another agent's hux.py.
    if args_list and args_list[0] == "infer":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    try:
        root = _resolve_root(args.root)
    except ValueError as exc:
        return _error(str(exc))

    payload = _verdict(root)
    if args.format == "json":
        _emit_json(payload)
    else:
        _emit_text(payload)
    return EXIT_READY if payload["local_ready"] else EXIT_NOT_READY


if __name__ == "__main__":
    sys.exit(main())
