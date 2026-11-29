<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Reverse engineering — slice 5 (design-system decision mechanisms)

**Date:** 2026-11-29. **Agent:** RE-5 (design-system reverse engineer).
**Source:** `evidence/research-slice-5.json` (119 repos). **Status:** `NOT PROVEN — advisory evidence, not a gate, not a conformance or outcome claim. Cost: 0.`

## Method and scope

I fetched **22 real repos** with `webfetch` (minimum required: 14). All quotes
below are verbatim fragments of the fetched pages; nothing is invented, no
paid/proprietary tool is used, and every cited project is open source on its
fetched page (MIT, Apache-2.0, BSD-3-clause/AFL-3.0). Every "gap" was checked by
reading `engine/tokens/tokens.json`, `engine/tokens/tokens.css`,
`engine/tokens/render_tokens.py`, `engine/tokens/validate_tokens.py`,
`engine/tokens/contrast.py`, `engine/tokens/README.md`,
`engine/js/adapters/dom.js`, `engine/js/index.js`, `engine/js/README.md`, and
`engine/tests/js/dom-adapters.test.mjs` in this project.

Fetched URLs, in order:
`https://github.com/rogueoak/canopy`,
`https://github.com/chakra-ui/ark`,
`https://github.com/stylelint/stylelint`,
`https://github.com/tamagui/tamagui`,
`https://github.com/mgifford/ACCESSIBILITY.md`,
`https://github.com/downshift-js/downshift`,
`https://github.com/html-validate/html-validate`,
`https://github.com/jsx-eslint/eslint-plugin-jsx-a11y`,
`https://github.com/Design-Lint-Plugin/Design-Lint-Figma-Plugin`,
`https://github.com/storybookjs/test-runner`,
`https://github.com/projectfluent/fluent`,
`https://github.com/json-schema-org/json-schema-spec`,
`https://github.com/portabletext/portabletext`,
`https://github.com/kubernetes/community`,
`https://github.com/GoogleChrome/web-vitals`,
`https://github.com/fonttools/fonttools`,
`https://github.com/retextjs/retext-equality`,
`https://github.com/awslabs/git-secrets`,
`https://github.com/testing-library/user-event`,
`https://github.com/fontsource/fontsource`,
`https://github.com/primer/react`,
`https://github.com/floating-ui/floating-ui`.

Each "code shape" is a **sketch of a proposed integration**, not code that was
written. No engine file was edited, no git operation was performed, no
credential was read or written, and no gate was advanced or claimed green by
this document. All 18 innovations are *mechanisms that make a good decision
enforceable and reusable*, not visual taste.

---

## 1. DTCG token source compiled to several deterministic targets

- **repo URL:** https://github.com/rogueoak/canopy
- **URL fetched:** https://github.com/rogueoak/canopy (format `markdown`)
- **specific mechanism:** Tokens authored once as DTCG JSON are compiled by Style Dictionary into CSS custom properties, a typed TypeScript export and a Tailwind `@theme` preset, so every consumer reads the same decision and the build, not the author, owns the projection.
- **short evidence quote:** "Tokens are authored once as DTCG JSON and compiled - via Style Dictionary - into the outputs each consumer needs"
- **gap in engine:** `engine/tokens/tokens.json` is DTCG-shaped (`$value`/`$type`/`source`) but `engine/tokens/render_tokens.py:walk()` projects to exactly one target, `engine/tokens/tokens.css`; a `$ref`-only node would be walked as a group and its `$ref` key silently skipped by the `str(key).startswith("$")` guard. There is no typed export and no second platform target.
- **concrete integration task:** In `engine/tokens/render_tokens.py` (existing), add `resolve_ref(value, doc)` before `css_name(prefix + [key])` and a `render(doc, targets=('css', 'dts'))` shape that emits `tokens.css` byte-identically (preserving `HEADER` and the `motion.reduced` block) plus a new generated `engine/tokens/tokens.d.ts` (new path). Code shape: `resolve_ref(token, doc) -> value`, fail closed with `ValueError` on an unresolved ref; keep `main()`'s `--tokens/--out` contract unchanged and add `--dts` as optional. Mirror the byte-identity check in `engine/tokens/validate_tokens.py:check_css_identity()`.
- **vision clause:** "bring the newest technologies and open source tools to their projects" while keeping "one system" — the machine, not taste, decides the output.
- **confidence:** High — mechanism verbatim from fetched page; single-target projection and `$ref` skip verified in source.

## 2. Two-tier tokens with a build-time AA guard across themes

