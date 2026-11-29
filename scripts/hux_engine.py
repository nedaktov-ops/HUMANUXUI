#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""hux_engine.py — thin offline wrapper for the hux-engine CLI.

House style follows scripts/hux.py: ``--root`` is the project root, resolved
from this file's location and never from the network. This wrapper does no git
work, opens no socket, reads no credential and caches nothing; it only puts the
in-tree package on sys.path and forwards argv to ``hux_engine.cli.main``.

Exit codes are the CLI's: ``audit`` 0 no findings / 1 findings present /
2 input error; read-only query subcommands 0 rows / 2 input error / 3 no
matches. Every report is stamped NOT PROVEN — advisory evidence, not a gate.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PYTHON_PACKAGE_ROOT = ROOT / "engine" / "python"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)

    # This file is itself named hux_engine.py, so scripts/ would shadow the
    # package when invoked directly. Pin the package root to index 0 always.
    package_root = str(PYTHON_PACKAGE_ROOT)
    sys.path = [entry for entry in sys.path if entry != package_root]
    sys.path.insert(0, package_root)

    # Pin the canon root to this project unless the caller explicitly supplied
    # one (an isolation override, never a relaxation switch).
    if (
        "--root" not in args
        and "-h" not in args
        and "--help" not in args
        and "audit" in args
    ):
        args = args + ["--root", str(ROOT)]

    try:
        from hux_engine.cli import main as cli_main
    except ImportError as exc:
        print(
            "ERROR: cannot import hux_engine from %s: %s" % (PYTHON_PACKAGE_ROOT, exc),
            file=sys.stderr,
        )
        return 2
    return cli_main(args)


if __name__ == "__main__":
    sys.exit(main())
