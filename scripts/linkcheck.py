#!/usr/bin/env python3
"""Check internal Markdown links and references under ROOT.

External links (http, https, mailto, any URI scheme, protocol-relative URLs)
are deliberately out of scope -- this checker is about links that must resolve
to a file or heading inside the project.

Deliberately ignored, because they are not Markdown links:
  * fenced code blocks (``` or ~~~) and inline code spans;
  * HTML comments;
  * wiki-style [[...]] tokens (e.g. shell `[[ "$x" == ... ]]` in fs-20.md);
  * HTML tags such as <br> (not valid CommonMark autolinks).

For each internal target:
  * resolve relative to the containing file's directory (Markdown semantics),
    with a root-relative fallback for docs-tooling compatibility;
  * strip query/fragment before checking file existence;
  * validate #fragments against GitHub-style heading slugs of Markdown files.

Prints `broken=<n>` on stdout and exits non-zero when n > 0.  Read-only.

Portable Python 3 standard library only -- no third-party packages.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from urllib.parse import unquote

FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"`+[^`\n]*`+")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
# [label](target "optional title") -- negative lookbehind excludes images.
INLINE_LINK_RE = re.compile(
    r"(?<!!)\[[^\]\n]*\]\(\s*(<?[^\s)]+>?)(?:\s+[\"'][^\"']*[\"'])?\s*\)"
)
# [label]: target "optional title"  (reference definition, at line start).
REF_DEF_RE = re.compile(
    r"^\s{0,3}\[([^\]\n]+)\]:\s*(<?[^\s>]+>?)(?:\s+[\"'][^\"']*[\"'])?\s*$"
)
# [text][label] and [text][] (collapsed reference use).
REF_USE_RE = re.compile(r"(?<!!)\[([^\]\n]*)\]\[([^\]\n]*)\]")
SCHEME_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.\-]*:|//)")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")


def default_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def strip_fences(text: str) -> list[tuple[int, str]]:
    """Return (line_number, line) pairs with fenced code blocks removed."""
    kept: list[tuple[int, str]] = []
    fence: tuple[str, int] | None = None
    for lineno, line in enumerate(text.splitlines(), 1):
        match = FENCE_RE.match(line)
        if fence is None:
            if match:
                marker = match.group(1)
                fence = (marker[0], len(marker))
            else:
                kept.append((lineno, line))
        elif (
            match and match.group(1)[0] == fence[0] and len(match.group(1)) >= fence[1]
        ):
            fence = None
    return kept


def slugify(heading: str) -> str:
    text = HTML_COMMENT_RE.sub("", heading).strip().lower()
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def heading_slugs(path: str) -> set[str] | None:
    """GitHub-style anchor slugs for a Markdown file, or None if unavailable."""
    if not os.path.isfile(path) or not path.lower().endswith(".md"):
        return None
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        lines = strip_fences(handle.read())
    slugs: set[str] = set()
    seen: dict[str, int] = {}
    for _lineno, line in lines:
        match = HEADING_RE.match(line)
        if not match:
            continue
        base = slugify(match.group(2))
        if not base:
            continue
        seen[base] = seen.get(base, 0) + 1
        slugs.add(base if seen[base] == 1 else "%s-%d" % (base, seen[base] - 1))
    return slugs


def is_external(target: str) -> bool:
    return bool(SCHEME_RE.match(target))


def check_target(target: str, source: str, root: str, slug_cache: dict) -> str | None:
    """Return a reason string if the target is broken, else None."""
    target = target.strip().strip("<>").strip()
    if not target or is_external(target):
        return None

    path, _hash, fragment = target.partition("#")
    path = unquote(path.split("?", 1)[0])

    def slugs_for(file_path: str) -> set[str] | None:
        key = os.path.abspath(file_path)
        if key not in slug_cache:
            slug_cache[key] = heading_slugs(key)
        return slug_cache[key]

    def anchor_ok(frag: str, slugs: set[str] | None) -> bool:
        if not frag:
            return True
        if slugs is None:  # cannot verify -> do not invent a failure
            return True
        return unquote(frag).lower() in slugs

    if path == "":
        return (
            None if anchor_ok(fragment, slugs_for(source)) else "anchor not found here"
        )

    candidates = []
    if os.path.isabs(path):
        candidates.append(os.path.normpath(os.path.join(root, path.lstrip("/"))))
    else:
        candidates.append(os.path.normpath(os.path.join(os.path.dirname(source), path)))
        candidates.append(os.path.normpath(os.path.join(root, path.lstrip("/"))))

    resolved = next((c for c in candidates if os.path.exists(c)), None)
    if resolved is None:
        return "target not found"

    if fragment and not anchor_ok(fragment, slugs_for(resolved)):
        return "anchor not found in target"
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=default_root(), help="project root to scan")
    args = parser.parse_args(argv)

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        raise SystemExit("linkcheck: not a directory: %s" % root)

    markdown_files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for name in sorted(filenames):
            if name.lower().endswith(".md"):
                markdown_files.append(os.path.join(dirpath, name))
    markdown_files.sort(key=os.fsencode)

    broken: list[str] = []
    checked = 0
    slug_cache: dict[str, set[str] | None] = {}

    for source in markdown_files:
        with open(source, "r", encoding="utf-8", errors="replace") as handle:
            lines = strip_fences(handle.read())

        # Reference definitions first, so uses later in the file can resolve.
        defs: dict[str, str] = {}
        uses: list[tuple[int, str, str]] = []  # (lineno, target, context)
        for lineno, raw in lines:
            line = HTML_COMMENT_RE.sub("", INLINE_CODE_RE.sub("", raw))

            for match in REF_DEF_RE.finditer(line):
                defs[match.group(1).lower().strip()] = match.group(2).strip("<>")
                uses.append((lineno, match.group(2), "reference definition"))

            for match in INLINE_LINK_RE.finditer(line):
                uses.append((lineno, match.group(1), "inline link"))

            for match in REF_USE_RE.finditer(line):
                label = (match.group(2) or match.group(1)).lower().strip()
                if label in defs:
                    uses.append((lineno, defs[label], "reference link"))
                else:
                    uses.append((lineno, "", "undefined reference [%s]" % label))

        for lineno, target, context in uses:
            if context.startswith("undefined reference"):
                broken.append(
                    "%s:%d: %s" % (os.path.relpath(source, root), lineno, context)
                )
                continue
            if is_external(target.strip().strip("<>").strip()):
                continue
            checked += 1
            reason = check_target(target, source, root, slug_cache)
            if reason is not None:
                broken.append(
                    "%s:%d: %s -> %s (%s)"
                    % (os.path.relpath(source, root), lineno, context, target, reason)
                )

    for entry in broken:
        print("BROKEN " + entry, file=sys.stderr)
    print("broken=%d" % len(broken))
    print(
        "linkcheck: scanned=%d internal_links=%d broken=%d"
        % (len(markdown_files), checked, len(broken)),
        file=sys.stderr,
    )
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
