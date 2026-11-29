<!--
SPDX-License-Identifier: Apache-2.0 OR MIT
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
-->

# RE-6 — verification-tool reverse engineer (research slice 6)

**Status: ADVISORY EVIDENCE ONLY.** These are observations of upstream
documentation fetched over the network. Nothing below was executed in this
repository, no file was changed, no check was run, and **no gate claim** is
made. "Gap" means "not observed in the files listed", not "proven absent from
the whole project". "Integration task" is a proposed shape for a future
session, not implemented work.

Input: `evidence/research-slice-6.json` (count = 118 repos). Selection bias:
only repos with an observable verification / honesty mechanism were fetched.
Hosted-SaaS and data-collection repos in the slice (for example `langfuse`,
`openstatus`, `pirsch`, `activitywatch`, `aruneshmathur/dark-patterns`) were
deliberately **not used**. `GitGuardian/ggshield` was fetched for diligence but
excluded from the innovation list because its detection depends on a hosted
API; only local, offline mechanisms are proposed here.

## Fetch log (real URLs, this session)

Distinct repos fetched: **16** (> 14 required). All returned content unless
marked FAILED.

| # | Repo (from slice) | URL fetched |
| --- | --- | --- |
| 1 | `GoogleChrome/lighthouse` | `https://github.com/GoogleChrome/lighthouse` |
| 2 | `GoogleChrome/lighthouse` | `https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md` |
| 3 | `mfrachet/cypress-audit` | `https://github.com/mfrachet/cypress-audit` |
| 4 | `mfrachet/cypress-audit` | `https://mfrachet.github.io/cypress-audit/` |
| 5 | `mfrachet/cypress-audit` | `https://mfrachet.github.io/cypress-audit/start-with-why.html` |
| 6 | `pa11y/pa11y-ci` | `https://github.com/pa11y/pa11y-ci` |
| 7 | `americanexpress/jest-image-snapshot` | `https://github.com/americanexpress/jest-image-snapshot` |
| 8 | `kubernetes/enhancements` | `https://github.com/kubernetes/enhancements` |
| 9 | `kubernetes/enhancements` | `https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/NNNN-kep-template/README.md` |
| 10 | `harfbuzz/harfbuzz` | `https://raw.githubusercontent.com/harfbuzz/harfbuzz/main/README.md` |
| 11 | `harfbuzz/harfbuzz` | `https://raw.githubusercontent.com/harfbuzz/harfbuzz/main/TESTING.md` |
| 12 | `harfbuzz/harfbuzz` | `https://raw.githubusercontent.com/harfbuzz/harfbuzz/main/test/fuzzing/README.md` |
| 13 | `unicode-org/icu4x` | `https://raw.githubusercontent.com/unicode-org/icu4x/main/README.md` |
| 14 | `tink-crypto/tink` | `https://raw.githubusercontent.com/tink-crypto/tink/master/README.md` |
| 15 | `exercism/exercism` | `https://raw.githubusercontent.com/exercism/exercism/main/README.md` (thin; not used as an innovation) |
| 16 | `donmccurdy/glTF-Transform` | `https://raw.githubusercontent.com/donmccurdy/glTF-Transform/main/README.md` |
| 17 | `microsoft/playwright` | `https://raw.githubusercontent.com/microsoft/playwright/main/README.md` |
| 18 | `11ty/eleventy` | `https://raw.githubusercontent.com/11ty/eleventy/main/README.md` |
| 19 | `GitGuardian/ggshield` | `https://raw.githubusercontent.com/GitGuardian/ggshield/main/README.md` (excluded: hosted API) |
| 20 | `w3ctag/design-principles` | `https://raw.githubusercontent.com/w3ctag/design-principles/main/README.md` |
| 21 | `googlefonts/fontmake` | `https://raw.githubusercontent.com/googlefonts/fontmake/main/README.md` (thin; not used) |
| 22 | `vaadin/web-components` | `https://raw.githubusercontent.com/vaadin/web-components/main/README.md` (inventory only; not used) |
| — | `microsoft/tabster` | `https://raw.githubusercontent.com/microsoft/tabster/main/README.md` — **FAILED 404**, not used |
| — | `mfrachet/cypress-audit` | `https://mfrachet.github.io/cypress-audit/lighthouse.html` — **FAILED 404**, not used |

---

