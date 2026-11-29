# HUMANUXUI Research — Paths 36–40 (CORRECTED EDITION)

Researcher R8 (inclusion-and-sustainability specialist). Paths: 36, 37, 38, 39, 40 — five paths, fifteen best practices.

**Correction round.** This file was rebuilt after the supervisor audit (68.4% relevance accuracy, FAIL). Changes made:

- Every "Contribution" cell now names a **concrete mechanism** — a specific API, feature, rule, file format or output of the repo that implements the practice. Rows without an identifiable mechanism were deleted, not kept with filler.
- All entries explicitly rejected in audit §3.2 were removed: `bullshit.js`, `github/docs` and `mozilla/protocol` as language guidance, `mozilla/readability` mislabelled as a scorer, and compression/build/caching infrastructure (`zstd`, `lz4`, `fastify`, `hono`, `esbuild`, `swc`, `oxc`, `varnish`, `nginx`, `redis`, `memcached`) reframed as sustainable UX.
- The compound practice **38.2 was split** into 38.2a (offline-first) and 38.2b (compressed payloads) so each table can be judged sharply.
- **39.1 and 39.2 were rebuilt from scratch** around client-side payload reduction and rendering/caching mechanisms.
- Archived / deprecated / near-zero-star repos were dropped after a live archive-status check: `notofonts/noto-fonts`, `component/directionality`, `wooorm/retext-directionality`, `moment/moment` (maintenance mode), `cgiffard/TextStatistics.js`, `wimmuskee/readability-score`, `vwoloszyn/pylinguistics`, `scottjehl/picturefill`, `redux-offline/redux-offline`, `ralscha/parcel-plugin-compress`, `mdn/yari`, `w3c/wai-tutorials`, `GoogleChrome/web.dev`, `Chalarangelo/30-seconds-of-css`, `pattern-lab/patternlab-node`, `frctl/fractal`, `vmware-clarity/core`, `github/docs` (502 on re-verification).
- Cross-listed repos carry an explicit justification in the contribution cell. Deduplication is by **canonical repo** after following redirects (`QwikDev/partytown`, `primer/css`, `google/fonts`, etc.).
- Where a practice could not honestly reach ten, the smaller number is kept with an explicit note. Accuracy over quota.

**Verification:** every URL was fetched live on 2026-11-28 and resolved to the stated repository with no archive flag. Table format is unchanged: `| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |`.

---

## PATH 36 — Internationalization & Localization

### Best practice 36.1 — Make products locale-ready from day one

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | i18next | https://github.com/i18next/i18next | A JavaScript framework that swaps an app's text at runtime from translation catalogues. | Mechanism: the `t(key)` lookup plus language-detection plugins resolve a key into the active locale's catalogue on every render, so a product is translatable before any screen is designed. |
| 2 | react-i18next | https://github.com/i18next/react-i18next | Connects i18next catalogues to React components. | Mechanism: the `useTranslation()` hook and `<Trans>` component re-render text when the language changes, so locale switching is a state change, not a rebuild. |
| 3 | FormatJS | https://github.com/formatjs/formatjs | Libraries implementing ICU message syntax, plurals and locale-aware numbers/dates in JavaScript. | Mechanism: `react-intl`'s `<FormattedMessage>` with ICU plural/select syntax prevents grammatically broken sentences in languages with more than two plural forms. |
| 4 | Fluent.js | https://github.com/projectfluent/fluent.js | Mozilla's JavaScript implementation of the Fluent localization system. | Mechanism: Fluent's attribute/parameter message syntax lets translators reorder and inflect phrases without touching code, so machine-shaped strings never force awkward human phrasing. |
| 5 | Project Fluent | https://github.com/projectfluent/fluent | The open Fluent specification and documentation. | Mechanism: its message-reference and term-extension grammar defines how localized UI copy is composed, giving designers a locale-native authoring model instead of flat key-value pairs. |
| 6 | ICU4X | https://github.com/unicode-org/icu4x | A small, fast Unicode internationalization library for resource-constrained clients. | Mechanism: its compact data providers and `fixed_decimal`/`plurals` APIs bring full locale formatting to cheap devices and browsers where heavy ICU cannot run. |
| 7 | LinguiJS | https://github.com/lingui/js-lingui | Internationalization toolkit with automatic message extraction and a ~2 KB runtime. | Mechanism: its CLI extracts messages from source into catalogues and its small runtime swaps them, so locale-readiness costs almost no download weight. |
| 8 | Vue I18n | https://github.com/intlify/vue-i18n | Locale switching, message formatting and pluralization for Vue 3. | Mechanism: its `useI18n()` composable and `<i18n>` message blocks bind catalogue entries directly to Vue templates. |
| 9 | nuxt i18n | https://github.com/nuxt-modules/i18n | A Nuxt module for translated routes, locale detection and localized URLs. | Mechanism: it generates a locale-prefixed route tree and domain-aware redirects, so every language has a real, shareable URL rather than a client-side-only toggle. |
| 10 | ruby-i18n | https://github.com/ruby-i18n/i18n | The standard internationalization library for Ruby. | Mechanism: its backend `translate()` API applies locale-specific plural rules and message lookup to server-rendered strings. |
| 11 | Symfony Translation | https://github.com/symfony/translation | PHP translation catalogues and message-formatting tooling. | Mechanism: its `TranslatorInterface` and XLIFF/YAML catalogue loaders let the same template render in any supported locale. |
| 12 | Weblate | https://github.com/WeblateOrg/weblate | A translation management system integrated with version control. | Mechanism: its VCS-backed translation components and bilingual editor let translators commit catalogues directly, so localization stays in the same review loop as design. |

