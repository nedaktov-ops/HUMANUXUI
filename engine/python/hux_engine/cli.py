# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Offline, read-only source-text auditor — ``hux-engine audit <path>``.

CUSTOM RECIPE: fail-closed offline auditor — "an auditor that returns 0 on a
missing input is a liar." A missing target, an unreadable file, a broken rule
table, an unresolved advisory citation or an unwritable report is an input /
usage error (exit 2), never an empty finding list (exit 0).

The DP-* rule vocabulary, regex patterns and structural checks are a cited
restatement of ``tools/dark_pattern_lint.py`` (RULES + SourceInspector), loaded
from ``rules.json``. They are not relabelled as original to this package. The
``SourceInspector`` below mirrors that linter's HTMLParser-based attribute
collection; it parses source text only — it renders no HTML and drives no
browser. Advisory finding IDs are resolved through the E-02 ``search_findings``
API and are attached as citations only; no confidence, verdict or status is
upgraded, and no score, certificate, suppression, fix, cache or credential is
involved.

Exit codes (part of the interface):
    0  no findings (and a real scan happened)
    1  one or more findings present
    2  input / usage error (including an unresolved advisory ID)

Both representations are always produced and always stamped with ``LABEL``:
``--format`` selects the stdout representation, ``--report`` always receives
the full JSON representation.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Iterable, Sequence

from . import rules as rules_mod
from .canon import CanonError, LABEL
from .query import search_findings
from .version import __version__

EXIT_CLEAN = 0
EXIT_FINDINGS = 1
EXIT_ERROR = 2

# Directories are scanned recursively; only source-text suffixes are read.
TEXT_SUFFIXES = frozenset(
    {
        ".html",
        ".htm",
        ".js",
        ".jsx",
        ".mjs",
        ".ts",
        ".tsx",
        ".css",
        ".scss",
        ".py",
        ".md",
        ".txt",
        ".vue",
        ".svelte",
    }
)

# Word lists below are copied verbatim from tools/dark_pattern_lint.py; they
# feed only its two documented structural checks (DP-SNEAK-001 / DP-OBS-002).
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


class AuditError(RuntimeError):
    """Input / usage error: always mapped to exit code 2, never a rule hit."""


def _has_word(tokens: str, words: Iterable[str]) -> bool:
    low = tokens.lower()
    return any(re.search(r"\b" + re.escape(word) + r"\b", low) for word in words)


