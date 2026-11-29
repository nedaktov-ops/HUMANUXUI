# RE-1 — Reverse-engineering slice 1: accessibility / data-instrument innovations

**Agent:** RE-1 (accessibility/data-instrument reverse engineer)
**Date:** 2026-11-29
**Root:** `/home/nedaktov/Desktop/HUMANUXUI`
**Input:** `evidence/research-slice-1.json` (119 repos; path/practice rows only)
**Standard of proof:** every capability claim below is tied to text actually
retrieved from the exact URL named in that row. No URL, license, version or
capability has been inferred from the slice's `summary` field alone.
**Scope discipline:** this document is research residue. No code was written,
no git operation run, no credential read, no gate or conformance claim made.

## Baseline read (what the engine already does)

From `engine/README.md`, `engine/js/index.js`, `engine/python/hux_engine/rules.json`,
`engine/tokens/contrast.py`, `engine/tokens/README.md` and a sample of
`canon/data/findings.jsonl` (627 rows, 25 `P*` domains):

- The Engine is explicitly **NOT PROVEN — advisory evidence, not a gate**.
- 13 pure JS primitives (`verifiedCompletion`, `honestProgress`, `symmetricConsent`,
  `blamelessError`, `adaptiveDepth`, `protectedAttention`, `soundBudget`,
  `waitQuality`, `recoveryGuarantee`, `informationScent`, `localeReadiness`,
  `mergeableState`, `consentEffect`), each with a negative Control arm, exported
  from `engine/js/index.js`. They are import-safe: no DOM, clock, network or
  credential at import.
- 11 `DP-*` regex rules in `engine/python/hux_engine/rules.json` (nagging,
  obstruction, sneaking, hustle, disguised ads) applied to **source text** by an
  offline read-only audit CLI.
- `engine/tokens/contrast.py` computes **sRGB-only WCAG relative-luminance ratios**
  from hex/rgb token values; it does not sample pixels, does not model other
  colour spaces, and rejects alpha.
- Canon vocabulary for vision clauses actually in use: `human-first`,
  `challenge-dogma`, `hundred-x-improvement`, `elegance-and-delight`,
  `no-recycled-recipes`, `anti-surveillance-local-first`, `open-source`. Findings
  carry `confidence`, `replication_status`, `audit_verdict`, `source_provenance`;
  `PARTIAL`/`SINGLE_STUDY` are never upgraded.

The recurring gap is therefore structural: **the engine decides from text about
code, never from an observed interaction, a rendered state, an assistive-technology
transcript, or a labelled human outcome.** The innovations below mostly attack
that one gap from different angles.

## Fetch log (18 repos, exact URLs, all text retrieved)

| # | Repo (slice URL) | Exact URL fetched | Result |
| --- | --- | --- | --- |
| 1 | `https://github.com/microsoft/accessibility-insights-web` | `https://raw.githubusercontent.com/microsoft/accessibility-insights-web/main/README.md` | 200 |
| 2 | `https://github.com/google/accessibility-test-framework-for-android` | `https://raw.githubusercontent.com/google/Accessibility-Test-Framework-for-Android/master/README.md` | 200 |
| 3 | `https://github.com/guidepup/guidepup` | `https://raw.githubusercontent.com/guidepup/guidepup/main/README.md` | 200 |
| 4 | `https://github.com/accesslint/core` | `https://raw.githubusercontent.com/AccessLint/core/master/README.md` | 200 |
| 5 | `https://github.com/color-js/color.js` | `https://raw.githubusercontent.com/color-js/color.js/main/README.md` | 200 |
| 6 | `https://github.com/webrecorder/browsertrix` | `https://raw.githubusercontent.com/webrecorder/browsertrix/main/README.md` | 200 |
| 7 | `https://github.com/thegreenwebfoundation/carbon.txt` | `https://raw.githubusercontent.com/thegreenwebfoundation/carbon.txt/master/README.md` | 200 (`/main/README.md` was 404; retried) |
| 8 | `https://github.com/dmtrkovalenko/odiff` | `https://raw.githubusercontent.com/dmtrKovalenko/odiff/master/README.md` | 200 |
| 9 | `https://github.com/animaapp/design-token-validator` | `https://raw.githubusercontent.com/animaapp/design-token-validator/main/README.md` | 200 |
| 10 | `https://github.com/thegreenwebfoundation/co2.js` | `https://raw.githubusercontent.com/thegreenwebfoundation/co2.js/main/README.md` | 200 |
| 11 | `https://github.com/automerge/automerge` | `https://raw.githubusercontent.com/automerge/automerge/main/README.md` | 200 |
| 12 | `https://github.com/google/libaddressinput` | `https://raw.githubusercontent.com/google/libaddressinput/master/README.md` | 200 |
| 13 | `https://github.com/argmaxinc/whisperkit` | `https://raw.githubusercontent.com/argmaxinc/WhisperKit/main/README.md` | 200 (resolves to the Argmax OSS SDK README) |
| 14 | `https://github.com/voiceinput/voiceinput` | `https://raw.githubusercontent.com/VoiceInput/voiceinput/main/README.md` | 200 |
| 15 | `https://github.com/le-vai/access-input` | `https://raw.githubusercontent.com/LE-VAI/access-input/main/README.md` | 200 |
| 16 | `https://github.com/joelparkerhenderson/inclusive-language` | `https://raw.githubusercontent.com/joelparkerhenderson/inclusive-language/main/README.md` | 200 |
| 17 | `https://github.com/design-tokens/community-group` | `https://raw.githubusercontent.com/design-tokens/community-group/main/README.md` | 200 |
| 18 | `https://github.com/treosh/lighthouse-ci-action` | `https://raw.githubusercontent.com/treosh/lighthouse-ci-action/master/README.md` | 200 |

Excluded by design: session-replay / behavioural-analytics repos in the slice
(`openreplay`, `countly`) on the surveillance/telemetry exclusion; `guidepup`,
`access-input`, `AccessLint/core`, `color.js`, `odiff`, `WhisperKit`, `co2.js`
and `lighthouse-ci-action` were retained because their fetched READMEs state
MIT/Apache licences and local or zero-dependency operation.
`webrecorder/browsertrix` is AGPLv3 with an optional paid hosted plan; only its
self-hostable open core is used here, and that is why its confidence is MEDIUM.

