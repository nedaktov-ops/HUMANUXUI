#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_variance.py — report run-to-run dispersion; never certify from one run.

CUSTOM RECIPE: variability auditor. The mechanism is ported, not the code:

  * https://github.com/GoogleChrome/lighthouse
    https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md
    Lighthouse documents that "The median Lighthouse score of 5 runs is twice
    as stable as 1 run" and advises readers to "use aggregate values like the
    median, 90th percentile, or even min/max instead of single test results."
    We keep the honesty rule: one green run proves nothing, so repeat a
    read-only check, publish min / max / spread beside every figure, and stamp
    the result as advisory. No score is promoted to a certification.

`hux variance --command "<read-only check>" [--runs N] [--report FILE]` runs the
same command N times (default 5), records each exit code and wall-clock
duration, and compares them. Exit codes disagreeing, or a duration spread
above the DECLARED tolerance, is variance (exit 1). Full agreement is exit 0.
Bad input, a refused command or a failed execution is exit 2. Every path ends
with the stamp below.

Hard rules, enforced by construction:

  * no network in this process: only stdlib is imported, no socket is opened;
  * no shell: the command is tokenised with shlex and executed with shell=False,
    so a metacharacter cannot spawn a second process or a redirect;
  * narrow allowlist of read-only executables, plus a denylist for destructive
    and network-capable commands (`git push`, `rm -rf`, `curl`, ...);
  * the allowlist is NOT a sandbox. A caller can still hand us a Python program
    that misbehaves; read-only input is the caller's responsibility. We refuse
    the known-bad shapes and never claim containment;
  * no corpus edit: a --report path inside the certified corpus directories
    (or inside scripts/ and engine/) is refused;
  * no credential, no git write, no publication, no clock-based stable IDs and
    no relaxation switch. Reports carry no timestamp, host or path.