## Innovation 1 — tri-state exit taxonomy with a distinct "technical fault" bucket

- **Repo URL:** `https://github.com/pa11y/pa11y-ci`
- **URL fetched:** `https://github.com/pa11y/pa11y-ci`
- **Mechanism:** Three different exits — `0` all pages passed, `1` technical fault (bad config / sitemap could not be loaded), `2` findings reached the threshold — with a default CLI threshold of `0`, plus an explicit statement that a pass is not a conformance guarantee. A runner failure can never be silently read as "no problems".
- **Evidence quote:** "*Pa11y CI failed due to a technical fault, such as an invalid configuration or a sitemap that could not be loaded*"; "*Passing these checks does not guarantee that your site is accessible or complies with accessibility standards.*"
- **Gap:** `scripts/prototype_check.py` uses `PASS, FAIL, SKIPPED` but returns a single non-zero (`1`) for both a found violation and an unverifiable check (lines 56, 541). `scripts/site_check.py` raises `CheckError` and aborts the whole run, so there is no per-view record of "could not verify".
- **Integration task — exact target:** `scripts/prototype_check.py`. Code shape: add `INCOMPLETE` to the result enum; map every current `SKIPPED` to `INCOMPLETE`; report shape `{"checks":[{name,status,detail}],"incomplete":[...]}`; exit shape `0` clean / `1` findings / `2` unable-to-verify. Companion test file `engine/tests/python/test_prototype_status_taxonomy.py` asserts that a missing `node` produces `INCOMPLETE` + exit `2`, never `FAIL`.
- **Vision clause:** A label that says "not proven" only protects the human reader if it is distinguishable from "proved bad"; this keeps honesty legible rather than decorative.
- **Confidence:** High (quote and exit table fetched directly).

## Innovation 2 — report measurement dispersion, not a single lucky number

- **Repo URL:** `https://github.com/GoogleChrome/lighthouse`
- **URL fetched:** `https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md`
- **Mechanism:** Treat one measurement as insufficient; compare medians/percentiles across repeated runs and tabulate which sources of variance are mitigated by which throttling strategy, including honest "NO MITIGATION" cells.
- **Evidence quote:** "*The median Lighthouse score of 5 runs is twice as stable as 1 run*"; "*use aggregate values like the median, 90th percentile, or even min/max instead of single test results.*"
- **Gap:** `scripts/site_check.py` `field()` (line 101) re-extracts one value per report with no sample count; `scripts/prototype_check.py` records one `node --check` exit. Neither reports dispersion, so a single run is presented as a settled fact.
- **Integration task — exact target:** `scripts/site_check.py`. Code shape: change extracted-record shape to `{"value":str,"samples":int,"method":"single"|"median-of-N","spread":str|null}`; require `samples >= 3` before any numeric score may be printed as a value, otherwise the record is `INCOMPLETE`. Companion `engine/tests/python/test_evidence_dispersion.py` feeds a report with no sample count and requires fail-closed.
- **Vision clause:** Numbers shown to a designer should carry their uncertainty; a precise-looking number without its error bar is a small lie.
- **Confidence:** High.

## Innovation 3 — baseline snapshots with an explicit update ritual and a partial-suite warning

- **Repo URL:** `https://github.com/americanexpress/jest-image-snapshot`
- **URL fetched:** `https://github.com/americanexpress/jest-image-snapshot`
- **Mechanism:** Persist a baseline image on first run, compare on later runs, require a deliberate `--updateSnapshot`/`-u` to change it; store the received image on failure; document that the obsolete-snapshot reporter must not be run on a partial suite because it would misclassify unrun tests.
- **Evidence quote:** "*To update the stored image snapshot run Jest with `--updateSnapshot` or `-u` argument.*"; "*Do not run a *partial* test suite with this flag as it may consider snapshots of tests that weren't run to be obsolete.*"
- **Gap:** `engine/tests/python/test_corrupted_fixture.py` injects one corruption into a temp copy, but there is no test that a *stale* baseline (`evidence/baseline-current.sha256`) is rejected until deliberately updated; `scripts/site_check.py` has no baseline-of-record for strip values.
- **Integration task — exact targets:** `engine/tests/python/test_corrupted_fixture.py` and `scripts/site_check.py`. Code shape: add `test_baseline_drift_is_hard_failure` — copy `evidence/baseline-current.sha256` into `tempfile.TemporaryDirectory`, mutate one hash, require non-zero; in `site_check.py` add optional `--baseline <path>` and a separate `--update-baseline` write mode that is explicitly forbidden in CI configuration.
- **Vision clause:** A change to what counts as good must be chosen, not silently absorbed — that is the "no recycled recipes" rule applied to evidence.
- **Confidence:** High.