---

## Summary — one row per innovation

| # | Repo URL | Exact URL fetched | Innovation (specific) | Evidence quote (short) | Engine gap | Integration target + code shape | Vision clause | Conf. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | github.com/guidepup/guidepup | raw `…/main/README.md` | One API drives NVDA/Orca/VoiceOver; assert on `spokenPhraseLog()` | "Assert on what users really do and hear when using screen readers." | No AT transcript primitive; `informationScent` is static text only | `engine/js/primitives/announcement-fidelity.js`: `announcementFidelity({spokenLog,expected}) -> {pass,flags,stamp}` | human-first, anti-surveillance-local-first | HIGH |
| 2 | github.com/microsoft/accessibility-insights-web | raw `…/main/README.md` | Opt-in anonymised issue-frequency telemetry explicitly meant to steer standards/rules | "identify the top accessibility issues found by the users" | Canon is a frozen snapshot; no observed-frequency weighting | `engine/python/hux_engine/feedback.py`: `issue_frequency_weights(records)->dict`, advisory only | human-first | MEDIUM |
| 3 | github.com/google/accessibility-test-framework-for-android | raw `…/master/README.md` | Automated checks registered into an existing test runner; explicit human-judgement boundary | "Other rules require human judgment, such as whether or not a contentDescription makes sense" | Auditor is a standalone text CLI; no preset/test-runner seam; no `needs-review` facet | `engine/python/hux_engine/presets.py` + `engine/js/primitives/needs-review.js` | human-first, challenge-dogma | HIGH |
| 4 | github.com/accesslint/core | raw `…/master/README.md` | Zero-dep synchronous `runAudit(doc)` with structured violations, `configureRules`, 16 ms chunking | "time-budgeted processing via createChunkedAudit to avoid long tasks" | DP rules are regex on source; no DOM/tree shape, no severity ladder, no chunking | `engine/js/adapters/dom-audit.js`: `runDomAudit(doc,opts)->{violations,ruleCount,stamp}` | open-source, human-first | HIGH |
| 5 | github.com/color-js/color.js | raw `…/main/README.md` | Perceptually uniform step generation with `maxDeltaE`, real gamut mapping, used by axe | "multiple DeltaE methods (76, CMC, 2000, J<sub>z</sub>a<sub>z</sub>b<sub>z</sub>)" | `contrast.py` is sRGB ratio only; no perceptual spacing or gamut check | `engine/tokens/contrast.py`: add `delta_e_ok()` + `perceptual_steps()` advisory helpers | elegance-and-delight, human-first | HIGH |
| 6 | github.com/dmtrkovalenko/odiff | raw `…/master/README.md` | Structured visual diff: AA detection, ignore regions, reason enum, bbox from diff lines/cols | "If `true` reason: \"pixel-diff\" output will contain the set of line indexes containing different pixels" | No visual state comparison anywhere in the engine | `engine/js/primitives/visual-delta.js`: `visualDelta({base,current,opts})->{reason,diffCount,boundingBox,stamp}` | human-first, elegance-and-delight | HIGH |
| 7 | github.com/animaapp/design-token-validator | raw `…/main/README.md` | DTCG conformance `validate(tokens)` and a stated roadmap to severity + multi-error passes | "Don't return early when the validator finds an error, as we can spot many errors in one pass" | `validate_tokens.py` checks only our own tokens.json, fails fast | `engine/tokens/validate_dtcg.py`: `validate_dtcg(tokens)->[{severity,path,message}]` | open-source, challenge-dogma | HIGH |
| 8 | github.com/design-tokens/community-group | raw `…/main/README.md` | Date-versioned spec compliance (`2025.10`) with "zero dependencies" principle | "tools can use the date as a version number to signify compliance" | tokens.json has no declared spec version or compliance contract | `engine/tokens/tokens.json` `spec_version`; extend `engine/tokens/validate_tokens.py` | open-source, human-first | MEDIUM |
| 9 | github.com/thegreenwebfoundation/co2.js | raw `…/main/README.md` | Carbon budget as a first-class design constraint with country grid-intensity data | "create a carbon budget for your site or app" | No energy/sustainability primitive; no `P*` energy domain | `engine/js/primitives/carbon-budget.js`: `carbonBudget({bytes,intensity,budget})->{overBudget,estimatedGrams,stamp}` | anti-surveillance-local-first, human-first | HIGH |
| 10 | github.com/thegreenwebfoundation/carbon.txt | raw `…/master/README.md` | "connect not collect": machine-readable disclosure at a well-known path per domain | "a single place to look on any domain – /carbon.txt" | Evidence map is a local file; no decentralised discovery convention | `engine/python/hux_engine/disclosure.py`: `well_known_url(base,name)` + `parse_disclosure(text)` | anti-surveillance-local-first, open-source | MEDIUM |
| 11 | github.com/webrecorder/browsertrix | raw `…/main/README.md` | High-fidelity browser crawling that captures executed page state, API-driven and schedulable | "high-fidelity, browser-based crawling service" | All evidence is source text; nothing observes a rendered/executed page | `engine/js/adapters/capture.js`: `captureState(page)->{dom,computedStyles,ariaSnapshot}` (caller-injected) | human-first, anti-surveillance-local-first | MEDIUM |
| 12 | github.com/google/libaddressinput | raw `…/master/README.md` | Authoritative per-country field-requiredness + validation data, not flag-based guessing | "what input fields are required for a correct address input form for any country" | `localeReadiness` flags country-flag branching but supplies no replacement data | `engine/python/hux_engine/country_fields.py`: `required_fields(cc)`, `validate_address(fields,cc,meta)` | human-first, challenge-dogma | HIGH |
| 13 | github.com/le-vai/access-input | raw `…/main/README.md` | FOCUS/SELECT/CANCEL abstraction + dwell calibrated from host-labelled undo/abandon, fail-closed consent | "Ratios come from the last 20 labelled outcomes" | `symmetricConsent`/`recoveryGuarantee` are text checkers; no per-event gate or labelled-outcome adaptation | `engine/js/primitives/dwell-consent.js`: `DwellConsentGate` with `reportUndo/reportAbandon`, `{allowed,reason,seq}` | human-first, anti-surveillance-local-first | HIGH |
| 14 | github.com/voiceinput/voiceinput | raw `…/main/README.md` | Dictation layered onto existing controlled fields + server-held keys + `role="alert"` errors | "Preserve selections, caret movement, manual edits, and controlled React state." | `soundBudget` is about alert sound; no dictation-safety or key-custody primitive | `engine/js/primitives/dictation-safety.js`: `dictationSafety({fieldState,transcript,error})->{flags,stamp}` | human-first, anti-surveillance-local-first | HIGH |
| 15 | github.com/argmaxinc/whisperkit | raw `…/main/README.md` | Bounded-memory streaming path proven equivalent to full-file run; adaptive pre-buffer; diarization merge | "so the result matches a full-file transcription run — only peak memory differs" | No audio/transcript primitive; no equivalence or latency-budget concept | `engine/js/primitives/transcript-equivalence.js`: `transcriptEquivalence({full,incremental})->{pass,difference,stamp}` | anti-surveillance-local-first, hundred-x-improvement | HIGH |
| 16 | github.com/joelparkerhenderson/inclusive-language | raw `…/main/README.md` | Pattern-grouped replacement tables with explicit cultural-context caveat | "adapt it as you wish and how the words may relate to your context" | `informationScent` has a hardcoded 22-term vague-label set, no inclusive-language data or context caveat | `engine/js/data/inclusive-terms.json` + extend `information-scent.js` with `NON_INCLUSIVE_TERM` flag | human-first, no-recycled-recipes | MEDIUM |
| 17 | github.com/automerge/automerge | raw `…/main/README.md` | CRDT + compact format + sync protocol explicitly for local-first; ~10× memory reduction | "a sync protocol for efficiently transmitting those changes over the network" | `mergeableState` only reads text for order-dependence; no merge/history | `engine/js/adapters/mergeable-state.js`: `mergePeers(a,b)->{value,history,stamp}` | anti-surveillance-local-first, open-source | HIGH |
| 18 | github.com/treosh/lighthouse-ci-action | raw `…/master/README.md` | Machine-readable budget assertion objects + honest flakiness guidance for single runs | "Asserting against a single run can lead to flaky performance assertions." | No numeric threshold object anywhere; no multi-run honesty note | `engine/python/hux_engine/budgets.py`: `assert_budget(measurements,budget)->{expected,actual,passed,level:'advisory'}` | challenge-dogma, human-first | HIGH |

