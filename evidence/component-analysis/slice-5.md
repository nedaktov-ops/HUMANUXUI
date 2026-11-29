<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Slice 5 — component / token system analysis (advisory)

> NOT PROVEN — advisory evidence, not a gate. Nothing below was executed, built,
> committed or certified. Every "acceptance command" is a **proposed** check for a
> later, separately approved change; no check in this file was run by this analysis.

## 1. Scope and method

- Read in full: `evidence/github-slice-5.json` (`count: 139`), `engine/tokens/tokens.json`,
  `engine/tokens/render_tokens.py`, `engine/tokens/validate_tokens.py`,
  `engine/tokens/README.md`, `engine/js/adapters/dom.js`, `canon/VOCABULARY.md` §1,
  `AGENTS.md` §3/§5/§6, `justfile`, and the `engine/`, `scripts/`, `docs/` layouts.
- Webfetch budget: **15 repos**, exactly the URLs in the slice JSON `url` field.
  No URL was invented; no capability was asserted beyond the fetched README or the
  slice JSON's own `summary` / `mechanism` field. Entries sourced only from the JSON
  are labelled MEDIUM in the Confidence row.
- Stage-0 freeze (`AGENTS.md` §3) is honoured: no framework, site generator, CI
  workflow or lockfile is proposed as a dependency. Tasks are stdlib/offline unless
  explicitly marked **DEFERRED** pending an ADR amendment.
- Vision clause labels are the ratified V1–V9 index in `canon/VOCABULARY.md` §1. Key:
  V1 humans first · V2 open-source repo for designers · V3 genuinely open newest tools ·
  V4 out-of-the-box, no recycled recipes · V5 "holy shit this is impressive" ·
  V6 re-imagine interaction · V7 100× improve what was good · V8 never repeat what was
  bad · V9 understand disliked experience, challenge dogma.
- Ground truth about our gap: `tokens.json` is DTCG-shaped (`$value`/`$type`/`source`)
  and `render_tokens.py` projects it byte-identically into `:root` plus a
  `prefers-reduced-motion` block; `validate_tokens.py` runs six structural checks C1–C6
  with a fixed `NOT PROVEN` stamp. `dom.js` binds eleven pure primitives via eleven
  `mount*` functions, toggles manipulative arms only with `control: true`, never touches
  the DOM at import, and carries the fixed stamp through `stampOf`. It does **not** read
  any `var(--*)` token: `prefersReducedMotion()` calls `matchMedia` directly and
  hardcodes `transition = 'opacity 200ms ease'`, so the DOM layer can drift from
  `--motion-duration-base` (240ms) and from the `motion.reduced` rest block.
  JS tests use a `FakeElement` stub; there is no real-browser check.

## 2. Superior components (17)

### C-01 — vanilla-extract: a typed token contract compiled to scoped variables

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/vanilla-extract-css/vanilla-extract |
| What it does | Zero-runtime Stylesheets-in-TypeScript; `createTheme` returns `[themeClass, vars]`; static CSS is generated at build time; scoped CSS variables, `@keyframes`, `@font-face`; simultaneous themes, no globals. MIT (repo page and README). |
| Superior mechanism | The token contract is a typed object; consumers reference `vars.color.brand` so an undeclared token is an authoring failure, and theme variants are *derived* from the one contract rather than duplicated. |
| Our gap | `render_tokens.py` emits untyped custom properties into `:root`; no contract lists the legal variable names, and `dom.js` never consumes `var(--*)`, so a typo in markup is silent. The reduced-motion block exists in CSS but is bypassed by `dom.js`. |
| Concrete code task (exact target path) | Extend `engine/tokens/validate_tokens.py` with check C7 "contract completeness": every group has its expected keys and `$type`, no undocumented token names; emit the allowed variable-name list into a new `engine/tokens/tokens.contract.json`. Add `engine/tests/python/test_token_contract.py` (new) asserting contract ↔ `tokens.css` name parity. Stdlib only. |
| Acceptance command (proposed, not executed) | `just verify-tokens && python3 -m unittest discover -s engine/tests/python -p 'test_token_contract.py'` |
| Vision clause | V1 — humans first (a design decision must not silently vanish in code); V4 — no recycled recipes (one contract, many themes). |
| Confidence | HIGH — README fetched, MIT shown on repo page; mechanism quoted from README. |

