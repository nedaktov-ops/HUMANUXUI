#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Superior mechanisms studied (NOT invoked; no network, no code copied):
#   https://github.com/ipfs/kubo
#   https://github.com/vite-pwa/vite-plugin-pwa
"""hux_content_id.py -- a content-addressed identifier for an evidence file.

CUSTOM RECIPE: durable-evidence engineer -- content-addressed evidence and an
offline shell that never phones home. This *ports a mechanism*, not code:

  * https://github.com/ipfs/kubo
    Superior mechanism: name a thing by a hash of its bytes instead of by its
    location, so a reader can verify identity by re-hashing. We keep that one
    idea and drop everything else -- no libp2p, no DHT, no blocks/CAR files, no
    multihash/multibase prefix, no pinning, no gateway, no network and no claim
    of IPFS interoperability. Our ``hux-sha256-v1`` is deliberately a plain
    local SHA-256 naming scheme, NOT a real IPFS CID.

  * https://github.com/vite-pwa/vite-plugin-pwa
    Cited as the sibling incorporation in RE-I6 (see hux_offline_audit.py): the
    family rule is that a generated artifact is not a verified artifact. An
    offline shell is generated; availability and durability are NOT PROVEN.

A hash proves byte-identity at the moment of reading. It does not prove that
the bytes are authentic, that they will still exist tomorrow, that a human
checked them, or that any archive preserved them. Hence the stamp on every
success and every error path: advisory, not an archival guarantee.

Stdlib only. Reads one regular file under --root, streams it in bounded chunks
and emits one JSON envelope on stdout. An optional --report path receives the
same bytes atomically. The tool never writes into the source file, never opens
a socket, uses no credential, touches no git state and edits no corpus file.

Command::

    python3 scripts/hux_content_id.py content-id <file> [--root ROOT] [--report FILE]

A relative <file> is resolved against ROOT (not the caller's cwd), so the same
command prints the same envelope from any working directory. Symlinks are
resolved: a link that escapes ROOT is rejected. Exit 0 on success, 2 on any
input error (missing/outside-root file, unreadable file, bad root, unwritable
report path, self-overwrite of the input, or bad flags).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Sequence

STAMP = "NOT PROVEN — advisory, not an archival guarantee"
CID_SCHEME = "hux-sha256-v1"
KUBO_URL = "https://github.com/ipfs/kubo"
VITE_PWA_URL = "https://github.com/vite-pwa/vite-plugin-pwa"
GENERATOR = "hux_content_id.py"
DEFAULT_ROOT = Path(__file__).resolve().parent.parent
CHUNK_SIZE = 1024 * 1024

EXIT_OK = 0
EXIT_INPUT = 2


class InputError(Exception):
    """Any unusable input or output path; mapped to exit 2."""


class _Parser(argparse.ArgumentParser):
    """argparse parser whose every usage error still carries the stamp."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print("ERROR: %s" % message, file=sys.stderr)
        print(STAMP, file=sys.stderr)
        raise SystemExit(EXIT_INPUT)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="hux content-id",
        description=(
            "Compute a %s identifier for one evidence file. " % CID_SCHEME + STAMP
        ),
    )
    parser.add_argument(
        "file", help="file to identify (relative paths resolve against --root)"
    )
    parser.add_argument(
        "--root",
        default=str(DEFAULT_ROOT),
        help="declared tree the file must stay inside (default: repository root)",
    )
    parser.add_argument(
        "--report",
        help="optional path that receives the same JSON envelope atomically",
    )
    return parser


def _resolve_file(root: Path, raw: str) -> Path:
    """Resolve <file> under ROOT; reject anything that escapes the tree."""
    candidate = Path(raw).expanduser()
    if not candidate.is_absolute():
        candidate = root / candidate
    resolved = candidate.resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        raise InputError("file resolves outside --root: %s" % raw)
    return resolved


def _digest(path: Path) -> tuple[str, int]:
    """Stream SHA-256 over the raw bytes, counting them without loading the file."""
    digest = hashlib.sha256()
    size = 0
    try:
        with path.open("rb") as handle:
            while True:
                block = handle.read(CHUNK_SIZE)
                if not block:
                    break
                digest.update(block)
                size += len(block)
    except OSError as exc:
        raise InputError("cannot read %s: %s" % (path, exc)) from exc
    return digest.hexdigest(), size


def _envelope(relative: str, size: int, sha256: str) -> dict[str, object]:
    """The exact, fixed output contract -- no timestamp, no host path, no claim."""
    return {
        "file": relative,
        "bytes": size,
        "sha256": sha256,
        "cid_scheme": CID_SCHEME,
        "stamp": STAMP,
    }


def _render(envelope: dict[str, object]) -> str:
    return json.dumps(envelope, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _atomic_write(path: Path, text: str) -> None:
    """Write via a sibling temp file, then replace; no partial report is left."""
    fd, temporary = tempfile.mkstemp(prefix=".hux-cid-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def _error(message: str) -> int:
    print("ERROR: %s" % message, file=sys.stderr)
    print(STAMP, file=sys.stderr)
    return EXIT_INPUT


def main(argv: Sequence[str] | None = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    # Read as "hux content-id ..." without editing another agent's hux.py.
    if args_list and args_list[0] == "content-id":
        args_list = args_list[1:]
    args = build_parser().parse_args(args_list)

    root_arg = Path(args.root).expanduser()
    if not root_arg.is_dir():
        return _error("--root is not a directory: %s" % root_arg)
    root = root_arg.resolve()

    try:
        target = _resolve_file(root, args.file)
    except InputError as exc:
        return _error(str(exc))
    if not target.is_file():
        return _error("not a regular file: %s" % target)
    if not os.access(str(target), os.R_OK):
        return _error("file is not readable: %s" % target)

    try:
        sha256, size = _digest(target)
    except InputError as exc:
        return _error(str(exc))

    rendered = _render(_envelope(target.relative_to(root).as_posix(), size, sha256))

    if args.report:
        report = Path(args.report).expanduser()
        try:
            resolved_report = report.resolve()
        except OSError as exc:
            return _error("cannot resolve --report %s: %s" % (report, exc))
        if resolved_report == target:
            return _error("--report must not overwrite the input file: %s" % report)
        if report.exists() and not report.is_file():
            return _error("--report path exists and is not a file: %s" % report)
        parent = report.parent if report.parent != Path("") else Path(".")
        if not parent.is_dir():
            return _error("--report parent is not a directory: %s" % parent)
        if not os.access(str(parent), os.W_OK):
            return _error("--report parent is not writable: %s" % parent)
        try:
            _atomic_write(report, rendered)
        except OSError as exc:
            return _error("cannot write --report %s: %s" % (report, exc))
        print("[hux content-id] wrote report: %s" % report, file=sys.stderr)

    sys.stdout.write(rendered)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