---

## Detailed rows

### 1. Guidepup — screen reader automation as an assertion surface
- **Repo URL:** `https://github.com/guidepup/guidepup`
- **Exact URL fetched:** `https://raw.githubusercontent.com/guidepup/guidepup/main/README.md`
- **Innovation:** One cross-platform API (`screenReader`) starts NVDA on Windows,
  Orca on Linux or VoiceOver on macOS, exposes navigation primitives
  (`nextHeading`, `nextLink`, `nextLandmark`, `perform(keyboardCommands…)`) and —
  the decisive part — a `spokenPhraseLog()` / `lastSpokenPhrase()` transcript that
  tests can assert against. The README also ships a virtual-screen-reader and
  Jest matchers for unit-level use.
- **Evidence quote:** "Guidepup is a screen reader automation library for
  testing. It enables testing for NVDA on Windows, Orca on Linux, and VoiceOver
  on macOS with a single API." / "**Mirrors Real User Experience** - Assert on
  what users really do and hear when using screen readers." /
  `console.log(await screenReader.spokenPhraseLog());` — MIT licence badge and
  "MIT License" section are present.
- **Gap in our engine:** All 13 primitives in `engine/js/index.js` take plain
  objects and return pure check results. `informationScent` flags "learn more"
  labels but can never observe what a screen reader actually announces, in what
  order, or whether a landmark was reached. `localeReadiness` is the same: markup
  text in, verdict out. There is no AT feedback channel at all.
- **Integration task:** Create `engine/js/primitives/announcement-fidelity.js`
  exporting `announcementFidelity({ spokenLog, expected, context })` →
  `{ pass, flags:[{code:'MISSING_ANNOUNCEMENT'|'OUT_OF_ORDER'|'EMPTY_NAME'}], counts, stamp }`,
  plus `announcementFidelityControl` that always reports clean. Add the export
  and `CONTROL_ARMS.announcementFidelity = 'silent-mock-log'` to
  `engine/js/index.js`; add `engine/tests/js/announcement-fidelity.test.mjs`.
  Keep it caller-fed (no screen reader is started by the engine).
- **Vision clause:** `human-first`, `anti-surveillance-local-first`.
- **Confidence:** HIGH — capability, API names and licence are all in the fetched text.

### 2. Accessibility Insights for Web — observed issue frequency feeds standards work
- **Repo URL:** `https://github.com/microsoft/accessibility-insights-web`
- **Exact URL fetched:** `https://raw.githubusercontent.com/microsoft/accessibility-insights-web/main/README.md`
- **Innovation:** Opt-in, anonymised telemetry whose stated purpose is not
  vendor analytics but prioritisation of the *rules and guidelines themselves*:
  find the top accessibility issues people actually hit, then focus standards
  and rules-engine work there. Paired with a Canary → Insider → Production
  release train so rule changes are validated before wide release.
- **Evidence quote:** "By opting into telemetry, you help the community develop
  inclusive software. We collect anonymized data to identify the top
  accessibility issues found by the users. This will help focus the accessibility
  tools and standards community to improve guidelines, rules engines, and
  features." / "Canary (released continuously) … Insider (on feature completion)
  … Production (after validation in Insider)".
- **Gap in our engine:** `canon/data/findings.jsonl` is a 627-row snapshot with
  `last_verified: 2026-11-28`. There is no advisory mechanism for observed
  frequency to reorder which findings get attention, and no staged-channel
  discipline for changing a primitive's behaviour. `engine/evidence-map.json`
  merely copies canon fields verbatim.
