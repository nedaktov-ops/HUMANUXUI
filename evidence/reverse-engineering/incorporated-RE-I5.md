<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporated RE-I5 — local-inference gatekeeper (run on device or refuse)

**UNVALIDATED PROTOTYPE — NOT A CLAIM**

**Status: NOT PROVEN — advisory evidence, not a gate.** This record reports the
behaviour of a new offline checker; it does not validate an AI feature, run
inference, certify a gate, or make any green claim. No network access, git
operation, credential read, corpus edit or edit to another agent's file was
performed. The mechanism summaries below are cited from the named source
repositories' public descriptions; they were **not re-fetched in this pass**
(the restriction forbids network use) and are not claims of verified versions.

## 1. URLs (both source repos cited)

| Source | URL | Role |
| --- | --- | --- |
| Hugging Face Transformers.js | https://github.com/huggingface/transformers.js | On-device inference runtime (JavaScript / ONNX Runtime Web) |
| Alpha Cephei Vosk API | https://github.com/alphacep/vosk-api | On-device speech runtime (native recogniser + local model directory) |

Both URLs are also printed in the tool's own JSON envelope (`sources` field)
and repeated in its header docstring, and are asserted by
`engine/tests/python/test_infer.py::ProvenanceTest`.

## 2. Mechanisms incorporated

### 2.1 Transformers.js — explicit local model path, refuse remote

- Mechanism (summary, not re-fetched): models run through ONNX Runtime Web in
  WASM/WebGPU. The library exposes a configured local model directory and a
  switch to disallow remote models; when local-only is selected, a missing
  model is an error rather than a quiet fetch from a host.
- Durable idea kept: **configuration is explicit and failure is loud.** No
  silently substituted source.
- Not taken: no library import, no model file, no WASM/WASM-path handling, no
  browser cache, no backend initialisation, no inference call.

### 2.2 Vosk API — model on disk before the recogniser exists

- Mechanism (summary, not re-fetched): a recogniser is constructed from a
  model directory that must already be present on disk; decoding runs
  in-process through the native library, with a local `vosk-transcriber` CLI.
  There is no hosted service in the path.
- Durable idea kept: **the model must exist locally before any work begins.**
- Not taken: no speech decoding, no native binding, no CLI invocation, no
  model download.

### 2.3 The rule enforced by this tool

`hux infer --check` inspects only two things:

1. `HUX_LOCAL_MODEL` — an explicitly configured path; the path must exist on
   the local filesystem (relative paths resolve against `--root`).
2. A local inference runtime executable — explicitly named by
   `HUX_LOCAL_RUNTIME`, or found on `PATH` from a short allow-list of specific
   local inference executables. An explicit name that is missing is a refusal;
   it never falls back to a different executable.

`local_ready = model configured AND model present AND runtime present`. There
is no cloud branch: `cloud_fallback` is the literal boolean `false` in every
output, `credentials_read`/`network_call`/`git_access`/`inference_run` are
`false`, and no credential environment variable is read even to test for its
presence. Missing configuration exits 1 (refusal), not a fallback and not a
pass. Every output carries `NOT PROVEN — advisory, no inference run`.

## 3. Code change

| Path | Change |
| --- | --- |
| `scripts/hux_infer.py` | New stdlib-only CLI. Imports: `argparse`, `json`, `os`, `shutil`, `sys`, `pathlib`, `typing`. `--check` required; `--root` and `--format json\|text` optional; optional leading `infer` token so it reads as `hux infer --check` without touching `hux.py`. Exit 0 ready / 1 not ready / 2 bad input. |
| `scripts/hux_infer.py.license` | New REUSE sidecar (`Apache-2.0 OR MIT`), matching the script header. |
| `engine/tests/python/test_infer.py` | New unittest suite: 11 tests, stubbed env and `PATH`, temp dirs under `/tmp/opencode`. Includes an AST assertion that the tool has no network/subprocess imports, and assertions that cloud credentials never change the verdict and never appear as a pass. |
| `evidence/reverse-engineering/incorporated-RE-I5.md` | This record. |

