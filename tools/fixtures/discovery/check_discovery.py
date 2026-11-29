#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Offline structural checks for the local discovery artifacts.

Standard library only. Reads local files under ``--root`` (repository root by
default) and performs **no network access, no writes, no corpus edit and no
gate claim**. It checks:

  C1  robots.txt present, RFC 9309 directive lines, User-agent group, Sitemap line
  C2  sitemap.xml present, valid sitemap 0.9 namespace, 1..50000 <loc> values,
      file <= 50 MiB (no <loc> is fetched)
  C3  atom.xml present, RFC 4287 feed namespace, id/title/updated on feed+entries
  C4  llms.txt v2.1 structural markers and its "informal proposal, not a
      standard" self-label
  C5  .md alternates linked from llms.txt, **if present locally** (absence is a
      SKIP, never a failure); each must be readable, in-root and carry an H1
  C6  Link headers, **if a local header manifest declares them** (absence is a
      SKIP); declared alternate relations must use text/markdown

Robots.txt is a *request*, not enforcement; llms.txt is a proposal, not a
standard; a placeholder host (example.invalid) is not a published deployment.
A pass is a structural observation, not proof of crawl, citation, deployment
or ethical behaviour.

Exit codes
----------
0  all applicable checks PASS (SKIP checks do not count as failures)
1  one or more applicable checks FAIL
2  usage, I/O or decode error (a check that cannot run is never a pass)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import unquote

STAMP = "NOT PROVEN — offline structural discovery check, not a crawl, deployment or gate result"
TOOL = "check_discovery.py"

# tools/fixtures/discovery/check_discovery.py -> repository root
ROOT = Path(__file__).resolve().parents[3]

SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
ATOM_NS = "{http://www.w3.org/2005/Atom}"
MAX_SITEMAP_URLS = 50000
MAX_SITEMAP_BYTES = 50 * 1024 * 1024
HEADER_MANIFESTS = (
    "_headers",
    ".headers",
    "netlify.toml",
    "vercel.json",
    "link-headers.txt",
)
AI_BOTS = (
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "Claude-SearchBot",
    "Claude-User",
    "PerplexityBot",
    "Perplexity-User",
    "Google-Extended",
    "Applebot-Extended",
    "CCBot",
)


class InputError(Exception):
    """Unreadable input or bad usage — exit 2, never a check failure."""


class StampParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        sys.stderr.write(STAMP + "\n")
        super().error(message)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise InputError(f"cannot read {path}: {exc}") from exc


def result(check: str, title: str, status: str, detail: str) -> dict[str, str]:
    return {"id": check, "title": title, "status": status, "detail": detail}


def check_robots(path: Path) -> dict[str, str]:
    if not path.is_file():
        return result("C1", "robots.txt", "FAIL", "missing")
    text = read_text(path)
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    malformed = [
        line for line in lines if not re.match(r"^[A-Za-z][A-Za-z-]*\s*:", line)
    ]
    ua = sum(1 for line in lines if re.match(r"^User-agent\s*:", line, re.I))
    sitemap = sum(
        1 for line in lines if re.match(r"^Sitemap\s*:\s*https?://\S+", line, re.I)
    )
    named_ai = sorted(
        {
            bot
            for bot in AI_BOTS
            if re.search(rf"User-agent\s*:\s*{re.escape(bot)}", text, re.I)
        }
    )
    problems = []
    if not ua:
        problems.append("no User-agent group")
    if not sitemap:
        problems.append("no Sitemap: URL line")
    if malformed:
        problems.append(f"{len(malformed)} malformed directive line(s)")
    detail = (
        f"directives={len(lines)}; user-agent-groups={ua}; sitemap-lines={sitemap}; "
        f"named-AI-groups={len(named_ai)}; malformed={len(malformed)}; "
        "note=RFC 9309 request, not enforcement; Sitemap host may be a placeholder"
    )
    if named_ai:
        detail += "; named=" + ",".join(named_ai)
    return result(
        "C1",
        "robots.txt",
        "FAIL" if problems else "PASS",
        detail + (" — " + "; ".join(problems) if problems else ""),
    )


