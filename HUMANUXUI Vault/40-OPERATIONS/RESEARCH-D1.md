# RESEARCH-D1 — GitHub-native patterns for a generated certification strip

**Packet:** targeted research for Defect D1 (reviewer Wave 1, `REVIEWER-WAVE1.md` §D1, C1).
**Date:** 2026-11-29.
**Method:** live fetch of real repository/README/doc pages; URLs below were opened successfully on this date. No invented repositories. No project code was edited and no git command was run for this research.
**Constraints honoured:** generated files rebuildable byte-identically; no hand-copied numbers; no proprietary SaaS; no new CI file; MkDocs NG 1.11.3 + NG Material 9.8.2; `scripts/` is plain Python stdlib.

**Outcome in one line:** adopt the *REUSE/Scorecard principle* (status is derived from source artefacts, never typed) expressed as a *Material admonition emitted by a stdlib generator* (`!!! warning`), with `evidence/config.json` holding only paths/regexes/labels and the certified audit reports holding the numbers.

---

## 1. Verified repositories and documentation systems

Ten verified sources; each was fetched and read, not recalled.

| # | Verified URL (opened 2026-11-29) | What it actually does | Exact pattern HUMANUXUI takes / rejects |
| ---: | --- | --- | --- |
| 1 | `https://github.com/squidfunk/mkdocs-material/blob/master/src/overrides/hooks/shortcodes.py` (raw master fetched) | A MkDocs `on_page_markdown` hook replaces `<!-- md:... -->` shortcodes with version/feature badges generated in Python. Unknown shortcode raises `RuntimeError` — fail closed. Badge text is computed from project data at build time. | **Take:** fail closed on an unreadable field; render the strip as a Material admonition from data. **Reject adopting the hook itself:** it requires MkDocs at render time and leaves the committed generated pages unchanged (D1 is about the committed files). |
| 2 | `https://squidfunk.github.io/mkdocs-material/reference/admonitions/` (rendered docs fetched) | Documents `!!! <type> "Title"` with 4-space-indented body, supported types including `warning`, and `markdown_extensions: - admonition`. Material 9.8.2 needs no extra plugin for this. | **Adopt verbatim:** `!!! warning "Certification strip — sampled, not a census"` with four `- **Field:** value` bullets. `mkdocs.yml` already enables `admonition` (`markdown_extensions`), so **no config change** is needed. |
| 3 | `https://github.com/fralau/mkdocs-macros-plugin/blob/master/README.md` (raw master fetched) | Jinja variables/macros in Markdown; variables can come from `extra` in `mkdocs.yml`, external YAML, or a Python `main.py`. `on_undefined: strict` makes a missing variable fail the build. | **Take:** a missing score/date/sample field must be a hard error, never an empty string or a guessed value. **Reject** adding the plugin: new dependency, and the build is `NOT PROVEN` (MkDocs not installed). |
| 4 | `https://github.com/oprypin/mkdocs-gen-files/blob/master/README.md` (raw master fetched) | Runs Python scripts at build time and writes pages into a virtual files collection; pages are regenerated every build and are not tracked as hand-maintained source. | **Take the invariant:** a generated page is owned by one generator; humans never patch its numbers. **Reject** the plugin for D1: it creates virtual pages rather than fixing the four committed `docs/generated/*.md` files, and adds a dependency under a pinned, unproven stack. |
| 5 | `https://github.com/mkdocstrings/mkdocstrings/blob/main/docs/recipes.md` (rendered recipes page fetched) | Official recipe: one `scripts/gen_ref_pages.py` walks source files and generates all reference pages plus a literate nav; page structure and nav come from the same generator, never from manually maintained lists. | **Take:** one script owns all four views and a single sorted view map, so no view can silently omit the strip. |
| 6 | `https://github.com/fsfe/reuse-tool/blob/main/README.md` (raw main fetched from the GitHub mirror; canonical development is on Codeberg) | `reuse lint` derives a compliance verdict by reading SPDX headers in the files; `reuse spdx` emits a machine-readable document. The README's REUSE badge is generated from repository state by `api.reuse.software`, not hand-typed. | **Take:** the strip is derived from the audit files; no hand-typed "CERTIFIED". **Reject** embedding the hosted badge: external service, mutable content, network egress. |
| 7 | `https://github.com/ossf/scorecard/blob/main/README.md` (raw main fetched) | Scorecard computes per-check scores 0–10 from repository evidence and publishes a badge whose value auto-updates from published results. Its own README warns an aggregate score says nothing about individual checks and that scores change with heuristics. | **Take:** show the score **with date, sample and caveat**, and keep the failed results visible (71.0% / 93.2%). **Reject** a bare score badge that can outrun the evidence. |
| 8 | `https://github.com/actions/attest-build-provenance/blob/main/README.md` (raw main fetched) | Binds a named subject + digest to a SLSA build-provenance predicate; signature verified with `gh attestation verify`. Now a wrapper over `actions/attest`. | **Take (optional hardening):** bind the strip to a digest of the audit files via the existing `scripts/manifest.py` habit. **Reject** adding a GitHub Actions workflow — "no new CI file" is binding. |
| 9 | `https://github.com/slsa-framework/slsa-verifier/blob/main/README.md` (raw main fetched) | Verifies signature and expected builder/source, and warns about TOCTOU: verify an immutable reference, not a mutable tag. README now says the project is no longer actively maintained and points to `gh attestation verify`. | **Take:** verification and display are separate steps; a strip is printed only from verified, immutable audit files. **Reject** citing this repo as an ongoing dependency. |
| 10 | `https://github.com/useblocks/sphinx-needs` (repository page fetched) | Generates requirements docs from data; the workspace publishes a `needs.json` exchange format, and `ub-test-reports` turns JUnit/ctest reports into `needs.json` without running Sphinx. | **Take:** a machine-readable audit artefact can feed a rendered page deterministically. **Reject** adopting Sphinx: wrong stack (MkDocs NG is pinned). |