- **repo URL:** https://github.com/rogueoak/canopy
- **URL fetched:** https://github.com/rogueoak/canopy (format `markdown`)
- **specific mechanism:** Primitive ramps are never consumed directly; components read only semantic roles, and a build-time test computes real contrast ratios for light **and** dark and fails the build on any regression. Theming is a remap of one layer.
- **short evidence quote:** "a build-time test computes the real contrast ratios for light and dark and fails the build on any regression."
- **gap in engine:** `engine/tokens/tokens.json` has one flat `color` group with literal hex and no `dark` theme. `engine/tokens/contrast.py` checks only `SEMANTIC_PAIRS` (`bg/fg`, `surface/fg-muted`, `bg/focus`) at one caller-supplied threshold; C7 prints numbers and explicitly states no conformance claim. There is no primitive→semantic `$ref` layer and no second theme to regress against.
- **concrete integration task:** In `engine/tokens/tokens.json` (existing), add a `primitive` group of ramps and convert `color.*` values to refs; add a `theme.dark` override map. In `engine/tokens/contrast.py` (existing), extend to `compare_pairs(pairs, themes=('light','dark'))` and add a `dark` variant of `SEMANTIC_PAIRS`; in `engine/tokens/validate_tokens.py` (existing) add advisory check **C8** "every semantic role resolves and clears the floor in both themes", reusing `check_contrast()`'s structured report and fixed `STAMP`. Do not upgrade the verdict wording.
- **vision clause:** "design for humans first, with modern open-source technology serving that goal — never the reverse": accessibility is a build constraint, not a note.
- **confidence:** High — quote and both engine files inspected directly.

## 3. Compiler flattens styled components into plain elements plus atomic CSS

- **repo URL:** https://github.com/tamagui/tamagui
- **URL fetched:** https://github.com/tamagui/tamagui (format `markdown`)
- **specific mechanism:** An optimizing compiler turns styled components into a plain `div` with atomic CSS (or a hoisted `View` on native), measurable as a Lighthouse gain; the optimization is a build step, not a developer instruction.
- **short evidence quote:** "it turns styled components, even with complex logic or cross-module imports, into a simple `div` alongside atomic CSS on the web, or a View with its style objects hoisted on native."
- **gap in engine:** `engine/js/adapters/dom.js:make()` emits fixed `class: 'hux ...'` strings with no token resolution, and `motionFor()` writes a literal `node.style.transition = 'opacity 200ms ease'` instead of reading `--motion-duration-base`/`--motion-easing` from `tokens.css`. There is no build-time flattening or style budget.
- **concrete integration task:** In `engine/js/adapters/dom.js` (existing), add `tokensFor(doc) -> {duration, easing}` via `getComputedStyle(doc.documentElement).getPropertyValue('--motion-duration-base')` with a documented fallback, and change `motionFor()` to compose from those values. Code shape: `motionFor(doc, wrap, node)` keeps `data-reduced-motion` and only writes a transition when `reduced === false`, but the duration/easing come from tokens. Add a golden assertion in `engine/tests/js/dom-adapters.test.mjs` (existing) that the literal `200ms` no longer appears.
- **vision clause:** "What's been done well before needs to be 100x improved" — take the decision out of the runtime and prove the gain.
- **confidence:** High — quote fetched; literal string and token names verified in both files.

## 4. Self-hosted, version-locked open font packages

- **repo URL:** https://github.com/fontsource/fontsource
- **URL fetched:** https://github.com/fontsource/fontsource (format `markdown`)
- **specific mechanism:** Fonts are bundled as version-locked npm packages so a consumer gets reproducible, offline, privacy-preserving typography without a CDN; the font decision is a dependency, not a `@import` at runtime.
- **short evidence quote:** "Fonts remain version locked."
- **gap in engine:** `engine/tokens/tokens.json:type.font-stack` is a system stack and `engine/tokens/README.md` states "System font stack only — no remote font, no asset fetch." That is a sound floor but there is no declared path for an optional self-hosted open family, so a future font change cannot be version-locked or audited.
- **concrete integration task:** In `engine/tokens/tokens.json` (existing), add `type.font-family-optional` with `$value: null`-equivalent policy text and a `source`; in `engine/tokens/README.md` (existing), add a short "optional self-hosted family" section naming version pinning as the rule. Code shape for the validator: in `engine/tokens/validate_tokens.py` (existing), `check_font_policy(doc)` rejects a `$value` containing `https://` or `@import` for any `type.*` token (advisory, stamped).
- **vision clause:** "the best of both worlds" — open tooling serving a human-first, offline-safe default.
- **confidence:** Medium — mechanism fetched; gap verified, but the integration is a policy seam rather than an existing font pipeline.