def check_sitemap(path: Path) -> dict[str, str]:
    if not path.is_file():
        return result("C2", "sitemap.xml", "FAIL", "missing")
    try:
        size = path.stat().st_size
    except OSError as exc:
        raise InputError(f"cannot stat {path}: {exc}") from exc
    try:
        root = ET.parse(str(path)).getroot()
    except (OSError, ET.ParseError) as exc:
        return result("C2", "sitemap.xml", "FAIL", f"unparseable XML: {exc}")
    problems = []
    if root.tag != SITEMAP_NS + "urlset":
        problems.append(f"root tag {root.tag!r} is not sitemap 0.9 urlset")
    locs = [(node.text or "").strip() for node in root.iter(SITEMAP_NS + "loc")]
    if not 1 <= len(locs) <= MAX_SITEMAP_URLS:
        problems.append(f"URL count {len(locs)} outside 1..{MAX_SITEMAP_URLS}")
    bad_urls = [loc for loc in locs if not re.match(r"^https?://\S+", loc)]
    if bad_urls:
        problems.append(f"{len(bad_urls)} <loc> value(s) are not http(s) URLs")
    if size > MAX_SITEMAP_BYTES:
        problems.append(f"file size {size} exceeds {MAX_SITEMAP_BYTES} bytes")
    placeholders = sum(1 for loc in locs if "example.invalid" in loc)
    detail = (
        f"namespace={'sitemap-0.9' if root.tag == SITEMAP_NS + 'urlset' else root.tag!r}; "
        f"urls={len(locs)}; bad-urls={len(bad_urls)}; bytes={size}; "
        f"placeholder-locs={placeholders}; no network fetch performed; "
        "note=Markdown-first site: .md URLs here are human pages, not machine-only duplicates"
    )
    return result(
        "C2",
        "sitemap.xml",
        "FAIL" if problems else "PASS",
        detail + (" — " + "; ".join(problems) if problems else ""),
    )


def check_atom(path: Path) -> dict[str, str]:
    if not path.is_file():
        return result("C3", "atom.xml", "FAIL", "missing")
    try:
        root = ET.parse(str(path)).getroot()
    except (OSError, ET.ParseError) as exc:
        return result("C3", "atom.xml", "FAIL", f"unparseable XML: {exc}")
    problems = []
    if root.tag != ATOM_NS + "feed":
        problems.append(f"root tag {root.tag!r} is not RFC 4287 feed")
    for tag in ("id", "title", "updated"):
        if root.find(ATOM_NS + tag) is None:
            problems.append(f"feed lacks <{tag}>")
    entries = root.findall(ATOM_NS + "entry")
    if not entries:
        problems.append("feed has no entries")
    incomplete = sum(
        1
        for entry in entries
        if any(entry.find(ATOM_NS + tag) is None for tag in ("id", "title", "updated"))
    )
    if incomplete:
        problems.append(f"{incomplete} entry/entries lack id/title/updated")
    detail = (
        f"namespace={'RFC 4287' if root.tag == ATOM_NS + 'feed' else root.tag!r}; "
        f"entries={len(entries)}; incomplete-entries={incomplete}"
    )
    return result(
        "C3",
        "atom.xml",
        "FAIL" if problems else "PASS",
        detail + (" — " + "; ".join(problems) if problems else ""),
    )


def check_llms(path: Path) -> dict[str, str]:
    if not path.is_file():
        return result("C4", "llms.txt", "FAIL", "missing")
    text = read_text(path)
    h1 = bool(re.search(r"^#\s+\S", text, re.M))
    quote = bool(re.search(r"^>\s+\S", text, re.M))
    h2 = len(re.findall(r"^##\s+\S", text, re.M))
    lower = text.lower()
    proposal_label = "informal proposal" in lower and "not a standard" in lower
    versioned = "v2.1" in lower
    problems = []
    if not h1:
        problems.append("no H1 title")
    if not quote:
        problems.append("no blockquote summary")
    if h2 < 3:
        problems.append(f"only {h2} H2 sections (need >= 3)")
    if not versioned:
        problems.append("no v2.1 marker")
    if not proposal_label:
        problems.append("missing 'informal proposal'/'not a standard' self-label")
    detail = (
        f"h1={'yes' if h1 else 'no'}; blockquote={'yes' if quote else 'no'}; "
        f"h2-sections={h2}; v2.1={'yes' if versioned else 'no'}; "
        f"informal-proposal-label={'yes' if proposal_label else 'no'}; "
        "note=proposal, not a standard; no ranking or ingestion claim"
    )
    return result(
        "C4",
        "llms.txt",
        "FAIL" if problems else "PASS",
        detail + (" — " + "; ".join(problems) if problems else ""),
    )


def llms_link_targets(llms_path: Path) -> list[str]:
    if not llms_path.is_file():
        return []
    text = read_text(llms_path)
    return [unquote(match) for match in re.findall(r"\]\(([^)]+)\)", text)]


