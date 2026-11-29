#!/usr/bin/env python3
"""Provenance verdict from `diff -u before after`.

Wraps the real `diff -u` and exits 0 if and only if the two manifests are
byte-identical (empty diff).  Any difference, missing file, or diff failure is
reported as NOT PROVEN with a non-zero exit.  The diff itself is printed so
the evidence is on the record, not merely asserted.

Read-only: `diff` does not write to either input, and this script writes only
to stdout/stderr.

Usage:
    python3 provenance_check.py [BEFORE AFTER]
    python3 provenance_check.py --before BEFORE --after AFTER

Defaults: /tmp/hux-corpus-before.sha256 and /tmp/hux-corpus-after.sha256.

Portable Python 3 standard library only -- no third-party packages.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys

DEFAULT_BEFORE = "/tmp/hux-corpus-before.sha256"
DEFAULT_AFTER = "/tmp/hux-corpus-after.sha256"


def line_count(path: str) -> int | None:
    try:
        with open(path, "rb") as handle:
            return sum(1 for _ in handle)
    except OSError:
        return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", nargs="?", default=None, help="before manifest")
    parser.add_argument("after", nargs="?", default=None, help="after manifest")
    parser.add_argument("--before", dest="before_flag", default=None)
    parser.add_argument("--after", dest="after_flag", default=None)
    args = parser.parse_args(argv)

    before = args.before_flag or args.before or DEFAULT_BEFORE
    after = args.after_flag or args.after or DEFAULT_AFTER

    for label, path in (("before", before), ("after", after)):
        if not os.path.isfile(path):
            print(
                "PROVENANCE: NOT PROVEN - %s manifest is not a readable file: %s"
                % (label, path),
                file=sys.stderr,
            )
            return 2

    print("provenance_check: diff -u %s %s" % (before, after))
    print(
        "provenance_check: before_lines=%s after_lines=%s"
        % (line_count(before), line_count(after))
    )

    try:
        result = subprocess.run(
            ["diff", "-u", before, after],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            check=False,
        )
    except OSError as exc:
        print("PROVENANCE: NOT PROVEN - could not run diff: %s" % exc, file=sys.stderr)
        return 2

    # Print the raw diff as the evidence for the verdict.
    if result.stdout:
        sys.stdout.write(result.stdout)
    if result.stderr:
        sys.stderr.write(result.stderr)
    sys.stdout.flush()

    if result.returncode == 0:
        print("PROVENANCE: PROVEN - before and after are byte-identical (empty diff).")
        return 0
    if result.returncode == 1:
        print(
            "PROVENANCE: NOT PROVEN - before and after differ (see diff above).",
            file=sys.stderr,
        )
        return 1
    print(
        "PROVENANCE: NOT PROVEN - diff failed with status %d." % result.returncode,
        file=sys.stderr,
    )
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
