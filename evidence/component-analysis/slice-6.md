<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Slice 6 — measurement and deterministic-verification component analysis

**Role:** ANALYST G-6, custom recipe *measurement/testing component hunter*.
**Date:** 2026-11-29.
**Source:** `evidence/github-slice-6.json` (138 repos). **Sampled:** 15 repos, each
fetched live at GitHub on 2026-11-29. The other 123 slice-6 rows were **not
re-audited**; no row was scored, ranked or certified.
**Status of this document:** candidate mechanisms only. It proposes future code
tasks; it makes no claim that any command below currently passes, and it is not
a gate. No code was written, no git operation, no credential, no network call
from the repository, no `.github/workflows/` change.

**Exclusion rule applied:** no hosted SaaS analytics and no tool whose primary
mode collects end-user data was selected as an adoptable component. Where an
upstream project also offers a hosted tier (GoatCounter, Umami, WebPageTest,
RUXAILAB, Quince), the *self-hosted / local / offline* path is the only one
carried forward; the hosted path is named explicitly as a caveat.

## Index

| # | Repo | Theme | Confidence |
| ---: | --- | --- | --- |
| 1 | GoatCounter | cookie-free local analytics | High |
| 2 | Umami | self-hosted event analytics | High (self-host only) |
| 3 | SurveyJS | JSON survey instruments | High |
| 4 | Quince | Q-sort forced-rank instrument | Medium (hosted DB caveat) |
| 5 | RUXAILAB | usability study definition | Medium (Firebase caveat) |
| 6 | axe-core | honest rule engine / `incomplete` bucket | High |
| 7 | pa11y-ci | multi-page fail-closed runner | High |
| 8 | static-a11y-check | self-validating measurement apparatus | High |
| 9 | Speedometer | aggregation honesty / performance budget | High |
| 10 | webpack-bundle-analyzer | diffable artifact-size report | High |
| 11 | WebPageTest.api-nodejs | lab timing without user data | Medium (self-host required) |
| 12 | jest-image-snapshot | committed visual baseline | Medium (CLA caveat) |
| 13 | DVC | local reproducible experiment ledger | High |
| 14 | attest-build-provenance | artifact-digest provenance | Medium (CI-only caveat) |
| 15 | cookieconsent | default-deny runtime consent gate | High |

---

## 1. GoatCounter

- **Repo URL:** https://github.com/arp242/goatcounter
- **What it does:** Self-hostable single-binary web analytics (Go, SQLite or
  PostgreSQL). README: "Easy web analytics. No tracking of personal data."
  Three ingestion paths — small JS tag (~3.5 KB), no-JavaScript tracking pixel,
  backend middleware, or nginx/Apache/Caddy logfile import — plus CSV/JSON
  export. Accessibility is stated as a high-priority feature.
- **Superior mechanism:** unique visits **without cookies** using a
  non-identifiable hash, with fine-grained control over which fields are
  collected; the logfile-import path means measurement can happen with **no
  client-side script at all**. Self-hosting plus export makes the data
  revocable, and one static binary plus a SQLite file makes the measurement
  stack itself reproducible.
- **Our gap:** there is no usage measurement of any kind. `scripts/prototype_check.py`
  hard-fails `fetch`, `sendBeacon`, `gtag` and `analytics`-as-code in prototype
  HTML/CSS/JS, and `evidence/privacy-check.json` reports 41 advisory hits
  (9 CRITICAL). `evidence/outcome-sample.json` explicitly says it is "not a
  measurement". We cannot answer "was this primitive used?" without inventing
  an egress mechanism — or adding a local-only aggregate counter.
- **Concrete code task:** add `scripts/hux_local_counter.py`: read an
  already-present local access log, emit aggregate counts only (page path,
  day bucket, count); refuse any event carrying IP, user agent, cookie or
  persistent identifier; refuse a `--server`/`--url` flag; write only
  `evidence/local-count.json`.
- **Acceptance command:**
  `python3 scripts/hux_local_counter.py --log tests/fixtures/example-access.log --json evidence/local-count.json && python3 -c "import json;d=json.load(open('evidence/local-count.json'));assert d['network']=='none' and not d['identifiers']"`