### C-02 — AnimaApp/design-token-validator: DTCG conformance as a list of actionable errors

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/animaapp/design-token-validator |
| What it does | `validate(tokens)` checks a token object against the Design Tokens Standard and returns an errors array; npm package plus a free web validator. README fetched: **archived read-only 2026-05-18**, 31 stars, 41 commits. |
| Superior mechanism | Conformance is a published *standard* checked by a pure function that returns all findings in one pass, with severity as a roadmap item — usable locally, in CI or in an editor; not a project-specific checklist. |
| Our gap | `validate_tokens.py` C1–C6 are bespoke to our file; `tokens.json` describes itself as "DTCG-shaped" but no `$type`/`$value`/`$description` conformance report exists, and failures are pass/fail with no severity. |
| Concrete code task (exact target path) | Create `engine/tokens/validate_dtcg.py` (new, stdlib): validate token shape and `$type` vocabulary, write an ERROR/WARN `--json` report, and never fetch anything. Only then edit the "DTCG-shaped" sentence in `engine/tokens/README.md`. |
| Acceptance command (proposed, not executed) | `python3 engine/tokens/validate_dtcg.py --tokens engine/tokens/tokens.json --json /tmp/hux-dtcg.json` |
| Vision clause | V8 — never repeat what was bad (an unverifiable format claim); V2 — open, local tooling. |
| Confidence | MEDIUM — README and archive notice fetched; no licence file displayed on the repo page and the README links a commercial Anima product. **Learn the mechanism; do not adopt the package.** |

### C-03 — chakra-ui/zag: behaviour in framework-agnostic state machines

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/chakra-ui/zag |
| What it does | Headless accessible component logic powered by finite state machines; adapters for React, Vue, Solid, Svelte, Preact and vanilla JS; keyboard/focus/ARIA follow WAI-ARIA authoring practices; Playwright checks behaviour across frameworks. MIT. |
| Superior mechanism | One portable machine holds the behaviour; adapters only map props. A single APG-derived behaviour suite runs against every framework, so "accessible" means a repeated test, not a claim. |
| Our gap | The eleven primitives in `engine/js/primitives/*.js` are pure functions with a hidden `control` arm; `dom.js` rebinds each one by hand and `dom-adapters.test.mjs` covers only five mounts with a stub. There is no shared mount contract and no matrix over all eleven. |
| Concrete code task (exact target path) | Add `engine/js/adapters/contract.js` (new) declaring the shared mount contract (caller-supplied adapters only, `control` false by default, stamp from `stampOf`, `role=status`/`aria-live` on status text, reduced motion from tokens). Refactor `engine/js/adapters/dom.js` to consume it; add `engine/tests/js/adapter-contract.test.mjs` (new) covering all eleven mounts. |
| Acceptance command (proposed, not executed) | `just engine-verify-js` |
| Vision clause | V9 — challenge dogma (a manipulative arm must be explicitly requested); V1 — humans first. |
| Confidence | HIGH — README fetched, MIT shown; mechanism quoted from README. |

### C-04 — mui/base-ui: "unstyled" as a governed, linted contribution contract

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/mui/base-ui |
| What it does | Unstyled accessible React components "from the creators of Radix, Floating UI and Material UI"; MIT. Repo root shows `docs/`, `test/`, `GLOSSARY.md`, `CONTRIBUTING.md`, `.vale.ini`, `stylelint.config.mjs`, `eslint.config.mjs`, `vitest.config.mts`. |
| Superior mechanism | Neutrality is enforced: prose is linted by Vale, CSS by stylelint, code by ESLint, behaviour by Vitest, and terms are fixed in a glossary — so "unstyled" cannot decay into hidden styling or hidden vocabulary. |
| Our gap | `engine/tokens/README.md` hand-writes a token→primitive→finding table with no lint; no glossary defines "primitive", "Control arm" or "stamp"; the stamp literal is repeated in `dom.js`. |
| Concrete code task (exact target path) | Add `docs/design-system/glossary.md` (new) defining the eleven primitive names, the stamp and the Control arm; add `scripts/check_docs_contract.py` (new, stdlib) that fails when a primitive name used in `engine/tokens/README.md` is missing from the glossary. No Vale dependency (Stage-0 freeze). |
| Acceptance command (proposed, not executed) | `python3 scripts/check_docs_contract.py --root .` |
| Vision clause | V2 — open-source repo for designers; V1 — humans first (plain, defined language). |
| Confidence | HIGH — README and repo root fetched, MIT shown. |