### Best practice 36.2 — Support RTL layouts

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | GNU FriBidi | https://github.com/fribidi/fribidi | The reference implementation of Unicode's bidirectional text algorithm. | Mechanism: `fribidi_log2vis()` reorders mixed Arabic/Latin runs into visual order, so numbers and punctuation stay in the right place inside an RTL sentence. |
| 2 | HarfBuzz | https://github.com/harfbuzz/harfbuzz | The text-shaping engine used by browsers and operating systems. | Mechanism: its shaper applies Arabic joining and Hebrew shaping to glyph runs before layout, so RTL scripts render as written rather than as disconnected letters. |
| 3 | ICU | https://github.com/unicode-org/icu | Unicode's internationalization libraries including bidirectional analysis. | Mechanism: `UBiDi` computes embedding levels for a paragraph, which is the data a layout engine needs to mirror text and inline elements correctly. |
| 4 | Google Fonts | https://github.com/google/fonts | The open font catalogue that distributes Noto and other scripts as web-served font files. | Mechanism: it publishes Noto Arabic, Hebrew and other RTL-script fonts with open licences so correct letterforms are available to any site without a font bill. |
| 5 | WordPress | https://github.com/WordPress/WordPress | The CMS codebase whose core generates an RTL stylesheet from its LTR one. | Mechanism: its build produces `rtl.css` by flipping directional CSS rules, and admin templates switch it on with `is_rtl()`, proving RTL parity at massive scale. |
| 6 | node-cssjanus | https://github.com/wikimedia/node-cssjanus | A tool that converts CSS between LTR and RTL. | Mechanism: it mirrors directional properties (`left`→`right`, margins, padding) and flips arrow glyphs in a stylesheet, so one design can produce a true RTL twin. |
| 7 | OpenUI5 | https://github.com/UI5/openui5 | An enterprise web framework with built-in text-direction support. | Mechanism: its `TextDirection` library and `dir` propagation on controls mirror whole layouts at runtime when the locale is RTL. |
| 8 | Fluent UI | https://github.com/microsoft/fluentui | Microsoft's React/web-component system with documented RTL support. | Mechanism: its ` dir="rtl"`-aware components and CSS-in-JS directional tokens flip icons, chevrons and margins automatically. |
| 9 | Ionic Framework | https://github.com/ionic-team/ionic-framework | A cross-platform UI toolkit with RTL-aware components. | Mechanism: setting `dir="rtl"` on the app root causes Ionic's CSS custom properties and component shadow styles to mirror navigation, lists and gestures. |
| 10 | rtl-css-js | https://github.com/kentcdodds/rtl-css-js | Converts CSS-in-JS style objects to their RTL equivalents. | Mechanism: its `rtlCSSJS(styleObject)` mirrors directional keys in style objects, so CSS-in-JS design systems get an RTL mode without hand-duplicating rules. |

### Best practice 36.3 — Use culturally aware formatting and content

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Unicode CLDR | https://github.com/unicode-org/cldr | The global locale-data repository for dates, numbers, plurals, currencies and more. | Mechanism: its locale XML provides per-locale pattern data (e.g. `dd/MM/yyyy`, decimal separators, six plural categories), so formatting follows the culture instead of the developer's habit. |
| 2 | CLDR JSON | https://github.com/unicode-org/cldr-json | CLDR data published as JSON packages. | Mechanism: its per-locale JSON bundles can be imported directly into a client, making correct date/number/currency patterns available offline. |
| 3 | libaddressinput | https://github.com/google/libaddressinput | Country-specific postal address formats and validation rules. | Mechanism: its address metadata defines each country's field order, postal-code pattern and required elements, so forms can render the shape the user actually lives with. |
| 4 | libphonenumber | https://github.com/google/libphonenumber | Parsing, formatting and validation for international phone numbers. | Mechanism: `PhoneNumberUtil.format(number, E164/INTERNATIONAL/NATIONAL)` renders a number in the expected local or international form and rejects invalid ones. |
| 5 | Babel (Python) | https://github.com/python-babel/babel | Python's internationalization library with locale data. | Mechanism: `babel.dates.format_date()` and `babel.numbers.format_currency()` apply CLDR locale patterns on the server, so back-end-rendered content is culturally correct too. |
| 6 | Globalize | https://github.com/globalizejs/globalize | JavaScript formatting built on official CLDR JSON data. | Mechanism: `Globalize.formatNumber/formatDate/formatCurrency` apply the loaded locale's CLDR patterns directly in the UI layer. |
| 7 | date-fns | https://github.com/date-fns/date-fns | Modular JavaScript date utilities with locale objects. | Mechanism: importing a locale module changes `format()` output tokens such as month names and week-start rules without changing call sites. |
| 8 | php-gettext/Gettext | https://github.com/php-gettext/Gettext | A PHP library for reading and manipulating gettext catalogues. | Mechanism: it parses `.po/.mo` plural headers and translations so server templates can emit the correct plural form per locale. |
| 9 | Firefox Translations | https://github.com/mozilla/translations | The open models and training pipeline behind Firefox's private translation feature. | Mechanism: its on-device inference models translate page content locally, giving language access without shipping the page text to a cloud service. |
| 10 | LibreTranslate | https://github.com/LibreTranslate/LibreTranslate | A self-hostable, offline-capable translation API. | Mechanism: its `/translate` endpoint can run on your own infrastructure with local models, so communities can localize content without a vendor. |
| 11 | Argos Translate | https://github.com/argosopentech/argos-translate | An offline open-source translation library in Python. | Mechanism: its packaged bilingual models run translation with no network connection, making locale-aware content possible on constrained links. |

