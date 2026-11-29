#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_pwa.py — generate a static web app manifest and a minimal offline worker.

CUSTOM RECIPE: durable-offline packager. This *ports a mechanism*, not code:

  * https://github.com/vite-pwa/vite-plugin-pwa
    superior mechanism: generated manifest + offline service worker. We keep
    the shape — one declared input produces a manifest and a worker as build
    artifacts — and drop the Workbox runtime, the npm toolchain and the
    silent byte-swap. Our worker precaches local pages only, issues no remote
    request, and deliberately has NO network fallback and no tracking surface.

  * https://github.com/green-software-foundation/if
    cited here as the sibling incorporation in X-6 (see hux_energy.py): the
    family rule is that a generated artifact carries its own model/status
    vocabulary instead of asserting a claim. Offline availability here is
    *generated*, never proven.

Stdlib only. Reads a directory of already-built local HTML pages and writes
exactly two files into --out:

  manifest.webmanifest   static JSON; no icons, no external fields
  sw.js                  cache on install; cache-only on request

Hard rules, enforced by construction: no socket, no credential, no git write,
no framework/npm dependency, no file written outside --out, no remote URL in
either artifact, and the stamp on every artifact and every report line.

Exit codes: 0 generated; 2 bad input (missing dir, unusable out path, no local
pages, bad flags). An optional leading "pwa" token is accepted so the command
reads as ``hux pwa --site-dir DIR --out DIR`` without editing hux.py (which is
another agent's file and is intentionally left untouched here).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Sequence

STAMP = "NOT PROVEN — generated offline shell, not a verified PWA"
GENERATOR = "hux_pwa.py"

#: Fix the identity strings: no timestamp, no path and no host may leak into
#: the artifacts, otherwise two runs over the same pages differ byte-for-byte.
APP_NAME = "HUMANUXUI offline corpus"
APP_SHORT_NAME = "HUX offline"
CACHE_NAME = "hux-offline-v1"
BACKGROUND = "#f7f7f5"  # engine/tokens/tokens.css --color-bg
THEME = "#1f5f8b"  # engine/tokens/tokens.css --color-accent
LANG = "en"  # mkdocs.yml theme.locale

#: A precache URL is a POSIX relative path from the site root. This rejects
#: absolute paths, drive letters, URI schemes, parent traversal and doubled
#: separators — every remaining string is guaranteed to be local.
_LOCAL_URL = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._~/-]*$")
SUFFIXES = (".html", ".htm")

EXIT_OK = 0
EXIT_INPUT = 2


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries the stamp."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux pwa",
        description=(
            "Generate manifest.webmanifest and a cache-only sw.js from local "
            "HTML pages. " + STAMP
        ),
    )
    parser.add_argument(
        "--site-dir",
        required=True,
        help="directory of already-built local HTML pages (read-only source)",
    )
    parser.add_argument(
        "--out",
        required=True,
        help="directory to write manifest.webmanifest and sw.js into",
    )
    return parser


def _local_pages(site: Path) -> list[str]:
    """Return sorted, validated, relative URLs of local HTML pages.

    Symlinks are skipped so a link inside the site cannot pull a file from
    outside the declared source tree into the precache list.
    """
    urls: list[str] = []
    for path in site.rglob("*"):
        if path.is_symlink() or not path.is_file():
            continue
        if path.suffix.lower() not in SUFFIXES:
            continue
        relative = path.relative_to(site).as_posix()
        if not _LOCAL_URL.fullmatch(relative) or "//" in relative:
            continue
        urls.append(relative)
    return sorted(set(urls))