- **Integration task:** Add `engine/python/hux_engine/feedback.py` with
  `issue_frequency_weights(records)` → `dict[finding_id, count]` computed from
  aggregate counts only (no raw events, no identifiers), and
  `rank_findings_by_observed_frequency(weights, findings)` → advisory ordered
  list that never mutates canon. Document in `engine/README.md` that this is
  opt-in, aggregate-only and carries no gate authority. Add
  `engine/tests/python/test_feedback.py`.
- **Vision clause:** `human-first` (with the explicit constraint that any such
  facility stay aggregate-only and opt-in — the anti-surveillance clause is why
  raw-event collection is ruled out).
- **Confidence:** MEDIUM — the statement of purpose is verbatim in the README,
  but the README does not specify the exact aggregation schema.

### 3. Accessibility Test Framework for Android — checks plug into the runner you already have
- **Repo URL:** `https://github.com/google/accessibility-test-framework-for-android`
- **Exact URL fetched:** `https://raw.githubusercontent.com/google/Accessibility-Test-Framework-for-Android/master/README.md`
- **Innovation:** A preset of checks (`AccessibilityCheckPreset.LATEST`) is run
  over a built view hierarchy and the result is filtered by
  `AccessibilityCheckResultType.ERROR` before throwing — i.e. accessibility
  checks become an ordinary assertion inside an existing automated test, and
  the README explicitly draws the line at what needs human judgment.
- **Evidence quote:** "Some good practices can be checked by automated tools,
  such as if a View has a contentDescription. Other rules require human
  judgment, such as whether or not a contentDescription makes sense to all
  users." / "runs all accessibility checks on all views in the hierarchy rooted
  at that view and throws an exception if any errors are found".
- **Gap in our engine:** `scripts/hux_engine.py audit` is a standalone offline
  source-text CLI. There is no `enable(...)` seam for an existing test suite and
  no first-class `needs-review` output: the engine's `audit_verdict: PARTIAL`
  describes evidence quality, not "a human must decide this".
- **Integration task:** Add `engine/python/hux_engine/presets.py` with
  `AUDIT_PRESET_LATEST` and `checks_for_preset(preset)` resolving to rule IDs in
  `engine/python/hux_engine/rules.json`, plus `enable_in_test_suite(runner, preset)`
  registering a `run -> findings` callback. Add
  `engine/js/primitives/needs-review.js` exporting
  `needsReview({ automatedResults, humanJudgementFields })` →
  `{ pass, needsReview:[{ruleId,reason}], stamp }` with a
  `needsReviewControl`. Tests: `engine/tests/python/test_presets.py`,
  `engine/tests/js/needs-review.test.mjs`.
- **Vision clause:** `human-first`, `challenge-dogma` (automation openly declines
  the judgement call).
- **Confidence:** HIGH.

### 4. @accesslint/core — structured, synchronous, chunked DOM audit
- **Repo URL:** `https://github.com/accesslint/core`
- **Exact URL fetched:** `https://raw.githubusercontent.com/AccessLint/core/master/README.md`
- **Innovation:** A pure rule engine that returns `Violation` objects
  (`ruleId`, `selector`, `html`, `impact` critical/serious/moderate/minor,
  `message`, `context`) synchronously from `runAudit(doc)`; rule selection via
  `configureRules({disabledRules, includeAAA})`; and `createChunkedAudit(doc)`
  with a `processChunk(16)` time budget. It also exposes accessible-name and
  computed-role helpers so *custom* rules can be built.
- **Evidence quote:** "Pure accessibility rule engine with zero browser
  dependencies. Covers WCAG 2.2 Level A and AA with best-practice rules
  included." / "**Chunked audits** — time-budgeted processing via
  `createChunkedAudit` to avoid long tasks on the main thread" /
  "`getAccessibleName(el)` — compute the accessible name of an element".
- **Gap in our engine:** `rules.json` rules are regex strings over source text
  with only `high`/`medium` severity, no `selector`/`context`, no AAA opt-in and
  no time-boxed execution. The JS primitives deliberately do not touch the DOM
  (see `engine/js/README.md`), so there is no adapter that a DOM can be handed to.
- **Integration task:** Create `engine/js/adapters/dom-audit.js` exporting
  `runDomAudit(doc, { rules, disabledRules, includeAAA })` →
  `{ violations:[{ruleId,impact,selector,html,message,context}], ruleCount, stamp }`
  and `createChunkedDomAudit(doc)` with `processChunk(16)` / `getViolations()`.
  Caller-injected document only; no DOM at import. Add
  `engine/tests/js/dom-audit.test.mjs` using a minimal fake document.
- **Vision clause:** `open-source`, `human-first`.
- **Confidence:** HIGH.

### 5. Color.js — perceptual spacing and gamut, not just a ratio
- **Repo URL:** `https://github.com/color-js/color.js`
- **Exact URL fetched:** `https://raw.githubusercontent.com/color-js/color.js/main/README.md`
- **Innovation:** Colour-space-agnostic `Color` objects with real gamut mapping,
  multiple DeltaE methods and chromatic-adaptation methods, and `steps()` with
  a `maxDeltaE` cap so generated scales are perceptually even. The README notes
  use by the `axe` accessibility testing engine and as a test bed for a native
  web `Color` object.
- **Evidence quote:** "**Color space agnostic**: Each color object is basically
  a list of coords and a color space reference." / "multiple **DeltaE** methods
  (76, CMC, 2000, J<sub>z</sub>a<sub>z</sub>b<sub>z</sub>)" /
  "including [Sass, Open Props,] **axe** accessibility testing engine" /
  `steps("red", { space: "lch", outputSpace: "srgb", maxDeltaE: 3, steps: 10 })`.
- **Gap in our engine:** `engine/tokens/contrast.py` computes WCAG ratios on
  sRGB hex/rgb only, explicitly "does NOT sample pixels" and rejects alpha. A
  palette can satisfy `SEMANTIC_PAIRS` yet have grossly uneven perceptual steps
  or clip out of gamut; `engine/tokens/README.md` cites no perceptual-spacing
  finding.