- **Vision clause:** "the outcomes of those designs are designed for humans" —
  learn from use without turning users into tracked data sources.
- **Confidence:** High — live README verified 2026-11-29 (single binary,
  SQLite/PostgreSQL, no cookies, logfile import, export). Caveat: a hosted
  service also exists; only the self-hosted path is carried forward.

## 2. Umami

- **Repo URL:** https://github.com/umami-software/umami
- **What it does:** MIT-licensed privacy-first web/product analytics: traffic,
  campaigns, behaviour, conversions, retention. Self-hosted from source
  (Node.js 20.19+, PostgreSQL 12.14+) or Docker; a separate Rollup tracker
  bundle and an inspectable Prisma schema.
- **Superior mechanism:** "No cookies, no surveillance" with funnels, cohorts
  and retention **without persistent identifiers**; the database schema is in
  the repo, so what is stored is auditable rather than a vendor black box.
  This is the "best of both worlds" pattern: real aggregate insight, no
  per-person profile.
- **Our gap:** the engine already emits structured, arm-labelled result objects
  (`verifiedCompletion`, `honestProgress`, `symmetricConsent`, …) in
  `engine/js/primitives/`, but nothing aggregates them. We have no event model,
  so a question like "do users cancel honest progress before completion?" can
  only be answered by guessing, not by a locally inspectable counter.
- **Concrete code task:** add `scripts/hux_event_model.py` plus
  `tools/fixtures/events/instrument.json`: a JSON Schema 2020-12 append-only
  event record (`event`, `primitive`, `arm`, coarse time bucket, no id field)
  and a local aggregator that produces funnel counts per primitive; reject any
  record containing `cookie`, `visitorId`, `ip` or `sessionId`.
- **Acceptance command:**
  `python3 scripts/hux_event_model.py --events tools/fixtures/events/sample.jsonl --json evidence/event-aggregate.json && python3 -c "import json;d=json.load(open('evidence/event-aggregate.json'));assert d['persistent_identifiers']==0"`
- **Vision clause:** "bring the best of both worlds together" — aggregate
  learning and privacy are not a trade-off here.
- **Confidence:** High — live README and MIT licence verified 2026-11-29.
  Caveat: the cloud tier is explicitly out of scope.

## 3. SurveyJS Form Library

- **Repo URL:** https://github.com/SurveyJS/survey-library
- **What it does:** MIT-licensed JS form library; renders multi-step surveys,
  quizzes and scored forms from a JSON definition in React, Angular, Vue 3 or
  plain JS. README: "runs in the browser and does not require a SurveyJS
  backend, so you retain control of form definitions, submitted responses, and
  data storage." 50+ locales, RTL, accessible controls; its own repo carries
  `accessibilityTests/`, `visualRegressionTests/` and `perf/` suites.
- **Superior mechanism:** the **instrument is a versionable JSON contract**,
  with form logic (`survey-core`) separated from rendering. Conditional logic,
  validation and scoring are data, not code — so an instrument can be
  reviewed, diffed and translated without touching an application.
- **Our gap:** there is no feedback instrument. The three prototypes are
  label-and-safety artefacts only (`scripts/prototype_check.py` states it
  checks no validity or measured outcome). We have no way to ask a human a
  fixed, auditable set of questions and store the answers locally.
- **Concrete code task:** add `tools/fixtures/survey-instrument/instrument.json`
  and `scripts/hux_survey_lint.py`: validate the JSON against a local
  JSON Schema 2020-12, require that every consent item be unchecked and
  reversible, reject any field named `id`, `email`, `tracking` or `analytics`,
  and emit `evidence/survey-lint.json`. Do not add a SurveyJS runtime package
  (Stage-0 dependency freeze) — the schema and rendering-neutral definition
  are the reusable parts.
- **Acceptance command:**
  `python3 scripts/hux_survey_lint.py tools/fixtures/survey-instrument/instrument.json --json evidence/survey-lint.json && grep -q '"status": "PASS"' evidence/survey-lint.json`
