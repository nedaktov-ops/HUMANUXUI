#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Incorporated mechanism source: https://github.com/icjia/contrastcap-mcp
"""contrast.py — advisory WCAG ratio math over declared tokens (stdlib only).

Source component: https://github.com/icjia/contrastcap-mcp

That component's superior mechanism is that it *resolves ambiguous contrast
cases with actual math*: where a checker can only say "incomplete", it samples
rendered pixels (worst case of a 5x3 grid), computes the WCAG relative-luminance
ratio, and even binary-searches a hex value that would clear the threshold.
This module incorporates the decisive part — the arithmetic and the structured
result — at token level, over the colours already declared in tokens.json. It
does NOT sample pixels, does not fetch anything, and does not suggest fixes.

Every result carries the literal stamp below. A ratio at or above a threshold
is a comparison of two numbers, not an accessibility, conformance or human
outcome claim. The threshold is a caller-supplied design floor, not a verdict.
"""

import re

STAMP = "NOT PROVEN — advisory, not a conformance claim"
SOURCE_URL = "https://github.com/icjia/contrastcap-mcp"
TOOL = "contrast.py"

# WCAG 2.1/2.2 relative-luminance constants (sRGB, IEC 61966-2-1).
DEFAULT_THRESHOLD = 4.5
_MIN_THRESHOLD = 1.0
_MAX_THRESHOLD = 21.0

VERDICT_AT_OR_ABOVE = "AT_OR_ABOVE_THRESHOLD"
VERDICT_BELOW = "BELOW_THRESHOLD"
VERDICT_PARSE_ERROR = "PARSE_ERROR"

# (pair name, background token path, foreground token path). "focus" is checked
# against the page ground bg: the focus indicator must be perceivable where the
# page itself is painted. surface/focus remains computable via compare() on
# demand but is not one of the three declared pairs.
SEMANTIC_PAIRS = (
    ("bg/fg", "color.bg", "color.fg"),
    ("surface/fg-muted", "color.surface", "color.fg-muted"),
    ("bg/focus", "color.bg", "color.focus"),
)

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
RGB_RE = re.compile(
    r"^rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})"
    r"\s*(?:,\s*([0-9]*\.?[0-9]+)\s*)?\)$"
)


class ColourError(ValueError):
    """Malformed or unsupported colour input — never silently defaulted."""


def _check_threshold(threshold):
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)):
        raise ValueError("threshold must be a number, got %r" % (threshold,))
    if not _MIN_THRESHOLD <= float(threshold) <= _MAX_THRESHOLD:
        raise ValueError(
            "threshold must be between %s and %s, got %r"
            % (_MIN_THRESHOLD, _MAX_THRESHOLD, threshold)
        )
    return float(threshold)


def parse_colour(value):
    """Return an opaque ``(r, g, b)`` triple from a hex or rgb() token value.

    Accepts ``#rgb``, ``#rgba``, ``#rrggbb``, ``#rrggbbaa``, ``rgb(r, g, b)``
    and ``rgba(r, g, b, a)``. Alpha must be fully opaque: compositing against a
    real backdrop is out of scope here and a partially transparent colour would
    make the computed ratio misleading. Anything else raises ``ColourError``.
    """
    if not isinstance(value, str):
        raise ColourError("colour must be a string, got %s" % type(value).__name__)
    text = value.strip()
    match = HEX_RE.match(text)
    if match:
        digits = match.group(1)
        if len(digits) == 3:
            digits = "".join(ch * 2 for ch in digits)
        elif len(digits) == 4:
            if int(digits[3] * 2, 16) != 255:
                raise ColourError(
                    "alpha is not composited; colour must be opaque: %r" % value
                )
            digits = "".join(ch * 2 for ch in digits[:3])
        elif len(digits) == 8:
            if int(digits[6:8], 16) != 255:
                raise ColourError(
                    "alpha is not composited; colour must be opaque: %r" % value
                )
            digits = digits[:6]
        return tuple(int(digits[i : i + 2], 16) for i in (0, 2, 4))
    match = RGB_RE.match(text)
    if match:
        parts = [int(match.group(i)) for i in (1, 2, 3)]
        if any(component > 255 for component in parts):
            raise ColourError("rgb channel out of 0..255 range: %r" % value)
        alpha = match.group(4)
        if alpha is not None and float(alpha) != 1.0:
            raise ColourError(
                "alpha is not composited; colour must be opaque: %r" % value
            )
        return tuple(parts)
    raise ColourError(
        "unrecognised colour %r (expected #rgb/#rrggbb or rgb(r, g, b))" % value
    )


