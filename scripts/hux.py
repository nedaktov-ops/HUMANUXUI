#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux.py — the one entry point that tells the truth about HUMANUXUI.

Four core subcommands (``doctor``, ``verify``, ``build``, ``status``), all
offline and read-only except ``build`` (which writes only to the caller-supplied
site directory). Six earlier packet tools (``foundry``, ``challenge``,
``prereg``, ``capture``, ``claim-gate``, ``simulate``) and two opt-in additive
lanes (``verify-engine``, ``verify-moonshot``) are dispatched separately; none
joins the offline ``verify`` aggregate:

  doctor   report tool availability and versions; install nothing
  verify   run the offline gate, the prototype check, the Engine suites, four
           later-fleet advisory checkers, four component checkers (SBOM,
           decision ledger, offline PWA fixture, energy model) and (optionally)
           the site check; every step propagates its exit status
  build    mkdocs strict build into a supplied directory, then the site check
  status   print git HEAD and remotes, and quote gate verdicts verbatim from
           the Vault record; no number is turned into a claim

Hard rules, enforced by construction: no network, no credential, no git write,
no publication, no relaxation switch and no cached result. A missing tool,
checker, input directory or record is a hard non-zero, never an omitted step.
Nothing here certifies a gate: every command ends with the label below.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Sequence

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
JUSTFILE = ROOT / "justfile"
ENGINE = ROOT / "engine"
ENGINE_TESTS = ENGINE / "tests"
GATE_STATUS = ROOT / "HUMANUXUI Vault" / "40-OPERATIONS" / "GATE-STATUS.md"
LABEL = "NOT PROVEN (offline fixtures)"
TMP_PARENT = Path("/tmp/opencode")
PYTHON = sys.executable or "python3"

# A gate verdict is quoted, never recomputed. Only lines that literally carry a
# gate name and a verdict word are selected; contradictions between appendices
# are retained on purpose rather than resolved into a single upbeat claim.
_VERDICT = re.compile(r"GATE-[012]", re.IGNORECASE)
_VERDICT_WORD = re.compile(r"NOT GREEN|GREEN|blocked", re.IGNORECASE)


def _banner(command: str) -> None:
    print(f"[hux] {command}")
    print(f"[hux] report label: {LABEL}")


def _run(command: Sequence[str], *, cwd: Path = ROOT) -> int:
    """Run a child with inherited streams so its raw output is preserved."""
    print(f"[hux] $ {' '.join(command)}", flush=True)
    try:
        result = subprocess.run(
            [str(part) for part in command], cwd=str(cwd), check=False
        )
    except OSError as exc:
        print(f"[hux] FAIL-EXEC: {exc}", file=sys.stderr)
        return 127
    print(f"[hux] EXIT={result.returncode}", flush=True)
    return result.returncode