## 5. Unstyled, state-machine primitives with cross-framework parity

- **repo URL:** https://github.com/chakra-ui/ark
- **URL fetched:** https://github.com/chakra-ui/ark (format `markdown`)
- **specific mechanism:** Headless components carry behaviour and accessibility only; styling is supplied by the consumer, and the same state-machine logic is exposed with the same API across React, Solid, Vue and Svelte. Correctness lives in one reusable behaviour layer.
- **short evidence quote:** "Zero styling opinions. Bring your own styles with CSS-in-JS, Tailwind, vanilla CSS, or any styling solution"
- **gap in engine:** The thirteen pure primitives in `engine/js/index.js` are already unstyled, but `engine/js/adapters/dom.js` hardcodes presentation (`class: 'hux ...'`, inline `transition`, `role`/`aria-*` per mount) inside the *same* function that invokes the primitive. There is no separated "behaviour" vs "view" contract and no parity check that two mounts expose the same `data-*` state vocabulary.
- **concrete integration task:** In `engine/js/adapters/dom.js` (existing), introduce `viewFor(result, doc)` returning `{classes, data, attrs}` and have `shell()`/each mount consume it; keep primitive invocation untouched. Add a parity test in `engine/tests/js/component-integration.test.mjs` (existing) asserting every mount's `class` begins `hux-` and every declared `data-*` key is present across all thirteen mounts. Code shape: `viewFor(name, result) -> {class: string, data: Record<string,string>, attrs: Record<string,string>}`.
- **vision clause:** "No recipes being re-used and recycled" — one behaviour layer, many presentations, none copied.
- **confidence:** High — quote fetched; adapter structure verified line by line.

## 6. Prop getters and a state reducer as the extension seam

- **repo URL:** https://github.com/downshift-js/downshift
- **URL fetched:** https://github.com/downshift-js/downshift (format `markdown`)
- **specific mechanism:** The logic component renders nothing; consumers spread `get*Props()` getters that carry ARIA, and a `stateReducer` lets a caller alter each transition without taking control of the component — extension is a typed function, not a fork.
- **short evidence quote:** "It allows you to modify the state change that will take place which can give you fine grain control over how the component interacts with user updates"
- **gap in engine:** `engine/js/adapters/dom.js` recomputes state via a local `compute()`/`refresh()` closure per mount (e.g. `mountSymmetricConsent`, `mountConsentEffect`) and exposes no reducer seam; a caller cannot intercept or audit a transition. The primitive's negative Control arm is selected only by `control: true`, which is correct but coarse.
- **concrete integration task:** In `engine/js/adapters/dom.js` (existing), add an optional `stateReducer` argument to mounts that mutate state (`mountSymmetricConsent`, `mountConsentEffect`, `mountMergeableState`), called as `stateReducer(current, next, {action})` inside `refresh()` before rendering. Code shape: `refresh(action)` computes `next = compute()`, then `effective = stateReducer ? stateReducer(result, next, {action}) : next`, then renders `effective`. Add one test in `engine/tests/js/dom-adapters.test.mjs` proving a reducer can veto a decision while the primitive result stays pure.
- **vision clause:** "challenge dogma and standards by switching things to a new dimension of UX" — make the decision path inspectable and changeable by the user of the system.
- **confidence:** High — quote fetched; `compute()`/`refresh()` closures inspected in source.

## 7. Low-level positioning plus exhaustive visual snapshot matrix

- **repo URL:** https://github.com/floating-ui/floating-ui
- **URL fetched:** https://github.com/floating-ui/floating-ui (format `markdown`)
- **specific mechanism:** A small positioning core is separated from interactions, a `Platform` object makes it portable to DOM/React Native/Canvas, and every state combination is exercised by Playwright screenshots in a visual test playground — the edge case is a test case, not a comment.
- **short evidence quote:** "Every single combination of state is tested visually via the snapshots to cover as much as possible."
- **gap in engine:** `engine/js/adapters/dom.js` has no positioning at all; `prefersReducedMotion(doc)` uses `matchMedia` only for motion, and `engine/tests/js/dom-adapters.test.mjs` uses a hand-written `FakeElement` stub (no layout, no snapshots). No visual or structural golden exists for a mounted component.
- **concrete integration task:** Add `engine/tests/js/dom-snapshots.test.mjs` (new path) that mounts all thirteen primitives into the existing DOM stub and compares a deterministic serializer `snapshot(wrap)` — sorted `data-*` attributes plus `role`/`aria-*` plus text — against golden files in `engine/tests/snapshots/` (new path). Code shape: `snapshot(el) -> string`, `assert.equal(snapshot(wrap), readFile(golden))`. Keep it offline; do not add Playwright or a browser dependency. Separately, add an optional `platform` argument to any future positioning mount, mirroring `Platform`, never imported at module scope.
- **vision clause:** "what's been done badly before has to be a lesson that we have learned from and we don't make the same mistakes again" — enumerate the combinations instead of discovering them in production.
- **confidence:** High — quote fetched; DOM stub and absence of snapshots verified.