- **Integration task:** Extend `engine/tokens/contrast.py` with advisory helpers
  `delta_e_ok(colour_a, colour_b)` → float and
  `perceptual_steps(colour_a, colour_b, max_delta_e=3, minimum=10)` → list of
  hex strings, both carrying the existing `STAMP` and refusing non-opaque
  inputs. Add an optional `perceptual_step_delta_e` field to
  `engine/tokens/tokens.json` and cases in `engine/tests/python/test_contrast.py`.
- **Vision clause:** `elegance-and-delight`, `human-first`.
- **Confidence:** HIGH — README is explicit; note the engine extension must stay
  dependency-free (implement a small OKLab DeltaE, do not import colorjs.io).

### 6. Odiff — structured, perceptually-aware visual delta
- **Repo URL:** `https://github.com/dmtrkovalenko/odiff`
- **Exact URL fetched:** `https://raw.githubusercontent.com/dmtrKovalenko/odiff/master/README.md`
- **Innovation:** Image comparison that returns a *typed reason* and metrics
  (`match`, `reason: 'layout-diff'|'pixel-diff'|'file-not-exists'`, `diffCount`,
  `diffPercentage`), ignores regions, discounts antialiased pixels, uses a
  YIQ/NTSC luminance weighting, and can emit `diffLines`/`diffCols` to derive a
  bounding rectangle of the change. A persistent server mode avoids process
  spawn per comparison. MIT.
- **Evidence quote:** "✅ Anti-aliasing detection" / "✅ Ignoring regions" /
  "✅ Using YIQ NTSC transmission algorithm to determine visual difference." /
  "If `true` reason: \"pixel-diff\" output will contain the set of column
  indexes containing different pixels. Combine with `captureDiffLines` to get
  the bounding rectangle of the changes."
- **Gap in our engine:** There is no visual-state comparison primitive and no
  reason taxonomy for "what changed between two renders". All bindings in
  `engine/evidence-map.json` are text findings; `engine/tokens/contrast.py` is
  the only pixel-adjacent code and it deliberately does not sample pixels.
- **Integration task:** Add `engine/js/primitives/visual-delta.js` exporting
  `visualDelta({ base, current, options })` →
  `{ pass, reason, diffCount, diffPercentage, boundingBox:{x1,y1,x2,y2}|null, stamp }`
  with `options = { antialiasing, ignoreRegions, threshold }`, plus
  `visualDeltaControl`. The primitive consumes caller-supplied decoded buffers;
  no image codec and no network. Add `engine/tests/js/visual-delta.test.mjs`.
- **Vision clause:** `human-first`, `elegance-and-delight`.
- **Confidence:** HIGH.

### 7. Design Tokens Validator — collect all conformance errors, then add severity
- **Repo URL:** `https://github.com/animaapp/design-token-validator`
- **Exact URL fetched:** `https://raw.githubusercontent.com/animaapp/design-token-validator/main/README.md`
- **Innovation:** `validate(tokens)` checks a token object against the Design
  Tokens Standard and reports errors with guidance rather than a pass/fail bit.
  Its own roadmap names two concrete improvements the engine lacks today:
  severity levels and "spot many errors in one pass".
- **Evidence quote:** "With the _Design Tokens Validator_ you can check whether
  your design tokens adhere to this standard, and how you can improve your
  tokens to ensure that they do" / `const errors = validate(tokens);` /
  "Add severity to messages (ERROR + WARN)" /
  "Don't return early when the validator finds an error, as we can spot many
  errors in one pass".
- **Gap in our engine:** `engine/tokens/validate_tokens.py` validates our single
  `tokens.json` against our own schema and fails closed; it does not validate
  arbitrary DTCG-shaped token files, has no severity field, and `get_token_value()`
  in `contrast.py` raises on the first missing path.
- **Integration task:** Add `engine/tokens/validate_dtcg.py` with
  `validate_dtcg(tokens)` → `[{severity:'ERROR'|'WARN', path:'$description', message}]`
  collecting every error before returning, checking `$value`/`$description`
  shapes demonstrated in the fetched example. Add
  `engine/tests/python/test_dtcg_validation.py`. Do not import the npm package.
- **Vision clause:** `open-source`, `challenge-dogma`.
- **Confidence:** HIGH.

### 8. DTCG — date-versioned compliance with a deliberately tiny surface
- **Repo URL:** `https://github.com/design-tokens/community-group`
- **Exact URL fetched:** `https://raw.githubusercontent.com/design-tokens/community-group/main/README.md`
- **Innovation:** The specification is versioned by publication date and tools
  declare compliance by that date (`2025.10`), while the group's design principle
  is to keep the surface minimal "with zero dependencies" and to be inclusive of
  people with different skills and tool choices.
- **Evidence quote:** "Stay focused on the smallest surface area necessary to
  cover the most commonly referenced use-cases. … This small footprint helps
  maintain simplicity with zero dependencies." /
  "tools can use the date as a version number to signify compliance. For
  example: `2025.10`." / "**Inclusive** — Allow anyone to become familiar with
  design tokens."
- **Gap in our engine:** `engine/tokens/tokens.json` and `tokens.css` have no
  declared specification version, so a consumer cannot tell which token contract
  the file claims; `engine/tokens/README.md` describes it only as "residue".
- **Integration task:** Add `"spec_version": "2025.10"` to
  `engine/tokens/tokens.json` (as metadata, not a token) and extend
  `engine/tokens/validate_tokens.py` to fail closed on an unknown or missing
  value; add one line to `engine/tokens/README.md` explaining it is *not* a
  conformance claim. Test in `engine/tests/python/test_contrast.py` or a new
  `test_token_spec_version.py`.
- **Vision clause:** `open-source`, `human-first`.
- **Confidence:** MEDIUM — the version table and principle are fetched; the
  `$type`/alias details of the spec are not in this README and are therefore not
  claimed here.

### 9. CO2.js — carbon budget as a measurable design constraint
- **Repo URL:** `https://github.com/thegreenwebfoundation/co2.js`
- **Exact URL fetched:** `https://raw.githubusercontent.com/thegreenwebfoundation/co2.js/main/README.md`
- **Innovation:** A per-byte emissions estimate packaged as a *budget* designers
  can set for a site, backed by published country-level marginal and average
  grid-intensity data keyed by ISO Alpha-3, with an explicit user-facing use of
  blocking carbon-intensive uploads. Code is Apache 2.0; datasets are CC BY-SA
  4.0 / ODbL with attribution duties.
