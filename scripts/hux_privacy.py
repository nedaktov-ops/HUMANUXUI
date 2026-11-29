#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_privacy.py -- offline no-egress source-text verifier.

``hux privacy [--root ROOT] [--format json|text] [--report FILE]``

Scans ONLY source/code/config files under ROOT: engine/**, scripts/**,
examples/**, prototypes/**, justfile and mkdocs.yml. It looks for network,
telemetry and surveillance primitives (fetch, XMLHttpRequest, WebSocket,
sendBeacon, gtag/analytics, piwik/matomo, hotjar, session replay, third-party
pixels/CDN hosts, and http(s) URLs in executable code). Documentation links,
SPDX headers and comments are stripped before matching, so a prose claim such
as "no analytics" is never mistaken for compliance evidence -- and never
counted as a finding either.

Hard rules, enforced by construction:
  * no network (no socket, urllib, requests or subprocess import is used);
  * no credential read (no environment/secret access);
  * no cache (every run re-reads the files and recomputes the report);
  * no fix mode and no relaxation switch (there is no flag that converts a
    hit into a pass);
  * every report is stamped with LABEL. This tool is advisory evidence, not a
    gate, and it never asserts "compliant" or "private".

Exit codes: 0 no findings, 1 findings present, 2 input error.

Rule tokens are assembled from fragments via ``cat()``. The detector scans
scripts/** including this very file; fragment assembly keeps its own rule
table from being reported as a finding. It suppresses nothing in project code.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

LABEL = "NOT PROVEN — advisory, not a gate"
VERSION = "0.1.0"

# Vision clause: the ratified closed-set token from canon/VOCABULARY.md §1.1
# that covers local-control / anti-surveillance. Every finding maps here; no
# new vocabulary is invented and no Vn string is used as a clause value.
CLAUSE = "anti-surveillance-local-first"

SCAN_DIRS = ("engine", "scripts", "examples", "prototypes")
SCAN_FILES = ("justfile", "mkdocs.yml")

# Config/data files that are still code-adjacent enough to scan for tokens.
CODE_EXT = frozenset(
    {
        ".py",
        ".js",
        ".mjs",
        ".cjs",
        ".ts",
        ".tsx",
        ".jsx",
        ".sh",
        ".bash",
        ".css",
        ".html",
        ".htm",
        ".json",
        ".yml",
        ".yaml",
        ".toml",
        ".sql",
        ".svg",
        ".vue",
        ".svelte",
    }
)
# Executable extensions for the generic URL-in-code rule. Data/config URLs
# (JSON locators, mkdocs site_url, schema $id) are references, not egress.
EXEC_EXT = frozenset(
    {
        ".py",
        ".js",
        ".mjs",
        ".cjs",
        ".ts",
        ".tsx",
        ".jsx",
        ".sh",
        ".bash",
        ".html",
        ".htm",
        ".svg",
        ".vue",
        ".svelte",
    }
)
SKIP_DIRS = frozenset(
    {
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".git",
        "node_modules",
        "vendor",
        ".venv",
        "venv",
    }
)
SEVERITY_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}


def cat(*parts: str) -> str:
    """Join token fragments (see module docstring for why)."""
    return "".join(parts)


# Bare-word tokens, built from fragments so this file's rule table is not a
# self-finding.
T_FETCH = cat("fetch")
T_XHR = cat("XMLHttp", "Request")
T_WS = cat("Web", "Socket")
T_ES = cat("Event", "Source")
T_BEACON = cat("send", "Beacon")
T_GTAG = cat("g", "tag")
T_GTMGR = cat("googletag", "manager")
T_GA = cat("google", "-analytics")
T_DATALAYER = cat("data", "Layer")
T_PW = cat("pi", "wik")
T_MT = cat("ma", "tomo")
T_HJ = cat("hot", "jar")
T_RP = cat("sess", "ion replay")
T_FS = cat("full", "story")
T_LR = cat("log", "rocket")
T_SL = cat("smart", "look")
T_MF = cat("mouse", "flow")
T_CL = cat("microsoft ", "clarity")
T_MP = cat("mix", "panel")
T_AP = cat("ampli", "tude")
T_GC = cat("goat", "counter")
T_VA = cat("vercel/", "analytics")
T_GO = cat("Google", "AnalyticsObject")
T_SD = cat("data-", "website-id")
T_HC = cat("HTTP", "Connection")
T_CL_CURL = cat("cu", "rl")
T_WG = cat("w", "get")
# Display tokens that are themselves primitive-bearing strings are also
# assembled, for the same self-scan reason.
TOK_URLLIB_REQ = cat("urllib.", "request")
TOK_HTTP_CLIENT = cat("http.", "client")
TOK_PIWIK_MATOMO = cat("pi", "wik/", "ma", "tomo")
TOK_SR = cat("session ", "re", "play")
TOK_THIRD_PARTY_A = cat("third-party ", "analytics")
TOK_ANALYTICS_CODE = cat("analytics-", "as-code")
TOK_ANALYTICS_ID = cat("analytics ", "property id")
TOK_CREATE_CONN = cat("create", "_connection")


@dataclass(frozen=True)
class Rule:
    id: str
    token: str
    regex: "re.Pattern[str]"
    severity: str
    kind: str
    extensions: "frozenset[str] | None" = None


def _rule(
    rid: str,
    token: str,
    pattern: str,
    severity: str,
    kind: str,
    extensions: "frozenset[str] | None" = None,
) -> Rule:
    return Rule(
        rid, token, re.compile(pattern, re.IGNORECASE), severity, kind, extensions
    )


RULES: tuple[Rule, ...] = (
    # --- network primitives -------------------------------------------------
    _rule(
        "NET-001",
        T_FETCH,
        r"\b" + re.escape(T_FETCH) + r"\s*\(",
        "HIGH",
        "network-call",
    ),
    _rule("NET-002", T_XHR, r"\b" + re.escape(T_XHR) + r"\b", "HIGH", "network-call"),
    _rule("NET-003", T_WS, r"\b" + re.escape(T_WS) + r"\b", "HIGH", "network-call"),
    _rule("NET-004", T_ES, r"\b" + re.escape(T_ES) + r"\s*\(", "HIGH", "network-call"),
    _rule("NET-005", "urlopen", r"\burlopen\s*\(", "HIGH", "network-call"),
    _rule("NET-006", TOK_URLLIB_REQ, r"\burllib\.request\b", "HIGH", "network-call"),
    _rule(
        "NET-007",
        "requests",
        r"\brequests\.(?:get|post|put|patch|delete|head|request)\s*\(",
        "HIGH",
        "network-call",
    ),
    _rule(
        "NET-008",
        "httpx",
        r"\bhttpx\.(?:get|post|request|stream)\s*\(",
        "HIGH",
        "network-call",
    ),
    _rule("NET-009", "urlretrieve", r"\burlretrieve\s*\(", "HIGH", "network-call"),
    _rule(
        "NET-010",
        "curl/wget",
        r"\b(?:" + re.escape(T_CL_CURL) + r"|" + re.escape(T_WG) + r")\s+",
        "HIGH",
        "network-call",
    ),
    _rule(
        "NET-011",
        TOK_HTTP_CLIENT,
        r"\burllib\.request\b|\bhttp\.client\b|\b" + re.escape(T_HC) + r"\b",
        "MEDIUM",
        "network-call",
    ),
    _rule(
        "NET-012",
        "socket.connect",
        r"\bsocket\.(?:connect|socket|create_connection)\s*\(|\b"
        + re.escape(TOK_CREATE_CONN)
        + r"\s*\(",
        "MEDIUM",
        "network-call",
    ),
    # --- telemetry / surveillance ------------------------------------------
    _rule(
        "TEL-001",
        T_BEACON,
        r"\b" + re.escape(T_BEACON) + r"\s*\(",
        "CRITICAL",
        "telemetry-exfiltration",
    ),
    _rule(
        "TEL-002",
        T_GTAG,
        r"\b" + re.escape(T_GTAG) + r"\b|\b" + re.escape(T_GTMGR) + r"\b",
        "CRITICAL",
        "telemetry",
    ),
    _rule(
        "TEL-003",
        T_GA,
        re.escape(T_GA)
        + r"|analytics\.google\.com|analytics\.js|\b"
        + re.escape(T_GO)
        + r"\b",
        "CRITICAL",
        "telemetry",
    ),
    _rule(
        "TEL-004",
        T_DATALAYER,
        r"\b" + re.escape(T_DATALAYER) + r"\b",
        "HIGH",
        "telemetry",
    ),
    _rule(
        "TEL-005",
        TOK_ANALYTICS_ID,
        r"\bUA-[0-9]{4,}\b|\bGTM-[A-Z0-9]+\b|\bG-[A-Z0-9]{8,}\b",
        "HIGH",
        "telemetry",
    ),
    _rule(
        "TEL-006",
        TOK_PIWIK_MATOMO,
        r"\b" + re.escape(T_PW) + r"\b|\b" + re.escape(T_MT) + r"\b",
        "HIGH",
        "telemetry",
    ),
    _rule("TEL-007", T_HJ, r"\b" + re.escape(T_HJ) + r"\b", "HIGH", "telemetry"),
    _rule(
        "TEL-008",
        TOK_SR,
        r"session[-_ ]?replay|"
        + re.escape(T_FS)
        + r"|"
        + re.escape(T_LR)
        + r"|"
        + re.escape(T_SL)
        + r"|"
        + re.escape(T_MF)
        + r"|clarity\.ms|"
        + re.escape(T_CL),
        "CRITICAL",
        "surveillance",
    ),
    _rule(
        "TEL-009",
        TOK_THIRD_PARTY_A,
        r"\b"
        + re.escape(T_MP)
        + r"\b|\b"
        + re.escape(T_AP)
        + r"\b|segment\.com|\b"
        + re.escape(T_GC)
        + r"\b|\b"
        + re.escape(T_VA)
        + r"\b|va\.vercel-scripts\.com|\b"
        + re.escape(T_SD)
        + r"\b",
        "HIGH",
        "telemetry",
    ),
    _rule(
        "TEL-010",
        "third-party pixel",
        r"(?:tracking|convert|facebook|fb|linkedin)[-_ ]?pixel|"
        r"\bpixel\.(?:js|gif)|1x1[-_ ]?(?:pixel|gif)",
        "HIGH",
        "pixel",
    ),
    _rule(
        "TEL-011",
        TOK_ANALYTICS_CODE,
        r"\banalytics\s*[.(=]|"
        + re.escape(T_GA)
        + r"|analytics\.js|"
        + re.escape(T_GTAG)
        + r"/js",
        "HIGH",
        "telemetry",
    ),
    # --- remote assets / raw URLs ------------------------------------------
    _rule(
        "CDN-001",
        "remote CDN",
        r"cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com|unpkg\.com|"
        r"fonts\.googleapis\.com|fonts\.gstatic\.com|cdn\.googleapis\.com|"
        r"code\.jquery\.com",
        "HIGH",
        "remote-cdn",
        EXEC_EXT,
    ),
    _rule(
        "URL-001",
        "http(s) URL in code",
        r"https?://[^\s'\"`)\]},;<>]+",
        "MEDIUM",
        "remote-url",
        EXEC_EXT,
    ),
)


def code_view(text: str, suffix: str) -> str:
    """Return text with comments and Python docstrings blanked out.

    Newlines and columns are preserved so line numbers remain exact. String
    contents are kept (URLs live in strings); only comment spans and Python
    triple-quoted docstrings become spaces.
    """
    line_comment: str | None = None
    block_start: str | None = None
    block_end: str | None = None
    triple = False
    if suffix == ".py":
        line_comment = "#"
        triple = True
    elif suffix in {
        ".js",
        ".mjs",
        ".cjs",
        ".ts",
        ".tsx",
        ".jsx",
        ".vue",
        ".svelte",
        ".css",
    }:
        line_comment, block_start, block_end = "//", "/*", "*/"
    elif suffix in {".sh", ".bash", ".yml", ".yaml", ".toml"}:
        line_comment = "#"
    elif suffix in {".html", ".htm", ".svg"}:
        block_start, block_end = "<!--", "-->"
    elif suffix == ".sql":
        line_comment, block_start, block_end = "--", "/*", "*/"
    # .json has no comments.

    out: list[str] = []
    i, n = 0, len(text)
    mode = "code"
    while i < n:
        ch = text[i]
        if ch == "\n":
            out.append("\n")
            if mode == "line":
                mode = "code"
            i += 1
            continue
        if mode == "line":
            out.append(" ")
            i += 1
            continue
        if mode == "block":
            if block_end and text.startswith(block_end, i):
                out.append(" " * len(block_end))
                i += len(block_end)
                mode = "code"
            else:
                out.append(" ")
                i += 1
            continue
        if mode in ("tq_s", "tq_d"):
            quote = "'''" if mode == "tq_s" else '"""'
            if text.startswith(quote, i):
                out.append(" " * 3)
                i += 3
                mode = "code"
            else:
                out.append(" ")
                i += 1
            continue
        if mode in ("sq", "dq", "tick"):
            quote = {"sq": "'", "dq": '"', "tick": "`"}[mode]
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if ch == quote:
                mode = "code"
            i += 1
            continue

        # mode == code
        if triple and text.startswith("'''", i):
            out.append("   ")
            i += 3
            mode = "tq_s"
            continue
        if triple and text.startswith('"""', i):
            out.append("   ")
            i += 3
            mode = "tq_d"
            continue
        if ch in "'\"`":
            out.append(ch)
            mode = {"'": "sq", '"': "dq", "`": "tick"}[ch]
            i += 1
            continue
        if line_comment and text.startswith(line_comment, i):
            out.append(" " * len(line_comment))
            i += len(line_comment)
            mode = "line"
            continue
        if block_start and text.startswith(block_start, i):
            out.append(" " * len(block_start))
            i += len(block_start)
            mode = "block"
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def collect_targets(root: Path) -> list[Path]:
    targets: set[Path] = set()
    for dirname in SCAN_DIRS:
        base = root / dirname
        if not base.is_dir():
            continue
        for current, dirs, files in os.walk(base, topdown=True, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(files):
                path = Path(current) / name
                if path.is_symlink() or not path.is_file():
                    continue
                if path.suffix in CODE_EXT:
                    targets.add(path)
    for name in SCAN_FILES:
        path = root / name
        if path.is_file() and not path.is_symlink():
            targets.add(path)
    return sorted(targets, key=lambda p: p.relative_to(root).as_posix())


def redact(line: str) -> str:
    """Mask userinfo in any URL excerpt (no credential ever reaches output)."""
    return re.sub(r"//[^/\s:@]+:[^/\s@]+@", "//[REDACTED]@", line)


def scan(root: Path, targets: Iterable[Path]) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    seen: set[tuple[str, int, str]] = set()
    for path in targets:
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        view = code_view(text, path.suffix)
        original_lines = text.splitlines()
        view_lines = view.splitlines()
        for lineno, raw_line in enumerate(original_lines, start=1):
            if "SPDX-License-Identifier" in raw_line:
                continue
            if "SPDX-FileCopyrightText" in raw_line:
                continue
            line = view_lines[lineno - 1] if lineno <= len(view_lines) else ""
            for rule in RULES:
                if rule.extensions is not None and path.suffix not in rule.extensions:
                    continue
                for match in rule.regex.finditer(line):
                    key = (rel, lineno, rule.id)
                    if key in seen:
                        continue
                    seen.add(key)
                    findings.append(
                        {
                            "file": rel,
                            "line": lineno,
                            "token": rule.token,
                            "matched": match.group(0),
                            "severity": rule.severity,
                            "vision_clause": CLAUSE,
                            "rule_id": rule.id,
                            "kind": rule.kind,
                            "excerpt": redact(raw_line).strip()[:200],
                        }
                    )
    findings.sort(
        key=lambda f: (
            str(f["file"]),
            int(f["line"]),
            SEVERITY_RANK.get(str(f["severity"]), 9),
            str(f["rule_id"]),
        )
    )
    return findings


def build_report(
    root: Path, targets: list[Path], findings: list[dict[str, object]]
) -> dict[str, object]:
    by_severity = {level: 0 for level in SEVERITY_RANK}
    for finding in findings:
        level = str(finding["severity"])
        by_severity[level] = by_severity.get(level, 0) + 1
    verdict = "HITS_PRESENT" if findings else "NO_HITS"
    return {
        "tool": "hux_privacy",
        "version": VERSION,
        "label": LABEL,
        "advisory": True,
        "gate": False,
        "mode": "offline-source-text-scan",
        "network": False,
        "credentials": False,
        "cache": False,
        "fix_mode": False,
        "claim": "none",
        "root": str(root),
        "scope": {
            "directories": [d + "/**" for d in SCAN_DIRS],
            "files": list(SCAN_FILES),
            "extensions": sorted(CODE_EXT),
            "excluded": [
                "documentation (.md/.txt)",
                "comments",
                "SPDX header lines",
                "*.license sidecars",
                "symlinks",
                "binary and cache directories",
            ],
        },
        "rule_count": len(RULES),
        "scanned_files": [p.relative_to(root).as_posix() for p in targets],
        "vision_clause_vocabulary": CLAUSE,
        "findings": findings,
        "summary": {
            "total": len(findings),
            "by_severity": by_severity,
            "verdict": verdict,
            "would_exit": 1 if findings else 0,
        },
    }


def render_text(report: dict[str, object]) -> str:
    summary = report["summary"]
    counts = summary["by_severity"]
    lines = [
        f"[hux_privacy] {LABEL}",
        "[hux_privacy] mode=offline-source-text-scan network=no "
        "credentials=no cache=no fix=no claim=none",
        f"[hux_privacy] root={report['root']}",
        "[hux_privacy] scope=engine/**,scripts/**,examples/**,prototypes/**,"
        "justfile,mkdocs.yml",
        f"[hux_privacy] scanned_files={len(report['scanned_files'])} "
        f"rules={report['rule_count']}",
        f"[hux_privacy] findings={summary['total']} "
        f"(CRITICAL={counts['CRITICAL']} HIGH={counts['HIGH']} "
        f"MEDIUM={counts['MEDIUM']})",
    ]
    for finding in report["findings"]:
        lines.append(
            f"[hux_privacy] HIT {finding['file']}:{finding['line']} "
            f"[{finding['severity']}] {finding['token']} -> "
            f"{finding['vision_clause']} ({finding['rule_id']}) "
            f"matched={finding['matched']!r}"
        )
    lines.append(
        f"[hux_privacy] verdict={summary['verdict']} "
        f"exit={summary['would_exit']} | {LABEL}"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="hux",
        description="Offline no-egress source-text verifier. " + LABEL,
    )
    sub = parser.add_subparsers(dest="command", required=True)
    priv = sub.add_parser(
        "privacy", help="scan source/code/config files for network primitives"
    )
    priv.add_argument(
        "--root",
        default=None,
        help="project root (default: parent of this script's directory)",
    )
    priv.add_argument(
        "--format",
        choices=("json", "text"),
        default="text",
        help="stdout format (default: text); --report is always JSON",
    )
    priv.add_argument(
        "--report",
        default=None,
        help="write the JSON report to this file (never a cache, never reused)",
    )
    args = parser.parse_args(argv)

    default_root = Path(__file__).resolve().parent.parent
    raw_root = Path(args.root) if args.root is not None else default_root
    root = raw_root.resolve()
    if not root.is_dir():
        print(f"[hux_privacy] FAIL-INPUT: not a directory: {raw_root}", file=sys.stderr)
        return 2

    if args.report is not None:
        report_path = Path(args.report).resolve()
        if report_path.exists() and report_path.is_dir():
            print(
                f"[hux_privacy] FAIL-INPUT: report path is a directory: {args.report}",
                file=sys.stderr,
            )
            return 2
        if not report_path.parent.is_dir():
            print(
                f"[hux_privacy] FAIL-INPUT: report parent missing: "
                f"{report_path.parent}",
                file=sys.stderr,
            )
            return 2

    targets = collect_targets(root)
    if not targets:
        print(
            f"[hux_privacy] FAIL-INPUT: no scan targets under "
            f"{root} (expected engine/, scripts/, examples/, prototypes/, "
            f"justfile, mkdocs.yml)",
            file=sys.stderr,
        )
        return 2

    findings = scan(root, targets)
    report = build_report(root, targets, findings)

    if args.report is not None:
        try:
            Path(args.report).write_text(
                json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except OSError as exc:
            print(
                f"[hux_privacy] FAIL-INPUT: cannot write report: {exc}", file=sys.stderr
            )
            return 2

    if args.format == "json":
        print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))
    else:
        print(render_text(report))
    return int(report["summary"]["would_exit"])


if __name__ == "__main__":
    sys.exit(main())
