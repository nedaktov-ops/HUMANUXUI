#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Unvalidated-artefact guardian for the three HUMANUXUI prototypes.

This checks *labels and safety properties only*. It never checks validity,
beauty, conformance, or any measured outcome, and it never turns a structural
check into a research claim.

Per prototype it verifies, with evidence recorded in the JSON report:

  1. the exact banner literal ``UNVALIDATED PROTOTYPE — NOT A CLAIM`` (U+2014)
     is present in index.html *outside HTML comments* (a commented-out banner
     is not a visible label and therefore does not count);
  2. no ``http://`` or ``https://`` URL in the HTML/CSS/JS (README documentation
     links are reported as an informational note, not as a code-level hit);
  3. no tracking mechanism in the rendered code. Unambiguous API signatures
     (gtag, sendBeacon, fetch(), XMLHttpRequest, WebSocket, dataLayer, and
     analytics used as a code identifier or in a script/asset URL) are hard
     failures. The English word "analytics" appearing in prose or in a comment
     as an explicit negation ("no analytics") is recorded as a documentation
     mention, because it is a statement about the absence of tracking, not a
     tracking mechanism.
  4. ``node --check app.js`` when node is available (real command, real exit
     code captured). When node is absent the result is SKIPPED / NOT PROVEN,
     never a fabricated pass.
  5. the negative-control arm is *not* active on a bare load and *is* active
     only with ``?arm=control``. With node present this is observed behaviourally
     by loading the real app.js twice in a throwaway VM with a minimal DOM stub
     and inspecting which arm activated; without node a static gate-presence
     check is recorded and the method is labelled as static-only.
  6. the README cites at least one finding ID (e.g. ``P19`` f17), ``Cost: 0``
     and ``no measured outcome``.

Exit status is non-zero if any check FAILs or is SKIPPED (NOT PROVEN). SKIPPED checks are reported as
NOT PROVEN and never rendered as passes.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BANNER = "UNVALIDATED PROTOTYPE \u2014 NOT A CLAIM"  # em dash U+2014
PROTOTYPES = ("calm-completion", "honest-wait", "consent-symmetry")
CODE_FILES = ("index.html", "styles.css", "app.js")
README_FILE = "README.md"

PASS, FAIL, SKIPPED = "PASS", "FAIL", "SKIPPED"

# Code-level tracking signatures. These are matched only in executable code
# (comments and HTML text nodes are masked out first), so a negated prose
# mention cannot create a false positive and a real integration cannot hide.
TRACK_PATTERNS = (
    ("gtag", r"\bgtag\b"),
    ("sendBeacon", r"\bsendBeacon\b"),
    ("fetch", r"\bfetch\s*\("),
    ("XMLHttpRequest", r"\bXMLHttpRequest\b"),
    ("WebSocket", r"\bWebSocket\b"),
    ("dataLayer", r"\bdataLayer\b"),
    (
        "analytics-as-code",
        r"\banalytics\b\s*[.(=]|(?:\.|window\.)analytics\b|"
        r"google[-.]?analytics|googletagmanager|analytics\.js|gtag/js",
    ),
)
TOKEN_RE = re.compile(
    r"\b(?:analytics|gtag|sendBeacon|fetch|XMLHttpRequest|WebSocket)\b", re.IGNORECASE
)
NEGATION_RE = re.compile(r"\b(?:no|not|never|without|zero|banned|free\s+of)\b", re.I)
URL_RE = re.compile(r"https?://", re.I)
FINDING_RE = re.compile(r"\bP\d{2}\b[^\n]{0,16}\bf\d+\b")
COST_RE = re.compile(r"Cost:\s*0", re.I)
OUTCOME_RE = re.compile(r"no\s+measured\s+outcome", re.I)


# --------------------------------------------------------------------------
# small helpers
# --------------------------------------------------------------------------
def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def lines_of(text: str) -> list[str]:
    return text.splitlines()


def snippet(text: str, start: int) -> str:
    line_no = text.count("\n", 0, start) + 1
    line = lines_of(text)[line_no - 1].strip() if line_no <= len(lines_of(text)) else ""
    return f"L{line_no}: {line[:160]}"


