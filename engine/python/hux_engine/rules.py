# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Rule-table loader for the offline auditor.

CUSTOM RECIPE: fail-closed offline auditor. A rule table that cannot be read,
parsed or validated is an input error — it never degrades into an empty rule
set (which would make a broken auditor report "no findings").

Provenance: the DP-* IDs, families, severities, regex patterns and structural
checks in ``rules.json`` are a cited restatement of ``tools/dark_pattern_lint.py``
(RULES + SourceInspector), not original work of this package. See the
``vocabulary_source`` field of the JSON file.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

#: The five ratified families, cited from tools/dark_pattern_lint.py (P07 f19).
FAMILIES = ("nagging", "obstruction", "sneaking", "hustle", "disguised ads")
STRUCTURAL_CHECKS = (None, "preticked", "prominence")

DEFAULT_RULES_PATH = Path(__file__).with_name("rules.json")


class RulesError(RuntimeError):
    """Input error in the rule table; never a rule hit."""


def load_rules(path: str | Path | None = None) -> dict[str, Any]:
    """Load and validate rules.json, failing closed on any defect.

    Validation covers: readable UTF-8 JSON, the five-family vocabulary, a
    non-empty unique DP-* rule set, a known structural-check tag per rule,
    compilable regexes, non-empty canon source tokens and a citation block
    naming tools/dark_pattern_lint.py (so third-party vocabulary cannot be
    silently relabelled as original).
    """
    target = Path(path) if path is not None else DEFAULT_RULES_PATH
    if not target.is_file():
        raise RulesError("rules file does not exist: %s" % target)
    try:
        text = target.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise RulesError("cannot read rules file %s: %s" % (target, exc)) from exc
    try:
        data = json.loads(text)
    except (ValueError, TypeError) as exc:
        raise RulesError("malformed rules JSON %s: %s" % (target, exc)) from exc
    if not isinstance(data, dict):
        raise RulesError("rules JSON must be an object: %s" % target)

    citation = data.get("vocabulary_source")
    if not isinstance(citation, dict) or not citation.get("file"):
        raise RulesError("rules JSON missing vocabulary_source citation")
    if "dark_pattern_lint.py" not in str(citation["file"]):
        raise RulesError("vocabulary_source must cite tools/dark_pattern_lint.py")

    families = data.get("families")
    if families != list(FAMILIES):
        raise RulesError("families must be the five cited families in order")

    rules = data.get("rules")
    if not isinstance(rules, list) or not rules:
        raise RulesError("rules must be a non-empty list")
    seen: set[str] = set()
    for entry in rules:
        if not isinstance(entry, dict):
            raise RulesError("each rule must be an object")
        rid = entry.get("id")
        if not isinstance(rid, str) or not rid.startswith("DP-") or rid in seen:
            raise RulesError("invalid or duplicate rule id: %r" % (rid,))
        seen.add(rid)
        if entry.get("family") not in FAMILIES:
            raise RulesError("%s: unknown family %r" % (rid, entry.get("family")))
        if entry.get("structural_check") not in STRUCTURAL_CHECKS:
            raise RulesError(
                "%s: unknown structural_check %r" % (rid, entry.get("structural_check"))
            )
        patterns = entry.get("patterns")
        if not isinstance(patterns, list):
            raise RulesError("%s: patterns must be a list" % rid)
        for pattern in patterns:
            if not isinstance(pattern, str):
                raise RulesError("%s: pattern is not a string" % rid)
            try:
                re.compile(pattern, re.IGNORECASE)
            except re.error as exc:
                raise RulesError("%s: bad regex %r: %s" % (rid, pattern, exc)) from exc
        tokens = entry.get("source_tokens")
        if (
            not isinstance(tokens, list)
            or not tokens
            or not all(isinstance(token, str) and token for token in tokens)
        ):
            raise RulesError("%s: source_tokens must be non-empty strings" % rid)

    return data
