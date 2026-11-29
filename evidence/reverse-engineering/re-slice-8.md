<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# RE-8 — durability reverse engineering of slice 8 (118 repos)

**Date:** 2026-11-29. **Recorder:** REVERSE-ENGINEERING AGENT RE-8, custom recipe
*durability reverse engineer* — mechanisms that keep software usable offline,
across platforms and long after a vendor changes.

**Status:** `NOT PROVEN — advisory evidence, not a gate, not a conformance,
outcome, build or certification claim`. **Cost: 0.** This note writes no code,
performs no git operation, uses no credential, changes no corpus/canon file,
advances no gate and vendors no source. Every "integration task" below is a
*proposal for a later, human-approved change*; the code shape is an interface
sketch, not an implementation. No repository was cloned and no upstream code
was copied.

## 1. Method and honest count

- Candidate universe: `evidence/research-slice-8.json` — `slice: 8`, `count: 118`.
  Every **Repo URL** in §4 is copied verbatim from that file's `links` map (the
  canonical `url` field, where it differs in case from the map key). No URL, no
  feature and no capability was invented.
- **URL fetched** is the exact URL passed to `webfetch` on 2026-11-29. Twenty-one
  (`21`) distinct real repositories were fetched successfully, exceeding the
  required 14. Seven homepages were fetched as `https://github.com/OWNER/REPO`
  (`format: markdown`); fourteen were fetched as
  `https://raw.githubusercontent.com/OWNER/REPO/HEAD/README.md`
  (`format: text`) to obtain quotable README lines.
- One fetch failed honestly: `https://raw.githubusercontent.com/webrecorder/pywb/HEAD/README.md`
  returned `404` (that repo's readme is `README.rst`, visible in the file
  listing). RE8-11 therefore records the successful homepage fetch instead;
  its quote comes from the rendered README on that page.
- `https://raw.githubusercontent.com/neondatabase/electric/HEAD/README.md`
  returned content whose badges and links point at `electric-sql/electric`.
  The row names the slice URL and records this redirect/rename observation
  rather than silently substituting a new repo.
- Excluded on purpose: paid/cloud-only services, hosted analytics or telemetry,
  account-gated products, and any mechanism whose durability depends on a
  vendor's continuing API. Where a verified repo has a licence or maturity
  caveat (AGPL-3.0, GPL-3.0, pre-draft, beta, Unicode Terms of Use, a tool that
  downloads an SDK from a vendor server), the caveat is stated in the row.
  "Superior" always means *superior to our current shell on the named axis*, not
  universally best. Each row names what we give up.

## 2. Baseline: the three files every "gap" refers to

Read in full before any row was written:

- `mkdocs.yml` — MkDocs NG 1.11.3 + Material 9.8.2, `docs_dir: .`, a zero-rewrite
  corpus contract, `theme.locale: en`, one palette, one local `search` plugin
  with `lang: en`, `exclude_docs` hiding `/evidence/`, and `extra` fields for
  pinned versions and integrity. There is no web app manifest link, no service
  worker registration, no RTL/multi-locale declaration, no precompression
  contract, no durable archive/export path and no font-durability policy.
- `scripts/hux_pwa.py` — stdlib-only generator. `_local_pages()` collects only
  `SUFFIXES = (".html", ".htm")` through a strict `_LOCAL_URL` regex;
  `_manifest()` emits a fixed field set with `x-hux-status`; `_worker()` emits a
  cache-only SW with a fixed `CACHE_NAME = "hux-offline-v1"` and **no network
  fallback by design**. It has no refresh prompt, no byte budget, no font/media
  precache, no export of source bytes and no energy-model reference. Offline
  availability is *generated*, never proven.
- `engine/js/runtime.js` — import-safe `bootHux(root, options)` dispatcher over
  13 declarative `data-hux-*` behaviours with a fixed `STAMP`, injectable I/O
  adapters, and a `snapshot()`/`restore()` teardown. `mount()` calls
  `querySelectorAll('[data-hux]')` and mounts **all** matches eagerly; there is
  no deferred mount, no message formatter, no sync checkpoint, no
  durable-preference primitive and no cross-target port contract.

## 3. Vision clause key (verbatim anchors, `HUMANUXUI Vision.md`)