"""

from __future__ import annotations

import argparse
import json
import shlex
import statistics
import subprocess
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Sequence

SOURCE_URL = "https://github.com/GoogleChrome/lighthouse"
SOURCE_DOC_URL = (
    "https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md"
)
STAMP = "NOT PROVEN — advisory, no certification from volatility"
ROOT = Path(__file__).resolve().parent.parent

EXIT_AGREE = 0
EXIT_VARIANCE = 1
EXIT_INPUT = 2

DEFAULT_RUNS = 5
RUN_TIMEOUT_S = 30
DEFAULT_JITTER_TOLERANCE_S = 0.25
DEFAULT_JITTER_FACTOR = 3.0

#: Executable heads that are read-only when run as a single simple command.
ALLOWED_EXECUTABLES = frozenset(
    {
        "python3",
        "python",
        "node",
        "just",
        "git",
        "cat",
        "echo",
        "printf",
        "head",
        "tail",
        "wc",
        "grep",
        "find",
        "ls",
        "pwd",
        "true",
        "false",
        "test",
        "sort",
        "uniq",
        "cut",
        "sha256sum",
        "diff",
        "cmp",
    }
)

#: git is allowed only in these read-only subcommands; `remote` is allowed only
#: as `git remote -v` (see validate_command).
GIT_READ_ONLY_SUBCOMMANDS = frozenset(
    {"status", "rev-parse", "log", "show", "diff", "ls-files", "cat-file", "remote"}
)

#: Raw-command substrings that are refused before tokenisation.
DENY_SUBSTRINGS = (
    "git push",
    "git commit",
    "git checkout",
    "git reset",
    "git clean",
    "git merge",
    "git rebase",
    "git rm",
    "rm -r",
    "rm -f",
    "curl",
    "wget",
    "ssh",
    "scp",
    "ftp://",
    "http://",
    "https://",
    "sudo",
    "chmod",
    "chown",
    "mkfs",
    "dd if=",
)

#: Conservative scan of the argument tokens: known network/eval surfaces.
DENY_TOKEN_FRAGMENTS = (
    "socket",
    "urllib",
    "requests",
    "httpx",
    "aiohttp",
    "urlopen",
    "sendbeacon",
    "xmlhttprequest",
    "websocket",
)

CORPUS_DIRS = ("research", "psychology-research", "future-stack", "canon")
WRITE_ZONES = ("scripts", "engine")


class CommandRefused(ValueError):
    """The supplied command is not a permitted read-only check."""


class RunFailed(RuntimeError):
    """The command could not be executed (not the same as a nonzero exit)."""


@dataclass(frozen=True)
class RunRecord:
    """One observed run. Durations are seconds; no timestamp is stored."""

    index: int
    exit_code: int
    duration_s: float


Runner = Callable[[list[str]], tuple[int, float]]


def validate_command(command: str) -> list[str]:
    """Return shlex tokens, or raise CommandRefused. Never invokes a shell."""
    if not isinstance(command, str) or not command.strip():
        raise CommandRefused("--command must be a non-empty command string")
    if any(char in command for char in ("\n", "\r", "\x00")):
        raise CommandRefused("newlines and null bytes in --command are refused")

    lowered = command.lower()
    for needle in DENY_SUBSTRINGS:
        if needle in lowered:
            raise CommandRefused("refused destructive/network token: %s" % needle)

    try:
        tokens = shlex.split(command)
    except ValueError as exc:
        raise CommandRefused("cannot tokenise --command: %s" % exc) from None
    if not tokens:
        raise CommandRefused("--command produced no tokens")

    executable = Path(tokens[0]).name
    if executable not in ALLOWED_EXECUTABLES:
        raise CommandRefused("executable not in read-only allowlist: %s" % tokens[0])

    for token in tokens:
        low_token = token.lower()
        for fragment in DENY_TOKEN_FRAGMENTS:
            if fragment in low_token:
                raise CommandRefused("refused network/eval token: %s" % fragment)

    if executable == "git":
        if len(tokens) < 2 or tokens[1] not in GIT_READ_ONLY_SUBCOMMANDS:
            raise CommandRefused(
                "git subcommand not in read-only allowlist: %s"
                % (tokens[1] if len(tokens) > 1 else "<none>")
            )
        if tokens[1] == "remote" and not all(
            token in ("-v", "--verbose") for token in tokens[2:]
        ):
            raise CommandRefused("only 'git remote -v' is permitted")
    return tokens


def default_runner(tokens: Sequence[str]) -> tuple[int, float]:
    """Execute once with shell=False; return (exit code, duration seconds)."""
    start = time.perf_counter()
    try:
        result = subprocess.run(
            list(tokens),
            shell=False,
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=RUN_TIMEOUT_S,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RunFailed("cannot execute %s: %s" % (tokens[0], exc)) from exc
    return int(result.returncode), time.perf_counter() - start


def collect(
    tokens: Sequence[str], runs: int, runner: Runner = default_runner
) -> list[RunRecord]:
    """Run the check N times. `runner` is injectable for deterministic tests."""
    if not isinstance(runs, int) or isinstance(runs, bool) or runs < 2:
        raise ValueError("runs must be an integer >= 2")
    records: list[RunRecord] = []
    for index in range(1, runs + 1):
        code, duration = runner(list(tokens))
        if not isinstance(code, int) or isinstance(code, bool):
            raise RunFailed("runner returned a non-integer exit code")
        if (
            not isinstance(duration, (int, float))
            or isinstance(duration, bool)
            or duration < 0
            or duration != duration
        ):
            raise RunFailed("runner returned an invalid duration")
        records.append(RunRecord(index, code, round(float(duration), 6)))
    return records


def summarize(
    records: Sequence[RunRecord],
    *,
    jitter_tolerance_s: float = DEFAULT_JITTER_TOLERANCE_S,
    jitter_factor: float = DEFAULT_JITTER_FACTOR,
) -> dict[str, object]:
    """Compute min/max/spread and the verdict. Pure; no I/O, no clock."""
    if not records:
        raise ValueError("summarize needs at least one record")
    if jitter_tolerance_s < 0 or jitter_factor < 0:
        raise ValueError("jitter tolerance and factor must be non-negative")

    codes = [record.exit_code for record in records]
    durations = [record.duration_s for record in records]
    code_min, code_max = min(codes), max(codes)
    duration_min, duration_max = min(durations), max(durations)
    spread = duration_max - duration_min
    median = statistics.median(durations)
    tolerance = max(jitter_tolerance_s, jitter_factor * median)

    codes_agree = code_min == code_max
    timing_agrees = spread <= tolerance
    agree = codes_agree and timing_agrees
    cli_exit = EXIT_AGREE if agree else EXIT_VARIANCE

    return {
        "banner": STAMP,
        "command": "hux variance",
        "source_url": SOURCE_URL,
        "source_doc_url": SOURCE_DOC_URL,
        "runs": len(records),
        "records": [asdict(record) for record in records],
        "exit_code_summary": {
            "min": code_min,
            "max": code_max,
            "spread": code_max - code_min,
            "distinct": sorted(set(codes)),
        },
        "duration_summary": {
            "min_s": duration_min,
            "max_s": duration_max,
            "spread_s": round(spread, 6),
            "median_s": round(median, 6),
            "tolerance_s": round(tolerance, 6),
            "tolerance_rule": "max(%g s, %g x median)"
            % (jitter_tolerance_s, jitter_factor),
        },
        "agreement": {
            "exit_codes_agree": codes_agree,
            "durations_within_tolerance": timing_agrees,
            "all_agree": agree,
        },
        "verdict": "AGREE" if agree else "VARIANCE DETECTED",
        "cli_exit": cli_exit,
        "note": (
            "One green run proves nothing. Dispersion is reported, never "
            "certified; wall-clock tolerance is declared, not hidden."
        ),
    }


class _Parser(argparse.ArgumentParser):
    """Usage errors carry the stamp and exit 2, like the sibling tools."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux variance",
        description="Repeat a read-only check and report its dispersion. " + STAMP,
    )
    parser.add_argument(
        "--command",
        required=True,
        help="read-only check command to repeat (single simple command, no shell)",
    )
    parser.add_argument(
        "--runs",
        type=int,
        default=DEFAULT_RUNS,
        help="number of runs, >= 2 (default: %d)" % DEFAULT_RUNS,
    )
    parser.add_argument(
        "--report",
        default=None,
        help="optional JSON report path (never inside corpus, scripts/ or engine/)",
    )
    return parser