- **Vision clause:** "a new way of using things that have been used before" —
  a survey as a diffable contract, not a hosted form.
- **Confidence:** High — live README verified 2026-11-29 (MIT, JSON-driven,
  no required backend, own storage, 50+ locales).

## 4. Quince

- **Repo URL:** https://github.com/shawnbanasick/quince
- **What it does:** GPL-3.0 open-source digital **Q-methodology sorting**
  tool (DOI 10.5281/zenodo.17438714): step-by-step pre-sort refinement,
  adaptive desktop/mobile UI, optional participant questionnaire, detailed
  results report, and exports formatted for KADE/PQMethod analysis.
- **Superior mechanism:** forced quasi-normal ranking makes subjective
  priorities comparable between participants; the pre-sort refinement pass
  explicitly reduces sorting errors; the result export is machine-importable,
  so the measurement output is inspectable rather than a dashboard opaque to
  the participant.
- **Our gap:** `scripts/hux_outcome.py` selects canon rows by keyword lens —
  "advisory evidence … not a measurement and not a gate". We have no instrument
  for eliciting *human rankings* of the 627 findings or of the prototype
  trade-offs; keyword hits are not participant judgement.
- **Concrete code task:** add `tools/fixtures/qsort/instrument.json` and
  `scripts/hux_qsort_check.py`: a **local, file-only** Q-sort with a fixed card
  set drawn from canon finding IDs, a forced distribution check, a check that
  no card can be submitted out of range, and JSON-only export. The upstream
  README's "required online database service" must never be called; this task
  reimplements the instrument, not the service.
- **Acceptance command:**
  `python3 scripts/hux_qsort_check.py --instrument tools/fixtures/qsort/instrument.json --responses tools/fixtures/qsort/valid-response.json --json evidence/qsort-check.json && python3 -c "import json;d=json.load(open('evidence/qsort-check.json'));assert d['network_calls']==0 and d['distribution_ok'] is True"`
- **Vision clause:** "a real understanding of what humans don't like to
  experience in their interaction with their tools" — ranked judgement, not
  keyword proxy.
- **Confidence:** Medium — capability verified live 2026-11-29; GPL-3.0 and a
  **hosted database dependency** make direct adoption unsuitable, so only the
  instrument pattern is carried forward.

## 5. RUXAILAB

- **Repo URL:** https://github.com/ruxailab/RUXAILAB
- **What it does:** MIT-licensed open platform for remote UX research,
  usability testing and accessibility evaluation: study management,
  participant response collection, heuristic evaluation, dashboards, and a
  documented **Firebase Emulator Suite** path for local development.
- **Superior mechanism:** study definition is separated from responses, and
  the local-emulator configuration (`VUE_APP_USE_*_EMULATOR` flags) lets the
  whole study run without a cloud backend. Heuristic/accessibility evaluation
  is a first-class study type, not an afterthought.
- **Our gap:** `scripts/prototype_check.py` verifies banners, URLs, tracking
  signatures, Node syntax and a `?arm=control` gate — labels and safety only.
  There is no task list, moderator script, participant consent text, or
  incident record for any of the three prototypes.
- **Concrete code task:** add `tools/fixtures/usability-study/study-v1.json`
  and `scripts/hux_study_check.py`: validate a study definition (tasks,
  success criteria, moderator prompt, consent text, `emulator_only: true`),
  reject any field for eye tracking, facial sentiment, audio transcription or
  video, and write `evidence/study-manifest.json`.
- **Acceptance command:**
  `python3 scripts/hux_study_check.py tools/fixtures/usability-study/study-v1.json --json evidence/study-manifest.json && python3 -c "import json;d=json.load(open('evidence/study-manifest.json'));assert d['emulator_only'] is True and d['biometric_fields']==[]"`
- **Vision clause:** "design for humans first, with modern open-source
  technology serving that goal — never the reverse."
- **Confidence:** Medium — live README verified 2026-11-29 (MIT, emulator path,
  usability/heuristic evaluation). Caveat: Firebase is the default backend and
  optional integrations collect biometric/audio data; both stay disabled.

## 6. axe-core