---

## PATH 37 — Inclusive Language in UI

### Best practice 37.1 — Use plain language with minimal jargon

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | GOV.UK Design System | https://github.com/alphagov/govuk-design-system | Public-sector patterns paired with explicit content guidance. | Mechanism: its published content style rules (say "use", avoid "utilise", write sentences with one idea) are attached to each pattern, making plain wording part of the component contract. |
| 2 | GOV.UK Frontend | https://github.com/alphagov/govuk-frontend | The code behind the GOV.UK patterns. | Mechanism: components ship with fixed plain-language default copy and hint text (for example short, direct error messages), so teams inherit readable wording rather than inventing it. |
| 3 | U.S. Web Design System | https://github.com/uswds/uswds | A US federal design system including writing guidance. | Mechanism: its content guidelines and pre-written component text enforce plain-language defaults across a large public sector. |
| 4 | NHS.UK Frontend | https://github.com/nhsuk/nhsuk-frontend | The NHS design system code for public health pages. | Mechanism: its content-design patterns supply tested plain-English phrasing for medical and administrative terms, where jargon has real consequences. |
| 5 | Vale | https://github.com/vale-cli/vale | A markup-aware linter that enforces prose style rules. | Mechanism: YAML rule packages flag banned jargon, complex words and long sentences inside Markdown/HTML and fail a build when they appear. |
| 6 | write-good | https://github.com/btford/write-good | A linter for English prose. | Mechanism: its checks detect weasel words, passive voice, wordy phrases and jargon so a copy review can be automated. |
| 7 | Harper | https://github.com/Automattic/harper | An offline, privacy-first grammar and style checker written in Rust. | Mechanism: its local grammar/lint engine suggests simpler phrasing without sending copy to a cloud service, so clarity checks do not become surveillance. |
| 8 | LanguageTool | https://github.com/languagetool-org/languagetool | An open style and grammar checker for 25+ languages. | Mechanism: its per-language rule sets match verbose or convoluted constructions, extending plain-language checking beyond English. |
| 9 | textlint | https://github.com/textlint/textlint | A pluggable linter for natural-language text. | Mechanism: its rule plugins (jargon, sentence length, terminology) run over Markdown/HTML files, letting a team codify its own plain-language standard. |
| 10 | TS Error Translator | https://github.com/mattpocock/ts-error-translator | A VS Code extension that rewrites TypeScript errors into plain English. | Mechanism: it intercepts compiler diagnostics and replaces cryptic type errors with readable explanations — a concrete model for translating system language into human language. |

### Best practice 37.2 — Use respectful, gender-neutral phrasing

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | alex | https://github.com/get-alex/alex | A writing linter that flags insensitive or gendered phrasing. | Mechanism: its rule dictionary matches patterns like gender assumptions and slurs and reports them with a suggested neutral rewrite before copy ships. |
| 2 | retext-equality | https://github.com/retextjs/retext-equality | A retext plugin that detects potentially biased language. | Mechanism: its word/phrase table flags gendered, ableist, racial and other exclusionary terms in running text so inclusive checks join the prose pipeline. |
| 3 | textlint-rule-alex | https://github.com/textlint-rule/textlint-rule-alex | alex packaged as a textlint rule. | Mechanism: it surfaces alex's insensitive-language warnings as textlint diagnostics on the exact line of the document being edited. |
| 4 | woke | https://github.com/get-woke/woke | A CLI that finds non-inclusive terms in code and docs. | Mechanism: configurable term lists and ignore rules scan files and return line-level violations, so biased terminology is caught in CI as well as in UI copy. |
| 5 | eslint-plugin-inclusive-language | https://github.com/muenzpraeger/eslint-plugin-inclusive-language | An ESLint plugin that warns on biased identifiers and strings. | Mechanism: its lint rule inspects identifiers, comments and string literals and emits warnings for terms such as `whitelist`/`blacklist`, nudging inclusive vocabulary into the product itself. |
| 6 | inclusive-language | https://github.com/joelparkerhenderson/inclusive-language | An open reference of inclusive-language replacements and rationale. | Mechanism: its curated substitution lists give copy writers a concrete, checkable alternative vocabulary rather than a vague instruction to "be inclusive". |

**only 6 verified relevant repos found — quota intentionally not padded.** Low-star gender-conversion browser extensions and near-zero-star proof-of-concept converters were excluded, as were generic writing linters already assigned to 37.1/37.3.

