#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Offline tracker-domain scanner for *shipped* HTML/JS.

Contract (fs-24 Stage 1/8; fs-09 "no analytics SDK in a component"):

  * stdlib only. NO network, no DNS, no fetch, no subprocess, no credential.
  * Reads only .html/.htm/.js/.mjs files under the given path(s).
  * Tests and fixtures are NOT shipped assets and are skipped by default
    (a negative-control test that asserts "no gtag" must not self-trigger).
    Pass --include-tests to scan them deliberately.
  * Exit 0 = clean, 1 = hits, 2 = input error (no path, missing/unreadable
    path, bad --format). A hit blocks nothing by itself: this is advisory
    evidence for a human, never a gate verdict.

Usage:
  python3 scripts/fixtures/tracker_scan.py PATH [PATH ...]
                                       [--format text|json] [--include-tests]
"""

from __future__ import annotations

import argparse
import json
import os
import sys

# Curated third-party analytics/adtech/session-replay/error-telemetry hosts.
# Self-hosted aggregate counters do not appear here: they use our own domain.
TRACKER_DOMAINS = (
    "google-analytics.com",
    "googletagmanager.com",
    "googlesyndication.com",
    "googleadservices.com",
    "googleadservices",
    "doubleclick.net",
    "analytics.google.com",
    "googletagservices.com",
    "bat.bing.com",
    "ads-twitter.com",
    "connect.facebook.net",
    "graph.facebook.com",
    "hotjar.com",
    "clarity.ms",
    "fullstory.com",
    "mouseflow.com",
    "crazyegg.com",
    "mixpanel.com",
    "segment.com",
    "segment.io",
    "amplitude.com",
    "heap.io",
    "intercom.io",
    "plausible.io",
    "umami.is",
    "matomo.org",
    "piwik.org",
    "sentry.io",
    "newrelic.com",
    "nr-data.net",
    "browser-intake-datadoghq.com",
    "quantserve.com",
    "scorecardresearch.com",
    "chartbeat.com",
)

# Inline loader snippets that can appear without a literal host string.
LOADER_SIGNATURES = ("gtag(", "dataLayer.push(")

SCAN_EXTENSIONS = frozenset({".html", ".htm", ".js", ".mjs"})
EXCLUDED_DIRS = frozenset(
    {"tests", "fixtures", "__pycache__", ".git", "node_modules", ".pytest_cache"}
)
EXCLUDED_FILE_MARKERS = (".test.", ".spec.")


class InputError(Exception):
    """Raised for bad invocation or unreadable input; maps to exit 2."""


def _excluded(path: str, include_tests: bool) -> bool:
    """True for non-shipped paths (tests/fixtures) unless explicitly included."""
    if include_tests:
        return False
    parts = os.path.normpath(path).replace(os.sep, "/").split("/")
    if any(part in EXCLUDED_DIRS for part in parts[:-1]):
        return True
    name = parts[-1]
    return any(marker in name for marker in EXCLUDED_FILE_MARKERS)


def collect_files(paths: list[str], include_tests: bool) -> tuple[list[str], int]:
    """Return (sorted shipped files to scan, count of skipped paths)."""
    found: set[str] = set()
    skipped = 0
    for raw in paths:
        path = os.path.abspath(raw)
        if not os.path.exists(path):
            raise InputError("path does not exist: %s" % raw)
        if os.path.isfile(path):
            candidates = [path]
        elif os.path.isdir(path):
            candidates = []
            for root, dirs, files in os.walk(path):
                dirs[:] = sorted(
                    d for d in dirs if d not in EXCLUDED_DIRS or include_tests
                )
                for name in sorted(files):
                    candidates.append(os.path.join(root, name))
        else:
            raise InputError("not a regular file or directory: %s" % raw)
        for candidate in candidates:
            ext = os.path.splitext(candidate)[1].lower()
            if ext not in SCAN_EXTENSIONS:
                continue
            if _excluded(candidate, include_tests):
                skipped += 1
                continue
            found.add(candidate)
    return sorted(found), skipped


def scan_file(path: str) -> list[dict]:
    """Return hit records for one file. Decoding errors are an input error."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            lines = handle.readlines()
    except OSError as exc:
        raise InputError("cannot read %s: %s" % (path, exc.strerror or exc))
    except UnicodeDecodeError as exc:
        raise InputError("not UTF-8 text %s: %s" % (path, exc))

    hits: list[dict] = []
    for lineno, line in enumerate(lines, 1):
        lowered = line.lower()
        for domain in TRACKER_DOMAINS:
            if domain in lowered:
                hits.append(
                    {"path": path, "line": lineno, "kind": "domain", "match": domain}
                )
        for signature in LOADER_SIGNATURES:
            if signature in lowered:
                hits.append(
                    {
                        "path": path,
                        "line": lineno,
                        "kind": "signature",
                        "match": signature,
                    }
                )
    return hits


def render_text(
    paths: list[str], skipped: int, hits: list[dict], exit_code: int
) -> str:
    out = [
        "tracker_scan files_scanned=%d files_skipped=%d hits=%d exit=%d network=NONE"
        % (len(paths), skipped, len(hits), exit_code)
    ]
    for hit in hits:
        out.append(
            "HIT %s:%d kind=%s match=%s"
            % (hit["path"], hit["line"], hit["kind"], hit["match"])
        )
    return "\n".join(out)


def render_json(
    paths: list[str], skipped: int, hits: list[dict], exit_code: int
) -> str:
    return json.dumps(
        {
            "tool": "tracker_scan",
            "files_scanned": len(paths),
            "files_skipped": skipped,
            "hit_count": len(hits),
            "hits": hits,
            "exit": exit_code,
            "network": False,
        },
        indent=2,
        sort_keys=True,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="HTML/JS file or directory to scan")
    parser.add_argument(
        "--format", choices=("text", "json"), default="text", help="output format"
    )
    parser.add_argument(
        "--include-tests",
        action="store_true",
        help="also scan tests/fixtures (not shipped; off by default)",
    )
    args = parser.parse_args(argv)

    try:
        if not args.paths:
            raise InputError(
                "no path given (expected a shipped HTML/JS file or directory)"
            )
        files, skipped = collect_files(args.paths, args.include_tests)
        hits: list[dict] = []
        for path in files:
            hits.extend(scan_file(path))
        hits.sort(key=lambda h: (h["path"], h["line"], h["kind"], h["match"]))
    except InputError as exc:
        if args.format == "json":
            sys.stdout.write(
                json.dumps(
                    {"tool": "tracker_scan", "error": str(exc), "exit": 2},
                    indent=2,
                    sort_keys=True,
                )
                + "\n"
            )
        else:
            sys.stderr.write("tracker_scan INPUT ERROR: %s\n" % exc)
        return 2

    exit_code = 1 if hits else 0
    renderer = render_json if args.format == "json" else render_text
    sys.stdout.write(renderer(files, skipped, hits, exit_code) + "\n")
    sys.stdout.flush()
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
