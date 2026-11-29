# Slice 1 — superior-component analysis (advisory only)

Result: **NOT PROVEN** — this is a catalogue of adoption candidates, not a gate, a
certificate, a measurement or a build plan. No code was written, no command below
was run, no git operation was made, no credential was touched.

Date: 2026-11-29

Source: `evidence/github-slice-1.json` (139 repos, read in full). Current-state
baseline read from `engine/README.md`, `engine/js/index.js`,
`engine/js/adapters/dom.js`, `engine/js/adapters/storage.js`,
`scripts/axe_smoke.mjs`, `scripts/hux_outcome.py`, `engine/tokens/tokens.json`
and `HUMANUXUI Vision.md`.

Verification: exactly 15 repository homepages were fetched (the cap): guidepup,
accessibility-insights-web, react-spectrum, contrastcap-mcp, user-research-assistant,
collect, gametime-longitudinal, readabilityCheckerCLI, swisspost/design-system,
Inclusive-Components, headlessui, Accessibility-Test-Framework-for-Android,
koko-analytics, local-whisper, radix-ui/colors. Every URL below is copied from the
slice file or from a fetched page; no URL or capability is invented. Where a repo
was not fetched, confidence is MEDIUM and the claim is limited to the slice summary.

## Baseline: what our engine already does

- Eleven pure, import-safe JS primitives (`verifiedCompletion`, `honestProgress`,
  `symmetricConsent`, `blamelessError`, `adaptiveDepth`, `protectedAttention`,
  `soundBudget`, `waitQuality`, `recoveryGuarantee`, `informationScent`,
  `localeReadiness`) plus names-only `CONTROL_ARMS`.
- Two adapters: `engine/js/adapters/dom.js` (semantic HTML, ARIA live regions,
  keyboard-operable controls, a mount-time `prefers-reduced-motion` read) and
  `engine/js/adapters/storage.js` (synchronous, local-only, write-then-read-back).
- Python canon query library, seven verbatim "human-outcome lenses" in
  `scripts/hux_outcome.py`, a privacy checker, and a read-only, local axe "smoke
  alarm" in `scripts/axe_smoke.mjs` that explicitly refuses to be a certificate.
- DTCG-shaped design tokens with a system font stack and reduced-motion values.

**Gaps that matter human-first:** no real screen-reader pass; no guided manual
inspection; no pixel-level contrast resolution; no research-instrument workflow;
no offline questionnaire instrument; no longitudinal human-outcome measure; no
verifiable contrast math over our own tokens; no documented focus-management
patterns; no formal WCAG criterion citations on our `DP-*` rules; no consent
persistence; no tracker-detection vocabulary; no undo stack behind
`recoveryGuarantee`; no privacy-preserving outcome counts.

Each acceptance command below is **proposed and unrun**. It is a one-sentence
future check for the described incorporation, not a claim that it exists today.

---

## Superior components

### 1. Guidepup — real screen-reader automation

- **Repo URL**: https://github.com/guidepup/guidepup
- **What it does (layman)**: Drives actual screen readers the way a person would and records what they say — on Windows (NVDA), Linux (Orca) and macOS (VoiceOver) through one API.
- **Specific superior mechanism**: `screenReader.spokenPhraseLog()` / `lastSpokenPhrase()` turn "what the user heard" into assertable data, with full keyboard-command control and framework-agnostic use (Jest, Playwright, plain script); MIT.
- **How it beats/completes us**: Our `axe_smoke.mjs` inspects the DOM only; nothing in the engine has ever heard a live region. This adds the missing ears to our eleven already-correct `role="status"` / `aria-live` mounts, converting a structural claim into an observed utterance — still advisory, never a conformance claim.
- **Code incorporation task (exact target)**: Create `scripts/screenreader_smoke.mjs` (new): mirror the optional-dependency, zero-cost pattern of `scripts/axe_smoke.mjs`, import `@guidepup/guidepup` only if locally present, walk a mounted page, and emit `spoken=` / `unspoken=` counts with the fixed `NOT PROVEN` stamp; no install, no network, no account.
- **Acceptance command (one sentence)**: Run `node scripts/screenreader_smoke.mjs --site-dir /tmp/hux-site --check` and confirm it prints `spoken=... unspoken=... result=NOT PROVEN` and exits `0` with no screen reader installed.
- **Vision clause**: Puts a real human sense — hearing the interface — at the centre of evidence, so "designed for humans" becomes observable rather than asserted.
- **Confidence**: HIGH (README fetched: NVDA/Orca/VoiceOver, spoken-phrase log, MIT).

