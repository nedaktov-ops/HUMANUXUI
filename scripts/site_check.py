#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Publication-proof check for a published HUMANUXUI site.

The site is an INPUT, never rebuilt. This checker proves that what is published
is derived from the certified corpus in ROOT, and that the honest status labels
survive the build:

  1. built index.html carries the front-door links declared in ROOT/index.md;
  2. every prototype declared by ROOT/prototypes/ is published with the exact
     literal ``UNVALIDATED PROTOTYPE — NOT A CLAIM``;
  3. every generated view declared in the audit_strips policy of
     ROOT/evidence/config.json carries a certification-status strip whose
     score / date / sample / caveat values are RE-EXTRACTED from the certified
     audit reports named by that same policy (no number is trusted from the
     site itself);
  4. no code/build artefacts leaked into the published tree;
  5. no deployed analytics / tracking token in any published HTML.

Content that merely *mentions* tracking tools (the tool index, honest
"No analytics" disclaimers, documentation examples) is not a tracking token;
the detector targets deployed trackers: CDN script loads, property IDs and
initialisation calls. Nothing here asserts accessibility, conformance or
validation of any artefact.

Stdlib only; no network, no clock, no corpus edits. Fail closed.

Usage
    python3 scripts/site_check.py --site-dir /tmp/hux-pages --root ROOT
    python3 scripts/site_check.py ... --json evidence/site-check.json
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

LEAK_SUFFIXES = (".py", ".bats", ".license", ".sqlite", ".jsonl")
LEAK_EXACT_NAMES = {"mkdocs.yml"}

# Deployed-tracking signatures (not prose mentions of analytics tools).
TRACKER_PATTERNS = [
    (r"googletagmanager\.com/gtag/js", "gtag.js CDN load"),
    (r"google-analytics\.com/(?:analytics|ga)\.js", "Google Analytics script"),
    (r"www\.google-analytics\.com", "Google Analytics host"),
    (r"analytics\.google\.com", "GA4 host"),
    (r"plausible\.io/js/", "Plausible script"),
    (r"\bumami[^\"<>\s]*\.js", "Umami script"),
    (r"(?:matomo|piwik)\.js|matomo\.cloud|cdn\.matomo", "Matomo script"),
    (r"(?:static|cdn)\.hotjar\.com", "Hotjar script"),
    (r"clarity\.ms/(?:tag|clarity)\.js", "Clarity script"),
    (r"cdn\.segment\.com", "Segment script"),
    (r"cdn\.mxpnl\.com|api\.mixpanel\.com", "Mixpanel script"),
    (r"static\.getclicky\.com", "Clicky script"),
    (r"va\.vercel-scripts\.com|/vercel/analytics", "Vercel Analytics"),
    (r"api\.goatcounter\.com|gc\.zgo\.at", "GoatCounter collector"),
    (r"hm\.baidu\.com/hm\.js", "Baidu Tongji script"),
    (r"\bUA-[0-9]{4,}\b", "Universal Analytics property ID"),
    (r"\bGTM-[A-Z0-9]{4,}\b", "Tag Manager container ID"),
    (r"\bG-[A-Z][A-Z0-9]{7,}\b", "GA4 measurement ID"),
    (r"\bAW-[0-9]{6,}\b", "Google Ads ID"),
    (r"data-website-id|data-goatcounter", "analytics config attribute"),
    (r"\bdataLayer\b", "GTM dataLayer"),
    (r"GoogleAnalyticsObject", "GA global object"),
    (r"\bgtag\.(?:js|config|event)\b", "gtag object call"),
    (r"plausible\.init", "Plausible init"),
    (
        r"""gtag\s*\(\s*['"](?:config|js)['"]\s*,\s*['"][^'"]*(?:UA|G|GTM|AW)-""",
        "gtag init with ID",
    ),
    (r"_paq\s*(?:=|\.push)", "Matomo _paq"),
    (r"""ga\s*\(\s*['"]create['"]\s*,\s*['"]UA-""", "ga create with ID"),
]

PROTOTYPE_LITERAL = "UNVALIDATED PROTOTYPE — NOT A CLAIM"


class CheckError(Exception):
    """Fail closed: an input is missing, malformed or not verifiable."""


def read_text(path: Path) -> str:
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            return handle.read()
    except OSError as exc:
        raise CheckError(f"cannot read {path}: {exc}") from exc


def unescape_norm(value: str) -> str:
    """Collapse whitespace and decode HTML entities before comparing."""
    return " ".join(html.unescape(value).split())


def field(report_text: str, patterns: list, join: str, source: str, name: str) -> str:
    """Re-extract one value via the policy regexes; a miss is a hard error."""
    values = []
    for pattern in patterns:
        try:
            match = re.search(pattern, report_text, re.MULTILINE)
        except re.error as exc:
            raise CheckError(f"{source}: bad {name} regex {pattern!r}: {exc}") from exc
        if match is None or match.lastindex is None:
            raise CheckError(
                f"{source}: {name} pattern not found (fail closed): {pattern}"
            )
        values.append(" ".join(match.group(1).split()))
    return join.join(values)


