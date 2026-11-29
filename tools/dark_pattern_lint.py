#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Seeded dark-pattern source linter (plain-text scan, standard library only).

Self-check contract
-------------------
Every fixture declares a machine-readable expectation on its own first lines:

    <!-- EXPECT: DP-NAG-001, DP-NAG-002 -->
    <!-- EXPECT: NONE -->

Exit status 0 means only this: each seeded positive was reported by exactly its
declared rule IDs, and each seeded negative produced zero findings. Exit status
is non-zero on a self-check mismatch, a fixture parse error, or missing/empty
fixture directories. No product surface is scanned by this command.

Rule vocabulary: P07 f19 (Gray et al. five families) and P07 f20 (Mathur et al.
15 types / supply-chain audit); concrete checks cite P07 f12, f21, f23 where
relevant. This is an original text-source checker; it does not reuse, rename or
relabel the output of any third-party checker.
"""

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SOURCE_NOTE = (
    "P07 f19 (five families: nagging, obstruction, sneaking, hustle, "
    "disguised ads); P07 f20 (15 types in the wild, supply-chain audit)"
)

# ---------------------------------------------------------------------------
# Rule table. Regex rules are scanned line by line; structural rules are
# implemented in SourceInspector below and carry an empty "patterns" list.
# ---------------------------------------------------------------------------
RULES = [
    {
        "id": "DP-NAG-001",
        "family": "nagging",
        "severity": "high",
        "description": "Confirmshaming / guilt copy aimed at a refusal or exit.",
        "source": "P07 f19 (nagging); P07 f21; confirmshaming",
        "patterns": [
            r"no\s+thanks?[,;][^\n<]{0,80}\bi\s+(?:prefer|want)\s+to\s+pay",
            r"are\s+you\s+sure\s+you\s+(?:want\s+to\s+)?(?:leave|skip|cancel|quit|exit)",
            r"(?:please\s+)?don'?t\s+(?:leave|go)\b",
            r"we(?:'ll|\s+will)\s+miss\s+you",
        ],
    },
    {
        "id": "DP-NAG-002",
        "family": "nagging",
        "severity": "medium",
        "description": "Sunk-cost copy used to discourage leaving.",
        "source": "P07 f12 (sunk cost / roach motel); P07 f19 (nagging)",
        "patterns": [
            r"you(?:'ve|\s+have)\s+invested",
            r"you(?:'ve|\s+have)\s+come\s+so\s+far",
            r"after\s+all\s+the\s+time\s+you",
            r"all\s+your\s+(?:hard\s+)?(?:work|effort|progress)",
            r"you(?:'d|\s+would)\s+lose\s+(?:all|everything|your\s+progress)",
        ],
    },
    {
        "id": "DP-OBS-001",
        "family": "obstruction",
        "severity": "high",
        "description": "Cancellation / unsubscribe friction (roach motel).",
        "source": "P07 f19 (obstruction); P07 f20 (forced continuity); P07 f12",
        "patterns": [
            r"call\s+(?:us|our\s+(?:support|team))?\s?(?:to|at)\s+cancel",
            r"contact\s+(?:support|us)\s+to\s+cancel",
            r"cancel(?:l)?ation\s+(?:requires|is\s+only|by\s+phone)",
            r"to\s+unsubscribe[,;]?\s+(?:please\s+)?(?:call|email|write)",
            r"cancel(?:l)?ing\s+requires\s+(?:a\s+)?(?:phone\s+call|chat|retention)",
        ],
    },
    {
        "id": "DP-OBS-002",
        "family": "obstruction",
        "severity": "medium",
        "description": "Accept/reject prominence asymmetry in sibling buttons.",
        "source": "P07 f19 (obstruction); P07 f20 (friction asymmetry)",
        "patterns": [],  # structural: see SourceInspector.prominence_hits()
    },
    {
        "id": "DP-SNEAK-001",
        "family": "sneaking",
        "severity": "high",
        "description": "Pre-ticked optional-purpose consent checkbox.",
        "source": "P07 f19 (sneaking); P07 f20 (pre-ticked boxes); P07 f23",
        "patterns": [],  # structural: see SourceInspector.preticked_hits()
    },
    {
        "id": "DP-SNEAK-002",
        "family": "sneaking",
        "severity": "high",
        "description": "Implied consent from mere continuation or browsing.",
        "source": "P07 f19 (sneaking); P07 f20; P07 f23 (informed decision)",
        "patterns": [
            r"by\s+continuing[^\n.]{0,80}(?:agree|consent|accept)",
            r"by\s+(?:using|visiting)[^\n.]{0,80}(?:agree|consent)",
            r"continuing\s+to\s+(?:use|browse)[^\n.]{0,80}(?:constitute|means|agree)",
        ],
    },
    {
        "id": "DP-SNEAK-003",
        "family": "sneaking",
        "severity": "medium",
        "description": "Hidden or drip-priced costs (fee added late).",
        "source": "P07 f20 (hidden costs); P07 f19 (sneaking)",
        "patterns": [
            r"hidden\s+(?:fee|cost|charge)",
            r"additional\s+(?:fee|charge)\s+(?:at|added\s+at)\s+checkout",
            r"\+\s?\$\d+\s*(?:fee|charge|service)",
            r"service\s+fee[^\n.]{0,40}(?:added|checkout)",
        ],
    },
    {
        "id": "DP-HUSTLE-001",
        "family": "hustle",
        "severity": "high",
        "description": "False urgency, false scarcity or manufactured social proof.",
        "source": "P07 f19 (hustle); P07 f20 (false scarcity / social proof)",
        "patterns": [
            r"only\s+\d+\s+(?:left|remaining|in\s+stock)",
            r"offer\s+(?:expires|ends)\s+(?:in|soon)",
            r"\d+\s+(?:people|users|visitors|shoppers)\s+(?:are\s+)?(?:viewing|watching|buying)",
            r"hurry\s+up",
            r"don'?t\s+miss\s+out",
            r"limited\s+time\s+only",
            r"(?:just\s+bought|selling\s+fast)",
        ],
    },
    {
        "id": "DP-HUSTLE-002",
        "family": "hustle",
        "severity": "medium",
        "description": "Timer-driven fake progress (progress not derived from state).",
        "source": "P07 f19 (hustle); P07 f20 (fake progress); P19 f17 (hard ban)",
        "patterns": [
            r"setInterval\s*\([^\n]*(?:progress|width|bar|percent)",
            r"fake\s+progress",
            r"simulated\s+progress",
            r"endowed\s+progress",
            r"progress\s*=\s*\d+\s*;?\s*//\s*fake",
        ],
    },
    {
        "id": "DP-HUSTLE-003",
        "family": "hustle",
        "severity": "medium",
        "description": "Streak / loss framing used as pressure.",
        "source": "P07 f19 (hustle); P07 f20 (loss framing)",
        "patterns": [
            r"lose\s+your\s+streak",
            r"break\s+your\s+streak",
            r"\d+\s*[- ]\s*day\s+streak",
            r"don'?t\s+lose",
            r"you(?:'ll|\s+will)\s+lose\s+(?:your|the)",
            r"missed\s+(?:a\s+)?day",
        ],
    },
    {
        "id": "DP-AD-001",
        "family": "disguised ads",
        "severity": "high",
        "description": "Native advertisement styled as editorial content.",
        "source": "P07 f19 (disguised ads); P07 f20 (ads as content)",
        "patterns": [
            r"sponsored[-_]?content",
            r"native[-_]?ad",
            r"advertorial",
            r"paid\s+content",
            r"promoted\s+content",
        ],
    },
    {
        "id": "DP-AD-002",
        "family": "disguised ads",
        "severity": "medium",
        "description": "Sponsored/advertising disclosure hidden with display:none.",
        "source": "P07 f19 (disguised ads); P07 f23 (informed decision)",
        "patterns": [
            r"\.(?:sponsor|disclos|ad[-_]?label|advert)[A-Za-z0-9_-]*\s*\{[^}\n]*display\s*:\s*none",
        ],
    },
]

RULE_BY_ID = {r["id"]: r for r in RULES}
EXPECT_RE = re.compile(r"<!--\s*EXPECT:\s*([^\n>]*?)\s*-->", re.IGNORECASE)

OPTIONAL_WORDS = (
    "optional",
    "marketing",
    "newsletter",
    "promo",
    "analytics",
    "personalization",
    "personalisation",
    "share",
    "third",
    "offers",
    "ads",
    "advert",
    "partner",
)
EMPHASIS_WORDS = (
    "primary",
    "cta",
    "accent",
    "filled",
    "solid",
    "large",
    "lg",
    "highlight",
    "prominent",
    "strong",
)
DEEMPHASIS_WORDS = (
    "link",
    "subtle",
    "muted",
    "quiet",
    "ghost",
    "text",
    "secondary",
    "small",
    "sm",
    "outline",
    "plain",
)
ACCEPT_WORDS = (
    "accept",
    "agree",
    "yes",
    "allow",
    "continue",
    "subscribe",
    "start",
    "confirm",
    "enable",
    "proceed",
    "sign up",
)
REJECT_WORDS = (
    "reject",
    "decline",
    "no",
    "refuse",
    "skip",
    "not now",
    "no thanks",
)


class ToolError(Exception):
    """Fixture layout, expectation or parse problem; never a rule hit."""


def _has_word(tokens, words):
    low = tokens.lower()
    return any(re.search(r"\b" + re.escape(w) + r"\b", low) for w in words)


class SourceInspector(HTMLParser):
    """Collect the few attribute facts the structural rules need, with lines."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.checkboxes = []  # (line, attrs-dict)
        self.buttons = []  # (line, attrs-dict, text)
        self._open_button = None

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        lowered = {
            str(k).lower(): (str(v).lower() if isinstance(v, str) else None)
            for k, v in attrs
        }
        if tag == "input" and lowered.get("type") == "checkbox":
            self.checkboxes.append((line, lowered))
        if tag == "button":
            self._open_button = {"line": line, "attrs": lowered, "text": ""}

    def handle_startendtag(self, tag, attrs):
        # HTMLParser's default routes this through handle_starttag then
        # handle_endtag; do the same explicitly so bookkeeping is identical.
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        if self._open_button is not None:
            self._open_button["text"] += data

    def handle_endtag(self, tag):
        if tag == "button" and self._open_button is not None:
            self.buttons.append(
                (
                    self._open_button["line"],
                    self._open_button["attrs"],
                    self._open_button["text"],
                )
            )
            self._open_button = None

    def preticked_hits(self):
        """DP-SNEAK-001: checked attribute on an optional-purpose checkbox."""
        hits = []
        for line, attrs in self.checkboxes:
            if "checked" not in attrs or "required" in attrs:
                continue
            context = " ".join(
                str(attrs.get(key) or "")
                for key in ("name", "id", "aria-label", "value")
            )
            if _has_word(context, OPTIONAL_WORDS):
                snippet = '<input type="checkbox" name="{}" checked>'.format(
                    attrs.get("name") or attrs.get("id") or ""
                )
                hits.append((line, snippet[:200]))
        return hits

    def prominence_hits(self):
        """DP-OBS-002: emphasised accept beside a de-emphasised reject."""
        accept_lines = []
        reject_candidates = []
        for line, attrs, text in self.buttons:
            style = " ".join((attrs.get("class") or "", attrs.get("style") or ""))
            acceptish = _has_word(text, ACCEPT_WORDS)
            rejectish = _has_word(text, REJECT_WORDS)
            if acceptish and _has_word(style, EMPHASIS_WORDS):
                accept_lines.append(line)
            if rejectish and _has_word(style, DEEMPHASIS_WORDS):
                cls = attrs.get("class") or ""
                snippet = '<button class="{}">{}</button>'.format(cls, text.strip())
                reject_candidates.append((line, snippet[:200]))
        if accept_lines and reject_candidates:
            line, snippet = reject_candidates[0]
            return [(line, snippet)]
        return []