### 2. Accessibility Insights for Web — guided manual inspection

- **Repo URL**: https://github.com/microsoft/accessibility-insights-web
- **What it does (layman)**: A browser extension that runs the cheap automated checks first, then walks a person through the checks a machine cannot judge (tab order, focus, names, structure).
- **Specific superior mechanism**: The "fast pass then guided manual test" split, with human-observable check prompts and per-check evidence rather than one slogan-like score.
- **How it beats/completes us**: Our axe smoke has only the fast pass and deliberately reports counts as data. It has no place to record "a human still has to look at this"; this supplies that second, explicitly unfinished lane without inventing a pass.
- **Code incorporation task (exact target)**: Extend `scripts/axe_smoke.mjs` with a `--manual` mode that emits a fixed `needs-human-review` list (tab order, visible focus, accessible name, reflow/zoom, reduced-motion preference) as separate data, never folding it into `violations`.
- **Acceptance command (one sentence)**: Run `node scripts/axe_smoke.mjs --site-dir /tmp/hux-site --manual --check` and confirm it prints `violations=... needs-human-review=... result=SMOKE ONLY` and exits `0`.
- **Vision clause**: Keeps the human's judgement in the loop instead of letting an automated score stand in for a person.
- **Confidence**: HIGH (README fetched). **Scope exclusion**: its opt-in telemetry to Microsoft is explicitly out of scope — adopt the manual-check structure only, never any data collection.

### 3. React Spectrum / React Aria (Adobe) — accessible behaviour as primitives

- **Repo URL**: https://github.com/adobe/react-spectrum
- **What it does (layman)**: Gives designers unstyled, ready-made accessible behaviour for components — keyboard, focus, screen-reader semantics — so they can draw their own look without rebuilding the hard part.
- **Specific superior mechanism**: React Aria hooks implement WAI-ARIA Authoring Practices with tested full keyboard and screen-reader support, adaptive mouse/touch/keyboard interaction, internationalisation, and a split between behaviour (`React Aria`), state (`React Stately`) and appearance (`React Spectrum`); Apache-2.0.
- **How it beats/completes us**: Our DOM adapter uses semantic HTML and ARIA live regions but has no focus-management contract and reads `prefers-reduced-motion` only once at mount. The behaviour/state/style split is exactly the discipline our pure primitives already follow, extended to focus and interaction.
- **Code incorporation task (exact target)**: Extend `engine/js/adapters/dom.js`: add a live `matchMedia` change listener for reduced motion plus documented focus-return / focus-visible patterns for the button actions in `mountSymmetricConsent`, `mountBlamelessError` and `mountRecoveryGuarantee`; keep primitive logic untouched.
- **Acceptance command (one sentence)**: Run `node --test engine/tests/js/*.test.mjs` and confirm the DOM-adapter tests assert focus returns to the invoking control and that a reduced-motion change updates `data-reduced-motion` after mount.
- **Vision clause**: Makes the invisible machinery of good interaction a shared primitive so designers spend their effort on the 100x improvement, not on re-solving keyboard access.
- **Confidence**: HIGH (README fetched: WAI-ARIA APG, screen-reader/keyboard tested, Apache-2.0).

### 4. contrastcap — decisive contrast where axe says "needs review"