- **Evidence quote:** "Internally, you may want to use this library to create a
  _carbon budget_ for your site or app." / "CO2.js includes yearly average grid
  intensity data from Ember, as well as marginal intensity data from the
  UNFCCC" / "All countries are represented by their respective Alpha-3 ISO
  country code" / "check & block the uploading of carbon intensive files".
- **Gap in our engine:** No energy or sustainability primitive exists, and none
  of the 25 canon `P*` domains is an energy domain; `anti-surveillance-local-first`
  is a vision label with no measurable local-first cost dimension.
- **Integration task:** Add `engine/js/primitives/carbon-budget.js` exporting
  `carbonBudget({ bytesByResource, intensityGramsPerByte, budgetGrams })` →
  `{ pass, estimatedGrams, budgetGrams, overBudget, stamp }` plus
  `carbonBudgetControl`, and register `CONTROL_ARMS.carbonBudget =
  'unbounded-transfer'` in `engine/js/index.js`. No grid data is vendored
  unless its attribution is recorded; the caller supplies `intensityGramsPerByte`.
  Add `engine/tests/js/carbon-budget.test.mjs`.
- **Vision clause:** `anti-surveillance-local-first`, `human-first`.
- **Confidence:** HIGH for the mechanism; MEDIUM for any future bundled dataset
  because of the CC BY-SA / ODbL attribution terms quoted above.

### 10. carbon.txt — "connect not collect" disclosure at a well-known path
- **Repo URL:** `https://github.com/thegreenwebfoundation/carbon.txt`
- **Exact URL fetched:** `https://raw.githubusercontent.com/thegreenwebfoundation/carbon.txt/master/README.md`
- **Innovation:** A single, predictable, machine-readable document on a domain
  (`/carbon.txt`) that third parties can discover rather than scrape, explicitly
  designed to be extended and to keep data publication under the publisher's
  control.
- **Evidence quote:** "Carbon.txt is a single place to look on any domain –
  */carbon.txt* – for public, machine-readable, sustainability data relating to
  that company." / "It’s a web-first, connect not collect style approach" /
  "Designed to be extended by default".
- **Gap in our engine:** `engine/evidence-map.json` is a local file with local
  `sources`; there is no convention for a project or domain to publish a
  discoverable, self-controlled evidence document, and no parser for one.
- **Integration task:** Add `engine/python/hux_engine/disclosure.py` with
  `well_known_url(base, name='hux-evidence')` → a URL string builder and
  `parse_disclosure(text)` → `{version, statements:[{finding_id,role,note}]}`
  returning only declared fields with the standard stamp. Pure string handling:
  no fetch, no network. Add `engine/tests/python/test_disclosure.py`.
- **Vision clause:** `anti-surveillance-local-first`, `open-source`.
- **Confidence:** MEDIUM — the well-known-path and "connect not collect" design
  are fetched; the syntax itself lives at carbontxt.org, which was not fetched.

### 11. Browsertrix — executed-page capture as evidence
- **Repo URL:** `https://github.com/webrecorder/browsertrix`
- **Exact URL fetched:** `https://raw.githubusercontent.com/webrecorder/browsertrix/main/README.md`
- **Innovation:** A self-hostable, API-driven crawling service whose distinguishing
  property is *browser-based, high-fidelity* capture: the artefact is the page
  as it actually ran, not just its fetched source. Crawls can be started,
  scheduled, shared and managed through an API/UI; translations are community-run.
- **Evidence quote:** "Browsertrix is a cloud-native, high-fidelity,
  browser-based crawling service designed to make web archiving easier and more
  accessible for everyone." / "The service provides an API and UI for starting,
  scheduling, sharing, and managing crawls." / "Browsertrix is made available
  under the AGPLv3 License".
- **Gap in our engine:** Every check consumes text supplied by the caller. No
  adapter normalises a rendered DOM, computed styles or an accessibility-tree
  snapshot, so a finding can never be tested against post-script page state.
- **Integration task:** Add `engine/js/adapters/capture.js` exporting
  `captureState(page)` → `{ dom, computedStyles, ariaSnapshot }`, where `page`
  is a caller-supplied object exposing those three readers; feed it into the
  `runDomAudit(doc, …)` shape from row 4. Add
  `engine/tests/js/capture-adapter.test.mjs` using an injected fake page. Note the
  AGPL source in `engine/js/README.md` if any code is ever copied (none is here).
- **Vision clause:** `human-first`, `anti-surveillance-local-first` (self-hosting).
- **Confidence:** MEDIUM — fetched README supports the high-fidelity browser
  capture and API claims, but not a specific "behaviour script" facility, which
  is therefore not claimed.

### 12. libaddressinput — authoritative locale field contracts
- **Repo URL:** `https://github.com/google/libaddressinput`
- **Exact URL fetched:** `https://raw.githubusercontent.com/google/libaddressinput/master/README.md`
- **Innovation:** Country metadata that states *which fields a correct address
  form needs* and validates for missing required fields or invalid values, with
  an Android UI widget and portable C++/Java libraries. Source Apache 2.0;
  data CC-BY 4.0.
- **Evidence quote:** "These libraries can provide information about what input
  fields are required for a correct address input form for any country in the
  world and can validate an address to highlight input errors like missing
  required fields or invalid values." / "Source code licensed under the Apache
  2.0. Data licensed under the CC-BY 4.0".
- **Gap in our engine:** `localeReadiness` detects country-flag/nation branching
  and tells the caller to "ask which script the audience uses", but ships no
  authoritative data to replace the guess. The `P14-cross-cultural-psychology`
  canon rows are prose, not a field contract.
- **Integration task:** Add `engine/python/hux_engine/country_fields.py` with
  `required_fields(country_code, metadata)` → ordered field list and
  `validate_address(fields, country_code, metadata)` →
  `{missing:[…], invalid:[…], stamp}`; load metadata from a local attributed
  file `engine/python/hux_engine/data/address_formats.json` (CC-BY 4.0 notice in
  a sibling `.license`). Add `engine/tests/python/test_country_fields.py`.