- **Repo URL:** https://github.com/dequelabs/axe-core
- **What it does:** MPL-2.0 accessibility engine. Rules for WCAG 2.0/2.1/2.2
  A/AA/AAA plus best practice; embeddable in unit, integration and browser
  tests; in-memory fixtures and arbitrarily deep iframes.
- **Superior mechanism:** an explicit **`incomplete`** result for elements the
  engine cannot judge, instead of forcing a binary pass — the README states
  "on average 57% of WCAG issues" are found automatically and that `incomplete`
  means manual review is needed. That is an honesty mechanism: the tool
  reports the boundary of its own knowledge. Zero-false-positive goal is a
  stated manifesto commitment.
- **Our gap:** `evidence/axe-smoke.md` is explicitly `NOT PROVEN (smoke only)`:
  jsdom and Playwright were absent, the real axe-core rule engine **was never
  run against a live DOM**, and only six shallow fallback checks executed.
  Nothing separates `VIOLATION` from `INCOMPLETE`, so absence of evidence can
  be misread as evidence of absence.
- **Concrete code task:** add `scripts/axe_ruleset.py` and
  `evidence/axe-ruleset.json`: pin the rule IDs/tags actually available,
  classify each observed outcome as `PASS`/`VIOLATION`/`INCOMPLETE`/`NOT PROVEN`,
  and make a missing engine produce `NOT PROVEN` with non-zero exit — never a
  pass. `INCOMPLETE` must never be counted as a pass.
- **Acceptance command:**
  `PY="$(command -v python3)"; out="$(PATH=/tmp/hux-no-node-path "$PY" scripts/axe_ruleset.py --json evidence/axe-ruleset.json 2>&1)"; rc=$?; test "$rc" -ne 0 && printf '%s' "$out" | grep -q 'NOT PROVEN'`
- **Vision clause:** "What's been done badly before has to be a lesson that we
  have learned from and we don't make the same mistakes again."
- **Confidence:** High — live README verified 2026-11-29 (MPL-2.0, rule levels,
  `incomplete`, embedding, zero-FP manifesto).

## 7. pa11y-ci

- **Repo URL:** https://github.com/pa11y/pa11y-ci
- **What it does:** LGPL-3.0-only CI accessibility runner. Tests a list of URLs,
  a sitemap, local HTML files or globs; `--threshold` (default 0) fails with
  exit 2; exit 1 means a technical fault; `useIncognitoBrowserContext` defaults
  to true so pages do not share cookies/storage; runners `axe` and `htmlcs`;
  JSON and custom reporters.
- **Superior mechanism:** **three distinct outcomes** (pass / threshold
  failure / technical fault) instead of one red/green bit, plus per-page
  incognito isolation and `--sitemap-find`/`--sitemap-replace` to retarget
  production URLs at a local build. Technical failure is never silently
  folded into "pass".
- **Our gap:** `scripts/site_check.py` and the `verify-site` guard check one
  site directory; there is no multi-page sweep, no "could not check" verdict,
  and no isolation between pages. `tests/verify_meta.bats` already proves
  corruption sensitivity for the gate, but the site path has no equivalent
  tri-state report.
- **Concrete code task:** add `scripts/hux_site_sweep.py`: walk a built site
  directory offline, check every HTML page with an isolated context, emit
  `PASS`/`FAIL`/`NOT_CHECKED` per page into `evidence/site-sweep.json`, and map
  exit codes 0 (all pass) / 2 (threshold breach) / 1 (technical fault). A site
  with zero pages must fail, not pass 0/0.
- **Acceptance command:**
  `python3 scripts/hux_site_sweep.py --site-dir tools/fixtures/site --json evidence/site-sweep.json; test "$?" -eq 2 && python3 -c "import json;d=json.load(open('evidence/site-sweep.json'));assert any(p['verdict']=='FAIL' for p in d['pages'])"`
- **Vision clause:** "What's been done well before needs to be 100x improved." —
  take an existing CI pattern and make the failure modes honest.
- **Confidence:** High — live README verified 2026-11-29 (exit codes,
  threshold, incognito default, local files, sitemap rewrite).