- **Repo URL**: https://github.com/icjia/contrastcap-mcp
- **What it does (layman)**: When a tool cannot tell whether text is readable over a gradient or image, this one screenshots the pixels, measures the real contrast and suggests a hex colour that would fix it.
- **Specific superior mechanism**: Resolves axe-core `incomplete` nodes by hiding the text, sampling rendered pixels (5x3 grid, worst-case pixel for high variance), computing the WCAG ratio, and returning a binary-search hex fix suggestion; free CLI + optional MCP, MIT, no file writes, SSRF/selector hardening.
- **How it beats/completes us**: Our axe smoke cannot resolve `incomplete` at all, and `engine/tokens/tokens.json` declares fg/bg colours with no ratio math anywhere. This closes both holes — one as a token-level calculator, one as an optional pixel-level hook.
- **Code incorporation task (exact target)**: Create `scripts/token_contrast.py` (new): stdlib WCAG 2.1 ratio computation over every declared fg/bg pair in `engine/tokens/tokens.json`, with a documented optional adapter seam for pixel sampling and a hex-suggestion routine; advisory output only.
- **Acceptance command (one sentence)**: Run `python3 scripts/token_contrast.py --tokens engine/tokens/tokens.json --check` and confirm every declared pair prints its ratio and the command exits `0` when no pair is below threshold.
- **Vision clause**: Replaces "looks fine to me" with evidence a designer can actually use, without turning it into a badge.
- **Confidence**: HIGH (README fetched, including algorithm and limits).

### 5. Magpie / user-research-assistant — a whole-study research instrument

- **Repo URL**: https://github.com/kirstenhosic/user-research-assistant
- **What it does (layman)**: A free research partner that stays with a study from "do we already know this?" to a report, asks the researcher to go first at key decisions, checks every quote and count, and keeps a record of impact.
- **Specific superior mechanism**: Seven "your turn" gates where the human answers before the tool offers its view; independent checker agents that see only raw material and the draft; quote/count checking scripts; strength labels (strong/moderate/weak) with small-sample ranges; an impact log; eight named stages and a study record; MIT, "sends nothing anywhere".
- **How it beats/completes us**: Our `scripts/hux_outcome.py` makes outcomes *queryable* but explicitly does not conduct research. This supplies the missing research workflow — human-first, provenance-traceable, honest about uncertainty — which is the natural producer of evidence our engine consumes.
- **Code incorporation task (exact target)**: Create `scripts/hux_research.py` (new): an offline, local-file-only stage machine (`--list-stages`, `--record`, `--next`) that stores the eight stages, seven human-first gates, finding-to-quote links, strength labels and an impact-log row; no external model call, no network, no score.
- **Acceptance command (one sentence)**: Run `python3 scripts/hux_research.py --list-stages` and confirm eight stages, seven human-first gates and the `NOT PROVEN` banner print before it exits `0`.
- **Vision clause**: Puts the researcher's judgement ahead of the machine's first answer — exactly "best of both worlds" with humans still in charge.
- **Confidence**: HIGH (README fetched in full; stages, gates, checkers, privacy and licence confirmed).

### 6. ODK Collect — offline research Forms that survive the field

- **Repo URL**: https://github.com/getodk/collect
- **What it does (layman)**: An Android form app used in places with no reliable power or connectivity; it fills XForms offline and submits later, and has been used for billions of data points.
- **Specific superior mechanism**: XForm-based form definition/instance separation with field-tested offline persistence and delayed submission, designed for resource-constrained environments; Apache-2.0.
- **How it beats/completes us**: `engine/js/adapters/storage.js` is local-first and synchronous but has no notion of a questionnaire instance or "saved but not yet submitted". This gives our research instrument a field-grade data shape without any cloud dependency.
- **Code incorporation task (exact target)**: Extend `engine/js/adapters/storage.js` with an explicit `formInstance(key, definition)` profile that stores definition + answers + a submission flag and reuses existing `write`/`readBack` verification; no maps, no API keys, no transport.
- **Acceptance command (one sentence)**: Run `node --test engine/tests/js/*.test.mjs` and confirm a new test writes an offline form instance, reads back exact bytes, and marks it done only after read-back succeeds.
- **Vision clause**: Research instruments that work where the human is, not where the network is — the offline-first half of designing for people.
- **Confidence**: HIGH (README fetched: offline XForms, resource-constrained design, Apache-2.0). **Scope exclusion**: its optional Google/Mapbox/Carto key flows are not part of this adoption.