**Cross-repo consensus:** every relevant source derives the displayed status from the source artefacts, fails on missing/unknown inputs, and keeps the evidence (checks, samples, verdicts) visible rather than collapsing it into a decorative badge. None of them hand-types a score into a generated page.

---

## 2. Recommended minimal pattern (adopt this)

### 2.1 Shape

1. Add one `audit_strips` object to `evidence/config.json`: the caveat string, a date regex, and a per-view map of **audit file + regexes + join strings**. It contains **no scores**. `config.json` is a ratified configuration/policy file, not a gate result (`"status": "RATIFIED-BY-ADR"`, own note) — numbers stay in the certified reports.
2. Add **one new stdlib script**, `scripts/generate_strips.py`, with `--write` and read-only `--check`. It extracts each field from the named audit file with `re.search`, fails closed if any pattern is absent, and writes a deterministically formatted Material `!!! warning` admonition between explicit markers.
3. The strip is emitted into the **four generated pages only** (`docs/generated/*.md`). The 78 certified corpus files are untouched, so the `scripts/manifest.py` zero-rewrite diff stays empty.
4. Wire `python3 scripts/generate_strips.py --check` into the existing `verify` recipe in `justfile` — **no new CI file, no workflow YAML**. `--check` never rewrites; drift exits non-zero.
5. `mkdocs.yml` needs **no change**: `admonition` is already in `markdown_extensions`, and Material 9.8.2 renders `!!! warning`.

### 2.2 Config addition (paths and regexes only — no numbers)

```json
"audit_strips": {
  "caveat": "Unsampled rows not re-audited.",
  "date": ["\\*\\*Date:\\*\\* (\\d{4}-\\d{2}-\\d{2}|\\d{1,2} \\w+ \\d{4})"],
  "views": {
    "docs/generated/50-path-finder.md": {
      "audit": "research/FINAL-REPORT.md",
      "score": ["Independent re-audit \\(final\\): (\\d+\\.\\d+)%"],
      "score_join": "% relevance accuracy (independent re-audit, 0 FAIL)",
      "sample": ["(\\d+/\\d+ real repos returned HTTP 200; \\d+/\\d+ negative controls returned 404)"],
      "sample_join": "",
      "failed": ["Supervisor audit \\(first\\): (\\d+\\.\\d+)%"]
    },
    "docs/generated/25-domain-finder.md": {
      "audit": "psychology-research/PSYCHOLOGY-FINAL-REPORT.md",
      "score": ["FINAL CERTIFICATION: CERTIFIED, (\\d+/\\d+ \\(100%\\))"],
      "score_join": " re-verified at final certification",
      "sample": ["\\*\\*Sample: (\\d+ findings)\\*\\*", "Independent (\\d+-finding spot-check)"],
      "sample_join": ", plus a ",
      "failed": ["= (\\d+\\.\\d+)%\\."]
    },
    "docs/generated/332-tool-index.md": {
      "audit": "psychology-research/PSYCHOLOGY-FINAL-REPORT.md",
      "score": ["FINAL CERTIFICATION: CERTIFIED, (\\d+/\\d+ \\(100%\\))"],
      "score_join": " re-verified at final certification",
      "sample": ["\\*\\*Sample: (\\d+ findings)\\*\\*", "Independent (\\d+-finding spot-check)"],
      "sample_join": ", plus a ",
      "failed": ["= (\\d+\\.\\d+)%\\."]
    },
    "docs/generated/folklore-register.md": {
      "audit": "psychology-research/PSYCHOLOGY-FINAL-REPORT.md",
      "score": ["FINAL CERTIFICATION: CERTIFIED, (\\d+/\\d+ \\(100%\\))"],
      "score_join": " re-verified at final certification",
      "sample": ["\\*\\*Sample: (\\d+ findings)\\*\\*", "Independent (\\d+-finding spot-check)"],
      "sample_join": ", plus a ",
      "failed": ["= (\\d+\\.\\d+)%\\."]
    }
  }
}
```