## Innovation 4 — fuzz corpus plus a second-implementation parity oracle

- **Repo URL:** `https://github.com/harfbuzz/harfbuzz`
- **URL fetched:** `https://raw.githubusercontent.com/harfbuzz/harfbuzz/main/test/fuzzing/README.md`
- **Mechanism:** Separate robustness fuzzers driven by a corpus and bounded by `-max_len`, **plus** a distinct correctness test that recomputes the same result through an independent algorithm specifically to catch implementation divergence, restricted to valid inputs.
- **Evidence quote:** "*fuzzbuild/test/fuzzing/hb-{shape,raster,vector,gpu,subset,repacker,depend}-fuzzer [-max_len=2048] [CORPUS_DIR]*"; "*the closure parity test validates correctness by emulating the glyph closure calculation used for subsetting with one generated from the dependency graph to avoid implementation divergence.*"
- **Gap:** `engine/tests/**` uses hand-written fixed fixtures; the only negative control is a single injected DP copy in `test_corrupted_fixture.py`. No generated inputs and no independent oracle exist.
- **Integration task — exact target:** new `engine/tests/python/test_property_parity.py`. Code shape: `SEED = 20261129`; `rng = random.Random(SEED)`; generate N=200 seeded mutations of a fixture; compute result via the primary CLI and via a small independent reference function; `assertEqual` on every case; report shape `{"seed":...,"cases":200,"divergences":0}`; any divergence is `FAIL`.
- **Vision clause:** Generated cases find the harms nobody wrote a fixture for, which is how "what humans don't like to experience" gets caught before release.
- **Confidence:** High (mechanism is explicit in fetched doc; the engine mapping is an adaptation).

## Innovation 5 — an instrumented runner arm recorded in the evidence

- **Repo URL:** `https://github.com/harfbuzz/harfbuzz`
- **URL fetched:** `https://raw.githubusercontent.com/harfbuzz/harfbuzz/main/TESTING.md`
- **Mechanism:** A separate build configured with AddressSanitizer (`-Db_sanitize=address`) runs the *same* test suite, so memory faults fail the existing checks instead of living in a different, unenforced pipeline.
- **Evidence quote:** "*meson setup build -Db_sanitize=address --reconfigure / meson compile -C build / meson test -C build*"
- **Gap:** `scripts/prototype_check.py` captures a real `node --check` exit but records no runner version/flags/instrumentation; `scripts/site_check.py` states "Stdlib only; no network, no clock" but does not record which environment produced a green result.
- **Integration task — exact target:** `scripts/prototype_check.py`. Code shape: add `{"runtime":{"binary":"node","version":<captured>,"flags":[],"instrumented":false}}` to the report; if a check is marked `requires-instrumentation`, refuse `PASS` when `instrumented` is false. Companion `engine/tests/python/test_runner_provenance.py` asserts version/flags are present or the status is `INCOMPLETE`.
- **Vision clause:** Evidence about an artefact is only honest when it also says what ran it.
- **Confidence:** Medium (upstream mechanism is clear; this is a transferred pattern, not a literal port).

## Innovation 6 — inline UNRESOLVED markers and provisional status

- **Repo URL:** `https://github.com/kubernetes/enhancements`
- **URL fetched:** `https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/NNNN-kep-template/README.md`
- **Mechanism:** A document can be merged while explicitly provisional; contested sections are wrapped in `<<[UNRESOLVED ...]>>` markers so no reader can mistake an argued point for a decision.
- **Evidence quote:** "*Just because a KEP is merged does not mean it is complete or approved. Any KEP marked as `provisional` is a working document*"; "*<<[UNRESOLVED optional short context or usernames ]>> Stuff that is being argued.*"
- **Gap:** `scripts/site_check.py` `field()` extracts a score/date/sample and treats a regex hit as settled; neither checker has a representation for "this value is contested".
- **Integration task — exact target:** `scripts/site_check.py`. Code shape: strip record gains `"unresolved":[{"field":..., "reason":..., "source":...}]`; `field()` returns `INCOMPLETE` (not a value) when the matched text sits inside an `UNRESOLVED` region. Companion `engine/tests/python/test_unresolved_strip.py` asserts such a strip cannot be rendered as a claim.
- **Vision clause:** Saying "we don't know yet" in the artefact itself is more respectful than a confident label a human will rely on.
- **Confidence:** High.

