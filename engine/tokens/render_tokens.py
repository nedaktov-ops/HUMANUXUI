#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""render_tokens.py — deterministic stdlib projection of tokens.json into CSS custom properties.

One system, one family, no CDN. The JSON file is the single source of truth;
this script never edits it and never fetches anything. Output is byte-identical
across runs: no timestamps, no environment data, insertion order preserved.

The ``motion.reduced`` subtree is projected into a ``@media
(prefers-reduced-motion: reduce)`` rest-state block: those variable names match
the base motion names so they override at rest. Fail closed on any token that
lacks a non-empty ``source`` string or a ``$value``.
"""

import argparse
import json
import os
import sys

HEADER = [
    # REUSE-IgnoreStart
    "/* SPDX-License-Identifier: Apache-2.0 OR MIT */",
    "/* SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors */",
    # REUSE-IgnoreEnd
    "/* generated — do not hand-edit — regenerate with: python3 render_tokens.py --tokens tokens.json --out tokens.css */",
    "/* NOT PROVEN — advisory evidence, not a gate */",
]


def css_name(parts):
    """Build a CSS custom-property name from a token path."""
    return "--" + "-".join(str(p) for p in parts)


def walk(node, prefix, skip=()):
    """Return [(css_name, token_dict)] for every token under node, in order."""
    out = []
    for key, value in node.items():
        if key in skip or str(key).startswith("$"):
            continue
        if isinstance(value, dict) and "$value" in value:
            out.append((css_name(prefix + [key]), value))
        elif isinstance(value, dict):
            out.extend(walk(value, prefix + [key], skip))
        else:
            raise ValueError(
                "non-token, non-group value at %r" % (".".join(prefix + [key]),)
            )
    return out


def validate(tokens):
    """Fail closed: every token must carry a $value and a non-empty source."""
    for name, token in tokens:
        if token.get("$value") is None:
            raise ValueError("token %s missing $value" % name)
        source = token.get("source")
        if not isinstance(source, str) or not source.strip():
            raise ValueError("token %s missing source string" % name)


def render(doc):
    """Render the full CSS document from a parsed token dict."""
    reduced = doc["motion"].pop("reduced", {})
    main = walk(doc, [])
    rest = walk({"motion": reduced}, []) if reduced else []
    validate(main + rest)

    lines = list(HEADER)
    lines.append("")
    lines.append(":root {")
    for name, token in main:
        lines.append("  %s: %s;" % (name, token["$value"]))
    lines.append("}")
    if rest:
        lines.append("")
        lines.append("@media (prefers-reduced-motion: reduce) {")
        lines.append("  :root {")
        for name, token in rest:
            lines.append("    %s: %s;" % (name, token["$value"]))
        lines.append("  }")
        lines.append("}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Project tokens.json into tokens.css (stdlib only)."
    )
    parser.add_argument(
        "--tokens", required=True, help="path to tokens.json (source of truth)"
    )
    parser.add_argument(
        "--out", required=True, help="path to write the generated tokens.css"
    )
    args = parser.parse_args(argv)

    try:
        with open(args.tokens, "r", encoding="utf-8") as handle:
            doc = json.load(handle)
        css = render(doc)
        parent = os.path.dirname(os.path.abspath(args.out))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(css)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write("render_tokens.py: FAIL: %s\n" % exc)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