## 8. Pluggable CSS lint with shareable configs and autofix

- **repo URL:** https://github.com/stylelint/stylelint
- **URL fetched:** https://github.com/stylelint/stylelint (format `markdown`)
- **specific mechanism:** A rule engine with built-in rules, plugins, shareable configs and autofix enforces conventions (including custom-property naming) at authoring/CI time rather than in review prose.
- **short evidence quote:** "enforce naming patterns, e.g. for custom properties"
- **gap in engine:** `engine/tokens/validate_tokens.py` has seven hardcoded advisory checks (C1–C7) but no plugin/rule registry and no notion of a shareable config; `check_colour()` uses one regex `CSS_COLOUR_PROP_RE` for hex confinement. Adding a rule means editing the monolith.
- **concrete integration task:** In `engine/tokens/validate_tokens.py` (existing), introduce `RULES = {id: fn}` built from the existing `CHECKS` tuple, so `--rules` can select a subset and a new rule is one dict entry; keep the seven defaults byte-compatible. Code shape: `register_rule(cid, title, fn)` and `run_rules(doc, css_bytes, css_text, selected) -> list[dict]`, with the same `STAMP` and exit codes 0/1/2. Add a test in `engine/tests/python/test_contrast.py` (existing) that a disabled rule cannot produce a PASS.
- **vision clause:** "an open source GitHub repo that is helping designers" — a reusable rule engine, not a one-off checker.
- **confidence:** High — quote fetched; C1–C7 and STAMP verified in source.

## 9. Named design lint rules that distinguish raw, spectral and wrong-role tokens

- **repo URL:** https://github.com/Design-Lint-Plugin/Design-Lint-Figma-Plugin
- **URL fetched:** https://github.com/Design-Lint-Plugin/Design-Lint-Figma-Plugin (format `markdown`)
- **specific mechanism:** An open rule set classifies token misuse into named rules (`no-raw-color`, `no-spectral-color`, `token-constraints`), reports them as records tied to a layer, and lets a click jump to the offending layer — the decision becomes named, searchable, reviewable and fixable at its source.
- **short evidence quote:** "The goal is not a single visual style. The goal is to keep design decisions named, searchable, themeable, and reviewable."
- **gap in engine:** C2 in `engine/tokens/validate_tokens.py` only asks whether hex appears outside colour-declared tokens; it cannot tell a semantic role from a raw ramp value, cannot flag a token used in the wrong role, and there is no consumer code in this repo for it to inspect. `engine/tokens/README.md` carries the role map as a human table only.
- **concrete integration task:** In `engine/tokens/validate_tokens.py` (existing), add advisory **C9** `check_token_roles(doc, consumers)` with a `ROLE_RULES` shape mirroring the repo's three categories: `no-raw-color` (hex in a non-colour token), `no-spectral-color` (a `primitive.*` ref used where a semantic `color.*` role is declared) and `token-constraints` (a role referenced from the wrong group). Code shape: `flags = [{'code': ..., 'path': ..., 'message': ...}]`, printed with `STAMP`, zero effect on exit 0 unless severity is explicitly raised by the caller.
- **vision clause:** "design decisions named, searchable, themeable, and reviewable" fits the project's demand for outcomes that are designed for humans, not merely coloured.
- **confidence:** High — quote and rule table fetched; C2 and README table inspected.

## 10. Offline, strict, fragment-capable HTML validation with generated tests