class SourceInspector(HTMLParser):
    """Cited restatement of tools/dark_pattern_lint.py's SourceInspector.

    Collects the few attribute facts the two structural rules need (checkbox
    ``checked`` state and accept/reject button emphasis) together with source
    line numbers. No DOM is built; no HTML is rendered.
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.checkboxes: list[tuple[int, dict[str, str | None]]] = []
        self.buttons: list[tuple[int, dict[str, str | None], str]] = []
        self._open_button: dict[str, Any] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        lowered = {
            str(key).lower(): (str(value).lower() if isinstance(value, str) else None)
            for key, value in attrs
        }
        if tag == "input" and lowered.get("type") == "checkbox":
            self.checkboxes.append((line, lowered))
        if tag == "button":
            self._open_button = {"line": line, "attrs": lowered, "text": ""}

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data: str) -> None:
        if self._open_button is not None:
            self._open_button["text"] += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "button" and self._open_button is not None:
            self.buttons.append(
                (
                    self._open_button["line"],
                    self._open_button["attrs"],
                    self._open_button["text"],
                )
            )
            self._open_button = None

    def preticked_hits(self) -> list[tuple[int, str]]:
        """DP-SNEAK-001: checked attribute on an optional-purpose checkbox."""
        hits: list[tuple[int, str]] = []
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

    def prominence_hits(self) -> list[tuple[int, str]]:
        """DP-OBS-002: emphasised accept beside a de-emphasised reject."""
        accept_lines: list[int] = []
        reject_candidates: list[tuple[int, str]] = []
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
            return [reject_candidates[0]]
        return []


def _resolve_advisory(
    table: dict[str, Any], root: str | Path | None
) -> dict[str, dict[str, Any]]:
    """Resolve every cited source token with E-02 ``search_findings``.

    A token that does not resolve to an exact canon id is a hard error: the
    CLI exits 2 rather than attaching a made-up or softened citation.
    """
    tokens = sorted(
        {token for rule in table["rules"] for token in rule["source_tokens"]}
    )
    resolved: dict[str, dict[str, Any]] = {}
    try:
        for token in tokens:
            hits = search_findings(query=token, root=root)
            row = next((item for item in hits if item["id"] == token), None)
            if row is None:
                raise AuditError("unresolved advisory finding ID: %s" % token)
            resolved[token] = {
                "id": row["id"],
                "title": row["title"],
                "confidence": row["confidence"],
                "audit_verdict": row["audit_verdict"],
            }
    except CanonError as exc:
        raise AuditError("canon lookup failed: %s" % exc) from exc
    return resolved


def _collect_files(target: Path) -> list[tuple[Path, str]]:
    """Return (absolute path, display path) pairs; fail closed on empty input."""
    if target.is_file():
        return [(target, target.name)]
    if not target.is_dir():
        raise AuditError("audit path does not exist: %s" % target)
    found = sorted(
        path
        for path in target.rglob("*")
        if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES
    )
    if not found:
        raise AuditError("audit path has no scannable source-text files: %s" % target)
    return [(path, path.relative_to(target).as_posix()) for path in found]


def _scan(
    files: list[tuple[Path, str]],
    table: dict[str, Any],
    advisory: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    """Scan each file read-only and return deterministic findings."""
    hits: list[dict[str, Any]] = []
    for path, display in files:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise AuditError("cannot read %s: %s" % (display, exc)) from exc
        lines = text.splitlines()

        for rule in table["rules"]:
            citations = [
                {"id": token, "title": advisory[token]["title"]}
                for token in rule["source_tokens"]
            ]
            if rule["structural_check"] is None:
                flagged: set[int] = set()
                compiled = [re.compile(p, re.IGNORECASE) for p in rule["patterns"]]
                for number, line in enumerate(lines, 1):
                    if number in flagged:
                        continue
                    if any(pattern.search(line) for pattern in compiled):
                        flagged.add(number)
                        hits.append(
                            {
                                "rule_id": rule["id"],
                                "family": rule["family"],
                                "severity": rule["severity"],
                                "file": display,
                                "line": number,
                                "snippet": line.strip()[:200],
                                "advisory_findings": citations,
                            }
                        )
            else:
                inspector = SourceInspector()
                try:
                    inspector.feed(text)
                    inspector.close()
                except Exception as exc:  # html.parser surface, wrapped
                    raise AuditError(
                        "%s: source parse error: %s" % (display, exc)
                    ) from exc
                structural = (
                    inspector.preticked_hits()
                    if rule["structural_check"] == "preticked"
                    else inspector.prominence_hits()
                )
                for number, snippet in structural:
                    hits.append(
                        {
                            "rule_id": rule["id"],
                            "family": rule["family"],
                            "severity": rule["severity"],
                            "file": display,
                            "line": number,
                            "snippet": str(snippet).strip()[:200],
                            "advisory_findings": citations,
                        }
                    )
    hits.sort(key=lambda item: (item["file"], item["line"], item["rule_id"]))
    return hits


def _json_payload(
    target: str,
    files: list[tuple[Path, str]],
    table: dict[str, Any],
    advisory: dict[str, dict[str, Any]],
    findings: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "tool": "hux-engine",
        "version": __version__,
        "command": "audit",
        "label": LABEL,
        "target": target,
        "files_scanned": [display for _, display in files],
        "vocabulary_source": table["vocabulary_source"],
        "source_note": table["source_note"],
        "advisory_resolution": [advisory[key] for key in sorted(advisory)],
        "finding_count": len(findings),
        "status": "findings present" if findings else "no findings",
        "findings": findings,
    }


def _render_text(payload: dict[str, Any]) -> str:
    lines = [
        "hux-engine audit %s" % LABEL,
        "target: %s" % payload["target"],
        "files scanned: %d" % len(payload["files_scanned"]),
        "vocabulary: DP-* cited from %s (not original to hux-engine)"
        % payload["vocabulary_source"]["file"],
        "--- findings (%d) ---" % payload["finding_count"],
    ]
    if payload["findings"]:
        for finding in payload["findings"]:
            ids = ",".join(item["id"] for item in finding["advisory_findings"])
            lines.append(
                "{:<13} {:<7} {}:{}  {}  [{}]".format(
                    finding["rule_id"],
                    finding["severity"],
                    finding["file"],
                    finding["line"],
                    finding["snippet"],
                    ids,
                )
            )
    else:
        lines.append("(none)")
    lines.append("--- advisory citations (search_findings) ---")
    if payload["advisory_resolution"]:
        for row in payload["advisory_resolution"]:
            lines.append("%s  %s" % (row["id"], row["title"]))
    else:
        lines.append("(none)")
    lines.append("RESULT: %s — %s" % (payload["status"], LABEL))
    return "\n".join(lines) + "\n"


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hux-engine",
        description=(
            "Offline, read-only source-text audit (advisory evidence only). " + LABEL
        ),
    )
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    audit = sub.add_parser(
        "audit", help="scan a source path for cited DP-* dark-pattern signals"
    )
    audit.add_argument("path", help="file or directory to scan (read-only)")
    audit.add_argument(
        "--rules",
        default=None,
        help="rule table JSON (default: packaged hux_engine/rules.json)",
    )
    audit.add_argument(
        "--format",
        choices=("json", "text"),
        default="text",
        help="stdout representation (default: text); --report always gets JSON",
    )
    audit.add_argument(
        "--report", default=None, help="write the full JSON report to this file"
    )
    audit.add_argument(
        "--root",
        default=None,
        help="project root holding canon/data for E-02 advisory lookup",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point. Returns 0 / 1 / 2 per the documented interface."""
    args = _build_parser().parse_args(list(sys.argv[1:] if argv is None else argv))

    try:
        table = rules_mod.load_rules(args.rules)
        advisory = _resolve_advisory(table, args.root)
        target = Path(args.path)
        files = _collect_files(target)
        findings = _scan(files, table, advisory)
        payload = _json_payload(str(target), files, table, advisory, findings)
    except (AuditError, rules_mod.RulesError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return EXIT_ERROR

    if args.report is not None:
        report = Path(args.report)
        try:
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(
                json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)
                + "\n",
                encoding="utf-8",
            )
        except OSError as exc:
            print("ERROR: cannot write report: %s" % exc, file=sys.stderr)
            return EXIT_ERROR

    if args.format == "json":
        sys.stdout.write(
            json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        )
    else:
        sys.stdout.write(_render_text(payload))

    return EXIT_FINDINGS if findings else EXIT_CLEAN


if __name__ == "__main__":
    sys.exit(main())