## 8. static-a11y-check

- **Repo URL:** https://github.com/curlewlabs-com/static-a11y-check
- **What it does:** Apache-2.0 OR MIT. Serves a built static site on a local
  port, runs pa11y-ci/axe over every page at rest, then runs a second forced
  pass with `:hover` and `:focus-visible` applied to every interactive element
  (including open shadow roots) and scores `color-contrast` there. A failing
  run writes diagnostics with host load average, memory before/after, duration
  and stacks.
- **Superior mechanism:** **the instrument validates its own sensor.** It
  first checks a built-in page whose only defect is visible under a forced
  state; if that page comes back clean (browser change, forcing no longer
  effective), every real page fails rather than reading green. It also counts
  any page it could not check as a failure, and fails on 0 pages instead of
  passing 0/0. Flake diagnostics distinguish an overloaded CI host from a real
  regression **without re-running**.
- **Our gap:** we have negative controls (E1–E4 in `scripts/controls.py`, arm
  gating in `engine/tests/js/`) but no checker that proves its *sensing
  capability* before it reports. `prototype_check.py` records `SKIPPED` when
  node is absent, which is honest, but does not verify that a known defect
  would have been caught when the sensor is present.
- **Concrete code task:** add `scripts/hux_sensor_selfcheck.py` and
  `tools/fixtures/sensor-sentinel/`: before any check, inject a sentinel with a
  known detectable defect; if the detector does not fire, record `NOT PROVEN`
  for the whole run and non-zero exit. Write duration, host load and memory
  into `evidence/sensor-diagnostics.json` on failure only.
- **Acceptance command:**
  `python3 scripts/hux_sensor_selfcheck.py --fixture tools/fixtures/sensor-sentinel/good --json evidence/sensor-diagnostics.json; test "$?" -ne 0 && python3 -c "import json;d=json.load(open('evidence/sensor-diagnostics.json'));assert d['sensor_operational'] is False and 'load_avg' in d"`
- **Vision clause:** "challenge dogma and standards by switching things to a
  new dimension of UX and UI thinking and execution" — a checker that must
  prove it can still see.
- **Confidence:** High — live README verified 2026-11-29 (sentinel self-check,
  forced states, flake diagnostics, 0-page fail).

## 9. Speedometer

- **Repo URL:** https://github.com/WebKit/Speedometer
- **What it does:** Open browser benchmark that times **simulated end-to-end
  user journeys** across real workloads. Each test has an unmeasured `prepare`
  step; measured steps are summed and split into synchronous and asynchronous
  phases. Runs by visiting a normal web page in any modern browser.
- **Superior mechanism:** score is the inverse of the **geometric mean** of
  test durations, with the arithmetic mean taken over multiple iterations.
  Geomean means a relative improvement counts equally in a fast test and a
  slow one; explicit unmeasured preparation means setup cost cannot be smuggled
  into the number; iteration averaging makes the result a distribution, not a
  single lucky run.
- **Our gap:** there is no performance measurement at all. Every prototype
  README must say `no measured outcome`; we have no budget, no iterations, no
  sample size and no aggregation rule — so any future speed claim would be
  uncheckable.
- **Concrete code task:** add `scripts/hux_perf_budget.py` and
  `tools/fixtures/perf-journey/journey.json`: run N offline deterministic
  journeys, tag phases `measured`/`unmeasured`, aggregate measured phase times
  by geomean, and compare against a committed budget in
  `tools/fixtures/perf-journey/budget.json`; record N and UTC date in
  `evidence/perf-budget.json`. No network, no user data.
- **Acceptance command:**
  `python3 scripts/hux_perf_budget.py --journey tools/fixtures/perf-journey/journey.json --iterations 5 --json evidence/perf-budget.json && python3 -c "import json;d=json.load(open('evidence/perf-budget.json'));assert d['iterations']==5 and d['unmeasured_excluded'] is True and d['aggregate']=='geomean'"`
- **Vision clause:** "What's been done well before needs to be 100x improved." —
  honest aggregation is the difference between a number and a claim.
