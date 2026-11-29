#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""validate_tokens.py — token gatekeeper (stdlib only, advisory).

A design token with no source, or no reduced-motion rest state, is a
decoration rather than a human-first decision. This tool checks seven advisory
properties of the token layer:

  C1  every token carries a non-empty ``source`` citing a finding ID
      (``Pnn-Fnn``) or a primitive (``primitive:<name>``);
  C2  semantic colour roles exist with a declared light ground and distinct
      high-contrast marks, and raw hex is confined to colour-declared tokens;
  C3  a ``motion.reduced`` rest-state token and an
      ``@media (prefers-reduced-motion: reduce)`` block are present in the CSS;
  C4  ``sound-budget`` declares max-concurrent, events-per-window, default
      silent, mute-control and quiet-everything;
  C5  ``density`` and ``status.calm`` / ``status.attention`` groups exist;
  C6  the CSS on disk is byte-identical to a fresh render of the JSON;
  C7  declared semantic colour pairs have a real WCAG ratio at or above the
      configurable design floor (``contrast.py``, stdlib math only).

C7 prints numbers only: a ratio compared with a caller-supplied threshold is
not an accessibility, conformance, validity, measurement or human-outcome
claim. Contrast arithmetic source: https://github.com/icjia/contrastcap-mcp
(the "resolve ambiguity with actual math" mechanism; pixel sampling and hex
fix suggestions are deliberately out of scope). Every output line carries the
fixed stamp; ``--json`` writes the same checks in machine-readable form.