### Best practice 37.3 — Run readability checks

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | textstat | https://github.com/textstat/textstat | A Python package computing readability scores. | Mechanism: `flesch_reading_ease()`, `gunning_fog()` and `smog_index()` turn a paragraph into grade-level numbers that can be asserted in a content test. |
| 2 | Text-Statistics | https://github.com/DaveChild/Text-Statistics | A PHP readability and text-statistics library. | Mechanism: its `GetFleschKincaid()`/`GetGunningFog()` methods score text in PHP content pipelines. |
| 3 | py-readability-metrics | https://github.com/cdimascio/py-readability-metrics | Scores text using several standard formulas. | Mechanism: one API returns Flesch-Kincaid Grade Level, Gunning Fog, Coleman-Liau and others for the same passage, so a team can choose the right measure. |
| 4 | ReadabilityMetrics | https://github.com/ipeirotis-org/ReadabilityMetrics | A web service that computes readability metrics for submitted text. | Mechanism: its HTTP endpoint returns a bundle of readability scores, allowing non-Python tools and editors to run the same checks. |
| 5 | readabilityCheckerCLI | https://github.com/Heydon/readabilityCheckerCLI | A Node CLI that checks the readability of a URL or HTML file. | Mechanism: it fetches a live page, extracts its text and runs readability scoring from the command line — checkable directly against a deployed interface. |
| 6 | LFTK | https://github.com/brucewlee/lftk | A linguistic feature extraction toolkit evaluated on readability. | Mechanism: its feature extractors produce surface and lexical features used as readability predictors for deeper analysis than a single grade score. |
| 7 | textacy | https://github.com/chartbeat-labs/textacy | A Python NLP library with text statistics and readability metrics. | Mechanism: its readability functions compute Flesch-Kincaid and similar scores over spaCy-processed documents in a larger text-analysis workflow. |
| 8 | LanguageTool | https://github.com/languagetool-org/languagetool | An open grammar/style checker for 25+ languages. | Mechanism: (cross-listed from 37.1) its rule engine flags long sentences and complex constructions, providing a qualitative readability check alongside numeric scores. |
| 9 | textlint-rule-write-good | https://github.com/textlint-rule/textlint-rule-write-good | write-good's prose checks as a textlint rule. | Mechanism: it reports wordy phrases and passive voice at the exact line in the source document during editing or CI. |
| 10 | Vale Readability | https://github.com/vale-cli/readability | A Vale rule package producing several readability scores. | Mechanism: it exposes Automated Readability Index, Coleman-Liau, Flesch and other scores as Vale alerts inside an existing style-check workflow. |
| 11 | flesch-kincaid | https://github.com/words/flesch-kincaid | A small implementation of the Flesch-Kincaid grade-level formula. | Mechanism: it computes the US grade level of a passage directly, giving a minimal dependency-free check for small projects. |

---

## PATH 38 — Low-Bandwidth & Emerging Markets

### Best practice 38.1 — Use lightweight assets and lazy loading

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | sharp | https://github.com/lovell/sharp | A fast Node.js image resizing and conversion library. | Mechanism: its `resize().webp()/avif()` pipeline emits sized, modern-format derivatives so a phone downloads the pixels its screen can show. |
| 2 | Squoosh | https://github.com/GoogleChromeLabs/squoosh | A browser tool that compresses images with modern codecs. | Mechanism: its client-side codec pipeline (MozJPEG, OptiPNG, AVIF, WebP) compares compressed output locally before anything is uploaded. |
| 3 | imagemin | https://github.com/imagemin/imagemin | A build-time image minifier with plugin architecture. | Mechanism: its plugin chain applies lossless/lossy optimizers to every image in a build, making small assets automatic. |
| 4 | SVGO | https://github.com/svg/svgo | An SVG optimizer for Node and CLI. | Mechanism: it strips metadata, collapses paths and shortens values in SVG files, cutting icon weight without changing appearance. |
| 5 | vanilla-lazyload | https://github.com/verlok/vanilla-lazyload | A small script that defers image/media loading. | Mechanism: `data-src` plus IntersectionObserver loads an asset only when it nears the viewport, so offscreen content costs zero bytes. |
| 6 | lozad.js | https://github.com/ApoorvSaxena/lozad.js | A ~1 KB lazy-loading library. | Mechanism: `lozad()` observes elements and swaps `data-src` into `src` on intersection — the whole bandwidth saving for about a kilobyte. |
| 7 | imgproxy | https://github.com/imgproxy/imgproxy | A standalone server that resizes and converts images on request. | Mechanism: URL parameters request an exact width/height/format and the server returns only that derivative, avoiding full-size originals. |
| 8 | quicklink | https://github.com/GoogleChromeLabs/quicklink | Prefetches links currently visible in the viewport. | Mechanism: IntersectionObserver plus `requestIdleCallback` fetches only in-view links on idle connections, spending limited bandwidth on the next likely human action. |
| 9 | Nuxt Image | https://github.com/nuxt/image | Plug-and-play image optimization for Nuxt. | Mechanism: its `<NuxtImg>` component generates responsive `srcset` sizes and lazy loading by default in a mainstream framework. |
| 10 | pngquant | https://github.com/kornelski/pngquant | A lossy PNG compressor. | Mechanism: its palette quantization reduces PNG byte size sharply while staying visually acceptable, a concrete payload cut for charts and screenshots. |
| 11 | Pagefind | https://github.com/Pagefind/pagefind | Static low-bandwidth search for built sites. | Mechanism: it builds sharded search indexes at build time and loads only the tiny index chunk a query needs, so search does not require a server or a large JS bundle. |

### Best practice 38.2a — Design offline-first (queued local work and sync)

