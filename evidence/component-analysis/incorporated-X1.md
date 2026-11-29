<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record X1 — honest-contrast engineer

Result: **NOT PROVEN — advisory, not a conformance claim**. Numbers below are
computed WCAG ratios compared with a caller-supplied design floor. They are not
an accessibility finding, a conformance verdict, a measurement of a rendered
page, or a human-outcome claim. No gate was advanced.

Date: 2026-11-29

## Source component

- Source URL: https://github.com/icjia/contrastcap-mcp
- Named in task: superior mechanism = "resolves ambiguous contrast cases with
  actual math". Recorded in component analysis `evidence/component-analysis/slice-1.md`
  §4 (contrastcap, confidence HIGH: README fetched, algorithm and limits recorded).

## Mechanism incorporated

contrastcap's decisive move is to refuse to leave an ambiguous case as
`incomplete`: it hides the text, samples rendered pixels on a 5x3 grid (worst
case for high variance), computes the WCAG relative-luminance ratio, and can
binary-search a hex value that would clear the threshold.

What was incorporated here is **the arithmetic and the structured, stamped
result**: parse declared colour values (hex/rgb), compute relative luminance
with the standard sRGB linearisation constants (0.04045 / 12.92 / 2.4 and
0.2126 / 0.7152 / 0.0722), form `(L_lighter + 0.05) / (L_darker + 0.05)`, and
compare it with a configurable threshold, returning `ratio`, `threshold`,
`verdict` and the literal stamp on **every** result, including malformed input.

Explicitly **not** incorporated (out of scope, no network or file writes): pixel
sampling, the MCP/CLI server, screenshot capture, selector/SSRF handling and hex
fix suggestions. No package was installed; both new Python files use the
standard library only. No git operation, no credential, no corpus file and no
other agent's file was touched.

## Exact code change

| File | Change |
| --- | --- |
| `engine/tokens/contrast.py` | **New.** Source URL in file header and docstring. `STAMP`, `DEFAULT_THRESHOLD = 4.5`, `SEMANTIC_PAIRS` (`bg/fg`, `surface/fg-muted`, `bg/focus`), `ColourError`, `parse_colour` (`#rgb`/`#rgba`/`#rrggbb`/`#rrggbbaa`/`rgb()`/`rgba()`; alpha must be opaque), `relative_luminance`, `contrast_ratio`, `compare`, `get_token_value`, `check_pairs`. Stdlib only (`re`; `argparse`/`json`/`os` in the convenience `__main__`). |
| `engine/tokens/validate_tokens.py` | **Edited.** Added C7 to `CHECKS` and the docstring; imports sibling `contrast`; `check_contrast(doc, threshold)` aggregates each pair's ratio/threshold/verdict with the stamp; `build_report` appends the C7 result and exposes `contrast_threshold` and `contrast` in the report/JSON; new `--contrast-threshold N` option (default 4.5, valid range 1.0–21.0). C1–C6 bodies, their detail strings and exit codes 0/1/2 are unchanged. |
| `engine/tests/python/test_contrast.py` | **New.** `unittest`: literal stamp; hex/rgb equivalence; known ratios (21.0, 16.225517, 7.503855, 6.381324, 1.0); failing pair and threshold flip; malformed colour raises `ColourError` and yields a stamped `PARSE_ERROR` result; the three real-token pairs; a raised floor flipping all verdicts; a malformed declared token reported without crashing. |
| `evidence/component-analysis/incorporated-X1.md` | This record (+ `.license` sidecar). |

Declared-pair choice: `focus` is checked against `color.bg`, the page ground on
which a focus indicator must be perceivable. `surface/focus` is computable via
`compare()` on demand but is not one of the three declared pairs. Alpha is
rejected rather than composited, so a partially transparent token cannot yield a
misleading number. Neither choice is a conformance judgement.

## Acceptance output (raw, unedited)

Command 1 — `python3 -m unittest engine.tests.python.test_contrast -v` (cwd
`/home/nedaktov/Desktop/HUMANUXUI`):

```text
test_higher_floor_flips_verdict_without_claiming_conformance (engine.tests.python.test_contrast.DeclaredPairsTest.test_higher_floor_flips_verdict_without_claiming_conformance) ... ok
test_malformed_declared_token_is_reported_not_crashed (engine.tests.python.test_contrast.DeclaredPairsTest.test_malformed_declared_token_is_reported_not_crashed) ... ok
test_real_tokens_three_declared_pairs (engine.tests.python.test_contrast.DeclaredPairsTest.test_real_tokens_three_declared_pairs) ... ok
test_hex_and_rgb_forms_resolve_to_same_channels (engine.tests.python.test_contrast.ParsingTest.test_hex_and_rgb_forms_resolve_to_same_channels) ... ok
test_malformed_colour_yields_structured_parse_error (engine.tests.python.test_contrast.ParsingTest.test_malformed_colour_yields_structured_parse_error) ... ok
test_malformed_colours_raise_colour_error (engine.tests.python.test_contrast.ParsingTest.test_malformed_colours_raise_colour_error) ... ok
test_failing_pair_and_configurable_threshold (engine.tests.python.test_contrast.RatioTest.test_failing_pair_and_configurable_threshold) ... ok
test_known_pairs_with_expected_ratios (engine.tests.python.test_contrast.RatioTest.test_known_pairs_with_expected_ratios) ... ok
test_every_compare_result_carries_the_stamp (engine.tests.python.test_contrast.StampTest.test_every_compare_result_carries_the_stamp) ... ok
test_stamp_is_the_literal_string (engine.tests.python.test_contrast.StampTest.test_stamp_is_the_literal_string) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
EXIT_CODE=0
```