### C-05 — chakra-ui/ark: tone-of-voice and changesets as contribution gates

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/chakra-ui/ark |
| What it does | Unstyled accessible components built on Zag with API parity across React, Solid, Vue and Svelte; 45+ components, WAI-ARIA patterns and screen-reader testing; MIT. Repo root shows `TONE_OF_VOICE.md`, `.storybook/`, `.changeset/`, `lefthook.yml`, `CODE_OF_CONDUCT.md`. |
| Superior mechanism | Two reviewable artifacts govern contributions: a written tone-of-voice file, and one changeset per behaviour change enforced by hooks — so voice and behaviour drift are visible before merge. |
| Our gap | Our user-visible strings are ad-hoc in `engine/js/adapters/dom.js`; `NOT PROVEN — advisory, not a validated outcome` is duplicated across every mount; no document bans claim words such as "certified" or "accessible badge". |
| Concrete code task (exact target path) | Add `docs/design-system/tone-of-voice.md` (new) recording the exact stamp, the "advisory not a gate" phrasing and the banned claim words; extend `scripts/verify_structure.py` to assert every emitted status string in `engine/js/adapters/dom.js` passes through `stampOf` and carries the fixed literal. |
| Acceptance command (proposed, not executed) | `just verify-structure` |
| Vision clause | V1 — humans first; V8 — never repeat bad overclaiming. |
| Confidence | HIGH — README and repo root fetched, MIT shown. |

### C-06 — Design-Lint-Plugin/Design-Lint-Figma-Plugin: named rules, one test each, and a report of what is suppressed

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/Design-Lint-Plugin/Design-Lint-Figma-Plugin |
| What it does | MIT Figma plugin that flags unlinked styles, raw colours and rogue effects. Named rules: `no-style-color`, `no-raw-color`, `no-spectral-color`, `no-undefined-token`, `token-constraints`, `no-opacity-modifier`, `no-dark-variant`, `no-useless-hover`, `no-component-color-override`. Per-rule Vitest tests; `cli.js report` lists disabled rules, disable comments and ignored paths. Fetched: 0 stars, 4 commits — immature. |
| Superior mechanism | Rules are data with a co-located test file each, and the CLI reports **suppressed** checks — a clean-looking run cannot hide disabled rules. Fixes select the exact offending layer. |
| Our gap | `validate_tokens.py` C1–C6 have no per-check corrupted-fixture tests and no suppression report; `--json` shows passes/failures but not "what was not checked". |
| Concrete code task (exact target path) | Add `engine/tests/python/test_token_checks.py` (new) with one deliberately corrupted input per C1–C6, and extend `engine/tokens/validate_tokens.py` so its `--json` report carries `checks_not_run=[]` and `suppressed=[]` counters. |
| Acceptance command (proposed, not executed) | `python3 -m unittest discover -s engine/tests/python -p 'test_token_checks.py' && just verify-tokens` |
| Vision clause | V8 — never repeat what was bad; V1 — humans first (reviewable checks). |
| Confidence | MEDIUM — README and rule list fetched, MIT shown, but repository maturity is low; borrow the mechanism, not the code. |