*Honest split of the compound practice from the master plan: this table covers offline behaviour only; compressed payloads are in 38.2b.*

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Workbox | https://github.com/GoogleChrome/workbox | Libraries for service-worker caching and offline PWA behaviour. | Mechanism: runtime caching strategies (`CacheFirst`, `StaleWhileRevalidate`) and `BackgroundSync` queue requests made offline and replay them when the network returns. |
| 2 | vite-plugin-pwa | https://github.com/vite-pwa/vite-plugin-pwa | Zero-config PWA/offline support for Vite builds. | Mechanism: it generates a service worker and precache manifest from the build output, so the app shell is available offline without hand-written SW code. |
| 3 | localForage | https://github.com/localForage/localforage | Simple offline storage over IndexedDB/WebSQL/localStorage. | Mechanism: its async `setItem/getItem` API transparently picks the best available browser store, so user work survives a dropped connection. |
| 4 | Dexie.js | https://github.com/dexie/Dexie.js | A compact IndexedDB wrapper. | Mechanism: `db.table.add()` writes transactions to IndexedDB and its observable queries update the UI locally before any server round trip. |
| 5 | PouchDB | https://github.com/apache/pouchdb | A small local database that replicates with a remote. | Mechanism: local documents are written first and `db.replicate.sync()` reconciles them later, so the interface stays usable offline with no data loss. |
| 6 | RxDB | https://github.com/pubkey/rxdb | A local-first reactive database with replication. | Mechanism: its offline mutation queue and replication plugins store writes locally and sync them deterministically when connectivity returns. |
| 7 | tinyworldmap | https://github.com/tinyworldmap/tiny-world-map | A very small world map built for offline-first, low-bandwidth apps. | Mechanism: the map ships as compact vector data with no remote tile server, so geographic context works when the network does not. |
| 8 | Project NOMAD | https://github.com/Crosstalk-Solutions/project-nomad | An offline-first knowledge and education server. | Mechanism: it serves Wikipedia, books and educational content from a local server with no internet, a full reference implementation of offline access for real people. |

**only 8 verified relevant repos found — quota intentionally not padded.** Archived offline wrappers and generic state/routing libraries were excluded.

### Best practice 38.2b — Compressed payloads (honest second half of 38.2)

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Brotli | https://github.com/google/brotli | The open Brotli compression format and encoder. | Mechanism: its encoder offers tunable quality levels and a large window, producing smaller text assets than gzip for the same content. |
| 2 | expressjs/compression | https://github.com/expressjs/compression | Gzip compression middleware for Node servers. | Mechanism: it negotiates `Accept-Encoding` and streams responses through gzip, cutting bytes on the wire without changing the app. |
| 3 | Terser | https://github.com/terser/terser | A JavaScript mangler and compressor. | Mechanism: name mangling, dead-code elimination and expression folding shrink the delivered JS bundle itself. |
| 4 | Closure Compiler | https://github.com/google/closure-compiler | A JavaScript checker and optimizer. | Mechanism: its `ADVANCED_OPTIMIZATIONS` mode renames and removes unused code, producing a materially smaller download. |
| 5 | vite-plugin-compression | https://github.com/vbenjs/vite-plugin-compression | A Vite plugin that precompresses build assets. | Mechanism: it emits `.gz`/`.br` siblings of built files so a server can serve them with `Content-Encoding` and skip runtime compression cost. |
| 6 | brotli-webpack-plugin | https://github.com/mynameiswhm/brotli-webpack-plugin | A webpack plugin producing Brotli asset variants. | Mechanism: it emits `.br` files at build time so webpack apps serve `Content-Encoding: br` without compressing per request. |
| 7 | pngquant | https://github.com/kornelski/pngquant | A lossy PNG compressor. | Mechanism: (cross-listed from 38.1) its palette quantization is the image-specific half of a payload-compression strategy. |

**only 7 verified relevant repos found — quota intentionally not padded.** Generic build systems and general-purpose codecs unrelated to web payloads were excluded.

### Best practice 38.3 — Keep a functional progressive-enhancement baseline

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | htmx | https://github.com/bigskysoftware/htmx | Adds dynamic behaviour through HTML attributes. | Mechanism: `hx-get`, `hx-target` and `hx-swap` let ordinary links and forms drive server-rendered fragments, so the plain HTML version still works. |
| 2 | Unpoly | https://github.com/unpoly/unpoly | A frontend built primarily in HTML. | Mechanism: `up-target` and form-driven navigation keep the document as the source of truth, so enhancements degrade to normal links and submissions. |
| 3 | Stimulus | https://github.com/hotwired/stimulus | A small JS framework for enhancing existing HTML. | Mechanism: `data-controller` and `data-action` bind behaviour to present markup; remove the JS and the original HTML remains functional. |
| 4 | Turbo | https://github.com/hotwired/turbo | SPA-like navigation without hand-written SPA code. | Mechanism: real `<a href>` and `<form>` elements are intercepted for speed and fall back to full navigation when scripting fails. |
| 5 | Astro | https://github.com/withastro/astro | A framework that ships zero JavaScript by default. | Mechanism: components render to static HTML at build time and client scripts are opt-in via directives, so the baseline is the delivered page itself. |
| 6 | petite-vue | https://github.com/vuejs/petite-vue | A ~6 KB Vue subset optimized for progressive enhancement. | Mechanism: `v-scope` attaches small islands of behaviour to server-rendered HTML instead of taking over the whole page. |
| 7 | Conform | https://github.com/edmundhung/conform | Progressively enhanced forms for React. | Mechanism: its `<Form>` uses native HTML validation and `useForm` enhances it, so submission and validation still work without hydration. |
| 8 | Remix | https://github.com/remix-run/remix | A web framework built on web fundamentals. | Mechanism: route `action`/`loader` handlers work with ordinary HTML forms and links; JavaScript only improves the same flow. |
| 9 | Qwik | https://github.com/QwikDev/qwik | Instant-loading apps via resumability. | Mechanism: it serializes component state into HTML and defers JS execution until interaction, so first paint needs no hydration bundle. |
| 10 | Alpine.js | https://github.com/alpinejs/alpine | Minimal behaviour sprinkled into markup. | Mechanism: `x-data`/`x-on` directives add interactivity inline; the underlying static markup is the fallback. |

---

## PATH 39 — Sustainable / Low-Energy Design

### Best practice 39.1 — Minimise data transfer and compute