## Innovation 7 — maturity ladder with a flake-free window and open-defect veto

- **Repo URL:** `https://github.com/kubernetes/enhancements`
- **URL fetched:** `https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/NNNN-kep-template/README.md`; `https://github.com/kubernetes/enhancements`
- **Mechanism:** Alpha/beta/stable graduation criteria where beta requires all functional, security, monitoring and testing requirements resolved, GA requires time for feedback, and promotion is blocked by recent flakes.
- **Evidence quote:** "*We expect no non-infra related flakes in the last month as a GA graduation criteria.*"; "*Generally we also wait at least two releases between beta and GA/stable, because there's no opportunity for user feedback, or even bug reports*"
- **Gap:** `engine/tests/README.md` records a real open defect (directory-form `node --test` fails on node v24) as "reported, not waived", but there is no rule preventing a success label while that defect is open, and no run-count requirement.
- **Integration task — exact targets:** `engine/tests/README.md` + new `engine/tests/python/test_maturity_ladder.py`. Code shape: status shape `ALPHA` (single run) → `BETA` (3 consecutive green runs) → `STABLE` (green runs on ≥2 distinct invocations with zero open defects for that check); the checker reads a small `open_defects` list and vetoes `STABLE`; print the ladder state in the report, never a bare "pass".
- **Vision clause:** A one-off green run must not be marketed as certainty; staged labels tell the human exactly how much to trust.
- **Confidence:** High.

## Innovation 8 — seeded golden output with an explicit data-presence failure

- **Repo URL:** `https://github.com/unicode-org/icu4x`
- **URL fetched:** `https://raw.githubusercontent.com/unicode-org/icu4x/main/README.md`
- **Mechanism:** Quick-start example is itself a test: a fixed input produces an exact expected localized string via `assert_eq!`, and missing backing data fails explicitly via `.expect(...)` instead of silently formatting something else.
- **Evidence quote:** "*assert_eq!(formatted_date, \"12 de septiembre de 2020\");*"; "*expect(\"locale should be present in compiled data\")*"
- **Gap:** `engine/tests/python/test_*.py` assert counts/stamps but have no data-driven golden string with a hard failure when the backing data is absent; `scripts/prototype_check.py` checks the negative-control arm with a minimal DOM stub, not a seeded app state with a known expected string.
- **Integration task — exact target:** new `engine/tests/python/test_seeded_golden.py`. Code shape: fixture files `{"input":{"locale":"...","variant":"..."},"expected":"..."}` under a temp copy; run the real CLI/JS path; `assertEqual(actual, expected)`; separately assert the missing-data branch raises; record `fixture_sha256` and `expected` in the JSON report.
- **Vision clause:** A concrete expected sentence a human can read is stronger evidence than an abstract "validated" badge.
- **Confidence:** High.

## Innovation 9 — honest per-component maturity labels

- **Repo URL:** `https://github.com/tink-crypto/tink`
- **URL fetched:** `https://raw.githubusercontent.com/tink-crypto/tink/master/README.md`
- **Mechanism:** The README separates production-ready language bindings from a component explicitly marked alpha and restricted to testing, so a project-level reputation does not vouch for every part.
- **Evidence quote:** "*Javascript/Typescript is in an alpha state and should only be used for testing.*"; "*extensive testing*"
- **Gap:** `scripts/site_check.py` emits one certification status per view; `scripts/prototype_check.py` stamps all three prototypes identically. No component-level maturity exists.
- **Integration task — exact target:** `scripts/site_check.py`. Code shape: strip record gains `{"component":str,"maturity":"alpha"|"beta"|"stable"}`; an `alpha` record must also carry `"caveat":"testing only"` and may not print a stable-style label. Companion `engine/tests/python/test_component_maturity.py` asserts an alpha component cannot render as stable.
- **Vision clause:** One successful audit should never quietly certify the immature part of a system.
- **Confidence:** High.

## Innovation 10 — cross-cutting audits executed inside the real harness