- **repo URL:** https://github.com/html-validate/html-validate
- **URL fetched:** https://github.com/html-validate/html-validate (format `markdown`)
- **specific mechanism:** A strict validator accepts partial component templates, refuses to guess or auto-correct markup, runs entirely locally, and auto-generates some tests from documentation examples so docs and behaviour cannot drift apart.
- **short evidence quote:** "Strict and non-forgiving parsing. It will not try to correct any incorrect markup or guess what it should do."
- **gap in engine:** `engine/js/adapters/dom.js:make()` accepts arbitrary `attrs` keys and silently coerces them with `el.setAttribute(key, String(value))`; a misspelled `aria-` attribute or a wrong `role` becomes a rendered defect with no diagnostic. `engine/tests/js/dom-adapters.test.mjs` asserts element counts and classes but not markup validity.
- **concrete integration task:** In `engine/js/adapters/dom.js` (existing), add `KNOWN_ATTRS` (a static set of the attributes this adapter emits) and have `make()` record an advisory `data-adapter-warning` on the element for unknown keys instead of silently setting them; keep `text`/`checked`/`on` semantics unchanged. Code shape: `make(doc, tag, attrs, text, warn=collector)` where `collector` is a caller-supplied sink (no import-time I/O). In `engine/tests/js/dom-adapters.test.mjs`, generate one assertion case per `KNOWN_ATTRS` entry so the test list is derived from the same table.
- **vision clause:** "what's been done badly before has to be a lesson" — never guess what the author meant; fail visibly and locally.
- **confidence:** High — quote fetched; `make()` and test stub inspected.

## 11. AST-level a11y lint with component-to-DOM semantic mapping

- **repo URL:** https://github.com/jsx-eslint/eslint-plugin-jsx-a11y
- **URL fetched:** https://github.com/jsx-eslint/eslint-plugin-jsx-a11y (format `markdown`)
- **specific mechanism:** Static rules flags inaccessible authoring before render, and a settings map tells the checker which DOM element a custom component represents — so wrapper components cannot escape the rule. The README explicitly says this is one step and must be paired with rendered-DOM testing.
- **short evidence quote:** "To enable your custom components to be checked as DOM elements, you can set global settings in your configuration file by mapping each custom component name to a DOM element type."
- **gap in engine:** The adapter emits `role="status"`/`role="alert"`, `aria-live`, `aria-valuemin/max/now`, but `engine/tests/js/dom-adapters.test.mjs` does not assert that every emitted `role` is supported by its tag, nor that a `progress` element's ARIA values match `result.value`/`result.max`. There is no component→DOM mapping table.
- **concrete integration task:** Add `engine/js/adapters/semantics.js` (new path) exporting `ELEMENT_ROLES = Object.freeze({'p': ['status'], 'div': ['alert'], 'progress': ['progressbar']})` and `checkSemantics(el, result)`; call it from `engine/js/adapters/dom.js:attach()` as an advisory collector. Code shape: `checkSemantics(element, result) -> flags[]`, flags carrying `{code, tag, role, message}`; assert in `engine/tests/js/dom-adapters.test.mjs` that `mountHonestProgress` never emits `aria-valuenow > aria-valuemax`.
- **vision clause:** "outcomes of those designs are designed for humans" — accessibility is checked where the decision is made, not after.
- **confidence:** High — quote fetched; emitted roles verified in `dom.js`.

## 12. Data-driven language rules with generated docs and structured messages

- **repo URL:** https://github.com/retextjs/retext-equality
- **URL fetched:** https://github.com/retextjs/retext-equality (format `markdown`)
- **specific mechanism:** Patterns live in YAML data files; `npm test` regenerates `rules.md`, and every diagnostic is a structured message with `source`, `ruleId`, `actual` and `expected` — adding a rule is data plus a test, not prose.
- **short evidence quote:** "To create new patterns, add them in the YAML files in the [`data/`] directory, and run `npm install` and then `npm test` to build everything. New English rules will automatically be added to `rules.md`."
- **gap in engine:** `engine/js/primitives/information-scent.js` already emits flags with `code`, `message` (examples: `VAGUE_LABEL`, `MISSING_DESTINATION_PREVIEW`) and `locale-readiness.js` does the same, but there is no `ruleId`/`actual`/`expected` contract and no generated rule catalogue, so the same advisory can be worded differently in two places.
- **concrete integration task:** Add `engine/js/schemas/flags.json` (new path) defining `{source, ruleId, actual, expected, message}` as the canonical advisory shape; add a generator `engine/js/scripts/build-flag-catalogue.mjs` (new path) that reads `code` constants from the thirteen primitive files and writes `engine/js/FLAGS.md` (new path). Code shape: `normaliseFlag(flag) -> {source:'hux-engine', ruleId: flag.code, actual: flag.actual ?? null, expected: flag.expected ?? null, message: flag.message}`. Keep the fixed `STAMP` in every message.
- **vision clause:** "a real understanding of what humans don't like to experience" — name each failure consistently so it can be fixed once.
- **confidence:** High — quote and message contract fetched; flag shape verified in `information-scent.js`.

## 13. Stories become executable tests with snapshot hooks and CI that refuses new snapshots