| ID | Verbatim anchor |
| --- | --- |
| V1 | "bring together best case practices in the industry regarding UX and UI" |
| V2 | "most of the internet is switching towards making websites, social media platforms, apps, and everything in between optimised for AI to collect and use data" |
| V3 | "an open source GitHub repo that is helping designers bring the newest technologies and open source tools" |
| V4 | "the most important emphasis is that the outcomes of those designs are designed for humans" |
| V5 | "No recipes being re-used and recycled" |
| V6 | "What's been done well before needs to be 100x improved. What's been done badly before has to be a lesson that we have learned from and we don't make the same mistakes again" |
| V7 | "elegant, intelligent, creative, unseen-before solutions" |
| V8 | "challenge dogma and standards by switching things to a new dimension of UX and UI thinking and execution" |
| V9 | "design for humans first, with modern open-source technology serving that goal — never the reverse" |

## 4. Innovations (19)

### RE8-01 — vite-plugin-pwa (PWA / offline)

- **Repo URL:** `https://github.com/vite-pwa/vite-plugin-pwa`
- **URL fetched:** `https://github.com/vite-pwa/vite-plugin-pwa`
- **Specific mechanism:** Offline is a *build artifact with a declared caching
  strategy*. One config yields both a manifest and a generated service worker;
  a "new content available" prompt hands the byte swap to the human instead of
  doing it silently. Durable because the offline capability lives in the built
  output, not in a running vendor service. Trade-off accepted: Workbox is more
  moving parts than a pure static site — we take the *contract*, not the npm
  dependency.
- **Evidence quote (verbatim):** "🔌 **Offline Support**: generate service worker
  with offline support (via Workbox)" and "💬 **Prompt for new content**".
- **Gap:** `scripts/hux_pwa.py` generates the two artifacts but its
  `CACHE_NAME` is a fixed literal and the SW has no update prompt; `mkdocs.yml`
  never links a manifest from the built pages.
- **Concrete integration task (proposed):** In `scripts/hux_pwa.py`, extend
  `_manifest(urls)` to emit two extra fields `x-hux-cache-strategy: "cache-only"`
  and `x-hux-cache-name: CACHE_NAME`, and add a `--check` flag whose body calls
  `_local_pages()` a second time and exits 2 on any precache URL that is not a
  local file. In `docs/how-to/offline-shell.md` (new) document that no refresh
  prompt is implemented yet. No Workbox, no Vite, no new dependency.
- **Vision clause:** V2 (local reading, no data collection) and V4.
- **Confidence:** HIGH — README verified 2026-11-29; fit read from the full local file.

### RE8-02 — Electric: checkpointed local-first sync (offline / durability)

- **Repo URL:** `https://github.com/neondatabase/electric`
- **URL fetched:** `https://raw.githubusercontent.com/neondatabase/electric/HEAD/README.md`
- **Specific mechanism:** A *read-path* sync engine whose durability comes from
  a resumable offset: `Shapes` declare a partial-replication filter, and the
  client resumes from an offset rather than re-reading everything. The core
  protocol is a plain HTTP API, so a client can be replaced without replacing
  the server. Caveat recorded: the fetched README's own badges/links name
  `electric-sql/electric`; it also warns its LiveDashboard is unauthenticated.
  We port only the offset + filter contract, never a server or a credential.
- **Evidence quote (verbatim):** "Specifically, Electric is a read-path sync
  engine for Postgres. It syncs data out of Postgres into ... anything you like."
  and "`curl -i 'http://localhost:3000/v1/shape?table=foo&offset=-1'`".
- **Gap:** `engine/js/runtime.js`'s `merge` case passes `base`, `updates` and
  `clock` but has no source identity or resume token, so a merge cannot be
  replayed after an interruption. `scripts/hux_pwa.py` caches whole pages with
  no partial-state notion.
- **Concrete integration task (proposed):** In `engine/js/primitives/mergeable-state.js`,
  accept additional option names `origin` and `checkpoint` and echo both into
  the primitive's result object; in `engine/js/runtime.js`'s `argsFor()` `case 'merge'`,
  add `origin: pick(options.origin, attrs.origin)` and
  `checkpoint: asNumberish(...)` alongside the existing three fields. Storage
  stays behind the existing `adapters/storage.js` port. No Postgres, no network.
- **Vision clause:** V3 and V6 (a lesson learned from sync engines that lock you in).
- **Confidence:** MEDIUM — README verified, but the rename/redirect and the
  "Beta" badge are recorded; only the contract is proposed.

### RE8-03 — vue-i18n (i18n / durable message catalogs)

- **Repo URL:** `https://github.com/intlify/vue-i18n`
- **URL fetched:** `https://github.com/intlify/vue-i18n`
- **Specific mechanism:** Separates the *message compiler* from the runtime
  (`@intlify/message-compiler`) and ships a reduced build (`petite-vue-i18n`),
  so catalogs can be compiled once and interpreted without a full framework.
  Durability comes from the compiled message form, not from a translation
  service. Caveat: README notes a mistaken deprecation of v11 and v8 EOL — a
  reason to own the catalog locally.