No existing file was edited. `hux.py` (another agent's file) was left untouched.

## 4. Acceptance — raw output (local, offline)

### 4.1 unittest

Command: `python3 -m unittest -v engine.tests.python.test_infer`

```
test_bad_input_exits_two_with_stamp (engine.tests.python.test_infer.InputTest.test_bad_input_exits_two_with_stamp) ... ok
test_both_source_urls_and_stamp_are_in_the_header (engine.tests.python.test_infer.ProvenanceTest.test_both_source_urls_and_stamp_are_in_the_header) ... ok
test_stdlib_only_no_network_or_subprocess_imports (engine.tests.python.test_infer.ProvenanceTest.test_stdlib_only_no_network_or_subprocess_imports) ... ok
test_allow_list_runtime_works_without_explicit_env (engine.tests.python.test_infer.VerdictTest.test_allow_list_runtime_works_without_explicit_env) ... ok
test_cloud_credentials_never_make_a_pass_and_are_ignored (engine.tests.python.test_infer.VerdictTest.test_cloud_credentials_never_make_a_pass_and_are_ignored) ... ok
test_explicit_runtime_missing_does_not_fall_back_to_allow_list (engine.tests.python.test_infer.VerdictTest.test_explicit_runtime_missing_does_not_fall_back_to_allow_list) ... ok
test_not_ready_when_model_path_does_not_exist (engine.tests.python.test_infer.VerdictTest.test_not_ready_when_model_path_does_not_exist) ... ok
test_not_ready_when_runtime_is_missing (engine.tests.python.test_infer.VerdictTest.test_not_ready_when_runtime_is_missing) ... ok
test_ready_when_model_and_runtime_are_present (engine.tests.python.test_infer.VerdictTest.test_ready_when_model_and_runtime_are_present) ... ok
test_relative_model_path_resolves_against_root (engine.tests.python.test_infer.VerdictTest.test_relative_model_path_resolves_against_root) ... ok
test_text_output_carries_stamp_and_never_says_cloud_pass (engine.tests.python.test_infer.VerdictTest.test_text_output_carries_stamp_and_never_says_cloud_pass) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.487s

OK
```

Exit: `0`. (A first run had one failure — the allow-list `candidate` field was
`null`; the field was corrected to report the selected executable, then the
suite above ran green. Recorded for transparency, not hidden.)

### 4.2 CLI — ready (JSON), stubbed local model + runtime

Command (env is a minimal stub; `PATH` contains only the stub bin directory):

```
env -i PATH="$FIX/bin" HOME="$FIX" \
  HUX_LOCAL_MODEL="$FIX/root/models/tiny" \
  HUX_LOCAL_RUNTIME="$FIX/bin/local-runner" \
  python3 scripts/hux_infer.py infer --check --root "$FIX/root" --format json
```

```
{
  "banner": "NOT PROVEN — advisory, no inference run",
  "cloud_fallback": false,
  "command": "hux infer --check",
  "credentials_read": false,
  "git_access": false,
  "inference_run": false,
  "local_ready": true,
  "model": {
    "configured": true,
    "env": "HUX_LOCAL_MODEL",
    "kind": "directory",
    "path": "/tmp/opencode/i5-cli-Hhn1Yl/root/models/tiny",
    "present": true
  },
  "network_call": false,
  "note": "Presence of a configured local path and a local executable is not proof that inference works. Nothing was run, fetched or measured.",
  "root": "/tmp/opencode/i5-cli-Hhn1Yl/root",
  "runtime": {
    "allow_list": [
      "ollama",
      "llama-cli",
      "llama-server",
      "vosk-transcriber"
    ],
    "candidate": "/tmp/opencode/i5-cli-Hhn1Yl/bin/local-runner",
    "env": "HUX_LOCAL_RUNTIME",
    "path": "/tmp/opencode/i5-cli-Hhn1Yl/bin/local-runner",
    "present": true,
    "source": "HUX_LOCAL_RUNTIME"
  },
  "sources": [
    "https://github.com/huggingface/transformers.js",
    "https://github.com/alphacep/vosk-api"
  ],
  "verdict": "LOCAL READY (configuration presence only)"
}
```

Exit: `0`. This is a presence verdict only — no model was loaded.

### 4.3 CLI — ready (text)

```
NOT PROVEN — advisory, no inference run
[hux infer] configuration-presence check; no inference was run
[hux infer] local_ready=true cloud_fallback=false
[hux infer] model: env=HUX_LOCAL_MODEL configured=true present=true path=/tmp/opencode/i5-cli-Hhn1Yl/root/models/tiny
[hux infer] runtime: source=HUX_LOCAL_RUNTIME present=true path=/tmp/opencode/i5-cli-Hhn1Yl/bin/local-runner
[hux infer] verdict: LOCAL READY (configuration presence only)
[hux infer] credentials_read=false network_call=false git_access=false
NOT PROVEN — advisory, no inference run
```

Exit: `0`.

### 4.4 CLI — not ready, with stubbed cloud credentials

Command differs from 4.2 only in that `HUX_LOCAL_MODEL`/`HUX_LOCAL_RUNTIME` are
absent and three cloud credential keys are present as inert stubs:

```
env -i PATH="$FIX/bin" HOME="$FIX" \
  OPENAI_API_KEY=stub ANTHROPIC_API_KEY=stub AI_GATEWAY_API_KEY=stub \
  python3 scripts/hux_infer.py infer --check --root "$FIX/root" --format json
```

```
{
  "banner": "NOT PROVEN — advisory, no inference run",
  "cloud_fallback": false,
  "command": "hux infer --check",
  "credentials_read": false,
  "git_access": false,
  "inference_run": false,
  "local_ready": false,
  "model": {
    "configured": false,
    "env": "HUX_LOCAL_MODEL",
    "kind": null,
    "path": null,
    "present": false
  },
  "network_call": false,
  "note": "Presence of a configured local path and a local executable is not proof that inference works. Nothing was run, fetched or measured.",
  "root": "/tmp/opencode/i5-cli-Hhn1Yl/root",
  "runtime": {
    "allow_list": [
      "ollama",
      "llama-cli",
      "llama-server",
      "vosk-transcriber"
    ],
    "candidate": null,
    "env": "HUX_LOCAL_RUNTIME",
    "path": null,
    "present": false,
    "source": "PATH allow-list"
  },
  "sources": [
    "https://github.com/huggingface/transformers.js",
    "https://github.com/alphacep/vosk-api"
  ],
  "verdict": "NOT READY — no local model/runtime; refuse, do not fall back"
}
```

Exit: `1`. Cloud keys did not change the verdict; `cloud_fallback` stayed
`false` and `credentials_read` stayed `false`.

### 4.5 CLI — bad input

```
env -i PATH="$FIX/bin" HOME="$FIX" \
  python3 scripts/hux_infer.py infer --format json
```

```
usage: hux infer --check [-h] --check [--root ROOT] [--format {json,text}]
ERROR: the following arguments are required: --check
NOT PROVEN — advisory, no inference run
```

Exit: `2`.

## 5. Sidecar

- `scripts/hux_infer.py.license` — SPDX `Apache-2.0 OR MIT`, matching the
  two-line header of `scripts/hux_infer.py` (code licences kept off CC BY-SA,
  per `AGENTS.md` §7).
- This Markdown record carries the `CC-BY-SA-4.0` comment header used by the
  other reverse-engineering records in this directory.
- `engine/tests/python/test_infer.py` carries its own SPDX header and is the
  executable sidecar for the claim boundary: it asserts the stamp, both URLs,
  stdlib-only/no-network imports, all three exit codes, and that no scenario
  produces a cloud pass.

## 6. Limit of this evidence

`local_ready: true` means **only** that a configured path exists and a runtime
executable was found. It is not proof that a model loads, that inference runs,
that output is correct, or that any human outcome is met. GATE-1 remains NOT
GREEN and GATE-2 remains blocked under `CONSTRUCTION-EXCEPTION.md`; nothing in
this record advances either. No measurement was attempted and no gate was run.