def _coerce(value):
    if isinstance(value, str):
        return parse_colour(value)
    if isinstance(value, (tuple, list)) and len(value) == 3:
        parts = []
        for component in value:
            if isinstance(component, bool) or not isinstance(component, int):
                raise ColourError("rgb channels must be integers: %r" % (value,))
            if not 0 <= component <= 255:
                raise ColourError("rgb channel out of 0..255 range: %r" % (value,))
            parts.append(component)
        return tuple(parts)
    raise ColourError("expected a colour string or (r, g, b) triple, got %r" % (value,))


def _linear(channel):
    value = channel / 255.0
    if value <= 0.04045:
        return value / 12.92
    return ((value + 0.055) / 1.055) ** 2.4


def relative_luminance(colour):
    """WCAG relative luminance L = 0.2126 R + 0.7152 G + 0.0722 B."""
    red, green, blue = _coerce(colour)
    return 0.2126 * _linear(red) + 0.7152 * _linear(green) + 0.0722 * _linear(blue)


def contrast_ratio(foreground, background):
    """Return (L_lighter + 0.05) / (L_darker + 0.05) for two colours."""
    fg = relative_luminance(foreground)
    bg = relative_luminance(background)
    lighter, darker = max(fg, bg), min(fg, bg)
    return (lighter + 0.05) / (darker + 0.05)


def compare(foreground, background, threshold=DEFAULT_THRESHOLD, name=""):
    """Compute one structured, stamped result; malformed colours never crash it."""
    threshold = _check_threshold(threshold)
    result = {
        "pair": name,
        "foreground": foreground,
        "background": background,
        "threshold": threshold,
        "ratio": None,
        "verdict": VERDICT_PARSE_ERROR,
        "stamp": STAMP,
    }
    try:
        fg_rgb = _coerce(foreground)
        bg_rgb = _coerce(background)
        result["foreground_rgb"] = list(fg_rgb)
        result["background_rgb"] = list(bg_rgb)
        result["luminance_foreground"] = relative_luminance(fg_rgb)
        result["luminance_background"] = relative_luminance(bg_rgb)
        result["ratio"] = contrast_ratio(fg_rgb, bg_rgb)
        result["verdict"] = (
            VERDICT_AT_OR_ABOVE if result["ratio"] >= threshold else VERDICT_BELOW
        )
    except ColourError as exc:
        result["error"] = str(exc)
    return result


def get_token_value(doc, path):
    """Resolve a dotted token path (e.g. ``color.bg``) to its ``$value``."""
    node = doc
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            raise ColourError("missing token path: %r" % path)
        node = node[part]
    if not isinstance(node, dict) or "$value" not in node:
        raise ColourError("not a token: %r" % path)
    return node["$value"]


def check_pairs(doc, threshold=DEFAULT_THRESHOLD, pairs=SEMANTIC_PAIRS):
    """Check declared semantic colour pairs; return stamped structured results."""
    threshold = _check_threshold(threshold)
    results = []
    for name, background_path, foreground_path in pairs:
        try:
            background = get_token_value(doc, background_path)
            foreground = get_token_value(doc, foreground_path)
        except ColourError as exc:
            result = compare("", "", threshold=threshold, name=name)
            result["error"] = str(exc)
            result["background_token"] = background_path
            result["foreground_token"] = foreground_path
        else:
            result = compare(foreground, background, threshold=threshold, name=name)
            result["background_token"] = background_path
            result["foreground_token"] = foreground_path
        results.append(result)
    below = sum(1 for r in results if r["verdict"] == VERDICT_BELOW)
    errors = sum(1 for r in results if r["verdict"] == VERDICT_PARSE_ERROR)
    return {
        "stamp": STAMP,
        "tool": TOOL,
        "source_url": SOURCE_URL,
        "threshold": threshold,
        "pairs": results,
        "summary": {
            "total": len(results),
            "computed": len(results) - errors,
            "below_threshold": below,
            "parse_errors": errors,
        },
        "claim": "Ratio comparisons only. No conformance, validity or human-outcome claim.",
    }


if __name__ == "__main__":  # pragma: no cover - convenience inspection only
    import argparse
    import json
    import os

    parser = argparse.ArgumentParser(prog=TOOL, epilog=STAMP)
    parser.add_argument("--tokens", required=True, help="path to tokens.json")
    parser.add_argument(
        "--threshold", type=float, default=DEFAULT_THRESHOLD, help="design floor"
    )
    opts = parser.parse_args()
    with open(opts.tokens, "r", encoding="utf-8") as handle:
        report = check_pairs(json.load(handle), threshold=opts.threshold)
    print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))
    print(os.path.basename(__file__) + ": " + STAMP)