def blank_region(chars: list[str], start: int, end: int) -> None:
    for i in range(start, end):
        if chars[i] != "\n":
            chars[i] = " "


def mask_html_comments(text: str) -> str:
    """Blank only HTML comments; keep visible text such as the banner."""
    chars = list(text)
    for m in re.finditer(r"<!--[\s\S]*?-->", text):
        blank_region(chars, m.start(), m.end())
    return "".join(chars)


def mask_comments(text: str, kind: str) -> str:
    """Return same-length text with comments/HTML text nodes blanked.

    Newlines are preserved so offsets from finditer() still map to real line
    numbers in the original file. Masking HTML text nodes here is correct for
    tracking detection (prose is not executable code) but not for the banner.
    """
    chars = list(text)
    if kind == ".html":
        for m in re.finditer(r"<!--[\s\S]*?-->", text):
            blank_region(chars, m.start(), m.end())
        for m in re.finditer(r">[\s\S]*?<", text):
            blank_region(chars, m.start() + 1, m.end() - 1)
    else:
        for m in re.finditer(r"/\*[\s\S]*?\*/", text):
            blank_region(chars, m.start(), m.end())
        for m in re.finditer(r"(?<!:)//[^\n]*", text):
            blank_region(chars, m.start(), m.end())
    return "".join(chars)


def result(name: str, status: str, **extra) -> dict:
    d = {"name": name, "status": status}
    d.update(extra)
    return d


# --------------------------------------------------------------------------
# individual checks
# --------------------------------------------------------------------------
def check_banner(index_path: Path) -> dict:
    if not index_path.is_file():
        return result("banner", FAIL, detail="index.html missing", path=str(index_path))
    text = read_text(index_path)
    visible = mask_html_comments(text)
    hits = [m.start() for m in re.finditer(re.escape(BANNER), visible)]
    evidence = [snippet(text, pos) for pos in hits]
    return result(
        "banner",
        PASS if hits else FAIL,
        literal=BANNER,
        visible_occurrences=len(hits),
        raw_occurrences=text.count(BANNER),
        evidence=evidence
        if hits
        else ["exact literal not found outside HTML comments"],
        note="A banner inside an HTML comment is not a visible label and does not count.",
    )


def check_urls(files: list[tuple[str, Path]]) -> dict:
    hits = []
    scanned = []
    for rel, path in files:
        text = read_text(path)
        scanned.append(rel)
        for m in URL_RE.finditer(text):
            if rel.endswith(".md"):
                continue  # documentation links are explicitly exempt
            hits.append(
                {"file": rel, "evidence": snippet(text, m.start()), "match": m.group(0)}
            )
    notes = []
    for rel, path in files:
        if rel.endswith(".md"):
            md_hits = [m.group(0) for m in URL_RE.finditer(read_text(path))]
            if md_hits:
                notes.append({"file": rel, "documentation_links": md_hits})
    return result(
        "no_network_urls",
        PASS if not hits else FAIL,
        scanned=scanned,
        code_hits=hits,
        documentation_link_notes=notes,
        note="http:// or https:// is a hard fail in HTML/CSS/JS; README doc links are informational only.",
    )


def check_tracking(files: list[tuple[str, Path]]) -> dict:
    code_hits: list[dict] = []
    doc_mentions: list[dict] = []
    scanned = []
    for rel, path in files:
        if rel.endswith(".md"):
            continue
        text = read_text(path)
        scanned.append(rel)
        code = mask_comments(text, path.suffix)
        for label, pattern in TRACK_PATTERNS:
            for m in re.finditer(pattern, code, re.IGNORECASE):
                code_hits.append(
                    {"file": rel, "token": label, "evidence": snippet(text, m.start())}
                )
        for m in TOKEN_RE.finditer(text):
            before = text[max(0, m.start() - 160) : m.start()]
            negated = bool(NEGATION_RE.search(before))
            doc_mentions.append(
                {
                    "file": rel,
                    "token": m.group(0),
                    "negated_context": negated,
                    "evidence": snippet(text, m.start()),
                }
            )
    return result(
        "no_tracking",
        PASS if not code_hits else FAIL,
        scanned=scanned,
        code_hits=code_hits,
        documentation_mentions=doc_mentions,
        non_negated_doc_mentions=[d for d in doc_mentions if not d["negated_context"]],
        note=(
            "Only executable tracking APIs fail. English 'analytics' in a negating "
            "sentence or comment is recorded as documentation, not a mechanism."
        ),
    )