### C-07 — jsx-eslint/eslint-plugin-jsx-a11y: authoring-time accessibility rules

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/jsx-eslint/eslint-plugin-jsx-a11y |
| What it does | ESLint plugin catching JSX accessibility problems in the editor: `<div role="button">`-style ARIA misuse and missing labels; peer range ESLint 3–9, flat config since 6.9.0. Slice JSON records 6.10.2, MIT, "stale but still current". |
| Superior mechanism | The cheapest defect to fix is the one the author never leaves the editor to create: named rule IDs on the source, before a browser or a reviewer is involved. |
| Our gap | Accessibility of the eleven mounts is witnessed only by a `FakeElement` stub and an axe smoke script; no static rule forbids a status line without `role=status`/`aria-live`, or a user-visible string that bypasses `stampOf`. |
| Concrete code task (exact target path) | Add `scripts/check_dom_adapter_a11y.py` (new, stdlib, source-text checker) over `engine/js/adapters/dom.js`: every status paragraph must declare `role` and `aria-live`, every button must have `type`, and every emitted state string must pass through `stampOf`. |
| Acceptance command (proposed, not executed) | `python3 scripts/check_dom_adapter_a11y.py --source engine/js/adapters/dom.js` |
| Vision clause | V1 — humans first; V9 — challenge dogma (lint the markup, do not badge it). |
| Confidence | MEDIUM — mechanism and version taken from the slice JSON `mechanism` field; repo not fetched in the 15-repo budget. |

### C-08 — html-validate/html-validate: an HTML contract in CI with an explicit ignore file

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/html-validate/html-validate |
| What it does | Slice JSON: "An HTML validator and linter runnable in CI." Corroborated by the fetched GOV.UK repo, which carries `.htmlvalidate.js` and `.htmlvalidateignore`. |
| Superior mechanism | Markup rules are machine-checkable and exceptions are named in an ignore file — absence of a file is not silently treated as a pass. |
| Our gap | `scripts/site_check.py` checks the built site, but no declared rule set covers the `hux-*` markup emitted by `dom.js` or the prototypes in `prototypes/`, and there is no explicit ignore list. |
| Concrete code task (exact target path) | Add `engine/tokens/html-rules.json` (new) declaring required attributes per emitted element (`role=status`, `aria-live`, `type=button`, `data-control`) and `scripts/check_html_contract.py` (new, stdlib) applying it to `prototypes/` with an explicit `prototypes/.html-ignore` (new). |
| Acceptance command (proposed, not executed) | `python3 scripts/check_html_contract.py --rules engine/tokens/html-rules.json --root prototypes` |
| Vision clause | V1 — humans first; V8 — learn from bad markup. |
| Confidence | MEDIUM — JSON summary plus corroborating config files in the fetched GOV.UK repo; tool repo itself not fetched. |

### C-09 — AccessLint/accesslint: one core engine, many thin adapters, plus source-only auditing

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/AccessLint/accesslint |
| What it does | Accessibility monorepo: `@accesslint/core` audit engine with thin CLI, Jest/Playwright/Vitest `toBeAccessible()` matchers, Storybook addon, MCP server, and `@accesslint/source` which audits JSX/TSX without running it. Fetched README shows 281 commits; licence not displayed. |
| Superior mechanism | A single assertion (`toBeAccessible()`) is reused across every runner, and source-level auditing covers components that were never mounted — one rule set, no per-harness reimplementation. |
| Our gap | `scripts/axe_smoke.mjs` is a one-off; the eleven mounts have no reusable assertion, and their unmounted primitive source is not audited at all. |
| Concrete code task (exact target path) | Add `engine/tests/js/accessibility-contract.test.mjs` (new) with one local `assertAccessible(element)` helper that walks emitted DOM from all eleven mounts and checks roles, live regions, preserved input, `data-control=false` by default and stamp presence; the existing `just engine-verify-js` glob picks it up. |
| Acceptance command (proposed, not executed) | `just engine-verify-js` |
| Vision clause | V1 — humans first; V9 — challenge dogma with a reusable check. |
| Confidence | HIGH for mechanism (README fetched); licence not shown — verify before any dependency is considered. No dependency is proposed here. |