- **Confidence:** High — live README verified 2026-11-29 (unmeasured prepare,
  geomean, arithmetic mean over iterations, simulated interactions).

## 10. webpack-bundle-analyzer

- **Repo URL:** https://github.com/webpack-contrib/webpack-bundle-analyzer
- **What it does:** MIT-licensed plugin/CLI that renders bundle contents as a
  zoomable treemap. `analyzerMode: "json"` emits a machine-readable report;
  sizes can be `stat`, `parsed`, `gzip`, `brotli` or `zstd`; the `server` mode
  binds to `127.0.0.1` by default.
- **Superior mechanism:** compressed-size reporting and a **JSON mode that
  makes size a diffable build artifact**. A budget can be enforced against a
  JSON report in CI; the loopback-only server means inspection does not egress.
- **Our gap:** `evidence/baseline-current.sha256` and
  `evidence/canon_manifest.sha256` pin the corpus, not built artefacts.
  `engine/js/` ships runtime + primitives with no size record, so "lightweight"
  is currently an assertion rather than a measured property.
- **Concrete code task:** add `scripts/hux_size_budget.py` and
  `tools/fixtures/size-budget.json`: compute stat/parsed/gzip byte sizes for
  `engine/js/**/*.js` with Python stdlib only, compare to the committed budget,
  and fail when any category exceeds it; write `evidence/size-budget.json`
  with per-file sizes and UTC date.
- **Acceptance command:**
  `python3 scripts/hux_size_budget.py --root . --budget tools/fixtures/size-budget.json --json evidence/size-budget.json && python3 -c "import json;d=json.load(open('evidence/size-budget.json'));assert d['over_budget']==[] and 'gzip' in d['totals']"`
- **Vision clause:** "open source at every layer" — a size claim must be as
  inspectable as the source it describes.
- **Confidence:** High — live README verified 2026-11-29 (MIT, JSON mode,
  gzip/brotli/zstd, 127.0.0.1 default).

## 11. WebPageTest.api-nodejs

- **Repo URL:** https://github.com/catchpoint/WebPageTest.api-nodejs
- **What it does:** MIT-licensed Node module and CLI wrapping the WebPageTest
  API: test/status/results/history, waterfall and timeline data, utilization,
  `--median` metric selection, `--runs`, `batch`, and `test specs` for CI.
- **Superior mechanism:** lab measurement of **synthetic** journeys (no
  end-user data), with `--dryrun` returning the request URL without making a
  request, `--sensitive` discarding script and HTTP headers from results, a
  configurable `WEBPAGETEST_SERVER` for a private instance, and `batch`
  returning the sum of individual exit codes. Median across runs is a declared
  aggregation, not an implied one.
- **Our gap:** no lab timing exists and no performance statement is made with
  sample size or median; AGENTS.md requires scores to carry date and sample
  size, but our evidence has no structure for that.
- **Concrete code task:** add `scripts/hux_lab_request.py`: build a request spec
  from a **self-hosted** WPT server supplied via `HUX_WPT_SERVER`; emit the
  request URL and a redacted header policy into `evidence/lab-plan.json`;
  refuse to run (non-zero, `NOT PROVEN`) when no local server is configured or
  when an API key is present. This produces a plan only — no egress.
- **Acceptance command:**
  `env -u HUX_WPT_SERVER python3 scripts/hux_lab_request.py --json evidence/lab-plan.json; test "$?" -ne 0 && grep -q 'NOT PROVEN' evidence/lab-plan.json`
- **Vision clause:** "outcomes of those designs are designed for humans" —
  performance measured on synthetic work, never on people.
- **Confidence:** Medium — live README verified 2026-11-29 (MIT, dryrun,
  sensitive, custom server, median, batch). Caveat: default server is the
  public hosted instance; self-hosting is mandatory here and no credential may
  be introduced.

## 12. jest-image-snapshot

- **Repo URL:** https://github.com/americanexpress/jest-image-snapshot
- **What it does:** Apache-2.0 Jest matcher for image comparison. Stores a
  committed baseline in `__image_snapshots__`, compares with `pixelmatch` or
  SSIM, supports pixel/percent failure thresholds, writes diff images, and
  offers an obsolete-snapshot reporter.