- **Repo URL:** `https://github.com/mfrachet/cypress-audit`
- **URL fetched:** `https://mfrachet.github.io/cypress-audit/start-with-why.html` (repo page also fetched: `https://github.com/mfrachet/cypress-audit`)
- **Mechanism:** Rather than maintaining a parallel audit workflow, put the audit tools behind the same custom commands the E2E suite already uses, so the verification runs on the same page state as the test.
- **Evidence quote:** "*The idea behind `@cypress-audit/*` is to aggregate all the underlying configurations behind dedicated Cypress custom commands ... you can run cross-cutting verifications directly inside your tests.*"
- **Gap:** `scripts/prototype_check.py` observes the negative-control arm in a VM with a stub DOM; `evidence/axe-smoke.md` is a separate artifact from `engine/tests/**`. Nothing imports the same checker into the behavioural harness.
- **Integration task — exact target:** new `engine/tests/js/audit-in-harness.test.mjs`. Code shape: import the checker module used by the CLI (node built-ins only), run a seeded fixture through it in the same process, assert the returned status object, and record the hash of `evidence/axe-smoke.md` in the report so the two cannot drift silently.
- **Vision clause:** One harness for real behaviour beats a separate "proof" that never exercises what ships.
- **Confidence:** Medium (fetched docs are thin on thresholds; mechanism is explicit but the engine mapping is a design proposal).

## Innovation 11 — replayable failure evidence captured on first retry/failure

- **Repo URL:** `https://github.com/microsoft/playwright`
- **URL fetched:** `https://raw.githubusercontent.com/microsoft/playwright/main/README.md`
- **Mechanism:** Capture traces/screenshots/videos on failure (`trace: 'on-first-retry'`), with full browser isolation per test, and expose an inspector for every action, DOM snapshot and network request.
- **Evidence quote:** "*Capture execution traces, screenshots, and videos on failure. Inspect every action, DOM snapshot, network request, and console message in the Trace Viewer*"; "*trace: 'on-first-retry'*"
- **Gap:** `scripts/prototype_check.py` records which arm activated but leaves no replayable trace of a failing run; `scripts/site_check.py` writes a JSON verdict with no step-level record.
- **Integration task — exact target:** `scripts/prototype_check.py`. Code shape: report gains `{"trace":{"mode":"on-failure","steps":[...],"artifact":<path under evidence/watch/>}}`; on non-zero write step entries containing check name, status and masked-code snippet; on clean runs the trace is empty. Companion `engine/tests/python/test_failure_trace.py` asserts trace exists on failure and is empty on clean.
- **Vision clause:** A failure a human can inspect is a failure they can actually fix.
- **Confidence:** High.

## Innovation 12 — a dedicated performance-regression budget beside correctness tests

- **Repo URL:** `https://github.com/11ty/eleventy`
- **URL fetched:** `https://raw.githubusercontent.com/11ty/eleventy/main/README.md`
- **Mechanism:** Maintain a separate benchmark suite for performance regressions alongside unit and browser-mode test suites, each in CI — cost is a tracked property, not an afterthought.
- **Evidence quote:** "*We have a few test suites, for various reasons: ... Benchmark for Performance Regressions*"
- **Gap:** No performance budget exists in `engine/tests/**`; the `soundBudget` JS test counts sound events, not time or bytes; neither checker records a cost number or limit.
- **Integration task — exact target:** new `engine/tests/python/test_budget.py`. Code shape: read a declared budget from `evidence/config.json` shape `{"budgets":{"cli_audit_ms":<int>}}`; run the CLI 3 times on a seeded fixture, take the median, assert `median <= budget` and record `{"samples":3,"median_ms":...}`; exceeding the budget is `FAIL`, not a warning.
- **Vision clause:** Respecting a person's time is a UX property; bounding cost is as much design work as bounding correctness.
- **Confidence:** Medium-High.

## Innovation 13 — reproducible transformation verified by dual builds