### C-10 — microsoft/playwright: one browser harness with media emulation and trace artifacts

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/microsoft/playwright |
| What it does | Web testing/automation across Chromium, Firefox and WebKit with one API; role/label locators, auto-waiting, tracing, screenshots/PDF, device emulation. Apache-2.0. Slice JSON records `page.emulateMedia({ reducedMotion: 'reduce', forcedColors: 'active', contrast: 'more' })` plus keyboard/focus APIs. |
| Superior mechanism | One harness exercises the *real* cascade: media emulation plus trace/screenshot artifacts mean a failed visual check carries the exact DOM and state, not a guessed screenshot. |
| Our gap | No browser is in any gate; `dom.js` tests use a stub `matchMedia` and hardcode `opacity 200ms ease`, so the `motion.reduced` block in `tokens.css` and forced-colors are never actually exercised. |
| Concrete code task (exact target path) | **DEFERRED** (new dependency; Stage-0 freeze): draft `engine/tests/js/visual-contract.spec.mjs` (new) rendering each mount into a real page and asserting computed motion values under `emulateMedia`, plus `data-control=false` and stamp text. Do not add the dependency or a workflow file; record the ADR amendment first. |
| Acceptance command (proposed, not executed) | Now (offline, syntax only): `node --check engine/tests/js/visual-contract.spec.mjs`. After ratification only: `npx playwright test engine/tests/js/visual-contract.spec.mjs` — **not runnable at Stage 0**. |
| Vision clause | V1 — humans first (real reduced-motion behaviour, not a simulated one); V8 — learn from false "accessible" claims. |
| Confidence | HIGH — README fetched, Apache-2.0 shown; `emulateMedia` API quoted from the slice JSON mechanism field. |

### C-11 — mfrachet/cypress-audit: budgets beside the test, not a badge after the fact

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/mfrachet/cypress-audit |
| What it does | Runs Lighthouse and Pa11y audits inside Cypress E2E suites, with optional thresholds; MIT; README fetched. |
| Superior mechanism | The budget is a checked-in value next to the test, so "fast/accessible" is a falsifiable assertion with a number rather than a post-hoc label. |
| Our gap | `engine/tokens/README.md`, `validate_tokens.py` and `evidence/live-report.md` all explicitly refuse conformance claims — correctly — but we have no declared threshold object, so a future claim would have no defined referent. |
| Concrete code task (exact target path) | Add `engine/evidence-bindings/ui-thresholds.json` (new) listing *declared, unmeasured* thresholds with their source finding IDs, and extend `scripts/hux_outcome.py` to print them under the fixed `NOT PROVEN` stamp. No audit is executed at Stage 0. |
| Acceptance command (proposed, not executed) | `just verify-outcome` |
| Vision clause | V1 — humans first; V8 — never repeat a badge without evidence. |
| Confidence | MEDIUM — README thin but fetched, MIT shown; thresholds detail from slice JSON summary. |

### C-12 — vitest-dev/vitest: checked-in component snapshots reviewed as diffs

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/vitest-dev/vitest |
| What it does | Slice JSON: "A Vite-powered test framework with component snapshot support." Corroborated by `vitest.config.js` in the fetched design-lint repo, `vitest.config.mts` in base-ui, and the Storybook README's migration advice (a11y and coverage out of the box). |
| Superior mechanism | Rendered output is serialized into the repository; a change becomes a reviewable diff instead of an invisible drift. |
| Our gap | No snapshot of what the eleven `mount*` functions emit. `dom-adapters.test.mjs` checks a handful of attributes; a future edit could change every status line without failing a test. |
| Concrete code task (exact target path) | Add `engine/tests/js/__fixtures__/mount-snapshots.json` (new) generated from the existing `FakeElement` stub, and extend `engine/tests/js/dom-adapters.test.mjs` to compare all eleven mounts against it. Implement with `node:test`; do not add Vitest as a dependency at Stage 0. |
| Acceptance command (proposed, not executed) | `node --test engine/tests/js/dom-adapters.test.mjs` |
| Vision clause | V8 — never repeat silent regressions; V1 — humans first. |
| Confidence | MEDIUM — JSON summary plus corroborating configs; tool repo not fetched in the budget. |