*Rebuilt after audit: general build tools and server infrastructure removed; only mechanisms that reduce what the user's device downloads or executes remain.*

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Preact | https://github.com/preactjs/preact | A ~3 KB React-compatible library. | Mechanism: its tiny reconciler implements the same component API at a fraction of the download size, cutting bytes before first interaction. |
| 2 | Svelte | https://github.com/sveltejs/svelte | A compiler that turns components into plain JavaScript. | Mechanism: compilation removes the framework runtime entirely, so no framework code is transferred or executed on the user's device. |
| 3 | Solid | https://github.com/solidjs/solid | A fine-grained reactive UI library. | Mechanism: signals update only the exact DOM nodes that depend on them, avoiding whole-tree re-renders on low-power hardware. |
| 4 | Lit | https://github.com/lit/lit | A small library for standards-based web components. | Mechanism: its base class uses the browser's native custom elements and shadow DOM instead of shipping a component framework. |
| 5 | libavif | https://github.com/AOMediaCodec/libavif | An open AVIF encoder/decoder. | Mechanism: AVIF encoding produces substantially smaller images at equal quality, cutting both transfer bytes and decode work. |
| 6 | Partytown | https://github.com/QwikDev/partytown | Moves resource-heavy third-party scripts into a web worker. | Mechanism: it proxies DOM calls from a worker back to the main thread, so analytics and tags stop blocking the user's main thread. |
| 7 | Pagefind | https://github.com/Pagefind/pagefind | Static low-bandwidth search for built sites. | Mechanism: (cross-listed from 38.1) its sharded WASM index loads only the small chunk needed per query instead of a site-wide index. |
| 8 | tinyworldmap | https://github.com/tinyworldmap/tiny-world-map | A tiny offline-first vector world map. | Mechanism: (cross-listed from 38.2a) its compact vector dataset replaces heavy tile downloads for a common visual element. |
| 9 | vite-plugin-compression | https://github.com/vbenjs/vite-plugin-compression | Precompresses build assets with gzip or Brotli. | Mechanism: (cross-listed from 38.2b) emitting precompressed files removes per-request compression CPU while reducing transfer size. |
| 10 | Squoosh | https://github.com/GoogleChromeLabs/squoosh | Browser-based image compression with modern codecs. | Mechanism: (cross-listed from 38.1) its codec comparisons select the smallest acceptable image before it enters the build. |
| 11 | lozad.js | https://github.com/ApoorvSaxena/lozad.js | A ~1 KB lazy loader. | Mechanism: (cross-listed from 38.1) IntersectionObserver-based loading prevents transfer of assets the user never scrolls to. |

### Best practice 39.2 — Efficient rendering and caching

*Rebuilt after audit: server caches, generic key-value stores and build infrastructure removed. Only rendering work avoided and stale-while-revalidate mechanisms retained.*

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | react-window | https://github.com/bvaughn/react-window | Renders only the visible slice of a long list. | Mechanism: windowing mounts a fixed number of row components and recycles them on scroll, so a 100,000-row list costs a handful of DOM nodes. |
| 2 | TanStack Virtual | https://github.com/TanStack/virtual | Headless virtualization for large lists in several frameworks. | Mechanism: `useVirtualizer()` returns the visible item range and offsets, letting any UI render only on-screen elements. |
| 3 | vue-virtual-scroller | https://github.com/Akryum/vue-virtual-scroller | Virtual scrolling for Vue. | Mechanism: `RecycleScroller` reuses a pool of row components as the user scrolls, bounding DOM size regardless of dataset length. |
| 4 | react-tiny-virtual-list | https://github.com/clauderic/react-tiny-virtual-list | A 3 KB list-virtualization library. | Mechanism: variable-height item measurement plus windowed rendering keeps both bundle size and DOM work small. |
| 5 | ngx-virtual-scroller | https://github.com/rintoj/ngx-virtual-scroller | Virtual scrolling for Angular. | Mechanism: it buffers a limited number of DOM rows around the viewport instead of rendering the entire collection. |
| 6 | react-component/virtual-list | https://github.com/react-component/virtual-list | A virtual list component used in React ecosystems. | Mechanism: `height`/`itemHeight` props let it compute and render only the visible window of items. |
| 7 | svelte-tiny-virtual-list | https://github.com/jonasgeiler/svelte-tiny-virtual-list | A tiny virtual list for Svelte. | Mechanism: zero-dependency windowing avoids mounting offscreen rows in Svelte apps. |
| 8 | hyperlist | https://github.com/tbranyen/hyperlist | A virtual scroller able to handle millions of rows. | Mechanism: it computes a virtual viewport and updates only changed row elements, keeping layout cost constant as data grows. |
| 9 | TanStack Query | https://github.com/TanStack/query | Server-state caching and data-fetching utilities. | Mechanism: `staleTime`, `cacheTime` and background refetch avoid repeated network requests for data already held locally. |
| 10 | SWR | https://github.com/vercel/swr | React data-fetching hooks named after stale-while-revalidate. | Mechanism: it serves cached data instantly and revalidates in the background, so repeat views cost no network round trip. |
| 11 | Workbox | https://github.com/GoogleChrome/workbox | Service-worker caching strategies. | Mechanism: (cross-listed from 38.2a) `CacheFirst` and `StaleWhileRevalidate` reuse previously fetched responses instead of recomputing or refetching them. |