- **Evidence quote (verbatim):** "Internationalization plugin for Vue.js" and
  the package table row "`petite-vue-i18n`".
- **Gap:** `mkdocs.yml` fixes `theme.locale: en` and `search.lang: en` with no
  alternate locale declared; `engine/js/runtime.js`'s `locale` case forwards
  `strings` but never formats a plural or select message.
- **Concrete integration task (proposed):** In `engine/js/primitives/locale-readiness.js`,
  add an injected `format` function to the accepted options and call it only
  when supplied, leaving the current behaviour unchanged when absent. In
  `engine/js/runtime.js`'s `argsFor()` `case 'locale'`, add
  `format: pick(options.format)`. In `mkdocs.yml`, add an `extra.locales`
  declaration listing only locally available catalogs; do not add a CDN script.
- **Vision clause:** V3, V4 and V9.
- **Confidence:** HIGH — README verified; the runtime gap read from source.

### RE8-04 — cldr-json (durable, versioned locale data)

- **Repo URL:** `https://github.com/unicode-org/cldr-json`
- **URL fetched:** `https://github.com/unicode-org/cldr-json`
- **Specific mechanism:** Locale data is *generated*, *status-gated* and
  *package-split*, with tagged releases and a single ZIP snapshot. A consumer
  can pin one release and read it forever without calling a service. Caveat:
  the data is governed by Unicode Terms of Use, not a permissive code licence;
  cite, do not copy wholesale.
- **Evidence quote (verbatim):** "This JSON data is generated using only data
  that has achieved `draft=\"contributed\"` or `draft=\"approved\"` status in the
  CLDR." and "As of v38, all JSON data is contained in this single repository."
- **Gap:** `engine/js/runtime.js` has no source for plural/direction rules;
  `mkdocs.yml` declares one locale with no data provenance field.
- **Concrete integration task (proposed):** Add `docs/locale-data-provenance.md`
  (new) recording the *names* of the relevant CLDR packages and the pinned
  release, with no vendored JSON. Add to `mkdocs.yml` `extra.locale_data:
  "cldr-json, release pinned by doc; Unicode Terms of Use"`. Add
  `scripts/hux_locale_check.py` (new) that reads only a declared local JSON
  subset and prints a status line carrying the existing STAMP vocabulary.
- **Vision clause:** V1 and V6.
- **Confidence:** HIGH — README verified; the caveat is quoted from the same page.

### RE8-05 — WriteFreely (RTL / non-Latin durability)

- **Repo URL:** `https://github.com/writefreely/writefreely`
- **URL fetched:** `https://raw.githubusercontent.com/writefreely/writefreely/HEAD/README.md`
- **Specific mechanism:** Treats right-to-left and non-Latin scripts as a
  first-class publishing capability, not a plugin, and deploys as a **static
  binary on any platform and architecture Go supports** with built-in SQLite.
  Durability = plain content + one portable binary + federation, with a
  self-host path. Caveat: AGPL-3.0 and a hosted service (Write.as) exist; we
  take only the self-hosted contract.
- **Evidence quote (verbatim):** "Blog elements are localized in 20+ languages,
  and WriteFreely includes first-class support for non-Latin and right-to-left
  (RTL) script languages." and "WriteFreely deploys as a static binary on any
  platform and architecture that Go supports."
- **Gap:** `mkdocs.yml` has a single `theme.locale: en` and one palette; there
  is no `dir` declaration. `engine/js/runtime.js`'s `locale` case takes a `css`
  and a `markup` option but never sets a document direction.
- **Concrete integration task (proposed):** In `engine/js/primitives/locale-readiness.js`,
  accept `direction: 'ltr' | 'rtl'` and set `dir` only on the mount root, never
  globally; in `engine/js/runtime.js`'s `argsFor()` `case 'locale'`, add
  `direction: pick(options.direction, attrs.direction)`. In `mkdocs.yml`, add an
  `extra.rtl_status: "not implemented in the theme — primitive-level only"` note
  rather than claiming theme RTL support.
- **Vision clause:** V4 and V8.
- **Confidence:** HIGH — README verified; direction handling scoped to the primitive.

### RE8-06 — Impact Framework (carbon estimation vocabulary)

- **Repo URL:** `https://github.com/Green-Software-Foundation/if`
- **URL fetched:** `https://github.com/Green-Software-Foundation/if`
- **Specific mechanism:** A manifest describes the application; a pipeline of
  plugins produces a structured output. The durable idea is *provenance of a
  number*: a model and its declared parameters travel with the estimate, so two
  figures are comparable only inside the same model. There is an optional local
  API server; it is not required.