- **repo URL:** https://github.com/storybookjs/test-runner
- **URL fetched:** https://github.com/storybookjs/test-runner (format `markdown`)
- **specific mechanism:** Each story is turned into a spec and run in a headless browser; `preVisit`/`postVisit` hooks allow DOM and image snapshots from Node, and `--ci` fails instead of silently recording a new snapshot — a regression cannot be accepted by inertia.
- **short evidence quote:** "Instead of the regular behavior of storing a new snapshot automatically, it will fail the test and require Jest to be run with `--updateSnapshot`."
- **gap in engine:** There is no snapshot harness; `engine/tests/js/dom-adapters.test.mjs` is a `node:test` suite with a `FakeElement` stub and no golden output. Nothing detects that a mount's `data-*` vocabulary or stamp line changed.
- **concrete integration task:** In the proposed `engine/tests/js/dom-snapshots.test.mjs` (new path), implement `--update-snapshots` as an explicit opt-in flag and make the default run fail when a golden file is missing, mirroring `--ci`. Code shape: `readGolden(id) -> string | null`; if `null` and `process.argv.includes('--update-snapshots')` then write, else `assert.fail('missing golden for ' + id)`. Store goldens under `engine/tests/snapshots/` (new path).
- **vision clause:** "There has to be a completely out-of-the-box thinking" — an accidental change must be a deliberate, reviewed change.
- **confidence:** High — quote fetched; absence of goldens verified by reading the test file.

## 14. Real-user metrics captured with buffered observation

- **repo URL:** https://github.com/GoogleChrome/web-vitals
- **URL fetched:** https://github.com/GoogleChrome/web-vitals (format `markdown`)
- **specific mechanism:** A tiny library measures what users actually experience using `PerformanceObserver` with the `buffered` flag, so late loading does not lose earlier evidence, and an attribution build explains *why* a metric is poor. It recommends self-hosting over a CDN.
- **short evidence quote:** "The `web-vitals` library uses the `buffered` flag for `PerformanceObserver`, allowing it to access performance entries that occurred before the library was loaded."
- **gap in engine:** `engine/js/adapters/dom.js` records no perceived-quality evidence at all — `waitQuality` reports `latencyMs` only from caller-supplied `start`/`end`, and `honestProgress` takes caller `units`/`report`. The engine forbids network and clock at import, so it cannot simply adopt the library.
- **concrete integration task:** Add an optional `onMetric` adapter to the mounts (`mountWaitQuality`, `mountHonestProgress`) in `engine/js/adapters/dom.js` (existing). Code shape: `onMetric({name, value, source})` invoked only when the caller supplies it; the adapter never imports `web-vitals`, never observes at import and never sends data. In `engine/js/README.md` (existing), document the caller-owned pattern and the self-hosting note.
- **vision clause:** "designed for humans" means measured on humans — but "no CDN, no analytics hook" stays intact.
- **confidence:** Medium — mechanism fetched; integration is deliberately adapter-only because the engine's import rules are strict.

## 15. Grammar generated from the reference implementation

- **repo URL:** https://github.com/projectfluent/fluent
- **URL fetched:** https://github.com/projectfluent/fluent (format `markdown`)
- **specific mechanism:** The formal EBNF spec and the test fixtures are *generated from the reference parser*, so the documentation cannot describe a grammar the code does not implement; the spec is a build output of the implementation.
- **short evidence quote:** "The `spec/` directory contains the formal EBNF grammar, autogenerated from the reference implementation."
- **gap in engine:** `engine/tokens/README.md` contains a hand-written "Token → primitive → finding map" table repeating IDs that already live in `engine/tokens/tokens.json` (`source` fields) and `engine/evidence-map.json`. The README itself admits it is "residue" — a generated projection would remove the drift risk.
- **concrete integration task:** Add `engine/tokens/build-token-docs.py` (new path) that reads `engine/tokens/tokens.json` and `engine/evidence-map.json` and regenerates the table section of `engine/tokens/README.md` between two markers, with a `--check` mode that fails on drift. Code shape: `render_table(doc, evidence) -> str`; `--check` compares against the existing file and prints `STAMP`. Wire into `engine/tokens/README.md` (existing) with `<!-- BEGIN GENERATED TOKEN MAP -->` / `<!-- END GENERATED TOKEN MAP -->`.
- **vision clause:** "What's been done well before needs to be 100x improved" — make the docs a compiled artifact of the decision.
- **confidence:** High — quote fetched; residue table and its caveat read in `README.md`.

## 16. Spec in Markdown, linted and link-checked, with a separate conformance suite