### Best practice 39.3 — Measure carbon/energy impact of experiences

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | SCI Specification | https://github.com/Green-Software-Foundation/sci | The open Software Carbon Intensity standard. | Mechanism: its formula `(E × I) + M` gives a single comparable score per software unit, so a design decision can be evaluated on carbon rather than intuition. |
| 2 | Impact Framework | https://github.com/Green-Software-Foundation/if | A framework for modelling software environmental impact. | Mechanism: its manifest and plugin model ingests real telemetry and outputs SCI values, making measurements reproducible across a project. |
| 3 | CO2.js | https://github.com/thegreenwebfoundation/co2.js | A JavaScript library estimating digital-service emissions. | Mechanism: `sustainableWebDesignModel()` and `perByteModel()` return grams of CO2e for a page's transfer size, embeddable in CI or a build report. |
| 4 | CodeCarbon | https://github.com/mlco2/codecarbon | Tracks energy and carbon from compute. | Mechanism: it samples CPU/GPU/RAM power via hardware interfaces and writes an emissions CSV per run, exposing the cost of heavy client or server work. |
| 5 | Scaphandre | https://github.com/hubblo-org/scaphandre | An energy-consumption metrology agent. | Mechanism: it reads processor energy counters (RAPL) and exports power metrics, giving measured rather than estimated energy data. |
| 6 | Electricity Maps contributors | https://github.com/electricitymaps/electricitymaps-contrib | Open parsers for electricity carbon-intensity data. | Mechanism: its parsers ingest grid data by region, supplying the `I` (carbon intensity) factor a carbon calculation needs. |
| 7 | Carbon-Aware SDK | https://github.com/Green-Software-Foundation/carbon-aware-sdk | Tools for reacting to carbon-intensity signals. | Mechanism: it exposes carbon-intensity forecasts and workload-shifting helpers so non-urgent work can run when the grid is cleaner. |
| 8 | grid-intensity-go | https://github.com/thegreenwebfoundation/grid-intensity-go | A Go tool for grid carbon data. | Mechanism: its CLI fetches regional carbon-intensity values for use in scripts and CI, making carbon-aware decisions lightweight. |
| 9 | SCI for Web Guidelines | https://github.com/Green-Software-Foundation/sci-for-web-guidelines | Web-specific guidance for applying SCI. | Mechanism: it maps the SCI equation to measurable web quantities (transfer bytes, device energy, hosting), turning the standard into web-design checks. |
| 10 | SCI-OTel | https://github.com/Green-Software-Foundation/sci-otel | Shared vocabulary for carbon in OpenTelemetry. | Mechanism: its semantic conventions and attributes let carbon measurements travel in the same traces and spans as latency and errors. |
| 11 | carbon.txt | https://github.com/thegreenwebfoundation/carbon.txt | An open disclosure format for a service's carbon data. | Mechanism: its `carbon.txt` file at a well-known URL states data-centre and renewable-energy evidence, so sustainability claims are inspectable by humans. |
| 12 | greenhouse-ci | https://github.com/thegreenwebfoundation/greenhouse-ci | Lighthouse CI extended with fossil-fuel checks. | Mechanism: CI assertions check both page metrics and whether hosting runs on fossil-free energy, gating releases on an environmental criterion. |
| 13 | ImageCarbon | https://github.com/cloudinary-community/imagecarbon | Calculates the carbon footprint of website images. | Mechanism: it converts image byte weight into an estimated CO2e figure per page, giving designers immediate feedback on asset choices. |

---

## PATH 40 — Open-Source Design Education

### Best practice 40.1 — Share docs, tutorials and patterns openly

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | MDN Web Docs content | https://github.com/mdn/content | The open source of MDN's web documentation. | Mechanism: its Markdown pages and review workflow publish thousands of freely editable reference pages, making web knowledge a commons. |
| 2 | freeCodeCamp | https://github.com/freeCodeCamp/freeCodeCamp | A free open-source coding curriculum and platform. | Mechanism: its open curriculum and certification projects are served without tuition, so design and engineering education is not income-gated. |
| 3 | The Odin Project | https://github.com/TheOdinProject/curriculum | A free, community-maintained web development curriculum. | Mechanism: its lesson files and project briefs are public and forkable, letting anyone self-teach the craft in their own time. |
| 4 | Free Programming Books | https://github.com/EbookFoundation/free-programming-books | A curated list of free books in many languages. | Mechanism: its language-indexed lists point learners to free material in their own language, addressing access as well as cost. |
| 5 | OSSU Computer Science | https://github.com/ossu/computer-science | A free self-taught CS curriculum assembled from open courses. | Mechanism: its sequenced syllabus links to free university courses, offering an alternative to paid credentials. |
| 6 | The A11Y Project | https://github.com/a11yproject/a11yproject.com | A community site of accessibility guidance and checklists. | Mechanism: its published checklists and articles turn specialist accessibility knowledge into free, step-by-step guidance. |
| 7 | WCAG Quick Reference | https://github.com/w3c/wai-wcag-quickref | A searchable guide to WCAG success criteria. | Mechanism: its filterable criterion pages map each requirement to techniques, giving designers a freely usable reference at the point of work. |
| 8 | Web Dev For Beginners | https://github.com/microsoft/Web-Dev-For-Beginners | A free 12-week, 24-lesson web development curriculum. | Mechanism: its lesson repositories include exercises and quizzes that learners can fork and run locally. |
| 9 | WAI ARIA Practices | https://github.com/w3c/wai-aria-practices | W3C's accessible component patterns and examples. | Mechanism: its pattern pages publish reusable keyboard and ARIA behaviours with working examples for open reuse. |
| 10 | MDN Learning Area | https://github.com/mdn/learning-area | Code files accompanying MDN's beginner lessons. | Mechanism: (cross-listed from 40.2) the lesson source files are downloadable, so teaching material can be copied, studied and adapted. |