- **Evidence quote (verbatim):** "**IF** is a framework to **M**odel,
  **M**easure, si**M**ulate and **M**onitor the environmental impacts of software"
  and "Every environment requires a different plugin of measurement, and there
  is no single solution you can use to calculate the environmental impacts for
  all components across all environments."
- **Gap:** `scripts/hux_energy.py` already carries model name/version (honest
  partial incorporation), but `scripts/hux_pwa.py`'s generated manifest carries
  no pointer to that model, so an offline artifact's byte count has no stated
  estimation context.
- **Concrete integration task (proposed):** In `scripts/hux_pwa.py`'s
  `_manifest(urls)`, add `x-hux-energy-model-ref: "scripts/hux_energy.py"`
  and `x-hux-energy-model-status: "estimate, not measurement"` — names and
  status only, no numbers asserted. Do not invoke `if-run`, npm or Docker.
  Note in `docs/how-to/offline-shell.md` that this is a reference, not a claim.
- **Vision clause:** V6 and V9.
- **Confidence:** HIGH — README verified; the sibling incorporation in
  `scripts/hux_energy.py` was read locally.

### RE8-07 — SCI for OpenTelemetry (carbon vocabulary, pre-draft)

- **Repo URL:** `https://github.com/Green-Software-Foundation/sci-otel`
- **URL fetched:** `https://github.com/Green-Software-Foundation/sci-otel`
- **Specific mechanism:** Names the four parts of the SCI formula explicitly —
  energy, intensity, embodied carbon and a functional unit — and works by
  assembly consensus before ratification. The durable idea is the *shape of the
  statement*, not a standard claim. Caveat recorded verbatim: **Pre-Draft**,
  nothing stable.
- **Evidence quote (verbatim):** "`SCI = ((E × I) + M) per R`" and
  "**Status: Pre-Draft.** ... Nothing in this repository should be treated as
  stable."
- **Gap:** `scripts/hux_energy.py` derives carbon from a byte proxy with one
  intensity constant and has no `R` (functional unit) field; `engine/js/runtime.js`
  has no vocabulary for it at all.
- **Concrete integration task (proposed):** In `scripts/hux_energy.py`, add an
  optional `--functional-unit` (default `"unspecified"`) and emit separate
  labelled fields `energy_proxy_j`, `intensity_assumed_g_per_kwh`,
  `embodied_proxy_g` and `functional_unit` while retaining the existing
  `estimate_not_measurement` field. Do **not** name the output "SCI". Add a
  comment that the pre-draft vocabulary is an inspiration, not a conformance.
- **Vision clause:** V1 and V6.
- **Confidence:** MEDIUM — README verified; standard is pre-draft, so no
  conformance language is used anywhere in this row.

### RE8-08 — vanilla-lazyload (low bandwidth / offline retry)

- **Repo URL:** `https://github.com/verlok/vanilla-lazyload`
- **URL fetched:** `https://github.com/verlok/vanilla-lazyload`
- **Specific mechanism:** Defers below-the-fold media with `data-*` placeholders,
  delegates to native lazy loading where supported, reserves space to avoid
  layout shift, and retries after connectivity returns. Durability = a 2.4 kB
  script that fails gracefully and needs no service. Trade-off: a JS observer
  where native support is absent.
- **Evidence quote (verbatim):** "LazyLoad is a lightweight (2.4 kB) and
  flexible script that **speeds up your web application** by deferring the
  loading of your below-the-fold images" and "NOTE: if the error was generated
  by a network down (navigator if temporarily offline), vanilla-lazyload will
  try and load the images again when the network becomes available again."
- **Gap:** `mkdocs.yml` has no lazy-media path; `scripts/hux_pwa.py` precaches
  every local HTML page with no notion of deferred content;
  `engine/js/runtime.js` mounts all `[data-hux]` nodes eagerly.
- **Concrete integration task (proposed):** Add `engine/js/primitives/deferred-media.js`
  (new) following the existing primitive signature `(args) => ({ result, element })`
  and using only `IntersectionObserver` when available with a no-observer
  fallback that leaves the original attributes untouched. Register it in
  `engine/js/runtime.js`: add `deferred: 'deferred'` to `BEHAVIOURS`, a
  `mountDeferredMedia` entry in `DEFAULT_MOUNTS`, and a `case 'deferred'` in
  `argsFor()` with `selector: pick(options.selector, attrs.selector)`.
- **Vision clause:** V4, V6 and V9 (no dependency on an image CDN).
- **Confidence:** HIGH — README verified; primitive contract read locally.