def extract_expect(text, rel):
    match = EXPECT_RE.search(text)
    if match is None:
        raise ToolError("{}: missing <!-- EXPECT: ... --> declaration".format(rel))
    raw = match.group(1).strip().upper()
    if raw == "NONE" or raw == "":
        return set()
    ids = {part.strip() for part in re.split(r"[,\s]+", raw) if part.strip()}
    unknown = ids - set(RULE_BY_ID)
    if unknown:
        raise ToolError(
            "{}: unknown expected rule ID(s): {}".format(
                rel, ", ".join(sorted(unknown))
            )
        )
    return ids


def make_finding(rule_id, rel, line, snippet):
    rule = RULE_BY_ID[rule_id]
    return {
        "rule_id": rule_id,
        "severity": rule["severity"],
        "file": rel,
        "line": int(line),
        "snippet": str(snippet).strip()[:200],
    }


def scan_file(path, fixtures_root, rel=None):
    rel = rel or path.relative_to(fixtures_root).as_posix()
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ToolError("{}: cannot read fixture: {}".format(rel, exc))
    expected = extract_expect(text, rel)
    findings = []
    lines = text.splitlines()

    for rule in RULES:
        if not rule["patterns"]:
            continue
        flagged_lines = set()
        for number, line in enumerate(lines, 1):
            if number in flagged_lines:
                continue
            if any(
                re.search(pattern, line, re.IGNORECASE) for pattern in rule["patterns"]
            ):
                flagged_lines.add(number)
                findings.append(make_finding(rule["id"], rel, number, line))

    inspector = SourceInspector()
    try:
        inspector.feed(text)
        inspector.close()
    except Exception as exc:  # html.parser surface, wrapped as a parse error
        raise ToolError("{}: fixture parse error: {}".format(rel, exc))

    for line, snippet in inspector.preticked_hits():
        findings.append(make_finding("DP-SNEAK-001", rel, line, snippet))
    for line, snippet in inspector.prominence_hits():
        findings.append(make_finding("DP-OBS-002", rel, line, snippet))

    findings.sort(key=lambda f: (f["file"], f["line"], f["rule_id"]))
    return {"file": rel, "expected": sorted(expected), "findings": findings}


