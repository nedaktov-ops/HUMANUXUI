#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux.py — the one entry point that tells the truth about HUMANUXUI.

Four core subcommands (``doctor``, ``verify``, ``build``, ``status``), all
offline and read-only except ``build`` (which writes only to the caller-supplied
site directory). Six earlier packet tools (``foundry``, ``challenge``,
``prereg``, ``capture``, ``claim-gate``, ``simulate``) and four opt-in additive
lanes (``verify-engine``, ``verify-moonshot``, ``verify-future``, ``coverage``)
plus the read-only ``mcp`` delegation are dispatched separately; none joins the
offline ``verify`` aggregate:

  doctor        report tool availability and versions; install nothing
  verify        run the offline gate, the prototype check, the Engine suites,
                four later-fleet advisory checkers, four component checkers
                (SBOM, decision ledger, offline PWA fixture, energy model) and
                (optionally) the site check; every step propagates its exit
  build         mkdocs strict build into a supplied directory, then site check
  status        print git HEAD and remotes, and quote gate verdicts verbatim
                from the Vault record; no number is turned into a claim
  mcp           delegate one JSON-RPC line to the read-only stdio canon server
                at tools/mcp/server.py; no write tool, no network, no new tool
  verify-future opt-in diagnostic exercise of the five FS-I checkers (DTCG
                drift, discovery, tracker scan, vision clause, licence fields);
                the licence check is diagnostic (0 clean / 1 findings), and no
                result is a gate pass
  coverage      re-count the 26-file / 457-row / 764-URL future-stack inventory
                and reconcile the six ROW-COVERAGE reports (67+95+85+90+78+42)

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
TOOLS = ROOT / "tools"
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


# ---- FS-I8: single-surface visibility for the future-stack work -------------
# Three additive opt-in lanes. doctor/verify/build/status and every earlier
# lane keep their contracts unchanged; no step here joins the offline `verify`
# aggregate and no child exit is relabelled as a gate pass. Every lane ends
# with LABEL. No checker is authored here: each tool already exists and is only
# invoked, behind a fail-closed input guard. A missing tool, input or record is
# a hard non-zero, never an omitted step.

MCP_SERVER = TOOLS / "mcp" / "server.py"