- **repo URL:** https://github.com/json-schema-org/json-schema-spec
- **URL fetched:** https://github.com/json-schema-org/json-schema-spec (format `markdown`)
- **specific mechanism:** The specification is authored in Markdown, built to HTML with Remark plugins that enforce style and validate links, while conformance tests live in a separate repository — prose, enforcement and test corpus are separate but mechanically connected.
- **short evidence quote:** "remark-validate-links -- Check for broken links."
- **gap in engine:** `engine/tokens/README.md` and `engine/js/README.md` cite finding IDs, primitive names and `canon/data/findings.jsonl` as plain text with no link validation; `engine/evidence-map.json` exists but no check verifies that every `source` string in `tokens.json` resolves to a real ID. `engine/tokens/validate_tokens.py:check_sources()` only checks the *shape* of the string (`Pnn-Fnn` or `primitive:name`).
- **concrete integration task:** In `engine/tokens/validate_tokens.py` (existing), add advisory **C10** `check_source_resolution(doc, evidence_path)` that parses each `source` ID and confirms presence in `engine/evidence-map.json` (existing) or the primitive list in `engine/js/index.js` (existing). Code shape: `unresolved = [path for path, token in tokens if not resolves(token['source'], evidence)]`, printed with `STAMP` and never upgraded to a conformance claim. Mirror the check for links in `engine/tokens/README.md` with a simple local-path resolver.
- **vision clause:** "evidence over assertion" is how the project is built — a citation that does not resolve is not a decision.
- **confidence:** High — quote fetched; `check_sources()` and evidence-map path verified.

## 17. Machine-readable accessibility manifest with a definition of done and drift-only reporting

- **repo URL:** https://github.com/mgifford/ACCESSIBILITY.md
- **URL fetched:** https://github.com/mgifford/ACCESSIBILITY.md (format `markdown`)
- **specific mechanism:** `ACCESSIBILITY.md` is a human- and machine-readable "living commitment" with metrics, a severity taxonomy, a Definition of Done requiring a11y lint before merge, and a cross-repo sync engine that reports drift without silently rewriting the derived artifact — every change needs a reviewed decision.
- **short evidence quote:** "It reports drift; it does not rewrite skill content or mark a skill synchronized."
- **gap in engine:** The repository has `SECURITY.md`, `CONTRIBUTING.md` and stamped advisory evidence, but no single machine-readable manifest stating what the engine does and does not claim, no severity taxonomy for advisory findings, and no "definition of done" that distinguishes an advisory PASS from a gate. That distinction matters because every engine output says `NOT PROVEN`.
- **concrete integration task:** Add `ACCESSIBILITY.md` (new path) modelled on the fetched template, with three sections: disclosed state, known gaps, and "advisory, not a gate"; add `engine/GENERATED_FILES` (new path) listing generated artifacts (`engine/tokens/tokens.css`, `engine/js/FLAGS.md` once proposed) and a `--check` mode in `engine/tokens/validate_tokens.py` that reports drift only. Code shape: `report_drift(manifest, generated_files) -> list[{path, status, action}]`, never writes. Document the DoD line in `CONTRIBUTING.md` (existing).
- **vision clause:** "helping designers bring the newest technologies ... but the most important emphasis is that the outcomes of those designs are designed for humans" — the commitment is visible and checkable.
- **confidence:** High — quote and framework fetched; repository root files inspected.

## 18. SIG-owned contribution policy with generated governance docs

- **repo URL:** https://github.com/kubernetes/community
- **URL fetched:** https://github.com/kubernetes/community (format `markdown`)
- **specific mechanism:** Governance is split into persistent groups that own a documented policy in their own folder, while generated files are edited through a documented generator rather than by hand (`.generated_files` is present in the tree). Ownership and regeneration are both explicit.
- **short evidence quote:** "A SIG can have its own policy for contribution, described in a `README` or `CONTRIBUTING` file in the SIG folder in this repo"
- **gap in engine:** `CONTRIBUTING.md` is a single root document; `engine/tokens/`, `engine/js/` and `engine/tests/` have their own READMEs but no per-area ownership/regeneration policy, and `engine/tokens/tokens.css` is generated yet has no machine-readable manifest saying so (the rule lives in a comment header and in prose).
- **concrete integration task:** Add `engine/OWNERS.md` (new path) with one row per engine area (tokens, js/adapters, js/primitives, tests) naming the owning document and the regeneration command; combine with `engine/GENERATED_FILES` from innovation 17. Code shape: a Markdown table `| path | owner doc | regenerate |`, and a `--check` assertion in `engine/tokens/validate_tokens.py` that no generated file is edited by hand (compare hash of a fresh render to the on-disk bytes, reusing `check_css_identity()`).
- **vision clause:** "come with a real understanding" and stay maintainable as an open source project — ownership is part of the design, not bureaucracy.
- **confidence:** Medium — quote and `.generated_files` observed on fetched page; integration is a repository-governance proposal.

