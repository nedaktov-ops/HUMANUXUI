<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Slice 8 — platform-architecture component hunt (analyst G-8)

**Date:** 2026-11-29. **Status:** `NOT PROVEN — advisory component candidates`. This
is an evidence note, not a build plan, not a gate result. No code, no git
operation, no credential and no gate claim is made by this analysis. Every code
task below is a *proposal* for a later, human-approved change.

## 1. Method and limits

- Candidate universe: `evidence/github-slice-8.json` — 138 links, `slice: 8`,
  `count: 138`. Every repo URL in §5 is copied **verbatim** from that file's
  `links` map. No URL and no capability was invented.
- Shell baseline read first: `mkdocs.yml`, `engine/tokens/tokens.css`,
  `engine/js/runtime.js`; then `engine/js/primitives/locale-readiness.js`,
  `engine/js/adapters/storage.js`, `engine/tokens/README.md`, `justfile`,
  `HUMANUXUI Vision.md` and the proposed V1–V9 index in
  `future-stack/research/fs-22.md`.
- Verification budget respected: **exactly 15** `webfetch` calls, at README
  level only, on 2026-11-29: rows C8-01…C8-15. C8-16 was **not** fetched; its
  claims come only from the slice's own `summary` field and are labelled
  accordingly.
- Excluded on purpose: paid/cloud-only and hosted-SaaS paths, hosted analytics
  or telemetry, AGPL/SSPL-as-default code to vendor, and anything requiring an
  account. Where a verified repo has a licence or maturity caveat (GPL-3.0,
  pre-draft, beta, deprecated sync, default egress), the caveat is stated in the
  row rather than hidden.
- "Superior" always means *superior to our current shell on the named axis*,
  not universally best. Each row names the trade-off we accept.

## 2. Our shell in one paragraph (the baseline every "gap" refers to)

`mkdocs.yml` builds a static MkDocs NG + Material site from the project root:
`theme.locale: en`, one offline `search` plugin with `lang: en`, no web app
manifest, no service worker, no precache, no RTL/locale switch, no asset
precompression and no lazy-media path. `engine/tokens/tokens.css` is generated,
CSS-custom-property only, with no logical-direction aliases; it has a
`prefers-reduced-motion` rest state but nothing for direction, script or
bandwidth. `engine/js/runtime.js` is an import-safe, one-import, declarative
`bootHux(root)` dispatcher over 11 `data-hux-*` behaviours with injectable I/O,
a destroy/restore path and the fixed `STAMP = 'NOT PROVEN — advisory, not a
validated outcome'`. `engine/js/adapters/storage.js` is a deliberately
synchronous local-first key/value adapter (IDB-with-sync-bridge → localStorage →
memory). That is a good local-first base, but there is no offline *shell*, no
carbon/energy accounting, no message formatting, no cross-platform port contract
and no durable archive of the published bytes.

## 3. Vision clause key (verbatim anchors, proposed V1–V9 pending ADR-0001)

| ID | Verbatim anchor from `HUMANUXUI Vision.md` |
| --- | --- |
| V1 | "bring together best case practices in the industry regarding UX and UI" |
| V2 | "most of the internet is switching towards making websites, social media platforms, apps, and everything in between optimised for AI to collect and use data" |
| V3 | "an open source GitHub repo that is helping designers bring the newest technologies and open source tools" |
| V4 | "the most important emphasis is that the outcomes of those designs are designed for humans" |
| V5 | "No recipes being re-used and recycled" |
| V6 | "What's been done well before needs to be 100x improved. What's been done badly before has to be a lesson that we have learned from and we don't make the same mistakes again" |
| V7 | "elegant, intelligent, creative, unseen-before solutions" |
| V8 | "challenge dogma and standards by switching things to a new dimension" |
| V9 | "design for humans first, with modern open-source technology serving that goal — never the reverse" |

## 4. Summary index