### RE8-09 — Turbo (low bandwidth / less custom JS)

- **Repo URL:** `https://github.com/hotwired/turbo`
- **URL fetched:** `https://raw.githubusercontent.com/hotwired/turbo/HEAD/README.md`
- **Specific mechanism:** Sends HTML over the wire; frames are independent
  contexts that "can be lazily loaded", so a small document can defer whole
  regions without a client router. Durability = the transport is plain HTML and
  degradation is a normal link.
- **Evidence quote (verbatim):** "Turbo Frames decompose pages into independent
  contexts, which scope navigation and can be lazily loaded." and "It's all
  done by sending HTML over the wire."
- **Gap:** `engine/js/runtime.js`'s `mount()` eagerly mounts every match from
  one `querySelectorAll`; there is no way to declare that a subtree should be
  mounted only when reached. `mkdocs.yml` has no section-level laziness.
- **Concrete integration task (proposed):** In `engine/js/runtime.js`'s `mount()`,
  before `mountFn(args)`, skip elements whose attributes contain
  `defer: true` (reuse existing `asBool(attrs.defer)`), and keep them in a
  separate `deferred` array for a later `mountDeferred()` method on the returned
  `api`. This preserves `destroy()`/`restore()` symmetry because skipped nodes
  were never snapshotted. Document it as primitive-level, not theme-level.
- **Vision clause:** V5 ("No recipes being re-used and recycled") and V9.
- **Confidence:** HIGH — README verified; exact insertion point read locally.

### RE8-10 — expressjs/compression (low bandwidth / honest negotiation)

- **Repo URL:** `https://github.com/expressjs/compression`
- **URL fetched:** `https://raw.githubusercontent.com/expressjs/compression/HEAD/README.md`
- **Specific mechanism:** Content negotiation with three codings (deflate,
  gzip, br), a size threshold, and an explicit refusal to transform responses
  marked `Cache-Control: no-transform`. The durable idea is *respect the
  sender's no-transform contract* plus a declared threshold — not a hosted
  optimisation service. We port the contract as static-file metadata; no
  server middleware is added.
- **Evidence quote (verbatim):** "This middleware will never compress responses
  that include a `Cache-Control` header with the `no-transform` directive, as
  compressing will transform the body." and "The following compression codings
  are supported:" with the list "deflate", "gzip", "br (brotli)".
- **Gap:** `scripts/hux_pwa.py`'s `_local_pages()` selects by suffix only and
  the manifest records no byte budget; `mkdocs.yml` declares no precompression
  or `no-transform` policy.
- **Concrete integration task (proposed):** In `scripts/hux_pwa.py`, add
  `--max-precache-bytes` (default 0 = unlimited) and have `_local_pages()`
  additionally stat each file and skip one that exceeds the limit; add
  `x-hux-precache-bytes: <sum>` to `_manifest(urls)`. Add an `extra.compression`
  note in `mkdocs.yml` recording that the static host's negotiation is outside
  this repo's control and must not transform archived bytes.
- **Vision clause:** V6 and V9.
- **Confidence:** HIGH — README verified; standard-library `stat()` only.

### RE8-11 — pywb (durable archives / replay)

- **Repo URL:** `https://github.com/webrecorder/pywb`
- **URL fetched:** `https://github.com/webrecorder/pywb`
- **Specific mechanism:** WARC-based web archiving with a *pluggable rewriting
  system*, standalone Warcserver/Recorder/Rewriter components, Memento
  aggregation with fallback chains, and a client-side rewriting subsystem.
  Durability = stored bytes plus an explicit rewrite layer (the archive is
  replayable after the original site changes). Caveat: GPL-3.0; port the
  mechanism, vendor nothing. Recorded fetch failure is in §1.
- **Evidence quote (verbatim):** "**pywb** is a Python 3 web archiving toolkit
  for replaying web archives large and small as accurately as possible." and
  "Flexible rewriting system with pluggable rewriters for different
  content-types."
- **Gap:** `scripts/hux_pwa.py` writes a precache list but no checksummed
  snapshot of the source bytes; `mkdocs.yml`'s zero-rewrite contract is proved
  by an ad-hoc manifest diff, not by a committed archive manifest.
- **Concrete integration task (proposed):** Add `scripts/hux_archive_manifest.py`
  (new, stdlib-only) that walks a declared site directory and emits a JSONL
  sidecar of `{path, sha256, bytes}` into `evidence/archive/archive-manifest.jsonl`
  with the same STAMP vocabulary; never fetch a URL, never rewrite a byte.
  Reference the sidecar from `docs/how-to/offline-shell.md`. Do not import pywb.