### 7. gametime-longitudinal — reproducible human-outcome measurement

- **Repo URL**: https://github.com/digital-wellbeing/gametime-longitudinal
- **What it does (layman)**: Publishes the data and code behind a longitudinal well-being study, with every cleaning, missing-data and analysis step runnable in order — so a claim about human well-being can be re-checked.
- **Specific superior mechanism**: Numbered R Markdown analysis stages, explicit missing-data handling, pinned `renv`/Docker reproducibility, an archived OSF + Zenodo copy, CC-BY-4.0, and a title that refuses an unsupported causal claim ("unlikely to impact").
- **How it beats/completes us**: Our `hux_outcome.py` lenses are keyword selections over canon text; they are honest but not a measurement design. This supplies the *shape* of an outcome measure: repeated observations, missingness declared, uncertainty stated, causal claims withheld.
- **Code incorporation task (exact target)**: Create `scripts/hux_outcome_longitudinal.py` (new): read `evidence/outcome-sample.json` and emit a verbatim, read-only report schema with observation count, declared-missing count, and a reproducibility hash of input+script — never an effect estimate or a causal verdict.
- **Acceptance command (one sentence)**: Run `python3 scripts/hux_outcome_longitudinal.py --sample evidence/outcome-sample.json --check` and confirm it prints `observations=... missing=... result=NOT PROVEN` and exits `0`.
- **Vision clause**: Human outcomes are treated as carefully as the interface — evidenced, repeatable and never overclaimed.
- **Confidence**: HIGH (README fetched: numbered stages, Docker/renv pinning, OSF/Zenodo, CC-BY-4.0).

### 8. readabilityCheckerCLI — plain-language evidence over real pages

- **Repo URL**: https://github.com/heydon/readabilitycheckercli
- **What it does (layman)**: A small command-line tool that reads a local HTML file (or URL) and reports a Flesch Reading Ease score, plus the specific long words and long sentences that dragged it down.
- **Specific superior mechanism**: Locates the *offending text*, not just a number — a list of longer words (>4 syllables) and longer sentences (>35 words) that a writer can act on immediately.
- **How it beats/completes us**: Our localeReadiness primitive checks CSS/markup/string readiness, and `textlint` is referenced in the slice but not wired in; nothing measures whether our own prose is readable. This turns "design for humans" into a per-sentence editing aid, with the score explicitly advisory.
- **Code incorporation task (exact target)**: Create `scripts/readability_check.py` (new): local-HTML-only Flesch score plus concrete long-word/long-sentence lists, reading from `--site-dir` and never fetching a URL; stamp `NOT PROVEN`.
- **Acceptance command (one sentence)**: Run `python3 scripts/readability_check.py --site-dir /tmp/hux-site --check` and confirm it prints `pages=... flesch-min=... long-sentences=... result=NOT PROVEN` and exits `0`.
- **Vision clause**: Respects the reader's time and attention by making hard-to-read sentences visible instead of hiding them behind a grade level.
- **Confidence**: HIGH (README fetched: Flesch scale, long-word and long-sentence lists, local HTML or URL).

### 9. Swiss Post Design System — inclusive patterns with tokens and guidance