| Row | Repo (short) | Priority axis | Confidence |
| --- | --- | --- | --- |
| C8-01 | vite-pwa/vite-plugin-pwa | PWA / offline shell | HIGH |
| C8-02 | formatjs/formatjs | i18n + cross-platform adapters | HIGH |
| C8-03 | kentcdodds/rtl-css-js | RTL tooling | HIGH |
| C8-04 | green-software-foundation/if | carbon / energy measurement | HIGH |
| C8-05 | green-software-foundation/sci-otel | carbon vocabulary (pre-draft) | MEDIUM |
| C8-06 | localsend/localsend | offline + cross-platform + i18n catalog | HIGH |
| C8-07 | hzblj/expo-rich-haptics | cross-platform adapters | MEDIUM |
| C8-08 | google/brotli | low bandwidth | HIGH |
| C8-09 | apoorvsaxena/lozad.js | low bandwidth | HIGH |
| C8-10 | qwikdev/qwik | low JS / progressive load (v2 beta) | MEDIUM |
| C8-11 | webrecorder/pywb | durable publishing (GPL-3.0) | MEDIUM |
| C8-12 | duckdb/duckdb-wasm | local-first analytics | HIGH |
| C8-13 | bigskysoftware/htmx | declarative enhancement | MEDIUM |
| C8-14 | realm/realm-js | local-first state (deprecation caveat) | MEDIUM |
| C8-15 | necolas/react-native-web | cross-platform port contract | MEDIUM |
| C8-16 | elegantapp/pwa-asset-generator | PWA installability (evidence-only) | MEDIUM-LOW |

## 5. Components

### C8-01 — vite-plugin-pwa

- **Repo URL:** `https://github.com/vite-pwa/vite-plugin-pwa`
- **What it does:** Zero-config, framework-agnostic PWA plugin for Vite; verified
  README (MIT) lists a generated service worker with offline support via
  Workbox, auto-injected web app manifest, stale-while-revalidate prompting,
  static-asset offline configuration, PWA asset generation, and integration
  with VitePress/Astro/Nuxt/Remix and others.
- **Superior mechanism:** Offline is a *build artifact with a declared caching
  strategy*, not a hope that the HTTP cache helps. The manifest and SW are
  generated from one config, and "new content available" is surfaced to the
  human instead of silently swapping bytes under them.
- **Our gap:** `mkdocs.yml` has no manifest, no service worker and no offline
  fallback; the local lunr search index is generated but nothing guarantees the
  shell that reads it survives a dropped connection.
- **Concrete code task (exact target path):** Add `scripts/check_offline_shell.py`
  (new) that fails closed unless `site/manifest.webmanifest`, `site/sw.js` and
  a declared offline fallback page exist and are reachable from the built site;
  add the contract to `docs/how-to/offline-shell.md` (new). Any actual plugin
  dependency change to `mkdocs.yml` stays behind a separate ADR (Stage-0 freeze,
  `AGENTS.md` §3).
- **Acceptance command:** `mkdocs build --strict && python3 scripts/check_offline_shell.py --site-dir site` (proposed; not run by this analyst).
- **Vision clause:** V2 (anti-surveillance: local offline reading, no data
  collection) and V4 ("outcomes … designed for humans").
- **Trade-off:** Workbox adds a generated JS artifact and a refresh prompt;
  that is more moving parts than a pure static site.
- **Confidence:** **HIGH** — README verified 2026-11-29; fit inferred from our
  `mkdocs.yml`.

### C8-02 — FormatJS

- **Repo URL:** `https://github.com/formatjs/formatjs`
- **What it does:** Monorepo for ICU `MessageFormat`, plural/select, locale-aware
  numbers/dates and Intl polyfills. Verified README shows the same message
  runtime published for JS/TS (npm), Rust (crates.io), Python (PyPI) and a
  Hermes/React Native SDK, plus CLI extraction/build transforms.