def check_md_alternates(root: Path, targets: list[str]) -> dict[str, str]:
    md_targets = [target for target in targets if target.lower().endswith(".md")]
    local: list[tuple[str, Path]] = []
    for target in md_targets:
        candidate = (root / target).resolve()
        try:
            candidate.relative_to(root.resolve())
        except ValueError:
            continue
        if candidate.is_file():
            local.append((target, candidate))
    if not local:
        return result(
            "C5",
            ".md alternates",
            "SKIP",
            "no local .md alternates found — absence is not a failure",
        )
    problems = []
    for target, path in local:
        text = read_text(path)
        if not text.strip():
            problems.append(f"{target}: empty")
        elif not re.search(r"^#\s+\S", text, re.M):
            problems.append(f"{target}: no H1 (not a human-readable page)")
    detail = (
        f"linked-md-targets={len(md_targets)}; local-md-alternates={len(local)}; "
        "note=alternates must mirror human-visible content; no hidden machine-only summary"
    )
    return result(
        "C5",
        ".md alternates",
        "FAIL" if problems else "PASS",
        detail + (" — " + "; ".join(problems) if problems else ""),
    )


def check_link_headers(root: Path) -> dict[str, str]:
    present = [name for name in HEADER_MANIFESTS if (root / name).is_file()]
    if not present:
        return result(
            "C6",
            "Link headers",
            "SKIP",
            "no local Link-header manifest — no network check performed",
        )
    declarations: list[tuple[str, str]] = []
    for name in present:
        for line in read_text(root / name).splitlines():
            if re.search(r"\blink\s*[:=]", line, re.I) and re.search(
                r"\brel\s*[:=]", line, re.I
            ):
                declarations.append((name, line.strip()))
    if not declarations:
        return result(
            "C6",
            "Link headers",
            "SKIP",
            f"manifest(s) present ({','.join(present)}) but no Link declaration — nothing to validate",
        )
    problems = []
    for name, line in declarations:
        alternate = re.search(r'rel\s*=\s*"?alternate"?', line, re.I)
        describedby = re.search(r'rel\s*=\s*"?describedby"?', line, re.I)
        markdown = re.search(r'type\s*=\s*"?text/markdown"?', line, re.I)
        if not alternate and not describedby:
            problems.append(f"{name}: unrecognised Link relation in {line[:60]!r}")
        elif alternate and not markdown:
            problems.append(
                f"{name}: rel=alternate without type=text/markdown in {line[:60]!r}"
            )
    detail = (
        f"manifests={','.join(present)}; link-declarations={len(declarations)}; "
        "note=RFC 8288 mechanism; relation use is an llms.txt proposal convention, not an RFC meaning"
    )
    return result(
        "C6",
        "Link headers",
        "FAIL" if problems else "PASS",
        detail + (" — " + "; ".join(problems) if problems else ""),
    )


def render_text(
    root: Path, checks: list[dict[str, str]], verdict: str, exit_code: int
) -> str:
    lines = [
        STAMP,
        f"{TOOL} — offline discovery structure checks (stdlib only, no network, no gate claim)",
        f"root: {root}",
        "",
    ]
    for check in checks:
        lines.append(
            f"[{check['status']}] {check['id']} {check['title']} — {check['detail']}"
        )
    passed = sum(c["status"] == "PASS" for c in checks)
    failed = sum(c["status"] == "FAIL" for c in checks)
    skipped = sum(c["status"] == "SKIP" for c in checks)
    lines += [
        "",
        f"checks: {passed} PASS / {failed} FAIL / {skipped} SKIP (SKIP is not a failure)",
        f"VERDICT: {verdict} — structural observation only; no crawl, deployment, citation or conformance result",
        f"EXIT={exit_code}",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = StampParser(
        prog=TOOL,
        description="Offline structural discovery checks (stdlib only, no network).",
        epilog=STAMP,
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="repository root holding the discovery files",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        sys.stderr.write(f"{TOOL}: INPUT ERROR: not a directory: {root}\n{STAMP}\n")
        return 2

    try:
        checks = [
            check_robots(root / "robots.txt"),
            check_sitemap(root / "sitemap.xml"),
            check_atom(root / "atom.xml"),
            check_llms(root / "llms.txt"),
            check_md_alternates(root, llms_link_targets(root / "llms.txt")),
            check_link_headers(root),
        ]
    except InputError as exc:
        sys.stderr.write(f"{TOOL}: INPUT ERROR: {exc}\n{STAMP}\n")
        return 2

    failed = sum(c["status"] == "FAIL" for c in checks)
    exit_code = 1 if failed else 0
    verdict = "DRIFT" if failed else "PASS (applicable checks)"
    if args.format == "json":
        payload: dict[str, Any] = {
            "stamp": STAMP,
            "tool": TOOL,
            "offline": True,
            "network_access": False,
            "no_gate_claim": True,
            "root": str(root),
            "checks": checks,
            "failed": failed,
            "verdict": verdict,
            "exit": exit_code,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(render_text(root, checks, verdict, exit_code))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