- **Repo URL**: https://github.com/swisspost/design-system
- **What it does (layman)**: An open pattern library — standards-based web components, styles, icons, design tokens and written guidance — aimed at a consistent and inclusive experience for a whole public web platform.
- **Specific superior mechanism**: Tokens, components and *documented patterns/guidance* are shipped as one governed system with ADRs and a contribution process, rather than a bag of CSS variables; Apache-2.0.
- **How it beats/completes us**: Our `engine/tokens/tokens.json` has values and canon sources but no usage guidance and no pattern-level contract. Borrowing the "token + documented pattern" pairing gives our stamps, status colours and target sizes a meaning a designer can apply.
- **Code incorporation task (exact target)**: Extend `engine/tokens/tokens.json` with documented `source`-linked usage notes for `space.target-min`, `status.calm` and `status.attention`, then regenerate `engine/tokens/tokens.css` via `engine/tokens/render_tokens.py` (never hand-edit the projection).
- **Acceptance command (one sentence)**: Run `python3 engine/tokens/validate_tokens.py --tokens engine/tokens/tokens.json` and confirm it exits `0`, then confirm `render_tokens.py` produces no diff in `engine/tokens/tokens.css`.
- **Vision clause**: One coherent system with real guidance beats a pile of recycled recipes — the "one system" discipline applied to inclusion.
- **Confidence**: HIGH (README fetched: web components, tokens, patterns, guidance, Apache-2.0).

### 10. Headless UI — behaviour with no styling hostage

- **Repo URL**: https://github.com/tailwindlabs/headlessui
- **What it does (layman)**: Fully accessible UI components with no visual styling at all, so the accessibility and keyboard behaviour come for free while the look stays completely yours; MIT.
- **Specific superior mechanism**: Unstyled, accessible state machines exposed to any design language (React and Vue), so behaviour cannot be broken by restyling.
- **How it beats/completes us**: Our DOM adapter already exposes `data-*` state on every mount (a headless-style contract) but keeps its flag lists as plain `<ul>`s. Adopting the headless discipline means keyboard-operable disclosure for those lists without imposing any visual opinion on `tokens.css`.
- **Code incorporation task (exact target)**: Extend `engine/js/adapters/dom.js`: make the flag lists in `mountInformationScent` and `mountLocaleReadiness` keyboard-operable (real button disclosure, stable accessible names, preserved `data-*` state), leaving all primitive logic untouched.
- **Acceptance command (one sentence)**: Run `node --test engine/tests/js/*.test.mjs` and confirm the new tests find named, keyboard-operable controls and no button without an accessible name.
- **Vision clause**: Accessibility survives any visual reinvention — essential if the project is to re-imagine interaction without losing the people it was designed for.
- **Confidence**: HIGH (README fetched: "completely unstyled, fully accessible", MIT).

### 11. W3C WCAG — cite the criteria, don't reinvent them

- **Repo URL**: https://github.com/w3c/wcag
- **What it does (layman)**: The source repository of the Web Content Accessibility Guidelines — the shared vocabulary for what "accessible" means, criterion by criterion (including 2.5.1 Pointer Gestures).
- **Specific superior mechanism**: Stable, citable success-criterion identifiers with understanding documents, so a finding can point at an external, reviewable definition instead of a private opinion.
- **How it beats/completes us**: `engine/python/hux_engine/rules.json` and the `DP-*` rules are a cited restatement of our own lint, but they carry no formal criterion reference. Adding a `wcag_sc` field keeps our advisory role while making each rule traceable to a public standard.
- **Code incorporation task (exact target)**: Extend `engine/python/hux_engine/rules.json` with a verbatim `wcag_sc` reference on each `DP-*` rule (e.g. contrast to 1.4.3, focus visibility to 2.4.7, pointer gestures to 2.5.1), and keep `engine/validate_evidence_map.py` unchanged in its fail-closed role.
- **Acceptance command (one sentence)**: Run `python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json` and confirm every `DP-*` rule resolves to a cited criterion with no claim-token drift.
- **Vision clause**: Challenge dogma by first knowing it precisely — citing the standard lets us improve on it without pretending it does not exist.
- **Confidence**: MEDIUM (in slice with summary; not among the 15 fetched pages — verify criterion text before adoption).

### 12. Radix Colors — a step-semantic, accessible colour system