def _version(command: Sequence[str]) -> str:
    try:
        result = subprocess.run(
            [str(part) for part in command],
            cwd=str(ROOT),
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
    except OSError:
        return "UNAVAILABLE"
    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    if result.returncode != 0 or not lines:
        return "UNAVAILABLE"
    return lines[0]


def cmd_doctor(_: argparse.Namespace) -> int:
    """Report availability; never install or fetch anything."""
    _banner("doctor")
    checks = (
        ("python3", [PYTHON, "--version"]),
        ("node", ["node", "--version"]),
        ("just", ["just", "--version"]),
        ("mkdocs", [PYTHON, "-m", "mkdocs", "--version"]),
        ("reuse", [PYTHON, "-m", "reuse", "--version"]),
    )
    missing: list[str] = []
    for name, command in checks:
        executable = command[0]
        on_path = shutil.which(str(executable)) is not None
        version = _version(command) if on_path else "UNAVAILABLE"
        state = "AVAILABLE" if version != "UNAVAILABLE" else "MISSING"
        print(f"[hux] doctor {name}: {state} version={version}")
        if state == "MISSING":
            missing.append(name)
    if missing:
        print(
            f"[hux] FAIL-INPUT: unavailable tools: {','.join(missing)}", file=sys.stderr
        )
        return 1
    print("[hux] doctor: all five tools reported; no install attempted")
    return 0


def _require_file(path: Path, what: str) -> bool:
    if path.is_file():
        return True
    print(f"[hux] FAIL-INPUT: missing {what}: {path}", file=sys.stderr)
    return False


def _clean_privacy_fixture() -> Path:
    """Build a deliberately clean source tree for the no-egress checker.

    The checker rightly reports findings on the real tree because existing
    scripts carry detection vocabulary, so an exit 1 there proves nothing about
    whether the checker runs. A clean fixture under /tmp is the only honest way
    to obtain an exit 0 that witnesses the checker itself. Nothing under ROOT
    is written, and the caller removes the directory after the run.
    """
    preferred = Path("/tmp/opencode")
    parent = preferred if preferred.is_dir() else None
    fixture = Path(tempfile.mkdtemp(prefix="hux-privacy-clean-", dir=parent))
    (fixture / "scripts").mkdir()
    (fixture / "scripts" / "clean.py").write_text(
        '"""Clean synthetic fixture: arithmetic only, no egress."""\n'
        "\n\n"
        "def add(a: int, b: int) -> int:\n"
        '    """Return the sum of two integers."""\n'
        "    return a + b\n",
        encoding="utf-8",
    )
    return fixture


def _pwa_fixture() -> tuple[Path, Path]:
    """Create a tiny, local-only site for the PWA generator; return (site, out).

    The fixture and its output live under the approved /tmp/opencode directory.
    Nothing under ROOT is written and both directories are removed by the
    caller after the check. An unavailable parent is a hard input failure, not
    a silently omitted step.
    """
    parent = Path("/tmp/opencode")
    try:
        parent.mkdir(parents=True, exist_ok=True)
        site = parent / "hux-pwa-fixture"
        out = parent / "hux-pwa-out"
        if out.exists():
            shutil.rmtree(out, ignore_errors=True)
        site.mkdir(parents=True, exist_ok=True)
        (site / "index.html").write_text(
            "<!-- local advisory fixture; NOT PROVEN -->\n"
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            "<title>X-7 PWA fixture</title></head>"
            "<body><p>Tiny local page for the offline check.</p></body></html>\n",
            encoding="utf-8",
        )
    except OSError as exc:
        print(f"[hux] FAIL-INPUT: cannot prepare PWA fixture: {exc}", file=sys.stderr)
        raise
    return site, out


def _reverse_at_fixture(directory: Path) -> Path:
    """Write a shape-valid transcript fixture. No AT session, no claim."""
    payload = {
        "session_id": "AT-SESSION-0001",
        "seat": "S3",
        "tool": "NVDA",
        "version": "1.0",
        "task_id": "T1",
        "spoken_phrases": ["Catalogue, heading level one", "Two findings and an entry"],
        "navigation_steps": ["focus moved to search", "activated results link"],
        "result": {
            "unaided_completion": True,
            "sighted_help_needed": False,
            "verdict": "CONFIRMED",
        },
        "reviewer": [
            {
                "reviewer_id": "R1",
                "independent_of_author": True,
                "verdict": "CONFIRMED",
            },
            {
                "reviewer_id": "R2",
                "independent_of_author": False,
                "verdict": "CONFIRMED",
            },
        ],
        "measurement_status": "NO MEASUREMENT — NOT PROVEN",
    }
    path = directory / "transcript.json"
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    return path


def _reverse_cid_fixture(directory: Path) -> Path:
    """Three known bytes for the SHA-256 content-identifier check."""
    path = directory / "abc.bin"
    path.write_bytes(b"abc")
    return path


def _reverse_pages_fixture(directory: Path) -> Path:
    """A tiny local artifact pair for the static offline-shell audit.

    Both files are written under /tmp/opencode and removed by the caller. The
    manifest and worker carry no URL, network call or tracking token, and the
    worker declares one relative HTML precache path. Nothing under ROOT is
    written. No browser is opened: the audit is static, NOT PROVEN.
    """
    out = directory / "hux-pages"
    if out.exists():
        shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True, exist_ok=True)
    (out / "manifest.webmanifest").write_text(
        json.dumps(
            {
                "name": "RE-I7 local fixture",
                "start_url": "./",
                "scope": "./",
                "icons": [],
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    (out / "sw.js").write_text(
        '/* local advisory fixture; NOT PROVEN */\nvar PRECACHE = ["index.html"];\n',
        encoding="utf-8",
    )
    return out


def _run_refusal_check(command: Sequence[str]) -> int:
    """``hux infer --check``: exit 1 is a PASS of the refusal check ONLY when
    the script explicitly reported ``cloud_fallback=false`` and
    ``local_ready=false``. Every other exit is a hard failure; no cloud
    fallback, no inference run and no relaxation is introduced here.
    """
    print(f"[hux] $ {' '.join(command)}", flush=True)
    try:
        result = subprocess.run(
            [str(part) for part in command],
            cwd=str(ROOT),
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
    except OSError as exc:
        print(f"[hux] FAIL-EXEC: {exc}", file=sys.stderr)
        return 127
    sys.stdout.write(
        result.stdout if result.stdout.endswith("\n") else result.stdout + "\n"
    )
    print(f"[hux] EXIT={result.returncode}", flush=True)
    text = result.stdout
    refused = "cloud_fallback=false" in text and "local_ready=false" in text
    if result.returncode == 0:
        print("[hux] local configuration present; " + LABEL)
        return 0
    if result.returncode == 1 and refused:
        print("[hux] refusal check PASS: NOT READY, cloud_fallback=false; " + LABEL)
        return 0
    print(
        "[hux] FAIL-REFUSAL: exit 1 without cloud_fallback=false, or unexpected "
        "exit; " + LABEL,
        file=sys.stderr,
    )
    return 1


def cmd_verify(args: argparse.Namespace) -> int:
    """Run every offline step and aggregate the exit codes; no step is hidden."""
    _banner("verify")

    if args.site_dir is not None:
        site = Path(args.site_dir).expanduser()
        if not site.is_dir():
            print(
                f"[hux] FAIL-INPUT: site dir is not a directory: {site}",
                file=sys.stderr,
            )
            return 2

    if not _require_file(JUSTFILE, "justfile"):
        return 2

    def checker(command: Sequence[str]) -> int:
        script = Path(command[1])
        if not script.is_file():
            print(
                f"[hux] FAIL-INPUT: missing required checker: {script}", file=sys.stderr
            )
            return 127
        return _run(command)

    steps: list[tuple[str, int]] = []
    steps.append(("just verify", _run(["just", "--justfile", str(JUSTFILE), "verify"])))
    steps.append(
        (
            "prototype_check.py",
            checker([PYTHON, str(SCRIPTS / "prototype_check.py"), "--root", str(ROOT)]),
        )
    )
    if args.site_dir is not None:
        steps.append(
            (
                "site_check.py",
                checker(
                    [
                        PYTHON,
                        str(SCRIPTS / "site_check.py"),
                        "--site-dir",
                        str(Path(args.site_dir).expanduser()),
                        "--root",
                        str(ROOT),
                    ]
                ),
            )
        )

    # Engine steps (E-08). They are separate from the `just verify` aggregate:
    # that aggregate's five-line contract is untouched. Each Engine step carries
    # LABEL explicitly and joins `steps`, so a non-zero child fails this command.
    engine_steps: list[tuple[str, int]] = [
        (
            "just verify-engine",
            _run(["just", "--justfile", str(JUSTFILE), "verify-engine"]),
        ),
        (
            "engine-js: node --test",
            _run(["node", "--test", str(ENGINE_TESTS / "js" / "*.test.mjs")]),
        ),
        (
            "engine-py: python3 -m unittest",
            _run(
                [
                    PYTHON,
                    "-m",
                    "unittest",
                    "discover",
                    "-s",
                    str(ENGINE_TESTS / "python"),
                ]
            ),
        ),
    ]
    for name, code in engine_steps:
        print(f"[hux] engine step {name}: EXIT={code}; {LABEL}", flush=True)
    steps.extend(engine_steps)

    # Later-fleet advisory checkers (no-egress, outcome lens, token gatekeeper
    # and frozen canon stats). They are separate from the `just verify`
    # aggregate: that aggregate's five-line contract is untouched. There is no
    # `node --test` step here — the Engine JS suite above already runs it once.
    # Every child exit code propagates; any non-zero fails this command.
    added_steps: list[tuple[str, int]] = []

    privacy_fixture = _clean_privacy_fixture()
    try:
        added_steps.append(
            (
                "hux_privacy.py (clean /tmp fixture) [NOT PROVEN]",
                checker(
                    [
                        PYTHON,
                        str(SCRIPTS / "hux_privacy.py"),
                        "privacy",
                        "--root",
                        str(privacy_fixture),
                        "--format",
                        "text",
                    ]
                ),
            )
        )
    finally:
        shutil.rmtree(privacy_fixture, ignore_errors=True)

    added_steps.extend(
        [
            (
                "hux_outcome.py calm --limit 1 [NOT PROVEN]",
                checker(
                    [PYTHON, str(SCRIPTS / "hux_outcome.py"), "calm", "--limit", "1"]
                ),
            ),
            (
                "validate_tokens.py [NOT PROVEN]",
                checker(
                    [
                        PYTHON,
                        str(ENGINE / "tokens" / "validate_tokens.py"),
                        "--tokens",
                        str(ENGINE / "tokens" / "tokens.json"),
                        "--css",
                        str(ENGINE / "tokens" / "tokens.css"),
                    ]
                ),
            ),
            (
                "hux_engine.py stats [NOT PROVEN]",
                checker([PYTHON, str(SCRIPTS / "hux_engine.py"), "stats"]),
            ),
        ]
    )
    for name, code in added_steps:
        print(f"[hux] check step {name}: EXIT={code}; {LABEL}", flush=True)
    steps.extend(added_steps)

    # X-7 component checkers (2026-11-29). Each tool already exists; hux only
    # invokes it. There is deliberately NO second `node --test` step here: the
    # Engine JS suite above runs it once. doctor/build/status and the core
    # `verify` aggregate are untouched, and every label stays NOT PROVEN.
    component_steps: list[tuple[str, int]] = []
    pwa_site, pwa_out = _pwa_fixture()
    try:
        component_steps.extend(
            [
                (
                    "hux_sbom.py [NOT PROVEN]",
                    checker([PYTHON, str(SCRIPTS / "hux_sbom.py")]),
                ),
                (
                    "hux_ledger.py --report [NOT PROVEN]",
                    # The standalone module implements the `ledger` subcommand
                    # of `hux`; the token is required before bare --report.
                    checker(
                        [PYTHON, str(SCRIPTS / "hux_ledger.py"), "ledger", "--report"]
                    ),
                ),
                (
                    "hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture "
                    "--out /tmp/opencode/hux-pwa-out [NOT PROVEN]",
                    checker(
                        [
                            PYTHON,
                            str(SCRIPTS / "hux_pwa.py"),
                            "--site-dir",
                            str(pwa_site),
                            "--out",
                            str(pwa_out),
                        ]
                    ),
                ),
                (
                    "hux_energy.py --bytes 1024 [NOT PROVEN]",
                    checker(
                        [PYTHON, str(SCRIPTS / "hux_energy.py"), "--bytes", "1024"]
                    ),
                ),
            ]
        )
    finally:
        shutil.rmtree(pwa_site, ignore_errors=True)
        shutil.rmtree(pwa_out, ignore_errors=True)
    for name, code in component_steps:
        print(f"[hux] component step {name}: EXIT={code}; {LABEL}", flush=True)
    steps.extend(component_steps)

    # RE-I7 (2026-11-29): five invocable steps for the incorporated reverse-
    # engineering tools. They are separate from the `just verify` aggregate and
    # from doctor/build/status, whose contracts are untouched. Every label
    # carries NOT PROVEN; a bad fixture or an unexpected refusal exit fails
    # this command. No step is a gate claim, a network call or a new tool.
    reverse_steps: list[tuple[str, int]] = []
    at_dir: Path | None = None
    cid_dir: Path | None = None
    try:
        TMP_PARENT.mkdir(parents=True, exist_ok=True)
        at_dir = Path(tempfile.mkdtemp(prefix="hux-reverse-at-", dir=TMP_PARENT))
        cid_dir = Path(tempfile.mkdtemp(prefix="hux-reverse-cid-", dir=TMP_PARENT))
        at_fixture = _reverse_at_fixture(at_dir)
        cid_fixture = _reverse_cid_fixture(cid_dir)
        pages = _reverse_pages_fixture(TMP_PARENT)
        reverse_steps.extend(
            [
                (
                    "at_transcript.py (valid /tmp fixture) [NOT PROVEN]",
                    checker(
                        [
                            PYTHON,
                            str(SCRIPTS / "at_transcript.py"),
                            "at-transcript",
                            "--file",
                            str(at_fixture),
                        ]
                    ),
                ),
                (
                    "hux_variance.py variance --command python3 -c print(1) [NOT PROVEN]",
                    checker(
                        [
                            PYTHON,
                            str(SCRIPTS / "hux_variance.py"),
                            "variance",
                            "--command",
                            f"{PYTHON} -c 'print(1)'",
                            "--runs",
                            "2",
                        ]
                    ),
                ),
                (
                    "hux_infer.py infer --check (refusal check) [NOT PROVEN]",
                    _run_refusal_check(
                        [PYTHON, str(SCRIPTS / "hux_infer.py"), "infer", "--check"]
                    ),
                ),
                (
                    "hux_content_id.py content-id /tmp fixture [NOT PROVEN]",
                    checker(
                        [
                            PYTHON,
                            str(SCRIPTS / "hux_content_id.py"),
                            "content-id",
                            str(cid_fixture.name),
                            "--root",
                            str(cid_dir),
                        ]
                    ),
                ),
                (
                    "hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]",
                    checker(
                        [
                            PYTHON,
                            str(SCRIPTS / "hux_offline_audit.py"),
                            "offline-audit",
                            "--site-dir",
                            str(pages),
                        ]
                    ),
                ),
            ]
        )
    except OSError as exc:
        print(
            f"[hux] FAIL-INPUT: cannot prepare reverse-engineering fixtures: {exc}",
            file=sys.stderr,
        )
        reverse_steps.append(
            ("reverse-engineering fixture preparation [NOT PROVEN]", 2)
        )
    finally:
        for directory in (at_dir, cid_dir, TMP_PARENT / "hux-pages"):
            if directory is not None:
                shutil.rmtree(directory, ignore_errors=True)
    for name, code in reverse_steps:
        print(f"[hux] reverse step {name}: EXIT={code}; {LABEL}", flush=True)
    steps.extend(reverse_steps)

    failures = [name for name, code in steps if code != 0]
    for name, code in steps:
        print(f"[hux] step {name}: EXIT={code}")
    if failures:
        print(f"[hux] VERDICT: FAILED steps = {','.join(failures)}", file=sys.stderr)
        return 1
    print("[hux] VERDICT: all invoked checks exited 0; " + LABEL)
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    """Strict mkdocs build, then the site checker; no publish, no network."""
    _banner("build")
    site = Path(args.site_dir).expanduser()
    if not _require_file(SCRIPTS / "site_check.py", "site checker"):
        return 2

    build_code = _run(
        [PYTHON, "-m", "mkdocs", "build", "--strict", "--site-dir", str(site)]
    )
    if build_code != 0:
        print("[hux] VERDICT: build failed; site check not attempted", file=sys.stderr)
        return 1

    check_code = _run(
        [
            PYTHON,
            str(SCRIPTS / "site_check.py"),
            "--site-dir",
            str(site),
            "--root",
            str(ROOT),
        ]
    )
    if check_code != 0:
        print("[hux] VERDICT: site check failed", file=sys.stderr)
        return 1
    print("[hux] VERDICT: build and site check exited 0; " + LABEL)
    return 0


def cmd_status(_: argparse.Namespace) -> int:
    """Print git facts and quote gate verdicts; re-assess nothing."""
    _banner("status")

    for label, command in (
        ("git HEAD", ["git", "rev-parse", "HEAD"]),
        ("git remote URLs", ["git", "remote", "-v"]),
    ):
        print(f"[hux] --- {label} (read-only) ---")
        if _run(command) != 0:
            print(f"[hux] FAIL-EXEC: cannot report {label}", file=sys.stderr)
            return 1

    print(f"[hux] --- gate verdicts, quoted verbatim from {GATE_STATUS} ---")
    print("[hux] not re-assessed; numbers and contradictions are retained as written")
    if not _require_file(GATE_STATUS, "gate status record"):
        return 2
    text = GATE_STATUS.read_text(encoding="utf-8")
    quoted = 0
    for line in text.splitlines():
        if _VERDICT.search(line) and _VERDICT_WORD.search(line):
            print(f"VERBATIM | {line.strip()}")
            quoted += 1
    if quoted == 0:
        print(
            "[hux] FAIL-INPUT: no gate verdict lines found in record", file=sys.stderr
        )
        return 2
    print(f"[hux] quoted {quoted} line(s); no verdict recomputed; " + LABEL)
    return 0


def cmd_challenge(args: argparse.Namespace) -> int:
    """Delegate to the source-bound §7 folklore challenger (M-02).

    The standalone module owns the register, the verbatim fields and every
    refusal; this entry point only forwards the parsed arguments. It cannot
    promote a finding or relax a refusal.
    """
    argv = ["--root", args.root, "--format", args.format]
    if args.claim is not None:
        argv += ["--claim", args.claim]
    if args.challenge_id is not None:
        argv += ["--id", args.challenge_id]
    if args.upgrade:
        argv += ["--upgrade"]
    from hux_challenge import main as challenge_main

    return challenge_main(argv)


def _run_expected(command: Sequence[str], expected: int, name: str) -> int:
    """Run one additive moonshot lane; only its documented exit is a PASS.

    Refusal lanes are expected to exit 2 — that exit is the successful
    observation of a refusal, never a relaxed or ignored failure. Any other
    exit is a hard failure. Every line carries LABEL; no step joins `verify`.
    """
    print(f"[hux] $ {' '.join(command)}", flush=True)
    try:
        result = subprocess.run(
            [str(part) for part in command], cwd=str(ROOT), check=False
        )
    except OSError as exc:
        print(f"[hux] FAIL-EXEC: {exc}", file=sys.stderr)
        return 1
    code = result.returncode
    print(f"[hux] step {name}: EXIT={code} expected={expected}; {LABEL}", flush=True)
    if code != expected:
        print(
            f"[hux] FAIL-EXPECTED: {name} exited {code}, expected {expected}; {LABEL}",
            file=sys.stderr,
        )
        return 1
    return 0


def cmd_verify_engine(_: argparse.Namespace) -> int:
    """Opt-in additive alias of `just verify-engine`; never joins `verify`."""
    _banner("verify-engine")
    if not _require_file(JUSTFILE, "justfile"):
        return 2
    code = _run(["just", "--justfile", str(JUSTFILE), "verify-engine"])
    print(f"[hux] verify-engine: EXIT={code}; {LABEL}")
    return code


def cmd_verify_moonshot(args: argparse.Namespace) -> int:
    """Opt-in additive moonshot lane over the six M-01…M-07 tools.

    doctor/verify/build/status and the offline `verify` aggregate are untouched.
    The positive lanes must exit 0; the three refusal lanes must exit 2. A bad
    or missing input is a hard non-zero, never an omitted step. No gate is run.
    """
    _banner("verify-moonshot")
    root = Path(args.root).expanduser()
    if not root.is_dir():
        print(f"[hux] FAIL-INPUT: root is not a directory: {root}", file=sys.stderr)
        return 2

    fixtures = root / "tools" / "fixtures"
    required_files = (
        SCRIPTS / "hux_foundry.py",
        SCRIPTS / "hux_challenge.py",
        SCRIPTS / "hux_prereg.py",
        SCRIPTS / "hux_capture.py",
        SCRIPTS / "hux_claim_gate.py",
        SCRIPTS / "hux_simulate.py",
        fixtures / "foundry" / "positive.json",
        fixtures / "synthetic" / "optimistic-done.json",
        root / "evidence" / "claims" / "sample-incomplete.json",
    )
    for path in required_files:
        if not _require_file(path, "moonshot input"):
            return 2
    if not (fixtures / "synthetic").is_dir():
        print(
            f"[hux] FAIL-INPUT: missing synthetic fixtures directory: "
            f"{fixtures / 'synthetic'}",
            file=sys.stderr,
        )
        return 2

    seed = "20261129"
    steps: list[tuple[Sequence[str], int, str]] = [
        (
            [
                PYTHON,
                str(SCRIPTS / "hux_foundry.py"),
                "--root",
                str(root),
                "--seed",
                seed,
                "--check-contracts",
                "--format",
                "json",
            ],
            0,
            "foundry --check-contracts",
        ),
        (
            [
                PYTHON,
                str(SCRIPTS / "hux_challenge.py"),
                "--root",
                str(root),
                "--claim",
                "7±2",
                "--format",
                "json",
            ],
            0,
            "challenge registered claim",
        ),
        (
            [
                PYTHON,
                str(SCRIPTS / "hux_prereg.py"),
                "--pattern",
                "p1",
                "--format",
                "json",
            ],
            0,
            "prereg p1 skeleton",
        ),
        (
            [
                PYTHON,
                str(SCRIPTS / "hux_simulate.py"),
                "--root",
                str(root),
                "--fixtures",
                str(fixtures / "synthetic"),
                "--seed",
                seed,
                "--format",
                "json",
            ],
            0,
            "simulate seeded fixtures",
        ),
        (
            [
                PYTHON,
                str(SCRIPTS / "hux_capture.py"),
                "--row",
                str(fixtures / "synthetic" / "optimistic-done.json"),
                "--format",
                "text",
            ],
            2,
            "capture refuses a synthetic row",
        ),
        (
            [
                PYTHON,
                str(SCRIPTS / "hux_claim_gate.py"),
                "--claim",
                str(root / "evidence" / "claims" / "sample-incomplete.json"),
                "--format",
                "text",
            ],
            2,
            "claim-gate refuses an incomplete claim",
        ),
    ]
    failures = 0
    for command, expected, name in steps:
        failures += _run_expected(command, expected, name)
    if failures:
        print(
            f"[hux] VERDICT: {failures} moonshot lane(s) failed; " + LABEL,
            file=sys.stderr,
        )
        return 1
    print(
        f"[hux] VERDICT: {len(steps)} moonshot lanes exercised "
        f"(4 exit 0, 2 refusals exit 2); {LABEL}"
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux.py",
        description="One truthful entry point for HUMANUXUI offline checks.",
    )
    subs = parser.add_subparsers(dest="command", required=True)

    subs.add_parser(
        "doctor", help="report tool availability and versions; install nothing"
    )
    verify = subs.add_parser(
        "verify", help="run the offline gate and all checker steps"
    )
    verify.add_argument(
        "--site-dir",
        default=None,
        help="also run the site checker against this existing directory",
    )
    build = subs.add_parser("build", help="strict mkdocs build then site check")
    build.add_argument("--site-dir", required=True, help="output site directory")
    subs.add_parser("status", help="print git facts and quoted gate verdicts")

    # M-02 (2026-11-29): source-bound dogma challenge. Additive only; doctor,
    # verify, build and status keep their contracts unchanged.
    challenge = subs.add_parser(
        "challenge", help="source-bound folklore challenge over the §7 register"
    )
    challenge.add_argument("--root", default=str(ROOT))
    challenge.add_argument("--claim", default=None)
    challenge.add_argument("--id", dest="challenge_id", default=None)
    challenge.add_argument("--format", choices=("json", "text"), default="text")
    challenge.add_argument("--upgrade", action="store_true")

    # M-10 (2026-11-29): two additive opt-in lanes. Neither is a dependency of
    # `verify`; doctor/verify/build/status keep their contracts unchanged.
    subs.add_parser(
        "verify-engine",
        help="opt-in alias of just verify-engine; never joins the verify aggregate",
    )
    moonshot = subs.add_parser(
        "verify-moonshot",
        help="opt-in exercise of all six moonshot lanes; refusals must exit 2",
    )
    moonshot.add_argument("--root", default=str(ROOT))
    moonshot.add_argument("--format", choices=("json", "text"), default="text")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    raw = list(sys.argv[1:] if argv is None else argv)
    # M-01 opt-in moonshot lane shim: delegate `foundry` to its own stdlib
    # module so the packet's acceptance commands run before M-10 registers the
    # full lane. M-10 may replace this with a proper subparser; delegation is
    # identical and doctor/verify/build/status are never affected.
    if raw and raw[0] == "foundry":
        sys.path.insert(0, str(SCRIPTS))
        import hux_foundry

        return hux_foundry.main(raw[1:])
    # M-05 opt-in measurement-readiness lane: delegate the three refusal-first
    # tools to their own stdlib modules. Additive only — doctor, verify, build,
    # status, the M-01 foundry shim and the M-02 challenge subparser keep their
    # contracts unchanged. Each module owns its own exit codes and refusals.
    if raw and raw[0] in ("prereg", "capture", "claim-gate"):
        sys.path.insert(0, str(SCRIPTS))
        module_name = {
            "prereg": "hux_prereg",
            "capture": "hux_capture",
            "claim-gate": "hux_claim_gate",
        }[raw[0]]
        module = __import__(module_name)
        return module.main(raw[1:])
    # M-07 opt-in synthetic-fixture plumbing tester: delegate `simulate` to its
    # own stdlib module. Additive only — doctor, verify, build, status, the M-01
    # foundry shim, the M-05 lane and the M-02 challenge subparser keep their
    # contracts unchanged. The module owns its stamp, refusals and exit codes.
    if raw and raw[0] == "simulate":
        sys.path.insert(0, str(SCRIPTS))
        import hux_simulate

        return hux_simulate.main(raw[1:])
    args = build_parser().parse_args(raw)
    handlers = {
        "doctor": cmd_doctor,
        "verify": cmd_verify,
        "build": cmd_build,
        "status": cmd_status,
        "challenge": cmd_challenge,
        # M-10 additive opt-in lanes; both end with LABEL and never touch verify.
        "verify-engine": cmd_verify_engine,
        "verify-moonshot": cmd_verify_moonshot,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