- **Superior mechanism:** structural-similarity (SSIM) comparison explicitly
  trades a small amount of precision for **fewer false positives**, with a
  documented recommendation of a 1% threshold; the baseline is a committed
  file updated only by an explicit `-u`, and a human-readable diff artifact is
  produced for review. The threshold is on the whole comparison, not per pixel.
- **Our gap:** no visual baseline exists for any prototype; `prototype_check.py`
  only checks that the banner literal is visible outside comments. A rendered
  regression could pass every current check.
- **Concrete code task:** add `scripts/hux_visual_baseline.py` and
  `tools/fixtures/visual-baseline/`: hash prototype render bytes (SHA-256),
  store a committed baseline, compute a whole-file difference ratio, and fail
  only above an explicit percent threshold; write a diff report to
  `evidence/visual-diff.json`. Reimplement the *baseline/threshold/diff*
  mechanism locally — do not add Jest, and do not adopt the upstream package
  (its contribution agreement is a CLA; AGENTS.md §7 says stop and ask).
- **Acceptance command:**
  `python3 scripts/hux_visual_baseline.py --baseline tools/fixtures/visual-baseline --render tools/fixtures/visual-baseline/render.bin --threshold-percent 1 --json evidence/visual-diff.json && python3 -c "import json;d=json.load(open('evidence/visual-diff.json'));assert d['verdict']=='MATCH'"`
- **Vision clause:** "What's been done well before needs to be 100x improved." —
  take the snapshot idea and remove its false-positive and hosted-reporting
  failure modes.
- **Confidence:** Medium — capability verified live 2026-11-29 (Apache-2.0,
  baseline, SSIM, thresholds); **CLA on contributions** is recorded as a
  governance caveat, so only the mechanism is proposed.

## 13. DVC