- **Vision clause:** V2 (resist a web that changes or disappears) and V6.
- **Confidence:** MEDIUM — homepage README verified; GPL-3.0 and the raw-README
  404 are recorded, so only the mechanism is proposed.

### RE8-12 — PeerTube (durable distribution / no vendor lock-in)

- **Repo URL:** `https://github.com/Chocobozzz/PeerTube`
- **URL fetched:** `https://raw.githubusercontent.com/Chocobozzz/PeerTube/HEAD/README.md`
- **Specific mechanism:** Many small federated instances interoperate; visitors
  share load with P2P WebRTC and instances cache one another's media. Content
  remains reachable when any single host disappears. Caveat: AGPL-3.0.
- **Evidence quote (verbatim):** "Be part of a network of multiple small
  federated, interoperable video hosting providers. Follow video creators and
  create videos. No vendor lock-in. All on a platform that is community-owned
  and ad-free." and "In addition to visitors using P2P with WebRTC to share the
  load among them, instances can help each other by caching one another's
  videos."
- **Gap:** `mkdocs.yml` publishes to one `site_url`; `scripts/hux_pwa.py`'s
  manifest has no portability field, so a reader cannot tell that the corpus
  is readable from any copy of the bytes.
- **Concrete integration task (proposed):** In `scripts/hux_pwa.py`'s
  `_manifest(urls)`, add `x-hux-portable: true` and
  `x-hux-source-url: "https://nedaktov-ops.github.io/HUMANUXUI/"`; keep
  `start_url` and `scope` relative so the same manifest works from a local
  directory or a mirror. Document the mirror path in `docs/how-to/offline-shell.md`.
- **Vision clause:** V2, V3 and V4.
- **Confidence:** MEDIUM — README verified; federation mechanism is cited as
  design inspiration, not replicated (no P2P code proposed).

### RE8-13 — system-font-css (durable typography / zero font bytes)

- **Repo URL:** `https://github.com/csstools/system-font-css`
- **URL fetched:** `https://raw.githubusercontent.com/csstools/system-font-css/HEAD/README.md`
- **Specific mechanism:** `@font-face` rules pointing at `local()` system fonts
  across OS generations, so rendering needs **no downloaded font file** and no
  font vendor. The fallback chain is enumerated per OS, which is the durable
  part.
- **Evidence quote (verbatim):** "System Font CSS is set of `@font-face` rules
  that let you use the native system font of the OS running the browser." and
  "`system-font.css` offers eight variations of the `system-ui` font family".
- **Gap:** `mkdocs.yml`'s Material theme supplies its own font loading;
  `scripts/hux_pwa.py` precaches no font assets; `engine/tokens/tokens.css` has
  no declared UI font stack token.
- **Concrete integration task (proposed):** In `engine/tokens/render_tokens.py`,
  add a `--font-stack system-ui` option that emits one
  `--hux-font-ui: system-ui, "Segoe UI", Tahoma, sans-serif;` declaration into
  the generated `engine/tokens/tokens.css`; regenerate by the existing documented
  command only after approval. Add an `extra.font_policy` note in `mkdocs.yml`
  stating that no web-font CDN is used. Never hand-edit the generated file.
- **Vision clause:** V9 and V6.
- **Confidence:** HIGH — README verified; generator path confirmed locally.

### RE8-14 — google/fonts (self-hostable, license-labelled font data)

- **Repo URL:** `https://github.com/google/fonts`
- **URL fetched:** `https://raw.githubusercontent.com/google/fonts/HEAD/README.md`
- **Specific mechanism:** Every top-level directory is a licence boundary, every
  family directory carries `METADATA.pb` and a description, and the whole
  collection is downloadable as a ZIP snapshot or synced incrementally with git.
  Durability = redistributable files with per-family licence and metadata,
  independent of the serving site. Caveat: SIL OFL reserved-font-name clauses
  must be respected per family.
- **Evidence quote (verbatim):** "Since all the fonts available here are
  licensed with permission to redistribute, subject to the license terms, you
  can self-host" and "Each font family directory contains the appropriate
  license file for the fonts in that directory."
- **Gap:** `scripts/hux_pwa.py`'s `SUFFIXES` admits only `.html`/`.htm`, so any
  locally self-hosted font would never be precached and the offline shell would
  silently fall back.
- **Concrete integration task (proposed):** In `scripts/hux_pwa.py`, change
  `SUFFIXES` to `(".html", ".htm", ".woff2")` **only** when the file lives under
  a declared local directory (`_LOCAL_URL` validation remains unchanged), and
  add `x-hux-font-policy: "self-hosted, per-family licence"` to `_manifest()`.
  Add a `docs/how-to/offline-shell.md` note that no font is currently bundled.