- **Repo URL**: https://github.com/radix-ui/colors
- **What it does (layman)**: A set of colour scales where each numbered step has a declared job (background, border, text), so a designer picks a role instead of guessing a hex value; MIT.
- **Specific superior mechanism**: Named step semantics across scales plus a documented accessible pairing model, instead of raw swatches with unspecified foreground/background relationships.
- **How it beats/completes us**: Our tokens use semantic names (`bg`, `fg`, `focus`, `status.calm.fg`) but declare no pairing or step contract, so nobody can tell which combinations were intended to be readable. This supplies the pairing declaration that `scripts/token_contrast.py` (component 4) can then verify.
- **Code incorporation task (exact target)**: Extend `engine/tokens/tokens.json` with a `pairing` note on each fg/bg token (`bg`↔`fg`, `status.calm.bg`↔`status.calm.fg`, `status.attention.bg`↔`status.attention.fg`) and regenerate `engine/tokens/tokens.css` with `engine/tokens/render_tokens.py`.
- **Acceptance command (one sentence)**: Run `python3 scripts/token_contrast.py --tokens engine/tokens/tokens.json --check` and confirm each declared pairing is reported with its ratio and the command exits `0`.
- **Vision clause**: Removes the daily guesswork that makes good design hard, while leaving the aesthetic choices entirely human.
- **Confidence**: HIGH (README fetched: accessible colour system, MIT).

### 13. Accessibility Test Framework for Android — separate machine checks from human judgement

- **Repo URL**: https://github.com/google/accessibility-test-framework-for-android
- **What it does (layman)**: Runs accessibility checks inside automated Android tests, and explicitly admits that some rules (does a content description actually make sense?) need a human, not a test.
- **Specific superior mechanism**: A typed result model (`AccessibilityHierarchyCheckResult`, `ERROR` vs other types) over both `View` objects and the derived `AccessibilityNodeInfo`, with a documented boundary between automatable checks and human judgement; Apache-2.0.
- **How it beats/completes us**: Our axe smoke collapses everything into `violations` and `serious`; it has no first-class "needs a person" outcome. This gives us the vocabulary to keep machine findings and human judgement in separate buckets — honestly unfinished, never a pass.
- **Code incorporation task (exact target)**: Extend `scripts/axe_smoke.mjs` to classify findings into `violations`, `needs-review` and `needs-human-judgment`, and print all three counts without treating the latter two as passes.
- **Acceptance command (one sentence)**: Run `node scripts/axe_smoke.mjs --site-dir /tmp/hux-site --check` and confirm the output includes `violations=... needs-review=... needs-human-judgment=...` on one line.
- **Vision clause**: Machines do what machines can prove; people keep the judgement that makes an interface actually usable.
- **Confidence**: HIGH (README fetched: typed results, human-judgement boundary, Apache-2.0).

### 14. Privacy Badger — local learning of invisible trackers

- **Repo URL**: https://github.com/efforg/privacybadger
- **What it does (layman)**: An EFF browser extension that learns which third parties are tracking you across sites and blocks them — no account, no tracking of its own.
- **Specific superior mechanism**: Local heuristic learning from observed cross-site behaviour rather than a centrally supplied blocklist, with the reasoning exposed to the user.
- **How it beats/completes us**: `scripts/hux_privacy.py` checks privacy claims from canon and fixtures but has no vocabulary for *observed* third-party tracking. This supplies a local-only detection vocabulary for the "no-surveillance" lens without adding a network dependency.
- **Code incorporation task (exact target)**: Extend `scripts/hux_privacy.py` with a read-only `tracker-signal` vocabulary (observed cross-site request patterns, third-party script origins) emitted as advisory findings; no network call, no remote list, no identifier stored.
- **Acceptance command (one sentence)**: Run `python3 scripts/hux_privacy.py --scan-dir tools/fixtures --format json --check` and confirm the output contains `tracker-signals=...` and the `NOT PROVEN` banner while making no network call.
- **Vision clause**: Defends the visitor's right not to be harvested — the negative space of designing for humans first.
- **Confidence**: MEDIUM (in slice with summary; not among the 15 fetched pages — verify licence and exact mechanism before adoption).

### 15. Consent-O-Matic — consent preferences that persist and withdraw