Regex capture groups were checked against the actual report text: `research/FINAL-REPORT.md` lines 30–31 and 225; `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` lines 3, 32, 241–242 and 269.

### 2.3 Generator (`scripts/generate_strips.py`)

```python
#!/usr/bin/env python3
"""Emit the HUX certification strip. Stdlib only; no network, no clock, no guessing."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "evidence" / "config.json"
BEGIN = "<!-- HUX:CERT-STRIP:BEGIN -->"
END = "<!-- HUX:CERT-STRIP:END -->"


def field(text: str, patterns: list[str], join: str = "") -> str:
    values = []
    for pattern in patterns:
        match = re.search(pattern, text, re.MULTILINE)
        if match is None:
            raise SystemExit(f"strip: pattern not found (fail closed): {pattern}")
        values.append(" ".join(match.group(1).split()))
    return join.join(values)


def build(spec: dict) -> dict[str, str]:
    strips = {}
    for rel in sorted(spec["views"]):                 # stable order
        view = spec["views"][rel]
        audit = (ROOT / view["audit"]).read_text(encoding="utf-8")
        strips[rel] = "\n".join([
            '!!! warning "Certification strip — sampled, not a census"',
            "    - **Score:** " + field(audit, view["score"], view.get("score_join", "")),
            "    - **Date:** " + field(audit, spec["date"]),
            "    - **Sample behind the score:** " + field(audit, view["sample"], view.get("sample_join", "")),
            "    - **Caveat:** " + spec["caveat"]
            + " Failed audit kept visible: " + field(audit, view["failed"]) + "%.",
            "",
        ])
    return strips


def apply(text: str, strip: str) -> str:
    if BEGIN in text or END in text:
        before, rest = text.split(BEGIN, 1)
        _, after = rest.split(END, 1)
        return before + BEGIN + "\n" + strip + END + after
    lines = text.splitlines(keepends=True)
    i = next(j for j, line in enumerate(lines) if line.startswith("# ")) + 1
    while i < len(lines) and (not lines[i].strip() or lines[i].startswith(">")):
        i += 1
    return "".join(lines[:i]) + BEGIN + "\n" + strip + END + "\n\n" + "".join(lines[i:])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="rewrite generated pages")
    args = parser.parse_args()
    spec = json.loads(CONFIG.read_text(encoding="utf-8"))["audit_strips"]
    drifted = []
    for rel, strip in sorted(build(spec).items()):
        path = ROOT / rel
        current = path.read_text(encoding="utf-8")
        updated = apply(current, strip)
        if current == updated:
            continue
        if args.write:
            with path.open("w", encoding="utf-8", newline="\n") as handle:
                handle.write(updated)
        else:
            drifted.append(rel)
    if drifted:
        raise SystemExit("strip drift (run with --write): " + ", ".join(drifted))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### 2.4 Rendered strip (example from `docs/generated/25-domain-finder.md`)

```markdown
# 25-domain finder

> **GENERATED — do not hand-edit.** … (existing provenance block unchanged)