### C-13 — storybookjs/test-runner: fail-closed snapshot policy via lifecycle hooks

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/storybookjs/test-runner |
| What it does | Turns stories into executable tests via Jest + Playwright; `setup` / `preVisit` / `postVisit` hooks; DOM and image snapshot recipes; `--failOnConsole`; `--ci` fails rather than auto-recording new snapshots. Fetched: **archived 2026-11-19**, official support ended in Storybook 11, migration points to the Vitest addon. MIT. |
| Superior mechanism | One config file owns browser-side assertions, and `--ci` makes an unrecorded snapshot a failure — the test runner cannot quietly bless a new baseline. |
| Our gap | Our stub tests can auto-accept new fixture values; no rule fails on an unexpected `data-state`, `data-verified` or `data-control` combination, and console errors are not observed. |
| Concrete code task (exact target path) | Add a fail-closed rule in `engine/tests/js/dom-adapters.test.mjs` requiring an explicit fixture entry for every `data-state`/`data-verified`/`data-control` value, and record the policy in `engine/tests/README.md`. |
| Acceptance command (proposed, not executed) | `node --test engine/tests/js/dom-adapters.test.mjs` |
| Vision clause | V8 — learn from silent baseline updates; V1 — humans first. |
| Confidence | MEDIUM-LOW — README fetched and MIT shown, but archived and superseded. **Mechanism only; do not adopt.** |

### C-14 — pattern-lab/patternlab-node: a reviewable catalogue with per-package change notes

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/pattern-lab/patternlab-node |
| What it does | Atomic-design pattern toolchain; monorepo where each package keeps its own changelog, plus code of conduct and an edition/starter-kit extension architecture. Fetched: **deprecated and archived 2026-05-13**, MIT, no further releases or patches. |
| Superior mechanism | The pattern hierarchy is expressed as files with per-package changelogs, so a contributor can see exactly which layer a change touched — atomic design becomes a review artifact, not a slide. |
| Our gap | The eleven primitives → tokens → finding bindings live split across `engine/tokens/README.md` and `engine/evidence-map.json`; there is no single catalogue row per primitive and no change-note requirement. |
| Concrete code task (exact target path) | Add `engine/COMPONENT-CATALOGUE.md` (new) with one row per primitive: name, finding IDs, token variables, DOM attributes, test file; add a contribution requirement to `CONTRIBUTING.md`. |
| Acceptance command (proposed, not executed) | `python3 -m unittest discover -s engine/tests/python -p 'test_evidence_map.py'` |
| Vision clause | V2 — open-source repo for designers; V4 — out-of-the-box structure, not recycled recipes. |
| Confidence | MEDIUM-LOW — README and archive notice fetched, MIT shown. **Mechanism only; do not adopt.** |

### C-15 — alphagov/govuk-design-system: guidance and code separated, guidance linted

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/alphagov/govuk-design-system |
| What it does | One place for service teams to find styles, components and **content guidance**; MIT; reusable code lives in a separate `govuk-frontend` package. Repo root shows `.htmlvalidate.js`, `.htmlvalidateignore`, `.lintstagedrc.js`, stylelint/jest configs, `__tests__/`, `docs/`. CI runs tests, Sass lint and a build. |
| Superior mechanism | Guidance is treated as a first-class, linted artifact: HTML rules plus an explicit ignore file, and a clean split between "how to design it" and "the reusable implementation". |
| Our gap | `docs/` and `prototypes/` are not checked for the semantic markup they teach; there is no ignore list, so omissions are invisible. Content guidance for tokens is confined to `engine/tokens/README.md`. |
| Concrete code task (exact target path) | Add `scripts/check_guidance_markup.py` (new, stdlib) validating that any `hux-*` markup in `docs/**/*.md` carries matching `role`/`aria-live`/`type` attributes, with an explicit `docs/.markup-ignore` (new). |
| Acceptance command (proposed, not executed) | `python3 scripts/check_guidance_markup.py --root docs` |
| Vision clause | V1 — humans first (guidance must not teach bad markup); V2 — open repo for designers. |
| Confidence | HIGH — README and repo root fetched, MIT shown; config files named on the fetched page. |

