# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""HUMANUXUI Engine v0.1 — local-first, evidence-bound canon query library.

Import is side-effect free: no canon file is opened until a query function is
called. Every query reads the on-disk canon read-only, fails closed on drift or
corruption, and returns verbatim rows sorted by id.

NOT PROVEN — advisory evidence, not a gate.
"""

from .version import __version__
from .canon import (
    EXPECTED_FINDINGS,
    EXPECTED_REPOS,
    LABEL,
    CanonError,
    load_findings,
    load_repos,
)
from .query import (
    canon_counts,
    findings_for_ids,
    get_finding,
    search_findings,
    stats,
)

__all__ = [
    "__version__",
    "EXPECTED_FINDINGS",
    "EXPECTED_REPOS",
    "LABEL",
    "CanonError",
    "load_findings",
    "load_repos",
    "get_finding",
    "search_findings",
    "findings_for_ids",
    "stats",
    "canon_counts",
]