def load_policy(root: Path) -> dict:
    cfg_path = root / "evidence" / "config.json"
    try:
        cfg = json.loads(read_text(cfg_path))
    except json.JSONDecodeError as exc:
        raise CheckError(f"invalid JSON in {cfg_path}: {exc}") from exc
    spec = cfg.get("audit_strips")
    if not isinstance(spec, dict):
        raise CheckError(f"{cfg_path}: missing 'audit_strips' policy object")
    required = ("title", "caveat", "begin", "end", "failed_gates", "views")
    missing = [key for key in required if key not in spec]
    if missing:
        raise CheckError(f"{cfg_path}: audit_strips missing keys: {missing}")
    if not isinstance(spec["views"], dict) or not spec["views"]:
        raise CheckError(f"{cfg_path}: audit_strips.views must be non-empty")
    if not spec["begin"] or not spec["end"] or spec["begin"] == spec["end"]:
        raise CheckError(f"{cfg_path}: strip markers missing or identical")
    return spec


def front_door_check(root: Path, site: Path) -> dict:
    """Front-door links are derived from the source index.md, not hard-coded."""
    source = read_text(root / "index.md")
    targets = re.findall(r"\]\(([^)]+)\)", source)
    expected = []
    for target in targets:
        if re.match(r"^[a-z]+://", target) or target.startswith("#"):
            continue
        stem = unquote(target.split("#", 1)[0])
        if stem.endswith(".md"):
            stem = stem[:-3]
        expected.append(quote(stem, safe="/") + "/")
    if not expected:
        raise CheckError(f"{root / 'index.md'}: no local front-door links found")

    index_page = site / "index.html"
    missing = []
    if not index_page.is_file():
        missing.append("index.html (missing)")
    else:
        rendered = read_text(index_page)
        missing = [slug for slug in expected if f'href="{slug}"' not in rendered]
    return {
        "ok": not missing,
        "expected_links": sorted(expected),
        "missing": missing,
    }


def prototype_check(root: Path, site: Path) -> tuple[dict, int]:
    """Prototype names are derived from the corpus prototype directories."""
    source_dir = root / "prototypes"
    if not source_dir.is_dir():
        raise CheckError(f"missing corpus prototype directory: {source_dir}")
    names = sorted(
        child.name
        for child in source_dir.iterdir()
        if child.is_dir() and (child / "index.html").is_file()
    )
    if not names:
        raise CheckError(f"{source_dir}: no prototype index pages to check")

    verified = []
    missing, unlabelled = [], []
    for name in names:
        page = site / "prototypes" / name / "index.html"
        if not page.is_file():
            missing.append(str(Path("prototypes") / name / "index.html"))
            continue
        if PROTOTYPE_LITERAL not in read_text(page):
            unlabelled.append(str(Path("prototypes") / name / "index.html"))
            continue
        verified.append(str(Path("prototypes") / name / "index.html"))
    return (
        {
            "ok": not missing and not unlabelled,
            "expected": [str(Path("prototypes") / n / "index.html") for n in names],
            "verified": verified,
            "missing": missing,
            "unlabelled": unlabelled,
            "required_literal": PROTOTYPE_LITERAL,
        },
        len(verified),
    )


def strip_check(root: Path, site: Path, spec: dict) -> tuple[dict, int]:
    """Re-derive every strip value from the certified reports named by policy."""

    def report(rel: str) -> str:
        return read_text(root / rel)

    failed = (
        " / ".join(
            field(report(g["audit"]), g["patterns"], "", g["audit"], "failed gate")
            + "%"
            for g in spec["failed_gates"]
        )
        + " — "
        + "; ".join(g["label"] for g in spec["failed_gates"])
        + "."
    )

    title, caveat = spec["title"], spec["caveat"]
    begin, end = spec["begin"], spec["end"]
    checked, invalid = [], {}

    for rel in sorted(spec["views"]):
        view = spec["views"][rel]
        src = view["audit"]
        text = report(src)
        expected = {
            "Score": field(text, view["score"]["patterns"], "", src, "score")
            + view["score"].get("suffix", ""),
            "Date": field(text, view["date"]["patterns"], "", src, "date"),
            "Sample size": field(
                text,
                view["sample"]["patterns"],
                view["sample"].get("join", ""),
                src,
                "sample",
            ),
            "Caveat": caveat,
            "Failed historical gates (kept visible)": failed,
        }
        page = site / rel[:-3] / "index.html"
        problems = []
        if not page.is_file():
            problems.append("page missing")
        else:
            rendered = read_text(page)
            if rendered.count(begin) != 1 or rendered.count(end) != 1:
                problems.append("strip markers not exactly one begin/one end")
            else:
                body = rendered.split(begin, 1)[1].split(end, 1)[0]
                title_match = re.search(
                    r'<p class="admonition-title">(.*?)</p>', body, re.S
                )
                if not title_match:
                    problems.append("admonition title missing")
                elif unescape_norm(title_match.group(1)) != unescape_norm(title):
                    problems.append("title mismatch")
                for label, value in expected.items():
                    pattern = r"<strong>" + re.escape(label) + r":</strong>(.*?)</li>"
                    match = re.search(pattern, body, re.S)
                    if not match:
                        problems.append(f"{label} line missing")
                    elif unescape_norm(match.group(1)) != unescape_norm(value):
                        problems.append(
                            f"{label} mismatch (expected {value!r}, "
                            f"got {unescape_norm(match.group(1))!r})"
                        )
        checked.append(str(page.relative_to(site)))
        if problems:
            invalid[str(page.relative_to(site))] = problems

    return (
        {
            "ok": not invalid,
            "expected_views": sorted(spec["views"]),
            "checked": checked,
            "invalid": invalid,
            "values_rederived_from": sorted(
                {v["audit"] for v in spec["views"].values()}
            ),
        },
        len(checked) - len(invalid),
    )


