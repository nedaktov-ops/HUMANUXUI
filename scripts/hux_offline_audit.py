#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Superior mechanisms studied (NOT invoked; no network, no code copied):
#   https://github.com/ipfs/kubo
#   https://github.com/vite-pwa/vite-plugin-pwa
"""hux_offline_audit.py -- static audit of a generated offline shell.

CUSTOM RECIPE: durable-evidence engineer -- content-addressed evidence and an
offline shell that never phones home. This *ports a mechanism*, not code:

  * https://github.com/vite-pwa/vite-plugin-pwa
    Superior mechanism: offline support is a generated manifest + service
    worker produced from one declared input. We keep the artifact pair and
    close the loop with a *static* audit of what was actually generated. We drop
    Workbox, the npm/Vite toolchain, the refresh prompt and every remote call.
    Generation is not verification: the audit never drives a browser, so it is
    NOT PROVEN that the shell works offline in any real browser.

  * https://github.com/ipfs/kubo
    Cited as the sibling incorporation in RE-I6 (see hux_content_id.py): a
    generated artifact carries a fixed identity and a status instead of a
    claim. Generation here is byte-addressed by the companion tool; this audit
    asserts only the local-only shape of the pair.

Stdlib only, read-only, no socket, no credential, no git, no writes. The audit
checks exactly three things and reports every violation it finds:

  1. both generated artifacts exist (sw.js and manifest.webmanifest);
  2. neither contains an external URL or a tracking/network-call surface;
  3. every path they declare is local HTML -- the worker's PRECACHE entries
     must be validated relative HTML paths, and any URL-bearing manifest field
     must be local (a plain "./" start_url/scope is accepted).

Exit codes: 0 clean, 1 one or more violations, 2 input error (missing site dir,
missing/unreadable artifact, or bad flags). An optional leading "offline-audit"
token is accepted so the command reads as ``hux offline-audit --site-dir DIR``
without editing hux.py (another agent's file, intentionally untouched here).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Sequence

STAMP = "NOT PROVEN — static offline-shell audit, not an observed offline reload"
KUBO_URL = "https://github.com/ipfs/kubo"
VITE_PWA_URL = "https://github.com/vite-pwa/vite-plugin-pwa"
GENERATOR = "hux_offline_audit.py"
REQUIRED = ("manifest.webmanifest", "sw.js")

EXIT_OK = 0
EXIT_VIOLATION = 1
EXIT_INPUT = 2

# A precache URL is a POSIX relative path from the site root: no scheme, no
# leading slash or drive letter, no parent traversal, no doubled separators,
# no backslash, no query/fragment. This is the same grammar hux_pwa.py emits.
LOCAL_PATH = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._~/-]*$")
HTML_SUFFIXES = (".html", ".htm")
PRECACHE_RE = re.compile(r"var\s+PRECACHE\s*=\s*(\[.*?\])\s*;", re.DOTALL)

# Absolute/protocol-relative URLs and explicit external URI schemes. An
# *explicit* scheme list avoids flagging JSON keys such as "x-hux-status:" or
# the SPDX "Identifier:" token as if they were URLs.
URL_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "absolute or protocol-relative URL",
        re.compile(r"(?:[A-Za-z][A-Za-z0-9+.-]*:)?//"),
    ),
    (
        "external URI scheme",
        re.compile(
            r"\b(?:https?|wss?|ftps?|file|data|blob|mailto|tel|sms|ipfs|ipns|javascript):",
            re.IGNORECASE,
        ),
    ),
)

# A network call or an analytics/telemetry identifier is a breach in an
# artifact whose contract is "cache-only, no remote request, no tracking".
BREACH_TOKENS: tuple[tuple[str, str], ...] = (
    ("network call", "fetch("),
    ("network call", "XMLHttpRequest"),
    ("network call", "sendBeacon"),
    ("network call", "EventSource"),
    ("network call", "WebSocket"),
    ("network call", "importScripts("),
    ("tracking surface", "gtag"),
    ("tracking surface", "googletagmanager"),
    ("tracking surface", "google-analytics"),
    ("tracking surface", "analytics"),
    ("tracking surface", "tracking"),
    ("tracking surface", "telemetry"),
    ("tracking surface", "hotjar"),
    ("tracking surface", "mixpanel"),
    ("tracking surface", "doubleclick"),
    ("tracking surface", "quantserve"),
)

# Manifest fields that can carry a URL/path. "start_url" and "scope" legitimately
# hold "./" for a root-scoped offline shell; that value is allowed below.
URL_FIELDS = (
    "start_url",
    "scope",
    "src",
    "url",
    "serviceworker",
    "navigation_fallback",
)


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries the stamp."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux offline-audit",
        description=("Statically audit a generated offline shell. " + STAMP),
    )
    parser.add_argument(
        "--site-dir",
        required=True,
        help="directory holding generated sw.js and manifest.webmanifest",
    )
    return parser


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def _is_local_path(value: object) -> bool:
    """True for a relative, traversal-free POSIX path with no URL surface."""
    if not isinstance(value, str) or not value:
        return False
    if value.startswith(("/", "\\")) or "\\" in value:
        return False
    if "?" in value or "#" in value or "://" in value or value.startswith("//"):
        return False
    if not LOCAL_PATH.fullmatch(value) or "//" in value:
        return False
    return not any(part in ("", ".", "..") for part in value.split("/"))


def _is_local_html(value: object) -> bool:
    """True only for a local relative path ending in .html/.htm."""
    return _is_local_path(value) and str(value).lower().endswith(HTML_SUFFIXES)


def _is_local_ref(value: object) -> bool:
    """A manifest URL/path field: "./" (root scope) or any relative local path."""
    return value == "./" or _is_local_path(value)


def _scan_text(name: str, text: str) -> list[str]:
    """Find external URLs and tracking/network surfaces in one artifact."""
    findings: list[str] = []
    seen: set[tuple[str, str]] = set()

    def add(label: str, detail: str) -> None:
        key = (label, detail)
        if key not in seen:
            seen.add(key)
            findings.append("%s: %s (%s)" % (name, label, detail))

    for label, pattern in URL_PATTERNS:
        match = pattern.search(text)
        if match:
            add("external URL", "%s: %r" % (label, match.group(0)))
    lowered = text.lower()
    for label, token in BREACH_TOKENS:
        if token.lower() in lowered:
            add(label, repr(token))
    return findings


def _precache_entries(worker: str) -> tuple[list[str] | None, list[str]]:
    """Return (entries, findings); entries is None when no list was declared."""
    match = PRECACHE_RE.search(worker)
    if not match:
        return None, [
            "sw.js: no PRECACHE list found (nothing was declared to precache)"
        ]
    try:
        entries = json.loads(match.group(1))
    except (ValueError, TypeError) as exc:
        return None, ["sw.js: malformed PRECACHE list: %s" % exc]
    if not isinstance(entries, list):
        return None, ["sw.js: PRECACHE is not a JSON array"]
    findings: list[str] = []
    for index, entry in enumerate(entries):
        if not _is_local_html(entry):
            findings.append(
                "sw.js: PRECACHE[%d] is not a local HTML path: %r" % (index, entry)
            )
    return [str(entry) for entry in entries], findings


def _manifest_entries(manifest_text: str) -> list[str]:
    """Validate URL/path-bearing manifest fields; malformed JSON is a violation."""
    try:
        payload = json.loads(manifest_text)
    except (ValueError, TypeError) as exc:
        return ["manifest.webmanifest: malformed JSON: %s" % exc]
    if not isinstance(payload, dict):
        return ["manifest.webmanifest: top level is not a JSON object"]
    findings: list[str] = []

    def walk(node: object, field: str, trail: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                next_trail = "%s.%s" % (trail, key)
                if key in URL_FIELDS and not isinstance(value, (dict, list)):
                    if not _is_local_ref(value):
                        findings.append(
                            "manifest.webmanifest: %s is not local: %r"
                            % (next_trail, value)
                        )
                else:
                    walk(value, key, next_trail)
        elif isinstance(node, list):
            for index, item in enumerate(node):
                walk(item, field, "%s[%d]" % (trail, index))

    walk(payload, "", "manifest")
    return findings


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    if args_list and args_list[0] == "offline-audit":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    site = Path(args.site_dir).expanduser()
    if not site.is_dir():
        return _error("site dir is not a directory: %s" % site)

    texts: dict[str, str] = {}
    for name in REQUIRED:
        path = site / name
        if not path.is_file():
            return _error("required artifact is missing: %s" % path)
        if not os.access(str(path), os.R_OK):
            return _error("required artifact is not readable: %s" % path)
        try:
            texts[name] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            return _error("cannot read %s: %s" % (path, exc))

    print(STAMP)
    print("[hux offline-audit] site_dir=%s" % site)
    print("[hux offline-audit] artifacts present: %s" % ", ".join(REQUIRED))

    findings: list[str] = []
    for name in REQUIRED:
        findings.extend(_scan_text(name, texts[name]))

    entries, precache_findings = _precache_entries(texts["sw.js"])
    findings.extend(precache_findings)
    findings.extend(_manifest_entries(texts["manifest.webmanifest"]))

    if entries is not None:
        print("[hux offline-audit] checked %d precache path(s)" % len(entries))
        for entry in entries:
            print("[hux offline-audit]   %s" % entry)

    if findings:
        for number, finding in enumerate(findings, 1):
            print("[hux offline-audit] VIOLATION %d: %s" % (number, finding))
        print("[hux offline-audit] RESULT: %d violation(s) — NOT CLEAN" % len(findings))
        print(STAMP)
        return EXIT_VIOLATION

    print("[hux offline-audit] RESULT: CLEAN (0 violations)")
    print("[hux offline-audit] static checks only: no browser, no network, no claim")
    print(STAMP)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