- **Superior mechanism:** One ICU message catalog is compiled once and consumed
  on every platform through native bindings — the *message* is the portable
  unit, not a per-platform string file. Plural rules and calendars are
  locale-selected rather than hard-coded.
- **Our gap:** `locale-readiness.js` is a *checker*: it flags physical CSS,
  missing `dir`, country-flag branching, colour-only meaning and a hard-coded
  calendar, but the engine has no formatter and no catalog. Our published
  locale is fixed to `en` in `mkdocs.yml`.
- **Concrete code task (exact target path):** Add a dependency-free
  `engine/js/i18n/format.js` (new) wrapping built-in `Intl.NumberFormat`,
  `Intl.DateTimeFormat` (locale-selected calendar), `Intl.PluralRules` and a
  small ICU `select`/`plural` interpreter; add
  `engine/tests/js/format.test.mjs` (new). Do not add the npm monorepo to the
  zero-dependency engine before an ADR.
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V9 ("design for humans first, with modern open-source
  technology serving that goal — never the reverse") and V3 (open source at
  every layer).
- **Trade-off:** A self-written ICU subset supports less than full FormatJS; we
  gain zero runtime dependencies and keep the pure, injectable contract.
- **Confidence:** **HIGH** — README and package matrix verified; our checker
  limitation read directly from `locale-readiness.js`.

### C8-03 — rtl-css-js

- **Repo URL:** `https://github.com/kentcdodds/rtl-css-js`
- **What it does:** MIT function that converts a CSS-in-JS object to its RTL
  counterpart (`paddingLeft` → `paddingRight`), supports kebab-case, exposes
  `/* @noflip */` and published core helpers, inspired by CSSJanus. README
  states the caveat that CSS-variable contents cannot be flipped.
- **Superior mechanism:** Directional transformation is an explicit,
  testable, opt-out-able *function over style data*, not a hand-maintained
  second stylesheet. The `@noflip` escape hatch is the important part: it
  admits that some values are inherently directional.
- **Our gap:** `tokens.css` is generated from `tokens.json` by
  `render_tokens.py` with only physical spacing tokens (`--space-*`); there is
  no logical-property projection and `locale-readiness.js` can only *warn*
  about physical CSS, never fix it.
- **Concrete code task (exact target path):** Extend
  `engine/tokens/render_tokens.py` to project a `direction` token group into
  logical aliases (`padding-inline-start`, `text-align: start`) in the
  generated `engine/tokens/tokens.css`; add `engine/tests/python/test_rtl_tokens.py`
  (new). Do not hand-edit the generated CSS.