Command 2 — `python3 engine/tokens/validate_tokens.py --tokens engine/tokens/tokens.json --css engine/tokens/tokens.css`:

```text
NOT PROVEN — advisory, not a conformance claim
validate_tokens.py — token gatekeeper; structural advisory checks only
tokens: engine/tokens/tokens.json
css:    engine/tokens/tokens.css

[PASS] C1 token provenance: every source cites a finding ID or primitive
       checked=53 tokens; source-defects=0
[PASS] C2 semantic colour roles, declared light/contrast marks, hex confined
       semantic-roles=7/7; light-ground=bg,surface; contrast-marks=fg,fg-muted,focus; declared-distinct=yes; json-hex-outside-colour=0; css-hex-outside-colour=0; no ratio computed
[PASS] C3 reduced-motion rest token and media block present in CSS
       reduced-tokens=5; none-rest=reduced.transition,reduced.animation; zero-duration=reduced.duration-fast,reduced.duration-base; css-media=yes; css-rest-declarations=4
[PASS] C4 sound-budget keys and default silent present
       keys=5/5; default=silent; empty-values=0
[PASS] C5 density and status.calm/attention groups present
       groups-present=density,status.calm,status.attention
[PASS] C6 CSS byte-identical to a fresh render of tokens.json
       bytes=2064; sha256=cb50f8e38f5cb9216bcc5c138afd24f162bb0e96bfadac1dd6d3dd50f97cae5d; byte-identical=yes
[PASS] C7 declared semantic colour pairs have a computed ratio at/above the design floor
       computed=3/3; below-floor=0; parse-errors=0; NOT PROVEN — advisory, not a conformance claim — bg/fg ratio=16.2255 threshold=4.5 verdict=AT_OR_ABOVE_THRESHOLD; surface/fg-muted ratio=7.5039 threshold=4.5 verdict=AT_OR_ABOVE_THRESHOLD; bg/focus ratio=6.3813 threshold=4.5 verdict=AT_OR_ABOVE_THRESHOLD

checks: 7/7 satisfied; 0 failed
verdict: advisory checks satisfied (7/7) — NOT PROVEN — advisory, not a conformance claim
exit: 0
EXIT_CODE=0
```

Command 3 — exit-code preservation (same cwd):

```text
### EXIT-1 PROOF (threshold raised to 20.0)
[FAIL] C7 declared semantic colour pairs have a computed ratio at/above the design floor
       computed=3/3; below-floor=3; parse-errors=0; NOT PROVEN — advisory, not a conformance claim — bg/fg ratio=16.2255 threshold=20.0 verdict=BELOW_THRESHOLD; surface/fg-muted ratio=7.5039 threshold=20.0 verdict=BELOW_THRESHOLD; bg/focus ratio=6.3813 threshold=20.0 verdict=BELOW_THRESHOLD

checks: 6/7 satisfied; 1 failed
verdict: advisory checks failed (6/7) — NOT PROVEN — advisory, not a conformance claim
exit: 1
EXIT_CODE=1
### EXIT-2 PROOF (missing tokens file)
validate_tokens.py: INPUT ERROR: cannot read tokens file 'engine/tokens/no-such.json': [Errno 2] No such file or directory: 'engine/tokens/no-such.json'
NOT PROVEN — advisory, not a conformance claim
EXIT_CODE=2
```

Command 4 — regression check, `python3 -m pytest -q engine/tests/python` (tail):

```text
................................................. [ 68%]
.....................                                   [100%]
66 passed, 1 warning, 44 subtests passed in 9.71s
```

## Limits / not checked

- Ratios are computed from declared token strings only; no rendered page, font,
  anti-aliasing, gradient or image was sampled. The source component's pixel
  path was not incorporated, so `incomplete` cases are still unresolved here.
- No WCAG criterion pass/fail is asserted. `AT_OR_ABOVE_THRESHOLD` means only
  `ratio >= threshold` for that pair at that floor.
- `focus` is measured against `bg` only, as declared above.
- Alpha is rejected, not composited; any future translucent token is a
  `PARSE_ERROR`, not a computed number.
- No git, credentials, corpus edit, other agent's file, network call or package
  install was involved. No gate was advanced by this record.
