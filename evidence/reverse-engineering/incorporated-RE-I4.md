<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record RE-I4 — variability auditor

**Date:** 2026-11-29. **Status:** `NOT PROVEN — advisory, no certification from volatility`.
This is a record of files actually written and commands actually run. It is not a
gate result, not a conformance claim and not a measurement claim. No git
operation, credential, network call, corpus edit or other agent's file is part
of this work. The only writes are the three new files named in §3, their SPDX
sidecar, and a report plus acceptance log under `/tmp/opencode`.

## 1. Source citation (URL verbatim)

| Role | URL | Why it is relevant |
| --- | --- | --- |
| Source repository | `https://github.com/GoogleChrome/lighthouse` | Upstream of the variability documentation |
| Mechanism document | `https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md` | Run-to-run variance and honest reporting of aggregate values |

The mechanism was read from the fetch already recorded in
`evidence/reverse-engineering/re-slice-6.md` (fetch log row 2 and Innovation 2);
**no network request was made in this session**. Both URLs are quoted in the
header docstring of `scripts/hux_variance.py`, in the header comment of
`engine/tests/python/test_variance.py`, and again in §2 here. A test
(`ProvenanceTest.test_source_urls_and_stamp_are_in_the_script_header`) guards the
script header so the citation cannot silently disappear.

## 2. Mechanism incorporated

Lighthouse documents that run-to-run variance makes a single result an unsafe
basis for a claim:

- "*The median Lighthouse score of 5 runs is twice as stable as 1 run*";
- "*use aggregate values like the median, 90th percentile, or even min/max
  instead of single test results*";
- its variance table explicitly includes "NO MITIGATION" cells rather than
  implying every source of noise has a fix.

The transferable rule is not a Lighthouse score: it is **one green run proves
nothing**. A repeatable check must publish its dispersion next to its result,
and must not turn that dispersion into a certificate. The "NO MITIGATION"
honesty is kept here by declaring the timing tolerance in the output rather
than hiding the noise behind a single verdict word.