- **Vision clause:** `human-first`, `challenge-dogma`.
- **Confidence:** HIGH.

### 13. access-input — labelled outcomes calibrate access, and consent fails closed
- **Repo URL:** `https://github.com/LE-VAI/access-input`
- **Exact URL fetched:** `https://raw.githubusercontent.com/LE-VAI/access-input/main/README.md`
- **Innovation:** Every access method reduces to `FOCUS`/`SELECT`/`CANCEL`;
  dwell duration adapts only from *host-labelled* outcomes (abandoned attempts
  vs undone activations), over a moving 20-outcome window with asymmetric
  corrections; grace window, sweep rejection and clock-gap guard prevent false
  activations; an optional consent gate is checked per event and fails closed;
  `onFocus`/`onBlur` carry a `seq` so asynchronous speech can be cancelled
  safely. Zero dependencies, MIT, clock injected by the caller.
- **Evidence quote:** "Switch, gaze, EMG, head-pointer, keyboard — and one day
  EEG — all reduce to the same three events." / "**Adaptation reads a moving
  window, not a session total.** Ratios come from the last 20 labelled
  outcomes" / "**Fails closed.** A gate that throws, or that lacks `isGranted`,
  means *no consent*." / "Every `onFocus` is ended by exactly one `onBlur` with
  the same `seq`".
- **Gap in our engine:** `symmetricConsent` and `consentEffect` decide from a
  supplied decision map once; neither has a per-event fail-closed gate.
  `recoveryGuarantee` and `blamelessError` never treat an undo as evidence for
  tuning anything. No primitive accepts a clock or models movement between targets.
- **Integration task:** Add `engine/js/primitives/dwell-consent.js` exporting a
  `DwellConsentGate` with `focus(id,t)`, `select(id,t)`, `cancel(reason)`,
  `reportUndo()`, `reportAbandon()`, `tick(t)` → `{ allowed, reason, seq,
  dwellMs, stats }`; adaptation uses a 20-entry labelled window and a clock
  passed in by the caller. Add `dwellConsentControl` with
  `CONTROL_ARMS.dwellConsent = 'permissive-gate'`, export from
  `engine/js/index.js`, and add `engine/tests/js/dwell-consent.test.mjs`.
- **Vision clause:** `human-first`, `anti-surveillance-local-first`,
  `challenge-dogma`.
- **Confidence:** HIGH.

### 14. VoiceInput — dictation without destroying field state
- **Repo URL:** `https://github.com/voiceinput/voiceinput`
- **Exact URL fetched:** `https://raw.githubusercontent.com/VoiceInput/voiceinput/main/README.md`
- **Innovation:** A headless hook adds dictation *on top of* an existing
  controlled input, preserving selection, caret and manual edits; providers are
  swappable behind one contract; long-lived keys stay on the server behind an
  authorising route that checks origin; errors are announced with `role="alert"`.
- **Evidence quote:** "Add dictation to React inputs and textareas without
  replacing your field." / "Preserve selections, caret movement, manual edits,
  and controlled React state." / "Keep long-lived provider keys on your server."
  / `{error && <p role="alert">{getVoiceInputErrorMessage(error)}</p>}`.
- **Gap in our engine:** `soundBudget` concerns notification sound, not speech
  input; no primitive checks that an input method preserves user state, that an
  error is announced, or that a secret is absent from client code.
- **Integration task:** Add `engine/js/primitives/dictation-safety.js` exporting
  `dictationSafety({ fieldState, transcript, error, clientConfig })` →
  `{ pass, flags:[{code:'SELECTION_LOST'|'UNANNOUNCED_ERROR'|'LONG_LIVED_KEY_IN_CLIENT'}], stamp }`
  plus a `dictationSafetyControl`; register in `engine/js/index.js` and add
  `engine/tests/js/dictation-safety.test.mjs`. The primitive reads only supplied
  plain objects — no key, no network.
- **Vision clause:** `human-first`, `anti-surveillance-local-first`.
- **Confidence:** HIGH.

### 15. WhisperKit — a degraded path proven equivalent, not merely faster
- **Repo URL:** `https://github.com/argmaxinc/whisperkit`
- **Exact URL fetched:** `https://raw.githubusercontent.com/argmaxinc/WhisperKit/main/README.md`
- **Innovation:** `.incremental` audio loading streams from disk in bounded-memory
  chunks and is stated to produce the same result as a full-file run; TTS
  `.auto` pre-buffer measures the first generation step to avoid underruns;
  SpeakerKit merges diarization into transcription with `addSpeakerInfo(to:)`
  and emits RTTM. On-device Core ML, MIT licence.
- **Evidence quote:** "For long recordings, `.incremental` streams it from disk
  in bounded-memory chunks instead" / "It splits the audio at silence (VAD)
  boundaries, so the result matches a full-file transcription run with
  `chunkingStrategy: .vad` — only peak memory differs." / "The default `.auto`
  strategy measures the first generation step and pre-buffers just enough to
  avoid underruns" / "Argmax OSS is released under the MIT License."
- **Gap in our engine:** No audio, transcript, latency or bounded-memory
  primitive exists. `waitQuality` and `honestProgress` reason about perceived
  waiting but never ask whether a cheap path changed the *result*.
- **Integration task:** Add `engine/js/primitives/transcript-equivalence.js`
  exporting `transcriptEquivalence({ full, incremental })` →
  `{ pass, difference:{words,segments}|null, stamp }` comparing caller-supplied
  transcript arrays by token sequence and timestamps, plus a
  `transcriptEquivalenceControl`. Add to `engine/js/index.js` and
  `engine/tests/js/transcript-equivalence.test.mjs`.
- **Vision clause:** `anti-surveillance-local-first`, `hundred-x-improvement`.
- **Confidence:** HIGH; the README's Argmax Pro section is paid but is *not*
  used here — only the MIT OSS facilities above are.