## 19. Secret prevention at three commit boundaries with explicit false-positive handling

- **repo URL:** https://github.com/awslabs/git-secrets
- **URL fetched:** https://github.com/awslabs/git-secrets (format `markdown`)
- **specific mechanism:** Hooks reject prohibited patterns at `pre-commit`, `commit-msg` and `prepare-commit-msg`, while `--allowed` patterns and a `.gitallowed` file provide a deliberate, reviewable false-positive path — prevention is automatic, exception is explicit.
- **short evidence quote:** "Allowed patterns are used to filter out false positives."
- **gap in engine:** `engine/tokens/tokens.json` is a plain-text value store: a `$value` string could accidentally contain a credential-shaped literal and `engine/tokens/validate_tokens.py` C1/C2 would still pass, because neither inspects the *content* of arbitrary values. The engine is a natural choke point for design values, not secrets, so this check must stay advisory.
- **concrete integration task:** In `engine/tokens/validate_tokens.py` (existing), add advisory **C11** `check_value_safety(doc)` scanning `$value`/`source` strings for credential-shaped patterns with a caller-supplied `allowed` list mirroring `--allowed`. Code shape: `PATTERNS = ('AKIA[0-9A-Z]{16}', '-----BEGIN PRIVATE KEY-----')`, `ALLOWED = ()`, `flags = [path for path, token in tokens if matches and not allowed]`, printed with `STAMP`; never prints the matched value itself. Document in `CONTRIBUTING.md` that exceptions must be added explicitly.
- **vision clause:** "no credentials" is a project rule; making the exception reviewable keeps the open-source promise honest.
- **confidence:** High — quote fetched; validator shape inspected.

## 20. Deterministic compiler with measured output as the acceptance criterion

- **repo URL:** https://github.com/tamagui/tamagui
- **URL fetched:** https://github.com/tamagui/tamagui (format `markdown`)
- **specific mechanism:** The optimizing compiler's success is stated as a measured count ("49 of the 55 ... flattened") and a Lighthouse delta, not an aesthetic claim — the build's output is inspectable and the improvement is quantified.
- **short evidence quote:** "49 of the 55 or so inline styled components are flattened to a `div`. The homepage gains nearly 15% on Lighthouse with the compiler on."
- **gap in engine:** `engine/tokens/tokens.css` is generated byte-identically and C6 verifies that, but no report states the *count* of generated tokens, themes or overrides; `engine/tokens/validate_tokens.py` prints counts for some checks (e.g. `reduced-tokens=N`) but there is no single deterministic manifest of what the renderer produced.
- **concrete integration task:** In `engine/tokens/render_tokens.py` (existing), add `--manifest PATH` writing `engine/tokens/tokens.manifest.json` (new path) with `{count, sha256, groups, targets}`; in `engine/tokens/validate_tokens.py` (existing), extend C6 to compare that manifest too. Code shape: `manifest(css, tokens) -> dict`, sorted keys, no timestamps, same `HEADER` discipline. Record the count in `engine/tokens/README.md` as generated text (see innovation 15).
- **vision clause:** "What's been done well before needs to be 100x improved" — improvement must be countable, not asserted.
- **confidence:** High — quote fetched; byte-identity check C6 verified in source.

---

## Cross-cutting reading

The repeated mechanism is **a single source of truth plus a mechanical consequence**: Canopy compiles tokens and fails the build on contrast regression; Fluent generates its grammar; JSON Schema lints its own prose; Storybook fails on an unapproved snapshot; ACCESSIBILITY.md reports drift instead of silently fixing it; git-secrets makes exceptions explicit. HUMANUXUI already has the first half — `tokens.json` is the single source, `render_tokens.py` is deterministic, C6 proves byte identity, every result carries a fixed `NOT PROVEN` stamp. What is missing is the **second half**: rules over roles, generated docs, structural goldens, and a reviewed way to change them. The highest-leverage first three integrations are, in order: (1) the `$ref`/two-tier resolver in `render_tokens.py`, (2) the flag catalogue and structural snapshot test for `dom.js`, and (3) the rule registry in `validate_tokens.py`. Each is additive, offline, stdlib-only where the existing code is, and none advances a gate.

**Final status:** `NOT PROVEN — advisory evidence, not a gate, not a conformance or outcome claim.` No engine file changed; no git operation; no credential; no gate claim.