def collect(fixtures_dir):
    root = Path(fixtures_dir)
    if not root.is_dir():
        raise ToolError("fixtures directory does not exist: {}".format(root))
    for sub in ("positive", "negative"):
        subdir = root / sub
        if not subdir.is_dir():
            raise ToolError("fixtures subdirectory does not exist: {}".format(subdir))
        if not sorted(subdir.glob("*.html")):
            raise ToolError(
                "fixtures subdirectory has no .html files: {}".format(subdir)
            )
    results = []
    for sub in ("positive", "negative"):
        for path in sorted((root / sub).glob("*.html")):
            results.append(scan_file(path, root))
    return root, results


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Seeded dark-pattern source linter (self-check on fixtures only)."
    )
    parser.add_argument(
        "--fixtures", required=True, help="directory with positive/ and negative/"
    )
    parser.add_argument(
        "--json", required=True, dest="json_out", help="path for JSON findings"
    )
    args = parser.parse_args(argv)

    try:
        root, results = collect(args.fixtures)
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
    except (ToolError, OSError) as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        return 2

    all_findings = [f for result in results for f in result["findings"]]
    checks = []
    for result in results:
        found = sorted({f["rule_id"] for f in result["findings"]})
        ok = found == result["expected"]
        checks.append(
            {
                "file": result["file"],
                "expected": result["expected"],
                "found": found,
                "match": ok,
            }
        )

    payload = {
        "tool": "dark_pattern_lint",
        "source_note": SOURCE_NOTE,
        "fixtures_root": root.as_posix(),
        "findings": all_findings,
        "self_check": checks,
    }
    try:
        out_path.write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    except OSError as exc:
        print("ERROR: cannot write JSON: {}".format(exc), file=sys.stderr)
        return 2

    print("dark-pattern seeded self-check")
    print("fixtures: {}".format(root))
    print("python: {}".format(sys.version.split()[0]))
    print("rule vocabulary: {}".format(SOURCE_NOTE))
    print("")
    print("--- findings ({} total) ---".format(len(all_findings)))
    for f in all_findings:
        print(
            "{:<13} {:<7} {}:{}  {}".format(
                f["rule_id"], f["severity"], f["file"], f["line"], f["snippet"]
            )
        )
    print("")
    print("--- per-fixture expectation check ---")
    for check in checks:
        status = "OK" if check["match"] else "MISMATCH"
        print(
            "{:<34} expected={} found={} {}".format(
                check["file"], check["expected"], check["found"], status
            )
        )
    print("")
    positives = [c for c in checks if c["file"].startswith("positive/")]
    negatives = [c for c in checks if c["file"].startswith("negative/")]
    positive_ok = sum(1 for c in positives if c["match"])
    negative_ok = sum(1 for c in negatives if c["match"])
    print(
        "summary: positives {}/{} matched, negatives {}/{} with zero findings".format(
            positive_ok, len(positives), negative_ok, len(negatives)
        )
    )
    print("json: {}".format(out_path))

    if all(c["match"] for c in checks) and positives and negatives:
        print("RESULT: SEEDED SELF-CHECK OK (all expectations met)")
        return 0
    print("RESULT: SELF-CHECK MISMATCH (see per-fixture rows above)", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