- **Repo URL:** `https://github.com/donmccurdy/glTF-Transform`
- **URL fetched:** `https://raw.githubusercontent.com/donmccurdy/glTF-Transform/main/README.md`
- **Mechanism:** Deterministic, lossless low-level transformations where indices and byte offsets are managed by the tool, making output reproducible enough to diff and trust.
- **Evidence quote:** "*provides fast, reproducible, and lossless control of the low-level details in a 3D model. The API automatically manages array indices and byte offsets*"
- **Gap:** `scripts/site_check.py` re-extracts numbers from an existing build but never rebuilds from the same corpus to prove identical output; `scripts/prototype_check.py` checks labels, not reproducibility.
- **Integration task — exact target:** new `engine/tests/python/test_reproducible_build.py`. Code shape: build the same certified fixture into two `tempfile.TemporaryDirectory` paths, compare file-by-file SHA-256, require identical sets and hashes; write the agreed manifest hash in `evidence/canon_manifest.sha256`-style format; any diff is `FAIL`.
- **Vision clause:** Reproducibility is what turns a claim into a recipe another human can actually verify.
- **Confidence:** Medium-High (upstream states reproducibility; the dual-build test is a proposed analogue).

## Innovation 14 — evidence anchors required for every finding, with consensus rollback

- **Repo URL:** `https://github.com/w3ctag/design-principles`
- **URL fetched:** `https://raw.githubusercontent.com/w3ctag/design-principles/main/README.md`
- **Mechanism:** Proposed principles are evaluated against explicit criteria including groundedness and evidence; changes merged without consensus should be backed by better evidence or backed out.
- **Evidence quote:** "*These criteria support consistent evaluation of proposed principles. They are not strict rules and may not all apply in every case. Principles should be: ... Evidence-based.*"; "*we'll either quickly find better evidence or back out the change*"
- **Gap:** `scripts/prototype_check.py` README check requires a finding ID, `Cost: 0` and "no measured outcome" but **no evidence path**; `scripts/site_check.py` re-extracts numbers from reports without requiring the report to be cited.
- **Integration task — exact target:** `scripts/prototype_check.py` (README section). Code shape: require an `Evidence:` line shaped `Evidence: <relative path> — "<short quote>"`; existence of the path and presence of the quote are checked; missing anchor yields `INCOMPLETE`. Companion `engine/tests/python/test_evidence_anchor.py` asserts a README with a finding ID but no anchor does not pass.
- **Vision clause:** "Design for humans first" needs reasons a human can follow, not assertions they must take on faith.
- **Confidence:** High.

## Innovation 15 — external adversarial negative-vector corpus

- **Repo URL:** `https://github.com/tink-crypto/tink`
- **URL fetched:** `https://raw.githubusercontent.com/tink-crypto/tink/master/README.md`
- **Mechanism:** Build the library from experience "fixing weaknesses in implementations" with a public adversarial test-vector project, i.e. negative cases come from an external corpus rather than from the implementer's imagination. *(Explicit inference: the README links to that corpus in the sentence quoted; the corpus-driven testing practice is the standard reading of that link, not a sentence copied from the page.)*
- **Evidence quote:** "*born out of our extensive experience working with Google's product teams, [fixing weaknesses in implementations](https://github.com/google/wycheproof)*"
- **Gap:** `engine/tests/python/test_corrupted_fixture.py` uses one injected copy as its negative control; there is no corpus of adversarial mutations with expected outcomes, so a whole class of past mistakes is untested.
- **Integration task — exact target:** new `engine/tests/python/test_adversarial_vectors.py`. Code shape: a directory of vector files `{"name":..., "mutation":<patch spec>, "expected":"FAIL"|"INCOMPLETE"}`; iterate every vector into a temp fixture copy; assert the gate returns non-zero with the expected finding token; any vector that passes is `FAIL`.
- **Vision clause:** The founding vision says what was done badly must become a lesson — adversarial vectors are that lesson in executable form.
- **Confidence:** Medium (upstream evidence is a link + characterisation; mechanism mapping is an inference, flagged as such).

---

## Summary of priority order for a future session

1. Highest confidence + lowest effort: innovations 1, 6, 9, 14 (status/caveat fields and evidence anchors).
2. Highest anti-green-theatre value: innovations 3, 4, 7, 15 (baseline ritual, oracle parity, flake veto, adversarial corpus).
3. Longer horizon: innovations 2, 5, 10, 11, 12, 13 (dispersion, provenance, harness unification, traces, budgets, reproducibility).

**Closing honesty note:** none of the above was implemented, none of it was run,
and the word "gate" appears here only in the names of upstream projects. The
existing `engine/tests/README.md` already labels itself "NOT PROVEN — advisory
evidence, not a gate"; this document inherits exactly that status.