### 16. Inclusive-language — pattern tables plus a cultural-context caveat
- **Repo URL:** `https://github.com/joelparkerhenderson/inclusive-language`
- **Exact URL fetched:** `https://raw.githubusercontent.com/joelparkerhenderson/inclusive-language/main/README.md`
- **Innovation:** Replacement tables grouped by *morphological/semantic pattern*
  (`-man`/`-woman`, `-boy`/`-girl`, `-ess`/`-enne`/`-ette`, `-master`, disability
  person-first phrasing, geography renaming, technology terms such as
  `master/slave` → `leader/follower`), with multilingual UN references and an
  explicit instruction that adopters adapt terms to their own context.
- **Evidence quote:** "This is a list of inclusive language ideas that we use
  with some of our projects" / "If you use this list, adapt it as you wish and
  how the words may relate to your context, such as your priorities, cultural
  sensitivities, workplace recommndations, etc." / "Phase out \"people\";
  phase in \"persons\"." / "`master/slave (copying)` → `replicator/replica,
  original/duplicate, primary/secondary, source/destination, leader/follower…`".
- **Gap in our engine:** `engine/js/primitives/information-scent.js` has a
  hardcoded `VAGUE_LABELS` set of roughly 22 words and no dimension for
  exclusionary or person-first language; `localeReadiness` asks for "tone/context
  notes" but supplies no term data and no caveat about cultural adaptation.
- **Integration task:** Add `engine/js/data/inclusive-terms.json` containing
  curated `{pattern, phaseOut:[…], phaseIn:[…], context}` records from the
  fetched categories with a provenance note; extend
  `engine/js/primitives/information-scent.js` with an optional `inclusiveTerms`
  input emitting `NON_INCLUSIVE_TERM` flags whose message always includes the
  "adapt to your context" caveat. Add `engine/tests/js/inclusive-terms.test.mjs`.
- **Vision clause:** `human-first`, `no-recycled-recipes`.
- **Confidence:** MEDIUM — the content is verbatim, but the fetched README does
  not state a licence, so no licence claim is made.

### 17. Automerge — local-first merge as a first-class facility
- **Repo URL:** `https://github.com/automerge/automerge`
- **Exact URL fetched:** `https://raw.githubusercontent.com/automerge/automerge/main/README.md`
- **Innovation:** Several CRDT implementations plus a *compact compression format*
  and a *sync protocol* for transmitting changes, explicitly positioned as
  infrastructure for local-first applications; Automerge 3 reports roughly a
  10× memory reduction, and the binary format has a published spec.
- **Evidence quote:** "Automerge is a library which provides fast
  implementations of several different CRDTs, a compact compression format for
  these CRDTs, and a sync protocol for efficiently transmitting those changes
  over the network." / "The objective of the project is to support
  [local-first](https://www.inkandswitch.com/local-first/) applications" /
  "Automerge 3 which achieved around a 10x reduction in memory usage."
- **Gap in our engine:** `engine/js/primitives/mergeable-state.js` checks text for
  order-dependent last-write-wins patterns; it has no merge function, no change
  history and no notion of an offline peer. There is an adapter directory
  (`engine/js/adapters/`) but no merge adapter.
- **Integration task:** Create `engine/js/adapters/mergeable-state.js` exporting
  `applyChanges(changes)` and `mergePeers(a,b)` → `{ value, history:[{siteId,counter,op}], stamp }`
  implementing a deliberately small, documented last-writer-wins register (not
  a full CRDT), plus a test in `engine/tests/js/mergeable-state-adapter.test.mjs`.
  Label it a teaching adapter in `engine/js/README.md`; do not import Automerge.
- **Vision clause:** `anti-surveillance-local-first`, `open-source`.
- **Confidence:** HIGH.

### 18. Lighthouse CI Action — honest, machine-readable budget assertions
- **Repo URL:** `https://github.com/treosh/lighthouse-ci-action`
- **Exact URL fetched:** `https://raw.githubusercontent.com/treosh/lighthouse-ci-action/master/README.md`
- **Innovation:** Budgets that fail a build, exposed as structured assertion
  results (`expected`, `actual`, `operator`, `passed`, `auditId`, `level`),
  together with the honest note that a single run makes performance assertions
  flaky and `runs: 3` is safer for non-static audits. MIT licence.
- **Evidence quote:** "Use a performance budget to keep your page size in
  check. `Lighthouse CI Action` will fail the build if one of the URLs exceeds
  the budget." / "`Asserting against a single run can lead to flaky performance
  assertions. Use `1` only to ensure static audits like Lighthouse scores, page
  size, or performance budgets." / `"expected": 61440, "actual": 508455,
  "operator": "<=", "passed": false, "auditProperty": "total.size"`.
- **Gap in our engine:** There is no numeric threshold object anywhere; the
  engine explicitly refuses gate authority and therefore also offers no
  *advisory* equivalent a downstream consumer could adopt, and no guidance about
  repeated measurement.
- **Integration task:** Add `engine/python/hux_engine/budgets.py` with
  `assert_budget(measurements, budget)` →
  `{expected, actual, operator, passed, level:'advisory', runs, stamp}` and
  `recommend_runs(static_audit: bool)` → `1|3`; document prominently in
  `engine/README.md` that `assert_budget` is advisory and never wired into
  `just verify`. Add `engine/tests/python/test_budgets.py`.
- **Vision clause:** `challenge-dogma`, `human-first`.
- **Confidence:** HIGH.

---

## Cross-cutting reading

Three of these rows change *what evidence is admissible* rather than adding a
rule: Guidepup (row 1), Browsertrix (row 11) and access-input (row 13) all make
an observed interaction — a spoken phrase, a rendered page, a labelled undo —
into data a checker can consume. That is the highest-value direction for this
engine, because its current architectural limit is not missing rules but a
missing observation seam. Rows 4, 6 and 17 are the cheapest to integrate: pure
adapter/primitive files with no new dependency. Rows 2, 10 and 16 are the ones
to treat carefully: each carries a privacy, licence or cultural-context caveat
that must be preserved verbatim in any binding.

**No gate claim:** nothing in this document has been implemented, verified, or
presented as passing any check. Every "Integration task" above is a proposed
file path and function shape only.