def report_path(raw: str) -> Path:
    """Resolve a report path and refuse writes into protected source trees."""
    path = Path(raw).expanduser().resolve()
    if path.exists() and path.is_dir():
        raise ValueError("--report must name a file, not a directory: %s" % path)
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return path  # outside the project is the normal, safe case
    parts = relative.parts
    if parts and parts[0] in CORPUS_DIRS:
        raise ValueError("--report refuses to write into corpus: %s" % path)
    if parts and parts[0] in WRITE_ZONES:
        raise ValueError("--report refuses to write into source tree: %s" % path)
    return path


def _emit_text(payload: dict[str, object]) -> None:
    codes = payload["exit_code_summary"]
    durations = payload["duration_summary"]
    agreement = payload["agreement"]
    assert isinstance(codes, dict) and isinstance(durations, dict)
    assert isinstance(agreement, dict)

    print(STAMP)
    print("[hux variance] source: %s" % SOURCE_URL)
    print("[hux variance] command: %s" % payload["invoked_command"])
    print("[hux variance] runs: %s" % payload["runs"])
    print(
        "[hux variance] exit codes: %s"
        % json.dumps(codes, sort_keys=True, ensure_ascii=False)
    )
    print(
        "[hux variance] durations_s: %s"
        % json.dumps(durations, sort_keys=True, ensure_ascii=False)
    )
    print(
        "[hux variance] exit codes agree: %s"
        % ("YES" if agreement["exit_codes_agree"] else "NO")
    )
    print(
        "[hux variance] durations within tolerance: %s"
        % ("YES" if agreement["durations_within_tolerance"] else "NO")
    )
    print("[hux variance] verdict: %s" % payload["verdict"])
    print("[hux variance] cli_exit=%s" % payload["cli_exit"])
    print(STAMP)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    # Read as "hux variance ..." without editing another agent's hux.py.
    if args_list and args_list[0] == "variance":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    try:
        tokens = validate_command(args.command)
    except CommandRefused as exc:
        return _error(str(exc))
    if not isinstance(args.runs, int) or args.runs < 2:
        return _error("--runs must be an integer >= 2 (one run proves nothing)")

    try:
        records = collect(tokens, args.runs)
    except (RunFailed, ValueError) as exc:
        return _error(str(exc))

    payload = summarize(records)
    payload["invoked_command"] = args.command

    if args.report is not None:
        try:
            destination = report_path(args.report)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(
                json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)
                + "\n",
                encoding="utf-8",
            )
        except (OSError, ValueError) as exc:
            return _error("cannot write --report: %s" % exc)

    _emit_text(payload)
    return int(payload["cli_exit"])


if __name__ == "__main__":
    sys.exit(main())