- **Repo URL:** https://github.com/treeverse/dvc
- **What it does:** Apache-2.0 data/ML experiment tool. README: version data
  and models, iterate with lightweight pipelines, "track experiments in your
  local Git repo (**no servers needed**)", compare any data/code/parameters/
  metrics, and reproduce anyone's experiment. `dvc stage add -d … -o … -M
  metrics.json` records dependencies, outputs and a metrics file; data lives in
  a cache outside Git.
- **Superior mechanism:** a **local experiment ledger with dependency hashes
  and a metrics file**. Reproducibility is a property of the checked-in
  metadata, not of a hosted experiment service; remotes are optional and only
  for sharing.
- **Our gap:** `evidence/*.json` reports are regenerated with fresh timestamps
  but carry no digest of the inputs that produced them. There is no ledger
  linking "command + input hashes + output hashes + UTC date", so a report
  cannot be independently reproduced or shown to be stale.
- **Concrete code task:** add `scripts/hux_repro_ledger.py` and
  `evidence/repro-ledger.json`: record `sha256` of named inputs (scripts,
  canon data, fixtures), the exact command, `sha256` of each output and a UTC
  timestamp; add a `--verify` mode that re-hashes inputs and outputs and fails
  on drift. No remote, no git operation, no network.
- **Acceptance command:**
  `python3 scripts/hux_repro_ledger.py --inputs scripts/prototype_check.py,canon/data/findings.jsonl --outputs evidence/prototype-check.json --json evidence/repro-ledger.json && python3 scripts/hux_repro_ledger.py --verify evidence/repro-ledger.json`
- **Vision clause:** "No recipes being re-used and recycled" — every evidence
  artefact must be traceable to the exact inputs that made it.
- **Confidence:** High — live README verified 2026-11-29 (Apache-2.0, local
  experiment tracking with no servers, dependency/output/metrics stages).

## 14. attest-build-provenance

- **Repo URL:** https://github.com/actions/attest-build-provenance
- **What it does:** MIT GitHub Action that generates signed build-provenance
  attestations: a subject (artifact name + digest) bound to a SLSA v1.0
  provenance predicate in in-toto format, signed with a short-lived Sigstore
  certificate, verifiable with `gh attestation verify`. Version 4 is a wrapper
  over `actions/attest`.
- **Superior mechanism:** the verifier needs **no trust in the producer** — it
  checks a signed digest binding, so "this artifact came from this build" is a
  checkable statement rather than an assertion. The subject is a hash, not a
  label.
- **Our gap:** corpus hashes exist (`evidence/baseline-current.sha256`,
  `evidence/canon_manifest.sha256`) but no evidence artefact has a record
  binding its own digest to the command and inputs that produced it. Nothing
  can be verified by a third party without rerunning our scripts.
- **Concrete code task:** first record a decision in
  `docs/decisions/ADR-00XX-local-provenance.md` (do **not** add a workflow —
  Stage 0 freeze bans `.github/workflows/`). Then add
  `scripts/hux_attestation_stub.py`: emit an **unsigned** in-toto-shaped JSON
  `{subject: name+sha256, predicate: {command, inputs, utc}}` plus a `--verify`
  mode; stamp `NOT SIGNED / NOT PROVEN` on every output.
- **Acceptance command:**
  `python3 scripts/hux_attestation_stub.py --subject evidence/prototype-check.json --command 'python3 scripts/prototype_check.py' --json evidence/provenance.json && python3 scripts/hux_attestation_stub.py --verify evidence/provenance.json && grep -q 'NOT SIGNED' evidence/provenance.json`
- **Vision clause:** "challenge dogma and standards" — replace "trust the
  badge" with "verify the digest", without importing a CI dependency.
- **Confidence:** Medium — live README verified 2026-11-29 (MIT, SLSA v1.0,
  in-toto, Sigstore, `gh attestation verify`). Caveat: GitHub-Actions-only and
  plan-limited; only the local, unsigned analogue is proposed now.

## 15. cookieconsent

- **Repo URL:** https://github.com/orestbida/cookieconsent
- **What it does:** MIT vanilla-JS consent plugin, v3.3.0, GDPR/CCPA-oriented.
  The slice-6 mechanism note records category-level script blocking before
  consent; the live README confirms MIT, v3.3.0, lightweight plain JS and a
  test workflow.
- **Superior mechanism:** the privacy-positive default is **not installing it
  at all** while the site has no non-essential scripts; if such scripts ever
  appear, categories are blocked before execution rather than after load.
  Consent is a runtime gate, not a banner.
- **Our gap:** `scripts/prototype_check.py` detects tracking APIs by static
  regex in code and `evidence/privacy-check.json` reports advisory hits, but
  there is no runtime state machine: if a future primitive adds an optional
  script, nothing enforces default-deny or one-click reversal.
- **Concrete code task:** add `engine/js/primitives/consent-gate.js` and
  `engine/tests/js/consent-gate.test.mjs`: a pure function
  `consentGate(state, category)` that denies everything by default, allows only
  explicitly granted categories, and is reversible in one step; no DOM, no
  storage, no network. Keep the control arm unreachable from the default
  barrel, matching the existing primitive convention in `engine/tests/js/`.
- **Acceptance command:**
  `node --test engine/tests/js/consent-gate.test.mjs && grep -Eq '^export .*consentGate' engine/js/primitives/consent-gate.js`
- **Vision clause:** "most of the internet is switching towards making
  websites … optimised for AI to collect and use data" — our counter-move is a
  default-deny gate.
- **Confidence:** High for MIT/v3.3.0/vanilla-JS (live README, 2026-11-29);
  the category-blocking detail is sourced from the slice-6 mechanism field, so
  the proposed gate is a local reimplementation rather than a direct copy.

---

## Cross-cutting observation

Nine of the fifteen mechanisms share one property that our current tooling
lacks: **they report the limits of their own measurement** — axe-core's
`incomplete`, pa11y-ci's separate exit 1, static-a11y-check's sentinel and
flake record, Speedometer's unmeasured preparation, WPT's `dryrun`, DVC's
input hashes. That is the concrete form of the project's `NOT PROVEN` rule:
not a disclaimer appended to a claim, but an instrument that cannot produce a
claim beyond what it actually observed.