Gap in this repository: `scripts/site_check.py::field()` re-extracts one value
per report with no sample count, and `scripts/prototype_check.py` records one
`node --check` exit. Neither publishes min/max/spread, so a single run reads as
a settled fact. This incorporation adds a *new* advisory tool; it deliberately
does not edit either checker (both are other agents' files) and does not change
the offline `verify` aggregate or any just recipe.

## 3. Code change (files written)

| Path | What was written |
| --- | --- |
| `scripts/hux_variance.py` | New stdlib-only CLI. `hux variance --command "<cmd>" [--runs N] [--report FILE]`; optional leading `variance` token so the command reads as `hux variance ...` without editing another agent's `hux.py`. |
| `engine/tests/python/test_variance.py` | New 13-test `unittest` module: provenance, denial, deterministic stub, real harmless command. |
| `evidence/reverse-engineering/incorporated-RE-I4.md` | This record. A `.license` sidecar accompanies it (SPDX is also inline). |

Behaviour implemented:

- Repeats the command N times (default 5), recording each exit code and
  `time.perf_counter()` duration. Prints min, max, spread, median and the
  declared tolerance rule `max(0.25 s, 3 x median)`.
- Exit taxonomy: **0** all runs agree (same exit code and durations within the
  declared tolerance), **1** exit-code disagreement or a duration outlier above
  tolerance, **2** bad input, refused command, unwritable report or a failed
  execution. Every path prints `NOT PROVEN — advisory, no certification from volatility`.
- Guard: `shlex` tokenisation and `subprocess.run(..., shell=False)` — no shell,
  so a metacharacter cannot spawn a second process or a redirect. Executable
  allowlist of read-only heads; `git` restricted to read-only subcommands
  (`git remote` only as `-v`). Denylist refuses `git push`, `git commit`,
  `rm -r`, `curl`, `wget`, `ssh`, URLs, `sudo`, and network libraries inside
  `-c` tokens. The allowlist is documented as **not a sandbox**: read-only
  input remains the caller's responsibility.
- `--report` writes byte-stable JSON (sorted keys, no timestamp, host or path)
  and refuses paths inside the corpus (`research/`, `psychology-research/`,
  `future-stack/`, `canon/`) or the source trees (`scripts/`, `engine/`).
- No socket, no credential, no git write, no publication, no relaxation switch.

## 4. Acceptance (raw output)

### 4.1 Targeted unittest

```
$ python3 -m unittest discover -s engine/tests/python -p 'test_variance.py' -v
test_real_harmless_command_is_repeated_and_report_is_stamped (test_variance.CliTest.test_real_harmless_command_is_repeated_and_report_is_stamped) ... ok
test_bad_run_count_exits_2 (test_variance.CommandGuardTest.test_bad_run_count_exits_2) ... ok
test_cli_denial_exits_2_with_stamp (test_variance.CommandGuardTest.test_cli_denial_exits_2_with_stamp) ... ok
test_destructive_and_network_commands_are_refused (test_variance.CommandGuardTest.test_destructive_and_network_commands_are_refused) ... ok
test_read_only_command_tokenises_without_a_shell (test_variance.CommandGuardTest.test_read_only_command_tokenises_without_a_shell) ... ok
test_report_into_corpus_is_refused (test_variance.CommandGuardTest.test_report_into_corpus_is_refused) ... ok
test_write_git_subcommands_are_refused_but_read_only_ones_pass (test_variance.CommandGuardTest.test_write_git_subcommands_are_refused_but_read_only_ones_pass) ... ok
test_agreement_gives_exit_0_and_reportable_spread (test_variance.DeterministicVarianceTest.test_agreement_gives_exit_0_and_reportable_spread) ... ok
test_collect_uses_the_stub_N_times_and_forwards_tokens (test_variance.DeterministicVarianceTest.test_collect_uses_the_stub_N_times_and_forwards_tokens) ... ok
test_exit_code_variance_gives_exit_1 (test_variance.DeterministicVarianceTest.test_exit_code_variance_gives_exit_1) ... ok
test_timing_outlier_above_declared_tolerance_gives_exit_1 (test_variance.DeterministicVarianceTest.test_timing_outlier_above_declared_tolerance_gives_exit_1) ... ok
test_no_shell_is_used_and_no_network_module_is_imported (test_variance.ProvenanceTest.test_no_shell_is_used_and_no_network_module_is_imported) ... ok
test_source_urls_and_stamp_are_in_the_script_header (test_variance.ProvenanceTest.test_source_urls_and_stamp_are_in_the_script_header) ... ok

----------------------------------------------------------------------
Ran 13 tests in 0.509s

OK
EXIT=0
```

### 4.2 CLI against the required harmless command

```
$ python3 scripts/hux_variance.py variance --command "python3 -c 'print(1)'" --runs 5 --report /tmp/opencode/hux-variance-report.json
NOT PROVEN — advisory, no certification from volatility
[hux variance] source: https://github.com/GoogleChrome/lighthouse
[hux variance] command: python3 -c 'print(1)'
[hux variance] runs: 5
[hux variance] exit codes: {"distinct": [0], "max": 0, "min": 0, "spread": 0}
[hux variance] durations_s: {"max_s": 0.016165, "median_s": 0.015977, "min_s": 0.015819, "spread_s": 0.000346, "tolerance_rule": "max(0.25 s, 3 x median)", "tolerance_s": 0.25}
[hux variance] exit codes agree: YES
[hux variance] durations within tolerance: YES
[hux variance] verdict: AGREE
[hux variance] cli_exit=0
NOT PROVEN — advisory, no certification from volatility
EXIT=0
```

Report written to `/tmp/opencode/hux-variance-report.json` (abridged here; the
full file was printed during the run):

```
{
  "banner": "NOT PROVEN — advisory, no certification from volatility",
  "cli_exit": 0,
  "duration_summary": {
    "max_s": 0.016165, "median_s": 0.015977, "min_s": 0.015819,
    "spread_s": 0.000346, "tolerance_rule": "max(0.25 s, 3 x median)",
    "tolerance_s": 0.25
  },
  "exit_code_summary": {"distinct": [0], "max": 0, "min": 0, "spread": 0},
  "runs": 5,
  "source_url": "https://github.com/GoogleChrome/lighthouse",
  "verdict": "AGREE"
}
```

### 4.3 Refusal paths

```
$ python3 scripts/hux_variance.py variance --command "git push origin main"
ERROR: refused destructive/network token: git push
NOT PROVEN — advisory, no certification from volatility
EXIT=2

$ python3 scripts/hux_variance.py variance --command "rm -rf /tmp/opencode/victim"
ERROR: refused destructive/network token: rm -r
NOT PROVEN — advisory, no certification from volatility
EXIT=2

$ python3 scripts/hux_variance.py variance --command "curl https://example.com"
ERROR: refused destructive/network token: curl
NOT PROVEN — advisory, no certification from volatility
EXIT=2
```

Exit 1 is exercised by the deterministic stub tests
(`test_exit_code_variance_gives_exit_1`,
`test_timing_outlier_above_declared_tolerance_gives_exit_1`): canned exit codes
`[0,0,1,0,0]` and canned durations `[0.010, ..., 2.000]` both produce
`VARIANCE DETECTED` / `cli_exit == 1` without depending on real timing.

### 4.4 Full Python Engine suite (regression check)

```
$ python3 -m unittest discover -s engine/tests/python
...............................................................................................
----------------------------------------------------------------------
Ran 95 tests in 8.569s

OK
```

### 4.5 Sidecar

`evidence/reverse-engineering/incorporated-RE-I4.md.license` carries:

```
SPDX-License-Identifier: CC-BY-SA-4.0
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
```

## 5. What this evidence does not prove

- Five agreeing runs of `python3 -c 'print(1)'` prove only that *that* command
  agreed five times. They do not validate any checker, page, gate or outcome.
- Wall-clock spread is dominated by scheduler noise. The tolerance is declared
  and generous on purpose; it is a variance *signal*, not a calibrated
  performance measurement, and no hardware figure is inferred from it.
- The allowlist/denylist is a guardrail, not a sandbox. A caller-supplied Python
  program can still misbehave; read-only input remains the caller's duty.
- No site build, just recipe, `hux.py`, `site_check.py` or prototype checker was
  edited. No gate was advanced or claimed, no browser was launched, no
  credential or git operation was used, and no corpus file was changed.
- No network was used in this session; the Lighthouse URL was read from the
  earlier fetch logged in `re-slice-6.md`.

NOT PROVEN — advisory, no certification from volatility.