- **Vision clause:** V3 and V4.
- **Confidence:** HIGH — README verified; change is confined to a constant and a field.

### RE8-15 — ODK Central (offline field data / open protocols)

- **Repo URL:** `https://github.com/getodk/central`
- **URL fetched:** `https://raw.githubusercontent.com/getodk/central/HEAD/README.md`
- **Specific mechanism:** A self-hosted server that stores form definitions and
  accepts submissions over the **OpenRosa** protocol, with REST and OData APIs
  alongside it. Field clients can work disconnected and upload later because
  the wire contract is open and documented. Caveat: Apache-2.0 but requires
  Docker/Postgres; we take the store-and-forward contract only.
- **Evidence quote (verbatim):** "Central is the [ODK](https://getodk.org/)
  server. It manages user accounts and permissions, stores Form definitions,
  and allows data collection clients like ODK Collect to connect to it for Form
  download and Submission upload." and "extensible with new features and
  functionality both directly in the software and with the use of our REST,
  OpenRosa, and OData programmatic APIs."
- **Gap:** `engine/js/runtime.js`'s `verified-completion` behaviour accepts
  injected `write`/`readBack` hooks but has no queue for a write that failed
  offline; `scripts/hux_pwa.py` deliberately has no network fallback and no way
  to record a deferred write.
- **Concrete integration task (proposed):** Add `engine/js/primitives/offline-submission.js`
  (new) whose result records `queued`, `flushed` and `failed` counts and which
  calls only injected `write`/`flush` functions — no fetch. Wire it into
  `engine/js/runtime.js` with a `submission: 'submission'` key, a
  `DEFAULT_MOUNTS` entry and a `case 'submission'` in `argsFor()` exposing
  `write`, `flush` and `storageKey`. Keep the SW cache-only.
- **Vision clause:** V4 and V6.
- **Confidence:** HIGH — README verified; no server component proposed.

### RE8-16 — Logseq (durable plain files)

- **Repo URL:** `https://github.com/logseq/logseq`
- **URL fetched:** `https://raw.githubusercontent.com/logseq/logseq/HEAD/README.md`
- **Specific mechanism:** Knowledge survives the app because notes are Markdown
  and Org-mode files, with git-based sync and export; the README explicitly
  names *longevity* and *user control*. Caveat recorded honestly: the newer DB
  version is beta, RTC is alpha and the README itself warns "data loss is
  possible" — a lesson in why the plain-file path is the durable one.
- **Evidence quote (verbatim):** "It focuses on **privacy**, **longevity**, and
  [**user control**]" and "with support for multiple file formats, including
  **Markdown** and **Org-mode**".
- **Gap:** The corpus is already verbatim files, but `scripts/hux_pwa.py`
  produces only a precache list; there is no portable, checksummed export of
  those same bytes outside the generated site. `mkdocs.yml`'s zero-rewrite
  contract is a build promise, not an export artifact.
- **Concrete integration task (proposed):** Extend `scripts/manifest.py` (existing)
  with an optional `--export-dir` that hard-links or copies the declared corpus
  files unchanged and writes a sibling checksum index; leave `scripts/hux_pwa.py`
  untouched. Add `docs/how-to/offline-shell.md` instructions for re-reading the
  export with no builder installed. No git command is run by the script.
- **Vision clause:** V2, V6 and V9.
- **Confidence:** HIGH — README verified, including the beta/data-loss caveat;
  target script confirmed locally.

### RE8-17 — Delta Chat Desktop (cross-platform adapters / local data)

- **Repo URL:** `https://github.com/deltachat/deltachat-desktop`
- **URL fetched:** `https://raw.githubusercontent.com/deltachat/deltachat-desktop/HEAD/README.md`
- **Specific mechanism:** One frontend consumed by several targets (Electron,
  an experimental browser edition, and a WIP Tauri edition that consumes the
  frontend through a **pinned upstream submodule**), with each account stored as
  a local SQLite file. Durability = a pinned interface between a stable core
  and interchangeable shells. Caveat: GPL-3.0-or-later.