Exit codes: 0 all seven advisory checks satisfied; 1 one or more failed;
2 input error (missing/unreadable file, invalid JSON, invalid --json target,
invalid --contrast-threshold).
"""

import argparse
import copy
import hashlib
import json
import os
import re
import sys

# contrast.py sits beside this script; make it importable both when this file is
# run directly (script dir already on sys.path) and when it is imported.
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
import contrast  # noqa: E402  (stdlib-only sibling module)

STAMP = "NOT PROVEN — advisory, not a conformance claim"
TOOL = "validate_tokens.py"

# Projection header — kept byte-for-byte in step with render_tokens.py:HEADER.
HEADER = [
    "/* SPDX-License-Identifier: Apache-2.0 OR MIT */",
    "/* SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors */",
    "/* generated — do not hand-edit — regenerate with: python3 render_tokens.py --tokens tokens.json --out tokens.css */",
    "/* NOT PROVEN — advisory evidence, not a gate */",
]

FINDING_RE = re.compile(r"\bP\d+-F\d+\b")
PRIMITIVE_RE = re.compile(r"\bprimitive:\s*[A-Za-z][A-Za-z0-9_-]*")
HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")
CSS_COLOUR_PROP_RE = re.compile(r"^--(?:color-[\w-]+|status-[\w-]+-(?:fg|bg|border))$")
REST_DECL_RE = re.compile(r"--[\w-]+\s*:\s*(?:none|0ms)\s*;")

COLOUR_ROLES = ("bg", "surface", "fg", "fg-muted", "border", "accent", "focus")
GROUND_ROLES = ("bg", "surface")
MARK_ROLES = ("fg", "fg-muted", "focus")
SOUND_KEYS = (
    "max-concurrent",
    "events-per-window",
    "default",
    "mute-control",
    "quiet-everything",
)
MEDIA_QUERY = "@media (prefers-reduced-motion: reduce)"

CHECKS = (
    ("C1", "token provenance: every source cites a finding ID or primitive"),
    ("C2", "semantic colour roles, declared light/contrast marks, hex confined"),
    ("C3", "reduced-motion rest token and media block present in CSS"),
    ("C4", "sound-budget keys and default silent present"),
    ("C5", "density and status.calm/attention groups present"),
    ("C6", "CSS byte-identical to a fresh render of tokens.json"),
    (
        "C7",
        "declared semantic colour pairs have a computed ratio at/above the design floor",
    ),
)


class InputError(Exception):
    """Unreadable or malformed input — exit 2, never a validation failure."""


class StampParser(argparse.ArgumentParser):
    """argparse exits 2 on bad CLI use; ensure the stamp is on that path too."""

    def error(self, message):
        sys.stderr.write(STAMP + "\n")
        super().error(message)


# --- projection (same algorithm as render_tokens.py; no validate() call) ----


def css_name(parts):
    return "--" + "-".join(str(p) for p in parts)


def walk(node, prefix, skip=()):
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


def render(doc):
    """Render CSS from a parsed token dict; source defects do not block compare."""
    motion = doc.get("motion", {})
    reduced = motion.pop("reduced", {}) if isinstance(motion, dict) else {}
    main = walk(doc, [])
    rest = walk({"motion": reduced}, []) if reduced else []
    lines = list(HEADER)
    lines.append("")
    lines.append(":root {")
    for name, token in main:
        lines.append("  %s: %s;" % (name, token.get("$value", "")))
    lines.append("}")
    if rest:
        lines.append("")
        lines.append("@media (prefers-reduced-motion: reduce) {")
        lines.append("  :root {")
        for name, token in rest:
            lines.append("    %s: %s;" % (name, token.get("$value", "")))
        lines.append("  }")
        lines.append("}")
    return "\n".join(lines) + "\n"


# --- helpers ----------------------------------------------------------------


def iter_tokens(node, prefix=()):
    """Yield (path_tuple, token_dict) for every token in a JSON object."""
    out = []
    if not isinstance(node, dict):
        return out
    for key, value in node.items():
        if str(key).startswith("$"):
            continue
        path = prefix + (str(key),)
        if isinstance(value, dict) and "$value" in value:
            out.append((path, value))
        elif isinstance(value, dict):
            out.extend(iter_tokens(value, path))
    return out


def is_token(value):
    return isinstance(value, dict) and "$value" in value


def is_colour_token(value):
    return is_token(value) and value.get("$type") == "color"


def as_path(path):
    return ".".join(path)


def read_inputs(tokens_path, css_path):
    try:
        with open(tokens_path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise InputError("cannot read tokens file %r: %s" % (tokens_path, exc))
    try:
        doc = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise InputError(
            "tokens file %r is not valid UTF-8 JSON: %s" % (tokens_path, exc)
        )
    if not isinstance(doc, dict):
        raise InputError("tokens file %r must hold a JSON object" % (tokens_path,))
    try:
        with open(css_path, "rb") as handle:
            css_bytes = handle.read()
    except OSError as exc:
        raise InputError("cannot read CSS file %r: %s" % (css_path, exc))
    try:
        css_text = css_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise InputError("CSS file %r is not valid UTF-8: %s" % (css_path, exc))
    return doc, css_bytes, css_text


# --- checks -----------------------------------------------------------------


def check_sources(tokens):
    bad = []
    for path, token in tokens:
        src = token.get("source")
        if not isinstance(src, str) or not src.strip():
            bad.append("%s: missing/empty source" % as_path(path))
        elif not (FINDING_RE.search(src) or PRIMITIVE_RE.search(src)):
            bad.append(
                "%s: source %r cites no finding ID or primitive" % (as_path(path), src)
            )
    detail = "checked=%d tokens; source-defects=%d" % (len(tokens), len(bad))
    if bad:
        detail += " — " + "; ".join(bad[:8]) + (" …" if len(bad) > 8 else "")
    return not bad, detail


def check_colour(doc, tokens, css_text):
    problems = []
    color = doc.get("color")
    if not isinstance(color, dict):
        problems.append("color group missing")
        color = {}
    missing = [r for r in COLOUR_ROLES if not is_token(color.get(r))]
    if missing:
        problems.append("missing semantic roles: " + ",".join(missing))
    ground = [r for r in GROUND_ROLES if is_colour_token(color.get(r))]
    marks = [r for r in MARK_ROLES if is_colour_token(color.get(r))]
    if len(ground) != len(GROUND_ROLES):
        problems.append(
            "light-ground roles bg/surface not both declared as colour tokens"
        )
    if len(marks) != len(MARK_ROLES):
        problems.append(
            "contrast-mark roles fg/fg-muted/focus not all declared as colour tokens"
        )
    distinct = any(
        str(color[a].get("$value", "")).lower()
        != str(color[b].get("$value", "")).lower()
        for a in ground
        for b in marks
    )
    if not distinct:
        problems.append("no declared value difference between ground and mark roles")

    hex_out = [
        as_path(p)
        for p, t in tokens
        if str(t.get("$type", "")) != "color"
        and HEX_RE.search(str(t.get("$value", "")))
    ]
    if hex_out:
        problems.append("raw hex outside colour-declared tokens: " + ",".join(hex_out))
    css_hex_out = []
    for line in css_text.splitlines():
        stripped = line.strip()
        if HEX_RE.search(stripped):
            prop = stripped.split(":", 1)[0].strip()
            if not CSS_COLOUR_PROP_RE.match(prop):
                css_hex_out.append(prop)
    if css_hex_out:
        problems.append(
            "raw hex outside CSS colour declarations: " + ",".join(css_hex_out)
        )

    detail = (
        "semantic-roles=%d/%d; light-ground=%s; contrast-marks=%s; "
        "declared-distinct=%s; json-hex-outside-colour=%d; css-hex-outside-colour=%d; "
        "no ratio computed"
        % (
            len(COLOUR_ROLES) - len(missing),
            len(COLOUR_ROLES),
            ",".join(ground) or "none",
            ",".join(marks) or "none",
            "yes" if distinct else "no",
            len(hex_out),
            len(css_hex_out),
        )
    )
    if problems:
        detail += " — " + "; ".join(problems)
    return not problems, detail


def check_reduced_motion(doc, css_text):
    motion = doc.get("motion", {})
    reduced = motion.get("reduced") if isinstance(motion, dict) else None
    rtokens = iter_tokens({"reduced": reduced}) if isinstance(reduced, dict) else []
    none_rest = [
        as_path(p)
        for p, t in rtokens
        if str(t.get("$value", "")).strip().lower() == "none"
    ]
    zero_rest = [
        as_path(p)
        for p, t in rtokens
        if str(t.get("$value", "")).strip().lower() == "0ms"
    ]
    css_media = MEDIA_QUERY in css_text
    block = css_text.split(MEDIA_QUERY, 1)[1] if css_media else ""
    css_rest = REST_DECL_RE.findall(block)

    problems = []
    if not rtokens:
        problems.append("motion.reduced has no tokens")
    if not none_rest:
        problems.append("no reduced rest token with value 'none'")
    if not zero_rest:
        problems.append("no reduced duration token with value '0ms'")
    if not css_media:
        problems.append("CSS lacks " + MEDIA_QUERY)
    if not css_rest:
        problems.append("CSS reduced-motion block lacks a 'none'/'0ms' declaration")
    detail = (
        "reduced-tokens=%d; none-rest=%s; zero-duration=%s; css-media=%s; "
        "css-rest-declarations=%d"
        % (
            len(rtokens),
            ",".join(none_rest) or "none",
            ",".join(zero_rest) or "none",
            "yes" if css_media else "no",
            len(css_rest),
        )
    )
    if problems:
        detail += " — " + "; ".join(problems)
    return not problems, detail


def check_sound_budget(doc):
    sb = doc.get("sound-budget", {})
    if not isinstance(sb, dict):
        sb = {}
    missing = [k for k in SOUND_KEYS if not is_token(sb.get(k))]
    default = sb.get("default", {}) if isinstance(sb, dict) else {}
    default_ok = (
        is_token(default) and str(default.get("$value", "")).strip().lower() == "silent"
    )
    empty_values = [
        k for k in SOUND_KEYS if is_token(sb.get(k)) and sb[k].get("$value") is None
    ]
    problems = []
    if missing:
        problems.append("missing sound-budget keys: " + ",".join(missing))
    if not default_ok:
        problems.append("sound-budget.default is not 'silent'")
    if empty_values:
        problems.append("empty $value for: " + ",".join(empty_values))
    detail = "keys=%d/%d; default=%s; empty-values=%d" % (
        len(SOUND_KEYS) - len(missing),
        len(SOUND_KEYS),
        str(default.get("$value", "n/a")) if is_token(default) else "n/a",
        len(empty_values),
    )
    if problems:
        detail += " — " + "; ".join(problems)
    return not problems, detail


def check_groups(doc):
    status = doc.get("status", {})
    if not isinstance(status, dict):
        status = {}
    groups = {
        "density": doc.get("density"),
        "status.calm": status.get("calm"),
        "status.attention": status.get("attention"),
    }
    present = [
        name
        for name, group in groups.items()
        if isinstance(group, dict) and len(iter_tokens(group)) > 0
    ]
    missing = [name for name in groups if name not in present]
    detail = "groups-present=%s%s" % (
        ",".join(present) or "none",
        "; missing=" + ",".join(missing) if missing else "",
    )
    return not missing, detail


def check_css_identity(doc, css_bytes):
    try:
        fresh = render(copy.deepcopy(doc)).encode("utf-8")
    except (ValueError, KeyError, TypeError) as exc:
        return False, "fresh render failed: %s" % exc
    fresh_sha = hashlib.sha256(fresh).hexdigest()
    css_sha = hashlib.sha256(css_bytes).hexdigest()
    if fresh == css_bytes:
        return True, "bytes=%d; sha256=%s; byte-identical=yes" % (len(fresh), fresh_sha)
    limit = min(len(fresh), len(css_bytes))
    offset = next((i for i in range(limit) if fresh[i] != css_bytes[i]), limit)
    return False, (
        "byte-identical=no; first-diff-byte=%d; fresh-bytes=%d; css-bytes=%d; "
        "fresh-sha256=%s; css-sha256=%s"
        % (offset, len(fresh), len(css_bytes), fresh_sha, css_sha)
    )


def check_contrast(doc, threshold=contrast.DEFAULT_THRESHOLD):
    """C7 — advisory WCAG math over declared pairs; never a conformance claim."""
    report = contrast.check_pairs(doc, threshold=threshold)
    fragments = []
    for pair in report["pairs"]:
        ratio = pair["ratio"]
        shown = "%.4f" % ratio if isinstance(ratio, float) else "n/a"
        fragment = "%s ratio=%s threshold=%s verdict=%s" % (
            pair["pair"],
            shown,
            pair["threshold"],
            pair["verdict"],
        )
        if pair.get("error"):
            fragment += " error=%r" % pair["error"]
        fragments.append(fragment)
    summary = report["summary"]
    detail = "computed=%d/%d; below-floor=%d; parse-errors=%d; %s — %s" % (
        summary["computed"],
        summary["total"],
        summary["below_threshold"],
        summary["parse_errors"],
        STAMP,
        "; ".join(fragments) if fragments else "no declared pairs",
    )
    ok = (
        summary["total"] > 0
        and not summary["below_threshold"]
        and not summary["parse_errors"]
    )
    return ok, detail, report


# --- report -----------------------------------------------------------------


def build_report(doc, css_bytes, css_text, args):
    tokens = iter_tokens(doc)
    results = [
        check_sources(tokens),
        check_colour(doc, tokens, css_text),
        check_reduced_motion(doc, css_text),
        check_sound_budget(doc),
        check_groups(doc),
        check_css_identity(doc, css_bytes),
    ]
    contrast_ok, contrast_detail, contrast_report = check_contrast(
        doc, args.contrast_threshold
    )
    results.append((contrast_ok, contrast_detail))
    checks = []
    for (cid, title), (ok, detail) in zip(CHECKS, results):
        checks.append(
            {
                "id": cid,
                "title": title,
                "status": "PASS" if ok else "FAIL",
                "detail": detail,
            }
        )
    passed = sum(1 for c in checks if c["status"] == "PASS")
    failed = len(checks) - passed
    verdict = "advisory checks %s (%d/%d) — %s" % (
        "satisfied" if not failed else "failed",
        passed,
        len(checks),
        STAMP,
    )
    return {
        "stamp": STAMP,
        "tool": TOOL,
        "tokens": args.tokens,
        "css": args.css,
        "contrast_threshold": args.contrast_threshold,
        "contrast": contrast_report,
        "checks": checks,
        "summary": {
            "total": len(checks),
            "passed": passed,
            "failed": failed,
            "exit": 1 if failed else 0,
        },
        "verdict": verdict,
        "claim": "No conformance, validity, measurement or human-outcome claim.",
    }


def format_text(report):
    lines = [
        STAMP,
        "%s — token gatekeeper; structural advisory checks only" % TOOL,
        "tokens: %s" % report["tokens"],
        "css:    %s" % report["css"],
        "",
    ]
    for check in report["checks"]:
        lines.append("[%s] %s %s" % (check["status"], check["id"], check["title"]))
        lines.append("       %s" % check["detail"])
    lines.append("")
    lines.append(
        "checks: %d/%d satisfied; %d failed"
        % (
            report["summary"]["passed"],
            report["summary"]["total"],
            report["summary"]["failed"],
        )
    )
    lines.append("verdict: %s" % report["verdict"])
    lines.append("exit: %d" % report["summary"]["exit"])
    return "\n".join(lines) + "\n"


def write_json(path, report):
    parent = os.path.dirname(os.path.abspath(path))
    try:
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(report, handle, indent=2, sort_keys=True, ensure_ascii=False)
            handle.write("\n")
    except OSError as exc:
        raise InputError("cannot write --json report %r: %s" % (path, exc))


def main(argv=None):
    parser = StampParser(
        prog=TOOL,
        description="Advisory structural checks for HUMANUXUI design tokens (stdlib only).",
        epilog=STAMP,
    )
    parser.add_argument(
        "--tokens", required=True, help="path to tokens.json (source of truth)"
    )
    parser.add_argument("--css", required=True, help="path to generated tokens.css")
    parser.add_argument(
        "--contrast-threshold",
        type=float,
        default=contrast.DEFAULT_THRESHOLD,
        metavar="N",
        help="C7 design floor for declared colour pairs (default: %(default)s)",
    )
    parser.add_argument(
        "--json",
        dest="json_out",
        metavar="OUT",
        help="also write the check report as JSON to OUT",
    )
    args = parser.parse_args(argv)
    if (
        not contrast._MIN_THRESHOLD
        <= args.contrast_threshold
        <= contrast._MAX_THRESHOLD
    ):
        parser.error(
            "--contrast-threshold must be between %s and %s"
            % (contrast._MIN_THRESHOLD, contrast._MAX_THRESHOLD)
        )

    try:
        doc, css_bytes, css_text = read_inputs(args.tokens, args.css)
        report = build_report(doc, css_bytes, css_text, args)
        if args.json_out:
            write_json(args.json_out, report)
    except InputError as exc:
        sys.stderr.write("%s: INPUT ERROR: %s\n%s\n" % (TOOL, exc, STAMP))
        return 2

    sys.stdout.write(format_text(report))
    return report["summary"]["exit"]


if __name__ == "__main__":
    sys.exit(main())