def leak_check(site: Path) -> dict:
    leaked = []
    for path in sorted(site.rglob("*")):
        rel = path.relative_to(site)
        parts = rel.parts
        if any(part == ".git" or part.startswith(".git") for part in parts):
            leaked.append(str(rel))
            continue
        if not path.is_file():
            continue
        if path.name in LEAK_EXACT_NAMES or path.name.endswith(LEAK_SUFFIXES):
            leaked.append(str(rel))
    return {"ok": not leaked, "files": leaked}


def tracking_check(site: Path) -> dict:
    compiled = [
        (re.compile(pattern, re.I), label) for pattern, label in TRACKER_PATTERNS
    ]
    hits = []
    for page in sorted(site.rglob("*.html")):
        try:
            rendered = page.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            raise CheckError(f"cannot read {page}: {exc}") from exc
        for regex, label in compiled:
            match = regex.search(rendered)
            if match:
                hits.append(
                    {
                        "file": str(page.relative_to(site)),
                        "signature": label,
                        "match": match.group(0)[:120],
                    }
                )
    return {"ok": not hits, "hits": hits}


def sidecar_text() -> str:
    return (
        "SPDX-License-Identifier: CC0-1.0\n"
        "SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors\n"
    )


def write_json_report(out: Path, report: dict) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    out.with_name(out.name + ".license").write_text(sidecar_text(), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--site-dir", required=True, type=Path, help="published site (input)"
    )
    parser.add_argument(
        "--root", required=True, type=Path, help="certified corpus root"
    )
    parser.add_argument(
        "--json", dest="json_out", type=Path, help="write JSON report (+ sidecar)"
    )
    args = parser.parse_args()

    site, root = args.site_dir, args.root
    try:
        if not root.is_dir():
            raise CheckError(f"--root is not a directory: {root}")
        if not site.is_dir():
            raise CheckError(f"--site-dir is not a directory: {site}")

        spec = load_policy(root)

        front = front_door_check(root, site)
        proto, prototype_pages = prototype_check(root, site)
        strips, strip_pages = strip_check(root, site, spec)
        leaks = leak_check(site)
        tracking = tracking_check(site)

        pages = sum(
            1 for path in site.rglob("*") if path.is_file() and path.suffix == ".html"
        )

        checks = {
            "front_door": front,
            "prototypes": proto,
            "certification_strips": strips,
            "leaked_files": leaks,
            "tracking_tokens": tracking,
        }
        failures = [name for name, result in checks.items() if not result["ok"]]
        counts = {
            "pages": pages,
            "prototype_pages": prototype_pages,
            "leaked_files": len(leaks["files"]),
            "strip_pages": strip_pages,
        }
        report = {
            "tool": "site_check",
            "site_dir": str(site),
            "root": str(root),
            "counts": counts,
            "checks": checks,
            "verdict": "PASS" if not failures else "FAIL",
            "failures": failures,
        }

        print(f"site: {site}")
        print(f"root: {root}")
        print(f"pages: {pages}")
        print(f"prototype_pages: {prototype_pages}")
        print(f"leaked_files: {len(leaks['files'])}")
        print(f"strip_pages: {strip_pages}")
        for name, result in checks.items():
            print(f"  {name}: {'OK' if result['ok'] else 'FAIL'}")
        if failures:
            for name in failures:
                print(f"FAILED CHECK: {name}", file=sys.stderr)
        print(f"VERDICT: {report['verdict']}")

        if args.json_out is not None:
            write_json_report(args.json_out, report)
            print(f"json: {args.json_out} (+ .license sidecar)")

        return 0 if not failures else 1
    except CheckError as exc:
        print(f"SITE-CHECK FAIL-CLOSED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