<!-- HUX:CERT-STRIP:BEGIN -->
!!! warning "Certification strip — sampled, not a census"
    - **Score:** 154/154 (100%) re-verified at final certification
    - **Date:** 2026-11-28
    - **Sample behind the score:** 118 findings, plus a 36-finding spot-check
    - **Caveat:** Unsampled rows not re-audited. Failed audit kept visible: 93.2%.
<!-- HUX:CERT-STRIP:END -->
```

The same four fields appear on all four pages; the research/future-stack views quote their own audit files (`96.4%` research re-audit with `71.0%` failed first audit; `315 HIGH` / `22 conflicts` decision-record score with its own date). The strip never says "full census" and never hides the failed audit.

### 2.5 Byte-identical rebuild proof (run after generation, not before)

```sh
python3 scripts/generate_strips.py --write
sha256sum docs/generated/*.md > /tmp/hux-strips-before.sha256
python3 scripts/generate_strips.py --write
sha256sum -c /tmp/hux-strips-before.sha256          # all four OK = byte-identical
python3 scripts/generate_strips.py --check          # exit 0 = no drift
python3 scripts/manifest.py --out /tmp/hux-docs-check.sha256
diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-docs-check.sha256   # empty = zero rewrite
```

**Validation actually performed for this research:** the generator logic above was executed against **copies** of the four generated pages in `/tmp/opencode` (project files untouched). All four were idempotent on a second `--write` pass, and the rendered strip matched §2.4. `mkdocs build --strict` was **not** run: MkDocs is not installed, so the site build remains `NOT PROVEN` by the project's own rule.

---

## 3. Anti-patterns — must not be done

1. **Hand-typing the strip into the four generated pages** or into `docs/start-here.md`. That is the root cause of D1: `start-here.md:22` claims every evidence page has the strip while the generated pages do not. Fix the generator, then regenerate.
2. **Putting numbers in `config.json` as if they were gate results.** Config is a ratified policy/index; the score, date, sample and failed-audit values must be extracted from the certified audit files by regex, with a hard failure when a pattern is missing.
3. **`date.today()`, `datetime.now()`, "generated at" stamps, random IDs, locale/case-dependent sorting, or unsorted dictionary iteration** in the generator. Any of these makes a rebuild differ byte-for-byte. Date comes from the audit file (research report writes `28 November 2026`; psychology report writes `2026-11-28` — quote verbatim, do not "normalise" by hand).
4. **Adding a MkDocs plugin or hook (`mkdocs-gen-files`, `mkdocs-macros-plugin`, a custom `hooks/`) to solve D1.** Valid upstream patterns, but they require new dependencies and render-time injection, leaving the committed generated pages still missing the strip while the site build is unproven.
5. **Embedding a hosted badge URL** (scorecard.dev, api.reuse.software, CI status image, any external PNG/SVG endpoint). Proprietary/external service, network dependency, mutable content, and the badge can outrun the evidence — all banned by the programme boundaries.
6. **A bare `!!! success "CERTIFIED"` with no score/date/sample/caveat**, or only a percentage. Board W1-A08 requires four fields; the failed audits must stay visible.
7. **Erasing or softening 71.0% / 93.2%** because a later re-audit passed. Both results are part of the shape; removing them is a new defect, not a fix.
8. **"HTTP 200 means true"** for any badge/audit fetch. `evidence/config.json` explicitly sets `http_200_is_not_truth: true`; no skip-verify or fail-open path exists.
9. **Adding `.github/workflows/*.yml` or any new CI file** to regenerate strips. Use the existing `justfile` `verify` recipe with `--check`.
10. **Changing any of the 78 certified corpus files** to make the strip consistent. Only `evidence/config.json` (policy) and `docs/generated/*.md` (generated output) change; the manifest diff must stay empty.
11. **Running the generator during verification in write mode.** Verification is read-only (`--check`); a gate that silently rewrites its own evidence is a liar.
12. **Calling the strip "proof" without running `--check`, the sha256 replay and the manifest diff.** Evidence over assertion; re-open the regenerated files.
13. **Claiming MkDocs rendered the strip correctly** without pasting `mkdocs build --strict` output. It has not been run here; report `NOT PROVEN`, never `PASS`.

---

## 4. Scope of this research note

Verified: the ten URLs above, the regex captures against the three audit reports, idempotence of the generator logic on temporary copies, and the existing `admonition` extension in `mkdocs.yml`.
Not verified: a real MkDocs build, any deployment, and human certification. This note is research only — no project code, corpus file, config or CI file was edited by this agent.