- **Acceptance command:** `python3 engine/tokens/render_tokens.py --tokens engine/tokens/tokens.json --out engine/tokens/tokens.css && just verify-tokens && just engine-verify-py` (proposed; not run here).
- **Vision clause:** V6 ("What's been done badly before has to be a lesson
  … we don't make the same mistakes again") and V4.
- **Trade-off:** Logical properties are not supported identically in every
  legacy browser; we accept a modern-browser floor, stated rather than assumed.
- **Confidence:** **HIGH** — README verified; renderer contract read from
  `engine/tokens/README.md` and `justfile`.

### C8-04 — Impact Framework (`if`)

- **Repo URL:** `https://github.com/green-software-foundation/if`
- **What it does:** GSF Graduated Project (MIT). Verified README: a framework
  to model, measure, simulate and monitor software environmental impact by
  running pipelines of plugins over a YAML manifest via `if-run`, with a local
  CLI, standard "builtins", an optional localhost API server and an Explorer
  for third-party plugins.
- **Superior mechanism:** Environmental impact is a **declarative manifest with
  versioned, swappable measurement plugins and a YAML output** — the model
  version travels with the number, so results are reproducible and comparable
  only within the same model.
- **Our gap:** There is no energy or carbon figure anywhere in the shell, and
  `evidence/` contains byte checksums but no impact model. We therefore cannot
  say whether a "low-bandwidth" claim is real.
- **Concrete code task (exact target path):** Add a stdlib-only
  `scripts/hux_carbon.py` (new) that reads `evidence/carbon/manifest.yaml`
  (new), applies a declared byte-count × energy-intensity model, and writes
  `evidence/carbon/report.json` (new) carrying the model name and version;
  never call a hosted API. Keep it advisory, off the gate.
- **Acceptance command:** `python3 scripts/hux_carbon.py --manifest evidence/carbon/manifest.yaml --out evidence/carbon/report.json && python3 -m json.tool evidence/carbon/report.json >/dev/null` (proposed; not run here).
- **Vision clause:** V1 ("best case practices … regarding UX and UI") and V2
  (cost to the human and the planet is not transferred to a third-party data
  collector).
- **Trade-off:** A byte-derived estimate is a proxy, not a measurement; label
  it `NOT PROVEN` and never turn it into a pass/fail gate.
- **Confidence:** **HIGH** — README verified; the recommendation to keep carbon
  as a reported metric, not a gate, is corroborated by `future-stack/research/fs-19.md`.

### C8-05 — SCI for OpenTelemetry (`sci-otel`)

- **Repo URL:** `https://github.com/green-software-foundation/sci-otel`
- **What it does:** Apache-2.0 GSF project drafting shared OpenTelemetry
  semantic conventions for Software Carbon Intensity. Verified README states
  `SCI = ((E × I) + M) per R` (energy, carbon intensity, embodied carbon,
  functional unit), references ISO/IEC 21031:2024, and says **Status:
  Pre-Draft — nothing in the repository is stable**.
- **Superior mechanism:** A carbon number is meaningless without its
  *dimensions*. This project's mechanism is a shared vocabulary binding E, I,
  M and R to named attributes so two systems mean the same thing by "SCI".
- **Our gap:** Even if we add a carbon estimate (C8-04), we have no declared
  functional unit or component breakdown; a single site-wide number would be
  uninterpretable.
- **Concrete code task (exact target path):** Add pure functions for the four
  components to `engine/python/hux_engine/carbon.py` (new) and tests in
  `engine/tests/python/test_carbon.py` (new); each function returns a named,
  unit-tagged value and the report must include a functional unit. Do not
  claim conformance to a pre-draft convention.
- **Acceptance command:** `just engine-verify-py` (proposed; not run here).
- **Vision clause:** V8 ("challenge dogma and standards by switching things to
  a new dimension") and V6 (don't repeat the mistake of a mysterious score).
- **Trade-off:** The vocabulary itself is unfinished; we adopt the *shape*
  (four named components + R), not a ratified spec.
- **Confidence:** **MEDIUM** — README verified including the pre-draft warning;
  no stable convention exists to adopt.

### C8-06 — LocalSend

- **Repo URL:** `https://github.com/localsend/localsend`
- **What it does:** Apache-2.0 cross-platform (Android/iOS/macOS/Windows/Linux,
  plus CLI) local-network file and message sharing. Verified README: REST API
  over HTTPS with a certificate generated on each device, **no internet
  connection and no third-party server**, and a translation catalog in
  `app/assets/i18n` with fields explicitly marked not to be translated.
- **Superior mechanism:** Two coupled mechanisms: (1) peer discovery over the
  LAN with no account and no cloud relay; (2) an i18n file format that carries
  translator context and marks non-translatable fields, so "localised" means
  more than string substitution.
- **Our gap:** Our storage adapter is local-first (`storage.js`), but the
  *published* site has no no-server sharing story and `mkdocs.yml` serves one
  locale with no catalog or context notes.
- **Concrete code task (exact target path):** Add
  `engine/js/primitives/offline-readiness.js` (new) — a pure checker that
  inspects a declared resource manifest for third-party origins, account gates
  and context-less string entries — plus
  `engine/tests/js/offline-readiness.test.mjs` (new).
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V2 ("… optimised for AI to collect and use data" — the
  anti-surveillance test) and V4.
- **Trade-off:** LAN-only transfer is not a substitute for the web; we take the
  *no-server, no-account* discipline, not the Flutter app.
- **Confidence:** **HIGH** — README verified, including the i18n directory and
  the no-internet claim.

### C8-07 — expo-rich-haptics

- **Repo URL:** `https://github.com/hzblj/expo-rich-haptics`
- **What it does:** MIT Expo package. Verified README: one semantic name
  (`haptics.success()`) is played with UIKit feedback / Core Haptics on iOS and
  the Android system haptics and rich primitives on Android; patterns are
  composed from named primitives; "never a vibrator buzz".
- **Superior mechanism:** A semantic-to-platform adapter: the caller names
  *what happened*, and each platform chooses its own primitive. The cross-platform
  contract is the name, not a lowest-common-denominator effect.
- **Our gap:** `sound-budget` tokens and `sound-budget.js` express *when* to
  be quiet, but the engine has no platform port abstraction — a web visual
  signal and a native haptic cannot share a contract.
- **Concrete code task (exact target path):** Add
  `engine/js/primitives/feedback-mapping.js` (new): pure, injected mapping from
  semantic feedback names to platform primitives, defaulting to visual-only on
  the web; tests in `engine/tests/js/feedback-mapping.test.mjs` (new). Keep the
  silent default from `--sound-budget-default: silent`.
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V7 ("elegant, intelligent, creative, unseen-before
  solutions") and V4.
- **Trade-off:** The repository is new with 0 stars/forks at verification — a
  design-pattern reference, not a dependency to pin.
- **Confidence:** **MEDIUM** — README verified; maturity is low, mechanism is
  clear.

### C8-08 — Brotli

- **Repo URL:** `https://github.com/google/brotli`
- **What it does:** MIT open lossless compression format (RFC 7932) with
  reference implementations in C, JavaScript, Python, Go, Java and C#.
  Verified README: denser than deflate at similar speed; no checksum inside the
  stream.
- **Superior mechanism:** Standards-track, multi-language, dependency-light
  compression that lets a static site ship precompressed `.br` sidecars instead
  of compressing on every request. The RFC gives us a durable, vendor-neutral
  format.
- **Our gap:** `mkdocs.yml` declares no precompression and the shell has no
  byte-budget check; low-bandwidth behaviour is an aspiration, not a measured
  property.
- **Concrete code task (exact target path):** Add
  `scripts/check_brotli.py` (new) that fails closed when a declared `.br`
  sidecar is missing or has a different uncompressed length than its source;
  document the contract in `docs/how-to/low-bandwidth-assets.md` (new).
- **Acceptance command:** `python3 scripts/check_brotli.py --site-dir site --manifest evidence/low-bandwidth-assets.json` (proposed; not run here).
- **Vision clause:** V3 (open standard, no paid-only runtime) and V4 (the human
  on a slow connection is the beneficiary).
- **Trade-off:** A stream has no integrity check of its own — the checker must
  verify the source pair; do not treat compression as authentication.
- **Confidence:** **HIGH** — README and RFC reference verified.

### C8-09 — lozad.js

- **Repo URL:** `https://github.com/apoorvsaxena/lozad.js`
- **What it does:** MIT, ~1 KB minified+gzip, dependency-free lazy loader using
  `IntersectionObserver` (plus `MutationObserver` for dynamically added nodes),
  with LQIP placeholders and a documented `load`/`loaded` hook. Verified README
  explains why `getBoundingClientRect()` on scroll forces layout and jank.
- **Superior mechanism:** Defer off-screen work without ever forcing a
  synchronous re-layout; the observer does the work, and a custom `load`
  callback keeps the mechanism independent of what is being loaded.
- **Our gap:** The engine mounts every `[data-hux]` host in `bootHux()` with no
  viewport awareness, and the site has no lazy-media path at all.
- **Concrete code task (exact target path):** Add
  `engine/js/primitives/lazy-media.js` (new) taking an injected
  `IntersectionObserver` and a `load` callback; tests in
  `engine/tests/js/lazy-media.test.mjs` (new) must prove nothing loads before
  intersection and that teardown restores the host.
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V6 ("100x improved" on a known mistake — scroll-listener
  jank) and V4.
- **Trade-off:** Observer-based loading delays off-screen content; needs a
  `<noscript>`/LQIP fallback to stay humane.
- **Confidence:** **HIGH** — README verified; the no-re-layout rationale is
  explicit.

### C8-10 — Qwik

- **Repo URL:** `https://github.com/qwikdev/qwik`
- **What it does:** MIT framework; verified README describes *resumability* —
  a page loads with almost no JavaScript and continues from the server's state
  — and precision lazy-loading of only the code an interaction needs. The
  fetched `main` branch is Qwik v2, explicitly labelled beta.
- **Superior mechanism:** Do not replay the app at startup; serialize the
  server's work and resume only on interaction. That is a structural answer to
  low bandwidth and slow CPUs, not a bundle-size tweak.
- **Our gap:** The *engine runtime* is already import-safe and defers DOM work
  to `bootHux()` — that part is good — but the published Material site ships
  theme JS eagerly and we have no byte budget to catch regressions.
- **Concrete code task (exact target path):** Add
  `scripts/site_js_budget.py` (new) that sums initial `<script>` bytes in the
  built site and fails above a declared budget; record the contract in
  `docs/how-to/progressive-enhancement.md` (new). Do not adopt Qwik itself
  while it is beta and Stage-0 freeze holds.
- **Acceptance command:** `mkdocs build --strict && python3 scripts/site_js_budget.py --site-dir site --budget-kb 30` (proposed; not run here).
- **Vision clause:** V8 ("new dimension" instead of the standard hydration
  recipe) and V4.
- **Trade-off:** Resumability is a framework-wide design, not a drop-in; we
  take the *budget + deferred boot* discipline, not the framework.
- **Confidence:** **MEDIUM** — README verified including the v2-beta warning.

### C8-11 — Webrecorder pywb

- **Repo URL:** `https://github.com/webrecorder/pywb`
- **What it does:** GPL-3.0 Python web-archiving toolkit. Verified README:
  replay and recording of WARC archives, standalone Warcserver/Recorder/Rewriter
  components, Memento aggregation, pluggable content rewriting, access control,
  client-side replay and a Localization/Multi-Language guide.
- **Superior mechanism:** Durability is an *open file format plus replay*:
  WARC captures the bytes, a rewriter makes them renderable later, and Memento
  aggregation finds them again. A published page is a snapshot you can re-read,
  not a URL that may rot.
- **Our gap:** We have `evidence/*.sha256` manifests proving corpus bytes did
  not change, but no replayable capture of the *published* site and no
  timestamped archive of what a reader actually received.
- **Concrete code task (exact target path):** Add `scripts/archive_capture.py`
  (new) that emits a minimal WARC of the built `site/` tree plus an index at
  `evidence/archive/` (new). Do **not** vendor pywb code: GPL-3.0 obligations
  and `AGENTS.md` §7 make that a stop-and-ask decision.
- **Acceptance command:** `mkdocs build --strict && python3 scripts/archive_capture.py --site-dir site --out evidence/archive/site.warc && python3 -m json.tool evidence/archive/index.json >/dev/null` (proposed; not run here).
- **Vision clause:** V6 ("a lesson … we don't make the same mistakes again")
  and V4 (a human can still read what we published).
- **Trade-off:** A self-written WARC emitter is minimal and must stay honest
  about what it captures (bytes, not rendered pixels); using pywb itself needs
  a licence decision first.
- **Confidence:** **MEDIUM** — README and GPL-3.0 status verified; minimal
  emitter is our own design, not a claimed pywb feature.

### C8-12 — DuckDB-Wasm

- **Repo URL:** `https://github.com/duckdb/duckdb-wasm`
- **What it does:** MIT WebAssembly build of DuckDB. Verified README: in-process
  SQL in the browser, reads Parquet/CSV/JSON from HTTP or filesystem APIs,
  speaks Arrow, tested across Chrome/Firefox/Safari/Node, with extensions
  autoloaded lazily and builds optimised for download speed (~3.2 MB compressed
  for the extension demo).
- **Superior mechanism:** Move the query to the data instead of the data to a
  server: a reader can analyze the corpus locally, offline, with no account and
  no egress. Lazy extension loading is the bandwidth-aware part.
- **Our gap:** Canon analytics are Python-only (`engine/python/hux_engine/`,
  `scripts/hux_engine.py`); a designer who downloads the corpus has no
  browser-side, no-server query path and no columnar export.
- **Concrete code task (exact target path):** Add
  `scripts/export_canon_arrow.py` (new) that emits a stable, documented CSV/JSON
  columnar export from `canon/data/findings.jsonl` into `evidence/export/`
  (new), with a schema file; document the no-egress browser query contract in
  `docs/how-to/offline-analytics.md` (new).
- **Acceptance command:** `python3 scripts/export_canon_arrow.py --in canon/data/findings.jsonl --out evidence/export/findings.csv && python3 -m json.tool evidence/export/schema.json >/dev/null` (proposed; not run here).
- **Vision clause:** V2 (local-first, no data-collection machinery) and V1.
- **Trade-off:** A columnar export duplicates data on disk; keep it derived and
  checksum-gated, never a second source of truth.
- **Confidence:** **HIGH** — README verified; the fit is inferred from our
  Python-only engine.

### C8-13 — htmx

- **Repo URL:** `https://github.com/bigskysoftware/htmx`
- **What it does:** Declarative HTML attributes (`hx-post`, `hx-swap`) for AJAX,
  CSS transitions, WebSockets and SSE; verified README states ~14 KB min+gzip,
  dependency-free and extendable. Note: the fetched README shows a `2.0.11`
  script tag while the slice's mechanism field records `4.0.2` on the `next`
  branch — versions disagree, so no version is claimed here.
- **Superior mechanism:** Behaviour lives in markup as a hypermedia contract;
  the server returns the next fragment. Progressive enhancement is the default,
  so the no-JS path is a real page, not a stub.
- **Our gap:** Our `data-hux-*` attributes are close in spirit but require the
  JS runtime to mount, and we have no documented no-JS fallback for each
  primitive. The published site is enhanced by Material JS without a contract.
- **Concrete code task (exact target path):** Add
  `docs/how-to/declarative-behaviour.md` (new) specifying the `data-hux-*`
  contract and its static fallback, plus
  `engine/tests/js/no-js-fallback.test.mjs` (new) asserting each primitive
  degrades to readable static content when no DOM adapter is injected.
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V5 ("No recipes being re-used and recycled" — we study the
  pattern, not copy the library) and V4.
- **Trade-off:** Hypermedia swaps suit document sites better than rich local
  state; our engine keeps pure injectable primitives instead.
- **Confidence:** **MEDIUM** — README verified; version conflict recorded
  honestly, so this is a pattern reference only.

### C8-14 — Realm JS

- **Repo URL:** `https://github.com/realm/realm-js`
- **What it does:** Apache-2.0 mobile-first object database for React Native,
  Node and Electron; verified README describes live queryable objects and
  optional Atlas Device Sync. **Two warnings on the page:** Device Sync and the
  SDKs were deprecated (Sept 2024), and npm install sends anonymised
  analytics unless `REALM_DISABLE_ANALYTICS` is set.
- **Superior mechanism:** The *local-first model* — writes go to an on-device
  object graph first, with synchronisation as an optional, explicitly separate
  layer. That separation is the architectural lesson.
- **Our gap:** `storage.js` is a correct but minimal synchronous K/V adapter
  with no change notification and no schema; a consumer cannot observe a
  committed write deterministically.
- **Concrete code task (exact target path):** Add
  `engine/js/adapters/storage-change.js` (new) wrapping `createStorage()` with
  an injectable, synchronously ordered change listener; tests in
  `engine/tests/js/storage-change.test.mjs` (new). Do **not** adopt the Realm
  SDK: deprecated sync and default egress fail the V2 test.
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V2 (anti-surveillance — explicit rejection of default
  egress) and V6 (learn from a deprecation instead of repeating it).
- **Trade-off:** A listener adds surface area to an intentionally tiny adapter;
  keep it opt-in.
- **Confidence:** **MEDIUM** — README verified including both warnings.

### C8-15 — React Native for Web

- **Repo URL:** `https://github.com/necolas/react-native-web`
- **What it does:** MIT cross-platform React UI packages; verified README (a
  development monorepo) maps one React component API onto web DOM primitives.
- **Superior mechanism:** One *port contract* — the same named component and
  props compile to each platform's primitives, so cross-platform consistency is
  enforced by the API rather than by discipline.
- **Our gap:** `engine/js/adapters/dom.js` is our only adapter. There is no
  declared port boundary, so a future non-DOM host would have to guess which
  primitives are supported.
- **Concrete code task (exact target path):** Add `engine/js/adapters/port.js`
  (new): a frozen registry of port names → mount functions with an explicit
  unsupported-port error and no silent fallback; tests in
  `engine/tests/js/port.test.mjs` (new).
- **Acceptance command:** `just engine-verify-js` (proposed; not run here).
- **Vision clause:** V3 (open source at every layer) and V7 (complexity
  justified by a real cross-platform need).
- **Trade-off:** A registry is ceremony until a second host actually exists;
  add it only alongside a named consumer.
- **Confidence:** **MEDIUM** — repository verified at README level; the
  cross-platform mapping itself is well established but not re-audited in source.

### C8-16 — PWA Asset Generator (evidence-only)

- **Repo URL:** `https://github.com/elegantapp/pwa-asset-generator`
- **What it does:** **Not web-fetched.** Slice-8 `summary`: "Automatically
  generates PWA icons and splash screens."
- **Superior mechanism:** From the slice summary only — one source image is
  expanded at build time into the complete, correctly sized icon/splash set —
  the asset matrix is generated, not hand-maintained.
- **Our gap:** `mkdocs.yml` declares no icons and no manifest; even a correct
  service worker (C8-01) would produce an installability gap without them.
- **Concrete code task (exact target path):** Add
  `scripts/check_pwa_assets.py` (new) that verifies every icon declared in
  `site/manifest.webmanifest` exists and matches its declared dimensions;
  acceptance data in `evidence/pwa-assets.json` (new). Do not pin the generator
  before an ADR authorises a new build dependency.
- **Acceptance command:** `python3 scripts/check_pwa_assets.py --site-dir site --manifest evidence/pwa-assets.json` (proposed; not run here).
- **Vision clause:** V4 and V6.
- **Trade-off:** Generated splash screens can drift from the human-authored
  visual system; keep one source and one family.
- **Confidence:** **MEDIUM-LOW** — evidence-slice summary only; no README
  verification, so this is a lead to check, not a ratified recommendation.

## 6. Cross-cutting observation for the architect

The single highest-leverage pattern across this slice is **a declarative,
versioned artifact checked by a small local verifier** — a Workbox config and
manifest (C8-01), an ICU catalog (C8-02), a token projection (C8-03), a carbon
manifest with its model version (C8-04/05), a WARC plus index (C8-11), a byte
budget (C8-08/09/10). That matches our existing shape: `tokens.json` →
`render_tokens.py` → `tokens.css`, and `evidence/*.sha256` as a before/after
diff. The gap is not a missing framework; it is that we have not yet declared
the same contract for offline, locale, bandwidth, impact and archive. Every
task above is deliberately stdlib-only, injectable and off the gate, so it can
be reviewed before it is allowed to influence a verdict.