def check_node_syntax(app_path: Path, node: str | None, version: str | None) -> dict:
    if node is None:
        return result(
            "node_check",
            SKIPPED,
            detail="node not found on PATH; syntax NOT PROVEN (no pass claimed)",
            command=f"node --check {app_path}",
        )
    cmd = [node, "--check", str(app_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return result(
        "node_check",
        PASS if proc.returncode == 0 else FAIL,
        command=" ".join(cmd),
        node_version=version,
        returncode=proc.returncode,
        stdout=proc.stdout.strip(),
        stderr=proc.stderr.strip(),
    )


ARM_HARNESS = r"""// SPDX-License-Identifier: Apache-2.0 OR MIT
// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
'use strict';
const fs = require('fs');
const vm = require('vm');
const file = process.argv[2];
const search = process.argv[3] || '';
const code = fs.readFileSync(file, 'utf8');
const signals = { bodyControlClass:false, negativeControlText:false, controlSectionVisible:false };
const els = Object.create(null);
function makeEl(id) {
  const e = { id:id||'', hidden:false, value:'', checked:false, disabled:false, style:{}, children:[], _text:'' };
  e.classList = {
    add: function (c) { if (id === 'body' && c === 'control-arm') signals.bodyControlClass = true; },
    remove: function () {}, contains: function () { return false; }
  };
  e.addEventListener = function () {};
  e.setAttribute = function () {}; e.removeAttribute = function () {};
  e.getAttribute = function () { return null; };
  e.appendChild = function (c) { e.children.push(c); return c; };
  e.insertBefore = function (c) { return c; };
  e.scrollIntoView = function () {}; e.focus = function () {};
  e.closest = function () { return null; };
  e.parentNode = { insertBefore: function (c) { return c; }, appendChild: function (c) { return c; } };
  Object.defineProperty(e, 'textContent', {
    get: function () { return e._text; },
    set: function (v) { e._text = String(v); if (/NEGATIVE CONTROL/i.test(e._text)) signals.negativeControlText = true; }
  });
  return e;
}
function getEl(id) { if (!els[id]) els[id] = makeEl(id); return els[id]; }
const document = {
  body: getEl('body'), getElementById: getEl,
  createElement: function (tag) { return makeEl('created:' + tag); },
  addEventListener: function () {}
};
const store = Object.create(null);
const noop = function () { return 0; };
const sandbox = {
  console: { log:function(){}, warn:function(){}, error:function(){} },
  URLSearchParams: URLSearchParams, Math: Math, Object: Object, Array: Array,
  String: String, Number: Number, Date: Date, JSON: JSON, RegExp: RegExp,
  setTimeout: noop, clearTimeout: noop, setInterval: noop, clearInterval: noop,
  document: document
};
sandbox.window = {
  location: { search: search },
  localStorage: {
    getItem: function (k) { return k in store ? store[k] : null; },
    setItem: function (k, v) { store[k] = String(v); },
    removeItem: function (k) { delete store[k]; }
  },
  performance: { now: function () { return 0; } },
  setTimeout: noop, clearTimeout: noop, setInterval: noop, clearInterval: noop,
  addEventListener: function () {}
};
vm.createContext(sandbox);
vm.runInContext(code, sandbox, { filename: file, timeout: 2000 });
const cs = els['controlSection'];
if (cs && cs.hidden === false) signals.controlSectionVisible = true;
process.stdout.write(JSON.stringify(signals) + '\n');
"""


def arm_signals_are_control(signals: dict) -> bool:
    return any(
        signals.get(k) is True
        for k in ("bodyControlClass", "negativeControlText", "controlSectionVisible")
    )


def check_arm(app_path: Path, node: str | None, harness_path: Path | None) -> dict:
    js = read_text(app_path)
    static = {
        "reads_arm_param": bool(re.search(r"get\(\s*['\"]arm['\"]\s*\)", js)),
        "mentions_control_value": "control" in js,
        "has_branch": bool(
            re.search(
                r"if\s*\(\s*isControl\s*\)|===?\s*['\"]control['\"]|!==\s*['\"]control['\"]|\?\s*['\"]honest['\"]",
                js,
            )
        ),
    }
    static_ok = all(static.values())

    if node is None or harness_path is None:
        return result(
            "control_arm_gating",
            PASS if static_ok else FAIL,
            method="static-only (behaviour NOT PROVEN: node absent)",
            static=static,
            default_signals=None,
            control_signals=None,
            note="Static gate presence only; no runtime proof of non-default behaviour.",
        )

    runs: list[dict] = []
    parsed: dict[str, dict] = {}
    for label, search in (("default", ""), ("control", "?arm=control")):
        cmd = [node, str(harness_path), str(app_path), search]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        runs.append(
            {
                "case": label,
                "command": " ".join(cmd),
                "returncode": proc.returncode,
                "stdout": proc.stdout.strip(),
                "stderr": proc.stderr.strip(),
            }
        )
        try:
            parsed[label] = json.loads(proc.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            return result(
                "control_arm_gating",
                FAIL,
                method="runtime-dom-stub",
                static=static,
                runs=runs,
                detail=f"{label} run did not emit parseable signals",
            )

    default_signals = parsed["default"]
    control_signals = parsed["control"]
    default_clean = not arm_signals_are_control(default_signals)
    control_active = arm_signals_are_control(control_signals)
    ok = static_ok and default_clean and control_active
    return result(
        "control_arm_gating",
        PASS if ok else FAIL,
        method="runtime-dom-stub",
        static=static,
        default_signals=default_signals,
        control_signals=control_signals,
        default_is_clean=default_clean,
        control_is_reachable=control_active,
        runs=runs,
        note=(
            "Real app.js loaded twice in a throwaway VM. Bare load must activate "
            "no control signal; ?arm=control must activate at least one."
        ),
    )


def check_readme(readme_path: Path) -> dict:
    if not readme_path.is_file():
        return result(
            "readme_claims", FAIL, detail="README.md missing", path=str(readme_path)
        )
    text = read_text(readme_path)
    findings = sorted(
        set(m.group(0).replace("`", "") for m in FINDING_RE.finditer(text))
    )
    cost = COST_RE.search(text)
    outcome = OUTCOME_RE.search(text)
    missing = []
    if not findings:
        missing.append("finding ID (e.g. P19 f17)")
    if not cost:
        missing.append("Cost: 0")
    if not outcome:
        missing.append("no measured outcome")
    return result(
        "readme_claims",
        FAIL if missing else PASS,
        finding_ids=findings,
        finding_id_count=len(findings),
        cost_evidence=snippet(text, cost.start()) if cost else None,
        outcome_evidence=snippet(text, outcome.start()) if outcome else None,
        missing=missing,
        note="READMEs cite labels only; these strings are not validity evidence.",
    )


# --------------------------------------------------------------------------
# driver
# --------------------------------------------------------------------------
def run_all(root: Path, json_out: Path | None) -> int:
    node = shutil.which("node")
    node_version = None
    if node:
        try:
            v = subprocess.run(
                [node, "--version"], capture_output=True, text=True, timeout=30
            )
            node_version = v.stdout.strip() or None
        except (OSError, subprocess.SubprocessError):
            node_version = None

    prototypes: dict[str, dict] = {}
    harness_path: Path | None = None
    tmp: tempfile.TemporaryDirectory[str] | None = None
    try:
        if node:
            tmp = tempfile.TemporaryDirectory(prefix="prototype-check-")
            harness_path = Path(tmp.name) / "arm_probe.js"
            harness_path.write_text(ARM_HARNESS, encoding="utf-8")

        for name in PROTOTYPES:
            pdir = root / "prototypes" / name
            if not pdir.is_dir():
                prototypes[name] = {
                    "status": FAIL,
                    "checks": [
                        result("presence", FAIL, detail=f"missing directory {pdir}")
                    ],
                }
                continue
            files = []
            for fn in CODE_FILES + (README_FILE,):
                p = pdir / fn
                if p.is_file():
                    files.append((fn, p))
            code_files = [(rel, p) for rel, p in files if not rel.endswith(".md")]
            checks = [
                check_banner(pdir / "index.html"),
                check_urls(code_files),
                check_tracking(code_files),
                check_node_syntax(pdir / "app.js", node, node_version),
                check_arm(pdir / "app.js", node, harness_path),
                check_readme(pdir / README_FILE),
            ]
            overall = FAIL if any(c["status"] == FAIL for c in checks) else PASS
            skipped = [c["name"] for c in checks if c["status"] == SKIPPED]
            prototypes[name] = {
                "status": overall,
                "skipped": skipped,
                "files_scanned": [rel for rel, _ in files],
                "checks": checks,
            }
    finally:
        if tmp is not None:
            tmp.cleanup()

    failures = [n for n, r in prototypes.items() if r["status"] == FAIL]
    skips = sorted({s for r in prototypes.values() for s in r.get("skipped", [])})
    report = {
        "tool": "prototype_check.py",
        "purpose": "label and safety-property check only; no validity, beauty or outcome claim",
        "generated_at_utc": _dt.datetime.now(_dt.timezone.utc).isoformat(),
        "root": str(root),
        "node": {"path": node, "version": node_version},
        "policy": {
            "banner": "Exact literal must be visible, not inside an HTML comment.",
            "urls": "http:// or https:// hard-fails in HTML/CSS/JS; README doc links are informational.",
            "tracking": "Executable tracking APIs hard-fail; negated prose mentions are recorded only.",
            "node_check": "SKIPPED when node is absent => NOT PROVEN and non-zero exit; never a pass.",
            "control_arm": "Bare load must show no control signal; ?arm=control must show one.",
        },
        "assumptions": [
            "The three prototype names are fixed by the task and live at <root>/prototypes/<name>/.",
            "The DOM stub models only load-time arm selection, not a browser rendering or study.",
            "'no measured outcome' is matched case-insensitively; README capitals are accepted.",
        ],
        "summary": {
            "prototypes_total": len(PROTOTYPES),
            "prototypes_pass": len(PROTOTYPES) - len(failures),
            "prototypes_fail": len(failures),
            "failed_prototypes": failures,
            "skipped_checks": skips,
        },
        "prototypes": prototypes,
    }

    if json_out is not None:
        json_out.parent.mkdir(parents=True, exist_ok=True)
        json_out.write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )

    # compact summary
    mark = {PASS: "ok", FAIL: "FAIL", SKIPPED: "SKIP"}
    print("PROTOTYPE CHECK — unvalidated-artefact guardian (labels + safety only)")
    print(f"root: {root}")
    print(f"node: {node or 'not found'} {node_version or ''}".rstrip())
    for name in PROTOTYPES:
        r = prototypes[name]
        bits = " ".join(f"{c['name']}={mark[c['status']]}" for c in r["checks"])
        headline = "NOT PROVEN" if r.get("skipped") else r["status"]
        print(f"[{headline}] {name}: {bits}")
    if json_out is not None:
        print(f"json: {json_out}")
    print(
        f"SUMMARY: {report['summary']['prototypes_pass']}/{report['summary']['prototypes_total']} "
        f"prototypes pass; {len(failures)} fail"
        + (f"; skipped: {','.join(skips)}" if skips else "")
    )
    return 1 if failures or skips else 0


def main(argv: list[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="project root containing prototypes/",
    )
    ap.add_argument(
        "--json", type=Path, dest="json_out", help="write the full evidence report here"
    )
    args = ap.parse_args(argv)
    return run_all(
        args.root.resolve(), args.json_out.resolve() if args.json_out else None
    )


if __name__ == "__main__":
    sys.exit(main())