def _manifest(urls: Sequence[str]) -> str:
    """Static manifest; custom fields carry status, never source URLs."""
    payload = {
        "lang": LANG,
        "name": APP_NAME,
        "short_name": APP_SHORT_NAME,
        "description": "Local, offline-first reading of the evidence corpus.",
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": BACKGROUND,
        "theme_color": THEME,
        "x-hux-generator": GENERATOR,
        "x-hux-status": STAMP,
        "x-hux-precache-count": len(urls),
    }
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _worker(urls: Sequence[str]) -> str:
    """Minimal cache-only worker: block comments only, no remote request.

    The fetch handler responds from the cache for precached local paths and
    returns without respondWith for everything else. It never calls the global
    network function, never opens a cross-origin request and never reports to
    a remote endpoint. There is no network fallback by design.
    """
    precache = json.dumps(list(urls), indent=2, ensure_ascii=False)
    lines = [
        # REUSE-IgnoreStart: literal generated CSS header, not a file tag
        "/* SPDX-License-Identifier: CC-BY-SA-4.0 */",
        # REUSE-IgnoreEnd
        "/* SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors */",
        "/* " + STAMP + " */",
        "/* Generated by " + GENERATOR + "; local pages only; no remote requests. */",
        "",
        "var CACHE = '%s';" % CACHE_NAME,
        "var PRECACHE = %s;" % precache,
        "",
        "self.addEventListener('install', function (event) {",
        "  event.waitUntil(",
        "    caches.open(CACHE).then(function (cache) {",
        "      return cache.addAll(PRECACHE);",
        "    }).then(function () {",
        "      return self.skipWaiting();",
        "    })",
        "  );",
        "});",
        "",
        "self.addEventListener('activate', function (event) {",
        "  event.waitUntil(",
        "    caches.keys().then(function (keys) {",
        "      return Promise.all(keys.map(function (key) {",
        "        return key === CACHE ? Promise.resolve() : caches.delete(key);",
        "      }));",
        "    }).then(function () {",
        "      return self.clients.claim();",
        "    })",
        "  );",
        "});",
        "",
        "self.addEventListener('fetch', function (event) {",
        "  var url = new URL(event.request.url);",
        "  if (url.origin !== self.location.origin) { return; }",
        "  var parts = url.pathname.split('/').filter(Boolean);",
        "  var key = parts.join('/') || 'index.html';",
        "  if (PRECACHE.indexOf(key) === -1",
        "      && PRECACHE.indexOf(key + '/index.html') !== -1) {",
        "    key = key + '/index.html';",
        "  }",
        "  if (PRECACHE.indexOf(key) === -1) { return; }",
        "  event.respondWith(",
        "    caches.match(new Request(key)).then(function (cached) {",
        "      return cached || new Response('', { status: 503 });",
        "    })",
        "  );",
        "});",
        "",
    ]
    return "\n".join(lines)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def _atomic_write(path: Path, text: str) -> None:
    """Write into --out via a sibling temp file, then replace."""
    fd, temporary = tempfile.mkstemp(prefix=".hux-pwa-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    # Read as "hux pwa ..." without modifying another agent's hux.py.
    if args_list and args_list[0] == "pwa":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    site = Path(args.site_dir).expanduser()
    out = Path(args.out).expanduser()

    if not site.is_dir():
        return _error("site dir is not a directory: %s" % site)
    if out.exists() and not out.is_dir():
        return _error("out path exists and is not a directory: %s" % out)
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        return _error("cannot create out directory %s: %s" % (out, exc))
    if not os.access(str(out), os.W_OK):
        return _error("out directory is not writable: %s" % out)

    urls = _local_pages(site)
    if not urls:
        return _error("no local HTML pages found under site dir: %s" % site)

    manifest_path = out / "manifest.webmanifest"
    worker_path = out / "sw.js"
    try:
        _atomic_write(manifest_path, _manifest(urls))
        _atomic_write(worker_path, _worker(urls))
    except OSError as exc:
        return _error("cannot write artifacts into %s: %s" % (out, exc))

    print(STAMP)
    print("[hux pwa] site_dir=%s out=%s" % (site, out))
    print("[hux pwa] precached %d local page(s):" % len(urls))
    for url in urls:
        print("[hux pwa]   %s" % url)
    print("[hux pwa] wrote %s" % manifest_path)
    print("[hux pwa] wrote %s" % worker_path)
    print("[hux pwa] cache-only worker: no network fallback, no remote URL")
    print(STAMP)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