- **Repo URL**: https://github.com/cavi-au/consent-o-matic
- **What it does (layman)**: Applies a person's already-chosen consent preferences across sites automatically, so saying "no" once does not mean re-saying it everywhere.
- **Specific superior mechanism**: Portable, reusable consent decisions with automatic application and withdrawal, rather than a one-off banner answer per site.
- **How it beats/completes us**: `symmetricConsent` is correct in memory (equal accept/reject weight, one box per purpose, same-place withdrawal) but its DOM adapter discards decisions on reload. This supplies the missing persistence-and-portability layer while keeping our equal-weight semantics.
- **Code incorporation task (exact target)**: Extend `engine/js/adapters/storage.js` with a `consentProfile(namespace)` helper that persists purpose decisions via the existing verified `write`/`readBack` pair, so withdrawal is immediate, local and same-place.
- **Acceptance command (one sentence)**: Run `node --test engine/tests/js/*.test.mjs` and confirm a new test persists a consent decision, reloads it byte-exact, and withdraws it through the same control.
- **Vision clause**: Respect for a person's choice should outlast the page reload — autonomy made durable instead of decorative.
- **Confidence**: MEDIUM (in slice with summary; not among the 15 fetched pages — verify licence before adoption).

### 16. Koko Analytics (free core only) — counts without people

- **Repo URL**: https://github.com/ibericode/koko-analytics
- **What it does (layman)**: Privacy-friendly site analytics that live entirely on your own server: no cookies, no personal data, no external service, and a single simple dashboard.
- **Specific superior mechanism**: Cookieless returning-visitor detection with aggregate counts only, GPL-3.0 core, GDPR/CCPA/PECR by design, and a collection endpoint that bypasses WordPress for near-zero page impact.
- **How it beats/completes us**: Our human-outcome lenses select text; they do not model an outcome signal. This is the strongest "measure without surveillance" pattern in the slice: count events, never people, and keep the data on the owner's machine.
- **Code incorporation task (exact target)**: Extend `scripts/hux_outcome.py` with an opt-in `count-only` output mode that emits aggregate counts and zero identifying fields, preserving the existing banner and verbatim canon copying.
- **Acceptance command (one sentence)**: Run `python3 scripts/hux_outcome.py --outcome dignity --count-only` and confirm the JSON contains only aggregate keys, no identifier fields, and the `NOT PROVEN` banner.
- **Vision clause**: Proves that understanding outcomes does not require watching individuals — measurement without surveillance.
- **Confidence**: HIGH (README fetched: cookieless, no personal data, GPL-3.0 core). **Scope exclusion**: the paid "Pro" tier and all premium features are excluded; only the free GPL core pattern is in scope.

---

## Explicit exclusions (checked, not adopted)

- https://github.com/gabrimatic/local-whisper — fetched: genuinely offline, no
  telemetry, but licensed **PolyForm Noncommercial 1.0.0**; commercial use needs
  written permission. Excluded as proprietary/restricted. (Its *pattern* — local
  only, no cloud fallback — is already satisfied by our storage adapter.)
- https://github.com/openreplay/openreplay — session replay with issue-tracker
  integration; surveillance-shaped, excluded without fetching.
- https://github.com/4darsh-dev/cognigaurd — dark-pattern classification via a
  fine-tuned BERT extension; opaque model, excluded without fetching.
- https://github.com/thegreenwebfoundation/co2.js — the library is Apache-2.0,
  but the slice records an API key for carbon.txt lookup; deferred to avoid any
  credential path in this pass.
- https://github.com/heydon/inclusive-components — fetched: the repo is
  documentation resources for the pattern blog, not runnable components; useful
  as reading, but below the bar for a code-incorporation item here.
- Microsoft's opt-in telemetry and Koko Analytics Pro are scope-excluded as noted
  in entries 2 and 16.

## Ranked top three (for the spawning session)

1. **Guidepup** — the single biggest gap: our engine has never heard a screen reader.
2. **contrastcap** — closes both the axe `incomplete` hole and our unmeasured token pairs.
3. **Magpie** — supplies the human-first research instrument our outcome lenses currently lack.

No gate was advanced by this document. Everything here is advisory evidence for a
human to read and decide on.