- **Evidence quote (verbatim):** "There is a third, **WIP** edition based on
  [`Tauri`](https://tauri.app/) instead of Electron. It lives in its own
  repository — [deltachat-tauri](https://github.com/deltachat/deltachat-tauri) —
  and consumes this repository's frontend through a pinned `upstream/` submodule."
  and "Each database is a SQLite file that represents the account for a given
  email address."
- **Gap:** `engine/js/runtime.js` already injects `adapters`, but there is no
  documented port contract stating what a second host must implement;
  `scripts/hux_pwa.py` emits one web target with no target declaration.
- **Concrete integration task (proposed):** Add a "Port contract" section to
  `engine/js/README.md` (exists) naming exactly the injected options used by
  `bootHux` (`root`, `adapters`, `write`, `readBack`, `report`, `onDone`,
  `onDecision`, `storage`, `control`, `emit`) and stating that no host may
  import a DOM at module scope. Add `x-hux-targets: ["web-static", "local-file"]`
  to `scripts/hux_pwa.py`'s manifest. No new host is built.
- **Vision clause:** V3 and V8.
- **Confidence:** HIGH — README verified; the boot options were read from source.

### RE8-18 — Quasar (one codebase, many targets, offline docs)

- **Repo URL:** `https://github.com/quasarframework/quasar`
- **URL fetched:** `https://raw.githubusercontent.com/quasarframework/quasar/HEAD/README.md`
- **Specific mechanism:** A single codebase targets SPA, SSR, SSG, PWA, browser
  extensions, hybrid mobile and Electron; the README explicitly adds that its
  documentation and API are readable **offline** by a coding agent. Durability =
  the build target is a configuration choice, and the docs do not require a
  network. Caveat: MIT-licensed, but a real framework — we take the *target
  matrix* idea, not the dependency.
- **Evidence quote (verbatim):** "The cross-platform Vue.js framework: build
  high-performance, accessible Single Page Apps, SSR Apps, SSG Apps, PWAs,
  browser extensions, hybrid mobile apps and Electron apps, all from the same
  codebase, with documentation and API your AI coding agent reads offline."
- **Gap:** `mkdocs.yml` builds exactly one output shape; `engine/js/runtime.js`
  has no declared target matrix; `scripts/hux_pwa.py` assumes a directory of HTML
  and nothing else.
- **Concrete integration task (proposed):** Add `docs/target-matrix.md` (new)
  listing the single supported target (`static site + local file + generated
  offline shell`) and explicitly listing unsupported targets with reasons, so
  a future agent does not silently add one. Add one `extra.target_matrix` line
  to `mkdocs.yml` pointing at that page. No framework is introduced.
- **Vision clause:** V3, V5 and V9.
- **Confidence:** HIGH — README verified; the "reads offline" phrase is the
  durability signal, not an endorsement of the framework.

### RE8-19 — dark-mode (persistent user preference)

- **Repo URL:** `https://github.com/jaywcjlove/dark-mode`
- **URL fetched:** `https://raw.githubusercontent.com/jaywcjlove/dark-mode/HEAD/README.md`
- **Specific mechanism:** A custom element follows `prefers-color-scheme` by
  default but allows a *permanent, remembered* override, and emits named events
  on both the scheme change and the override change. Durability = the user's
  choice is stored locally and the host can react without polling. Caveat: the
  README's npm/CDN install path is excluded; only the behaviour is ported.
- **Evidence quote (verbatim):** "A custom element that allows you to easily put
  a Dark Mode 🌒 toggle. so you can initially adhere to your users' preferences
  according to `prefers-color-scheme`, but also allow them to (optionally
  permanently) override their system setting for just your site."
- **Gap:** `mkdocs.yml` declares one palette with no user override;
  `engine/js/runtime.js` has no preference-persistence behaviour even though an
  injectable `storage` option and `adapters/storage.js` already exist.
- **Concrete integration task (proposed):** Add `engine/js/primitives/theme-preference.js`
  (new) that reads an injected `storage` key, writes only on an explicit user
  action and returns `{ mode, persisted }`; register in `engine/js/runtime.js`
  with `theme: 'theme'` in `BEHAVIOURS`, a `DEFAULT_MOUNTS` entry and a
  `case 'theme'` in `argsFor()` exposing `storage` and `key`. Keep the generated
  stamp unchanged and do not add a CDN script to `mkdocs.yml`.
- **Vision clause:** V4 and V7.
- **Confidence:** HIGH — README verified; storage seam confirmed locally.

## 5. Cross-cutting observation (no claim of completion)

Most of the nineteen rows point at the *same* structural gap: our shell
generates artifacts but does not carry a machine-readable declaration of what
they guarantee (cache strategy, byte budget, locale/direction, energy model
reference, portability, export path). The cheapest durable move is therefore not
a new framework: it is to add explicit `x-hux-*` declaration fields to
`scripts/hux_pwa.py::_manifest()` and matching status notes to `mkdocs.yml`
`extra`, leaving `engine/js/runtime.js` untouched except where a behaviour is
genuinely missing. Every such change still needs a separate approved plan; this
note makes no claim that any of it was implemented, tested, built or shipped.
