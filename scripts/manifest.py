#!/usr/bin/env python3
"""Deterministic SHA-256 manifest of the certified HUMANUXUI corpus.

Hashes every regular file under research/, psychology-research/ and
future-stack/, plus the two root vision files, in a single byte-wise sorted
order (the equivalent of `sort -z` under the C locale).  Output is one
`sha256sum`-style line per file:

    <64 hex digits>  <path relative to ROOT>

The corpus is READ-ONLY to this script: the only path written is --out.
Use --out /dev/stdout (or '-') to emit the manifest on stdout; in that case
the human-readable count goes to stderr so stdout stays a clean manifest
(diffable byte-for-byte by downstream gates).

Portable Python 3 standard library only -- no third-party packages.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys

# The certified corpus, by construction: 15 + 30 + 31 + 2 = 78 files.
CORPUS_DIRS = ("research", "psychology-research", "future-stack")
VISION_FILES = ("HUMANUXUI Vision.md", "HUMANUXUI Vision.docx")
EXPECTED_LINES = 78
CHUNK_SIZE = 64 * 1024


def default_root() -> str:
    """ROOT is the parent of the scripts/ directory holding this file."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def collect_files(root: str) -> list[str]:
    """Return corpus paths relative to root, sorted by raw path bytes."""
    paths: list[str] = []

    for directory in CORPUS_DIRS:
        base = os.path.join(root, directory)
        if not os.path.isdir(base):
            raise SystemExit("manifest: missing corpus directory: %s" % base)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames.sort()
            for name in filenames:
                # REUSE 3.3 sidecars are licensing metadata, not corpus evidence.
                # They must not change the 78-file certified corpus manifest.
                if name.endswith(".license"):
                    continue
                full = os.path.join(dirpath, name)
                if os.path.isfile(full):
                    paths.append(os.path.relpath(full, root))

    for name in VISION_FILES:
        full = os.path.join(root, name)
        if not os.path.isfile(full):
            raise SystemExit("manifest: missing vision file: %s" % full)
        paths.append(name)

    # `sort -z` equivalent: order by the filesystem bytes of the path,
    # never by locale or by case-folding, so the order is reproducible.
    paths.sort(key=os.fsencode)
    return paths


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=default_root(),
        help="project root (default: parent of this script's directory)",
    )
    parser.add_argument(
        "--out",
        default="/dev/stdout",
        help="manifest destination; /dev/stdout or - writes to stdout",
    )
    parser.add_argument(
        "--expect",
        type=int,
        default=EXPECTED_LINES,
        help="required line count; a mismatch is a hard failure (default: 78)",
    )
    args = parser.parse_args(argv)

    root = os.path.abspath(args.root)
    to_stdout = args.out in ("/dev/stdout", "-")

    if not to_stdout:
        out_abs = os.path.abspath(args.out)
        # Read-only with respect to the corpus: never write inside ROOT.
        if out_abs == root or out_abs.startswith(root + os.sep):
            raise SystemExit("manifest: refusing to write inside ROOT: %s" % out_abs)

    paths = collect_files(root)
    lines = ["%s  %s" % (sha256_file(os.path.join(root, rel)), rel) for rel in paths]
    payload = "\n".join(lines) + "\n"

    if to_stdout:
        sys.stdout.write(payload)
        sys.stdout.flush()
        report_stream = sys.stderr
    else:
        out_dir = os.path.dirname(os.path.abspath(args.out))
        if out_dir and not os.path.isdir(out_dir):
            os.makedirs(out_dir, exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
        report_stream = sys.stdout

    count = len(lines)
    print("manifest: lines=%d expect=%d" % (count, args.expect), file=report_stream)
    if count != args.expect:
        print(
            "manifest: FAIL - expected %d lines, got %d; nothing downstream "
            "may call this proven" % (args.expect, count),
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