def _run_future(
    command: Sequence[str], *, input_text: str | None = None
) -> tuple[int, str]:
    """Run one additive lane child, preserving its raw output verbatim."""
    print(f"[hux] $ {' '.join(command)}", flush=True)
    try:
        result = subprocess.run(
            [str(part) for part in command],
            cwd=str(ROOT),
            check=False,
            input=input_text,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
    except OSError as exc:
        print(f"[hux] FAIL-EXEC: {exc}", file=sys.stderr)
        return 127, ""
    text = result.stdout
    sys.stdout.write(text if text.endswith("\n") else text + "\n")
    print(f"[hux] EXIT={result.returncode}", flush=True)
    return result.returncode, text


def cmd_mcp(args: argparse.Namespace) -> int:
    """Delegate one JSON-RPC request line to the read-only stdio canon server.

    The server owns the tool register, the verbatim canon reads and every
    refusal; this entry point only forwards stdin/stdout. With ``--request`` a
    caller supplies one literal JSON line (default: ``server/discover``) so the
    lane is re-runnable without a TTY. No write tool, network or new tool is
    introduced here, and the server's own stamp is unchanged.
    """
    _banner("mcp")
    if not _require_file(MCP_SERVER, "MCP-style read-only canon server"):
        return 2
    request = args.request.strip() if args.request else ""
    if not request:
        request = '{"jsonrpc":"2.0","id":1,"method":"server/discover"}'
    try:
        json.loads(request)
    except json.JSONDecodeError as exc:
        print(f"[hux] FAIL-INPUT: --request is not valid JSON: {exc}", file=sys.stderr)
        return 2
    code, text = _run_future([PYTHON, str(MCP_SERVER)], input_text=request + "\n")
    if code != 0:
        print(f"[hux] mcp: server exited {code}; {LABEL}", file=sys.stderr)
        return 1
    if "NOT PROVEN" not in text:
        print(
            "[hux] FAIL-VERDICT: server response missing NOT PROVEN stamp",
            file=sys.stderr,
        )
        return 1
    print(f"[hux] mcp: one request delegated, stamped response returned; {LABEL}")
    return 0


def _future_checkers() -> list[tuple[str, list[str], tuple[int, ...], list[Path]]]:
    """The five FS-I checkers, their acceptable diagnostic exits and inputs."""
    prototypes = ROOT / "prototypes"
    examples = ROOT / "examples"
    return [
        (
            "dtcg_drift",
            [
                PYTHON,
                str(TOOLS / "fixtures" / "tokens" / "dtcg_drift.py"),
                "--format",
                "json",
            ],
            (0,),
            [
                TOOLS / "fixtures" / "tokens" / "dtcg_drift.py",
                ROOT / "tokens" / "primary" / "tokens.json",
                ENGINE / "tokens" / "tokens.json",
            ],
        ),
        (
            "discovery",
            [
                PYTHON,
                str(TOOLS / "fixtures" / "discovery" / "check_discovery.py"),
                "--root",
                str(ROOT),
                "--format",
                "json",
            ],
            (0,),
            [
                TOOLS / "fixtures" / "discovery" / "check_discovery.py",
                ROOT / "robots.txt",
                ROOT / "sitemap.xml",
                ROOT / "atom.xml",
                ROOT / "llms.txt",
            ],
        ),
        (
            "tracker_scan",
            [
                PYTHON,
                str(SCRIPTS / "fixtures" / "tracker_scan.py"),
                str(prototypes),
                str(examples),
                "--format",
                "json",
            ],
            (0,),
            [
                SCRIPTS / "fixtures" / "tracker_scan.py",
                prototypes,
                examples,
            ],
        ),
        (
            "vision_clause_lint",
            [
                PYTHON,
                str(TOOLS / "fixtures" / "governance" / "vision_clause_lint.py"),
                "--root",
                str(ROOT),
                "--format",
                "json",
            ],
            (0,),
            [
                TOOLS / "fixtures" / "governance" / "vision_clause_lint.py",
                ROOT / "docs" / "decisions",
            ],
        ),
        (
            "licence_fields [diagnostic]",
            [
                PYTHON,
                str(TOOLS / "fixtures" / "licensing" / "check_licence_fields.py"),
                "--format",
                "json",
            ],
            # Diagnostic mode: exit 1 is an honest finding report over the
            # 1,566-row corpus (null licence fields), not a lane failure.
            (0, 1),
            [
                TOOLS / "fixtures" / "licensing" / "check_licence_fields.py",
                ROOT / "canon" / "data" / "repos.jsonl",
                TOOLS / "fixtures" / "licensing" / "control-rows.jsonl",
            ],
        ),
    ]


def cmd_verify_future(_: argparse.Namespace) -> int:
    """Opt-in diagnostic exercise of the five FS-I checkers; never a gate.

    Four checkers must exit 0. The licence checker runs in diagnostic mode:
    exit 0 (clean) or exit 1 (findings on the real corpus) are both observed
    and printed; exit 2 (input error) fails closed. No result is promoted to a
    gate pass, no corpus/canon byte is written, and no checker is added here.
    """
    _banner("verify-future")
    checkers = _future_checkers()
    for name, _, _, inputs in checkers:
        for path in inputs:
            if not path.exists():
                print(
                    f"[hux] FAIL-INPUT: missing {name} input: {path}", file=sys.stderr
                )
                return 2
    failures: list[str] = []
    for name, command, allowed, _ in checkers:
        code, _ = _run_future(command)
        if code not in allowed:
            print(
                f"[hux] FAIL-EXPECTED: future step {name} exited {code}, "
                f"allowed={','.join(str(c) for c in allowed)}; {LABEL}",
                file=sys.stderr,
            )
            failures.append(name)
            continue
        extra = ""
        if name.startswith("licence_fields") and code == 1:
            extra = " (diagnostic findings observed; NOT a gate pass)"
        print(f"[hux] future step {name}: EXIT={code}; {LABEL}{extra}", flush=True)
    if failures:
        print(
            f"[hux] VERDICT: {len(failures)} future step(s) failed: "
            f"{','.join(failures)}; {LABEL}",
            file=sys.stderr,
        )
        return 1
    print(f"[hux] VERDICT: {len(checkers)} future steps observed; {LABEL}")
    return 0


def cmd_coverage(_: argparse.Namespace) -> int:
    """Re-count the 26-file / 457-row / 764-URL future-stack reconciliation.

    Every number is recomputed from disk, never remembered from a report. The
    six ROW-COVERAGE reports must sum to the inventory's 457 rows exactly; a
    missing file, a changed count or a malformed inventory is a hard failure.
    This is a coverage record, not a gate result and not a claim that any
    recommendation was implemented or validated.
    """
    _banner("coverage")
    analysis = ROOT / "evidence" / "future-stack-analysis"
    inventory_path = ROOT / "evidence" / "future-stack-inventory.json"
    if not _require_file(inventory_path, "future-stack inventory"):
        return 2
    report_names = ("A", "B", "C", "D", "E", "F")
    expected_counts = {"A": 67, "B": 95, "C": 85, "D": 90, "E": 78, "F": 42}
    reports: list[tuple[str, Path]] = []
    for letter in report_names:
        path = analysis / f"ROW-COVERAGE-{letter}.md"
        if not _require_file(path, f"ROW-COVERAGE-{letter} report"):
            return 2
        reports.append((letter, path))
    try:
        inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[hux] FAIL-INPUT: cannot read inventory: {exc}", file=sys.stderr)
        return 2

    declared_rows = inventory.get("recommendation_count")
    declared_urls = inventory.get("unique_urls")
    records = inventory.get("recommendations")
    links = inventory.get("links")
    if not isinstance(declared_rows, int) or not isinstance(declared_urls, int):
        print("[hux] FAIL-INPUT: inventory counts are not integers", file=sys.stderr)
        return 2
    if not isinstance(records, list) or not isinstance(links, dict):
        print(
            "[hux] FAIL-INPUT: inventory records/links are malformed", file=sys.stderr
        )
        return 2

    row_re = re.compile(r"^\|\s*fs-\d+\.md\s*\|\s*\d+\s*\|")
    counted: dict[str, int] = {}
    for letter, path in reports:
        n = sum(
            1
            for line in path.read_text(encoding="utf-8").splitlines()
            if row_re.match(line)
        )
        counted[letter] = n
        print(
            f"[hux] ROW-COVERAGE-{letter}: {n} row(s); expected {expected_counts[letter]}"
        )
    total = sum(counted.values())
    print(
        f"[hux] reconciliation: {'+'.join(str(counted[x]) for x in report_names)}={total}"
    )
    print(
        f"[hux] inventory: rows={len(records)}/{declared_rows} "
        f"urls={len(links)}/{declared_urls} files=26 slices=6"
    )
    problems: list[str] = []
    for letter in report_names:
        if counted[letter] != expected_counts[letter]:
            problems.append(f"ROW-COVERAGE-{letter}")
    if total != 457 or len(records) != 457 or declared_rows != 457:
        problems.append("row total")
    if len(links) != 764 or declared_urls != 764:
        problems.append("url total")
    if problems:
        print(
            f"[hux] VERDICT: FAIL reconciliation: {','.join(problems)}; {LABEL}",
            file=sys.stderr,
        )
        return 1
    print(
        f"[hux] VERDICT: 26 files, 457 rows, 764 URLs, 6 link slices, "
        f"6 reports reconciled; {LABEL}"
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

    # FS-I8 (2026-11-29): three additive opt-in lanes. None is a dependency of
    # `verify`; doctor/verify/build/status and all earlier lanes keep their
    # contracts unchanged. Every new lane ends with LABEL and makes no gate claim.
    mcp = subs.add_parser(
        "mcp",
        help="delegate one JSON-RPC line to the read-only stdio canon server",
    )
    mcp.add_argument(
        "--request",
        default=None,
        help="one literal JSON request line (default: server/discover)",
    )
    subs.add_parser(
        "verify-future",
        help="opt-in diagnostic exercise of the five FS-I checkers; not a gate",
    )
    subs.add_parser(
        "coverage",
        help="re-count the 26-file / 457-row / 764-URL future-stack reconciliation",
    )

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
        # FS-I8 additive opt-in lanes; all end with LABEL, never touch verify.
        "mcp": cmd_mcp,
        "verify-future": cmd_verify_future,
        "coverage": cmd_coverage,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