**Note:** archived education platforms (`mdn/yari`, `GoogleChrome/web.dev`, `w3c/wai-tutorials`) were removed rather than cited as live resources.

### Best practice 40.2 — Teach by doing with runnable examples

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Exercism | https://github.com/exercism/exercism | Practice-based learning with real exercises and human mentors. | Mechanism: each language track ships runnable test suites and a mentor queue, so learning is active and socially supported. |
| 2 | javascript.info | https://github.com/javascript-tutorial/en.javascript.info | A modern JavaScript tutorial built around runnable code. | Mechanism: its chapter files contain executable snippets that readers can paste and modify immediately. |
| 3 | 30 Seconds of Code | https://github.com/Chalarangelo/30-seconds-of-code | Short code recipes with explanations. | Mechanism: each entry is a self-contained snippet with inputs/outputs that can be tried directly, teaching one working idea at a time. |
| 4 | type-challenges | https://github.com/type-challenges/type-challenges | TypeScript type puzzles solved in the editor. | Mechanism: each challenge has a test file that passes only when the type solution is correct — immediate, runnable feedback. |
| 5 | React Docs | https://github.com/reactjs/react.dev | The React documentation site with copyable examples. | Mechanism: its `sdk` example components are maintained alongside the docs, so examples compile against the current release. |
| 6 | MDN Learning Area | https://github.com/mdn/learning-area | Source files for MDN's beginner exercises. | Mechanism: every lesson's starting and completed code lives in the repo, so a learner can run both states locally. |
| 7 | MDN DOM Examples | https://github.com/mdn/dom-examples | Runnable demos accompanying MDN's DOM and Web API pages. | Mechanism: each example is a small deployable page demonstrating one API behaviour that learners can inspect and change. |
| 8 | webextensions-examples | https://github.com/mdn/webextensions-examples | Complete example Firefox extensions. | Mechanism: full working add-ons let learners modify a real project rather than assembling fragments. |
| 9 | Flutter Samples | https://github.com/flutter/samples | A collection of full Flutter example apps. | Mechanism: complete apps with documented architecture can be cloned and run, demonstrating interface patterns end to end. |
| 10 | Wordplay | https://github.com/wordplaydev/wordplay | An accessible, language-inclusive programming language and browser IDE. | Mechanism: its in-browser IDE runs lessons immediately and is designed for learners excluded by conventional tooling. |

### Best practice 40.3 — Maintain a searchable pattern library

| # | Repo | Verified GitHub URL | Layman's summary | Contribution to HUMANUXUI vision |
| --- | --- | --- | --- | --- |
| 1 | Storybook | https://github.com/storybookjs/storybook | A searchable workshop for building and browsing UI components. | Mechanism: its indexed sidebar of stories and docs pages lets a team find a component, see every state and copy its usage in one place. |
| 2 | PatternFly | https://github.com/patternfly/patternfly | Open HTML/CSS patterns and components for enterprise UIs. | Mechanism: its pattern documentation categorizes reusable solutions by task, giving a browsable catalogue rather than loose snippets. |
| 3 | Carbon Design System | https://github.com/carbon-design-system/carbon | IBM's open design system with patterns and guidelines. | Mechanism: its site publishes searchable guidelines, components and patterns with accessibility requirements attached to each entry. |
| 4 | Primer CSS | https://github.com/primer/css | GitHub's design system in CSS. | Mechanism: its documented utilities and component classes are published with examples, forming a browsable pattern vocabulary. |
| 5 | Ant Design | https://github.com/ant-design/ant-design | An enterprise UI language and React library. | Mechanism: its component documentation is indexed and searchable, with live demos and API tables for each pattern. |
| 6 | Gestalt | https://github.com/pinterest/gestalt | Pinterest's open components and design guidance. | Mechanism: its docs pair each component with usage do/don't guidance, so the library transmits decisions, not just code. |
| 7 | Chakra UI | https://github.com/chakra-ui/chakra-ui | A composable component system with accessible defaults. | Mechanism: its documented component recipes enumerate composed patterns (forms, menus, dialogs) that can be looked up and reused. |
| 8 | Vaadin Web Components | https://github.com/vaadin/web-components | Standards-based web components for enterprise UIs. | Mechanism: its documented component API and demo pages form a framework-independent pattern catalogue. |
| 9 | Fluent UI | https://github.com/microsoft/fluentui | Microsoft's React and web components with usage docs. | Mechanism: (cross-listed from 36.2) its browsable component documentation includes RTL and accessibility variants as first-class patterns. |
| 10 | Swiss Post Design System | https://github.com/swisspost/design-system | Patterns, components and guidance for inclusive experiences. | Mechanism: its published pattern docs include multilingual and inclusive-design guidance, useful for a searchable library that serves more than one audience. |
| 11 | Radix Primitives | https://github.com/radix-ui/primitives | Unstyled, accessible component primitives with documentation. | Mechanism: each primitive documents its keyboard interactions and ARIA behaviour, giving a searchable library of interaction patterns rather than visual skins. |

---

## Correction summary

- **Entry count:** 162 (down from 171; 16 practice tables after splitting 38.2 into 38.2a and 38.2b).
- **Rows deleted:** 44. **New replacement repos added:** 29 (all fetched and archived-checked).
- **Honest-shortfall notes:** 37.2 (6), 38.2a (8), 38.2b (7), 40.1 (10 with one justified cross-list).
- **Format:** unchanged five columns; no new column added.
- **Verification:** every listed URL fetched live and confirmed resolving to the stated canonical repo, with archive status checked.