### C-16 — get-alex/alex: named prose rules with reviewable, explicit suppressions

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/get-alex/alex |
| What it does | MIT writing linter for insensitive/inconsiderate phrasing; named rule IDs (`he-she`, `master-slave`, `dad-mom`), `.alexrc` `allow`/`deny`, inline `<!--alex ignore/disable/enable-->`, `.alexignore`, and `--diff` to flag only newly changed lines. |
| Superior mechanism | Suppression is named, inline and visible in the diff; `--diff` keeps legacy warnings from drowning out a new contribution. The tool also states plainly that no automated tool replaces human judgement. |
| Our gap | Our "NOT PROVEN / advisory" framing is a convention, not a check; a new doc could call the project "certified" or "accessible" with no reviewable suppression. |
| Concrete code task (exact target path) | Add `scripts/check_claim_language.py` (new, stdlib) scanning `docs/**/*.md` for a denylist of unproven claim words, allowing only explicit `<!--hux allow: <rule> -->` comments, and printing the suppressions it saw. |
| Acceptance command (proposed, not executed) | `python3 scripts/check_claim_language.py --root docs` |
| Vision clause | V8 — never repeat overclaiming; V1 — humans first (considerate, honest language). |
| Confidence | HIGH — README fetched, MIT shown; rules and flags quoted from README. |

### C-17 — vale-cli/readability: golden file plus clean rewrite proves a rule is actionable

| Field | Value |
| --- | --- |
| Repo URL | https://github.com/vale-cli/readability |
| What it does | MIT Vale rule package: Automated Readability Index, Coleman–Liau, Flesch–Kincaid, Flesch reading ease, Gunning fog, LIX, SMOG, plus a `Polysyllables` rule naming the offending words; per-rule thresholds and `scope=paragraph`; `./test.sh` runs `vale test --coverage`, a golden-file comparison and a clean-rewrite fixture. |
| Superior mechanism | The test pair — a golden file *and* a rewritten-clean version — proves the advice can be followed, not just that a number was computed; paragraph scope puts feedback where the reader struggles. |
| Our gap | No readability or plain-language check on our prose; the token→primitive table in `engine/tokens/README.md` is dense; no golden/clean pair exists anywhere in `tests/`. |
| Concrete code task (exact target path) | Add `engine/tests/python/test_prose_readability.py` (new, stdlib approximate scorer) with fixtures `engine/tests/fixtures/readability-golden.txt` (new) and `readability-clean.txt` (new); emit advisory scores only, never a conformance verdict. |
| Acceptance command (proposed, not executed) | `python3 -m unittest discover -s engine/tests/python -p 'test_prose_readability.py'` |
| Vision clause | V1 — humans first (readable guidance); V4 — out-of-the-box, no recycled template prose. |
| Confidence | HIGH — README fetched, MIT shown. Vale itself is not proposed as a dependency; implementation is stdlib to respect the Stage-0 freeze. |

## 3. Excluded and watch-only (recorded so the exclusions are auditable)

| Repo URL | Reason | Disposition |
| --- | --- | --- |
| https://github.com/mustafalazzawe/design-system | README fetched: licensed **CC BY-NC-ND 4.0** (non-commercial, no derivatives) — not open source for our purposes. | Excluded from adoption and from the superior-component list. The primitive→semantic-colour mapping idea is noted but must be re-derived, not copied. |
| https://github.com/animaapp/design-token-validator | Archived read-only 2026-05-18; README also markets a commercial Anima product. | Mechanism only (C-02). Do not add as a dependency. |
| https://github.com/storybookjs/test-runner | Archived 2026-11-19; official support ended in Storybook 11. | Mechanism only (C-13). Do not add as a dependency. |
| https://github.com/pattern-lab/patternlab-node | Deprecated and archived 2026-05-13; no patches. | Mechanism only (C-14). Do not add as a dependency. |
| Hosted/preview services linked from fetched READMEs (Netlify, Chromatic, Anima paid tiers) | Proprietary/hosted; Stage-0 freeze bans hosted/CI-service adoption and credentials are out of scope. | Not proposed. No credential, account or hosted service was used in this analysis. |

## 4. Limits of this analysis

- No code was written, no git operation was performed, no credential was touched and
  no acceptance command above was executed. This file proposes tasks; it certifies none.
- No "wow", 100×, "accessible", "validated" or conformance claim is made. All proposed
  checkers carry the same advisory posture as `engine/tokens/validate_tokens.py`.
- Every proposal remains subject to the ADR as sole build plan and to `AGENTS.md` §3
  (Stage-0 freeze), §4 (authoritative plan → evidence → code) and §6 (evidence over
  assertion). Confidence labels describe evidence quality, not readiness to build.
