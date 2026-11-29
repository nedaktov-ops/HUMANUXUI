<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Component incorporation — slice-1..8 candidates and the six adopted mechanisms

**Date:** 2026-11-29. **Recorder:** CODE AGENT X-7 (single-surface integrator).
**Status:** `NOT PROVEN — advisory evidence, not a gate, not a conformance or
outcome claim`. **Cost: 0.** No git write, no credential, no corpus/canon edit,
no dependency, no hosted service and no gate advance. Every URL below is copied
from the slice register files or from a fetched repository page; none is
invented. No source code was vendored from any candidate repository: only a
mechanism idea was re-derived locally, in stdlib/offline code.

## 1. Scope and honest count

The eight analyst registers live in `evidence/component-analysis/slice-1.md`
through `slice-8.md` (with their `evidence/github-slice-N.json` inputs). Counting
the candidate rows actually enumerated in those registers gives:

| Slice | Register | Candidate rows | Theme | Verification recorded in the register |
| --- | --- | ---: | --- | --- |
| 1 | `slice-1.md` | 16 | Accessibility and human judgement | 15 repository homepages fetched (cap) |
| 2 | `slice-2.md` | 14 | Local-first / data | 15 pages fetched (cap) |
| 3 | `slice-3.md` | 14 | Consent and anti-surveillance | 14 pages fetched |
| 4 | `slice-4.md` | 14 | Motion, immersion, budgeted feedback | 14 pages fetched |
| 5 | `slice-5.md` | 17 | Component / token system | 15 pages fetched (cap) |
| 6 | `slice-6.md` | 15 | Measurement and deterministic verification | 15 pages fetched |
| 7 | `slice-7.md` | 14 | Human-first AI | 14 pages fetched |
| 8 | `slice-8.md` | 16 | Platform architecture | 15 pages fetched (cap); C8-16 evidence-only |

**Total enumerated candidates: 120** (16+14+14+14+17+15+14+16). The task brief
described "122 candidate components"; the two-figure difference is recorded
here rather than resolved by inventing two entries. Unsampled repository rows
in the underlying JSON slices were not re-audited by X-7; no row was scored,
ranked or certified. The counted per-slice figures come from the register
headings/index tables, not from memory.

## 2. Candidate register (all enumerated rows)

IDs are local labels for this summary (`S1-*` etc.) except where the slice
already assigns an ID (`C-01`, `C8-01`, ...). "Source URL" repeats the URL the
slice register records; see the slice file for the mechanism, gap, proposed
code task and confidence.

### Slice 1
| ID | Candidate | Source URL |
| --- | --- | --- |
| S1-1 | 1. Guidepup — real screen-reader automation | https://github.com/guidepup/guidepup |
| S1-2 | 2. Accessibility Insights for Web — guided manual inspection | https://github.com/microsoft/accessibility-insights-web |
| S1-3 | 3. React Spectrum / React Aria (Adobe) — accessible behaviour as primitives | https://github.com/adobe/react-spectrum |
| S1-4 | 4. contrastcap — decisive contrast where axe says "needs review" | https://github.com/icjia/contrastcap-mcp |
| S1-5 | 5. Magpie / user-research-assistant — a whole-study research instrument | https://github.com/kirstenhosic/user-research-assistant |
| S1-6 | 6. ODK Collect — offline research Forms that survive the field | https://github.com/getodk/collect |
| S1-7 | 7. gametime-longitudinal — reproducible human-outcome measurement | https://github.com/digital-wellbeing/gametime-longitudinal |
| S1-8 | 8. readabilityCheckerCLI — plain-language evidence over real pages | https://github.com/heydon/readabilitycheckercli |
| S1-9 | 9. Swiss Post Design System — inclusive patterns with tokens and guidance | https://github.com/swisspost/design-system |
| S1-10 | 10. Headless UI — behaviour with no styling hostage | https://github.com/tailwindlabs/headlessui |
| S1-11 | 11. W3C WCAG — cite the criteria, don't reinvent them | https://github.com/w3c/wcag |
| S1-12 | 12. Radix Colors — a step-semantic, accessible colour system | https://github.com/radix-ui/colors |
| S1-13 | 13. Accessibility Test Framework for Android — separate machine checks from human judgement | https://github.com/google/accessibility-test-framework-for-android |
| S1-14 | 14. Privacy Badger — local learning of invisible trackers | https://github.com/efforg/privacybadger |
| S1-15 | 15. Consent-O-Matic — consent preferences that persist and withdraw | https://github.com/cavi-au/consent-o-matic |
| S1-16 | 16. Koko Analytics (free core only) — counts without people | https://github.com/ibericode/koko-analytics |

### Slice 2
| ID | Candidate | Source URL |
| --- | --- | --- |
| S2-1 | https://github.com/automerge/automerge | https://github.com/automerge/automerge |
| S2-2 | https://github.com/yjs/yjs | https://github.com/yjs/yjs |
| S2-3 | https://github.com/rocicorp/mono | https://github.com/rocicorp/mono |
| S2-4 | https://github.com/opendatakit/collect (fetch redirected to `getodk/collect`) | https://github.com/opendatakit/collect (fetch redirected to `getodk/collect`) |
| S2-5 | https://github.com/ipfs/kubo | https://github.com/ipfs/kubo |
| S2-6 | https://github.com/prisma/prisma (fetch redirected to `prisma/orm`) | https://github.com/prisma/prisma (fetch redirected to `prisma/orm`) |
| S2-7 | https://github.com/in-toto/attestation | https://github.com/in-toto/attestation |
| S2-8 | https://github.com/ggml-org/llama.cpp | https://github.com/ggml-org/llama.cpp |
| S2-9 | https://github.com/bluesky-social/atproto | https://github.com/bluesky-social/atproto |
| S2-10 | https://github.com/nostr-protocol/nips | https://github.com/nostr-protocol/nips |
| S2-11 | https://github.com/jquense/yup | https://github.com/jquense/yup |
| S2-12 | https://github.com/ueberdosis/hocuspocus | https://github.com/ueberdosis/hocuspocus |
| S2-13 | https://github.com/pre-commit/pre-commit | https://github.com/pre-commit/pre-commit |
| S2-14 | https://github.com/semantic-release/semantic-release | https://github.com/semantic-release/semantic-release |

### Slice 3
| ID | Candidate | Source URL |
| --- | --- | --- |
| S3-1 | https://github.com/fabiodalez-dev/FAZ-Cookie-Manager | https://github.com/fabiodalez-dev/FAZ-Cookie-Manager |
| S3-2 | https://github.com/electerious/Ackee | https://github.com/electerious/Ackee |
| S3-3 | https://github.com/trufflesecurity/trufflehog | https://github.com/trufflesecurity/trufflehog |
| S3-4 | https://github.com/aboutcode-org/scancode-toolkit | https://github.com/aboutcode-org/scancode-toolkit |
| S3-5 | https://github.com/licensee/licensee | https://github.com/licensee/licensee |
| S3-6 | https://github.com/actions/attest | https://github.com/actions/attest |
| S3-7 | https://github.com/evilmartians/lefthook | https://github.com/evilmartians/lefthook |
| S3-8 | https://github.com/anonaddy/anonaddy | https://github.com/anonaddy/anonaddy |
| S3-9 | https://github.com/chatmail/core | https://github.com/chatmail/core |
| S3-10 | https://github.com/pi-hole/pi-hole | https://github.com/pi-hole/pi-hole |
| S3-11 | https://github.com/denoland/deno | https://github.com/denoland/deno |
| S3-12 | https://github.com/ajv-validator/ajv | https://github.com/ajv-validator/ajv |
| S3-13 | https://github.com/remarkjs/remark-lint | https://github.com/remarkjs/remark-lint |
| S3-14 | https://github.com/spruceid/didkit | https://github.com/spruceid/didkit |

### Slice 4
| ID | Candidate | Source URL |
| --- | --- | --- |
| C-01 | https://github.com/mrdoob/three.js | https://github.com/mrdoob/three.js |
| C-02 | https://github.com/d3/d3-transition | https://github.com/d3/d3-transition |
| C-03 | https://github.com/zingchart/zingtouch | https://github.com/zingchart/zingtouch |
| C-04 | https://github.com/sunilanumolu/react-native-adaptive-haptics | https://github.com/sunilanumolu/react-native-adaptive-haptics |
| C-05 | https://github.com/LChouRepo/MotionCalm | https://github.com/LChouRepo/MotionCalm |
| C-06 | https://github.com/bvaughn/react-window | https://github.com/bvaughn/react-window |
| C-07 | https://github.com/GoogleChrome/workbox | https://github.com/GoogleChrome/workbox |
| C-08 | https://github.com/focus-trap/focus-trap | https://github.com/focus-trap/focus-trap |
| C-09 | https://github.com/sveltejs/svelte | https://github.com/sveltejs/svelte |
| C-10 | https://github.com/tsparticles/tsparticles | https://github.com/tsparticles/tsparticles |
| C-11 | https://github.com/adityareddy-dev/react-inp-blame | https://github.com/adityareddy-dev/react-inp-blame |
| C-12 | https://github.com/siddharthkp/bundlesize | https://github.com/siddharthkp/bundlesize |
| C-13 | https://github.com/iamhosseindhv/notistack | https://github.com/iamhosseindhv/notistack |
| C-14 | https://github.com/esthor/react-native-swipeable-list | https://github.com/esthor/react-native-swipeable-list |

### Slice 5
| ID | Candidate | Source URL |
| --- | --- | --- |
| C-01 | vanilla-extract: a typed token contract compiled to scoped variables | https://github.com/vanilla-extract-css/vanilla-extract |
| C-02 | AnimaApp/design-token-validator: DTCG conformance as a list of actionable errors | https://github.com/animaapp/design-token-validator |
| C-03 | chakra-ui/zag: behaviour in framework-agnostic state machines | https://github.com/chakra-ui/zag |
| C-04 | mui/base-ui: "unstyled" as a governed, linted contribution contract | https://github.com/mui/base-ui |
| C-05 | chakra-ui/ark: tone-of-voice and changesets as contribution gates | https://github.com/chakra-ui/ark |
| C-06 | Design-Lint-Plugin/Design-Lint-Figma-Plugin: named rules, one test each, and a report of what is suppressed | https://github.com/Design-Lint-Plugin/Design-Lint-Figma-Plugin |
| C-07 | jsx-eslint/eslint-plugin-jsx-a11y: authoring-time accessibility rules | https://github.com/jsx-eslint/eslint-plugin-jsx-a11y |
| C-08 | html-validate/html-validate: an HTML contract in CI with an explicit ignore file | https://github.com/html-validate/html-validate |
| C-09 | AccessLint/accesslint: one core engine, many thin adapters, plus source-only auditing | https://github.com/AccessLint/accesslint |
| C-10 | microsoft/playwright: one browser harness with media emulation and trace artifacts | https://github.com/microsoft/playwright |
| C-11 | mfrachet/cypress-audit: budgets beside the test, not a badge after the fact | https://github.com/mfrachet/cypress-audit |
| C-12 | vitest-dev/vitest: checked-in component snapshots reviewed as diffs | https://github.com/vitest-dev/vitest |
| C-13 | storybookjs/test-runner: fail-closed snapshot policy via lifecycle hooks | https://github.com/storybookjs/test-runner |
| C-14 | pattern-lab/patternlab-node: a reviewable catalogue with per-package change notes | https://github.com/pattern-lab/patternlab-node |
| C-15 | alphagov/govuk-design-system: guidance and code separated, guidance linted | https://github.com/alphagov/govuk-design-system |
| C-16 | get-alex/alex: named prose rules with reviewable, explicit suppressions | https://github.com/get-alex/alex |
| C-17 | vale-cli/readability: golden file plus clean rewrite proves a rule is actionable | https://github.com/vale-cli/readability |

### Slice 6
| ID | Candidate | Source URL |
| --- | --- | --- |
| S6-1 | GoatCounter | https://github.com/arp242/goatcounter |
| S6-2 | Umami | https://github.com/umami-software/umami |
| S6-3 | SurveyJS Form Library | https://github.com/SurveyJS/survey-library |
| S6-4 | Quince | https://github.com/shawnbanasick/quince |
| S6-5 | RUXAILAB | https://github.com/ruxailab/RUXAILAB |
| S6-6 | axe-core | https://github.com/dequelabs/axe-core |
| S6-7 | pa11y-ci | https://github.com/pa11y/pa11y-ci |
| S6-8 | static-a11y-check | https://github.com/curlewlabs-com/static-a11y-check |
| S6-9 | Speedometer | https://github.com/WebKit/Speedometer |
| S6-10 | webpack-bundle-analyzer | https://github.com/webpack-contrib/webpack-bundle-analyzer |
| S6-11 | WebPageTest.api-nodejs | https://github.com/catchpoint/WebPageTest.api-nodejs |
| S6-12 | jest-image-snapshot | https://github.com/americanexpress/jest-image-snapshot |
| S6-13 | DVC | https://github.com/treeverse/dvc |
| S6-14 | attest-build-provenance | https://github.com/actions/attest-build-provenance |
| S6-15 | cookieconsent | https://github.com/orestbida/cookieconsent |

### Slice 7
| ID | Candidate | Source URL |
| --- | --- | --- |
| C1 | In-browser LLM inference with model-artifact integrity | https://github.com/mlc-ai/web-llm |
| C2 | Fully offline speech stack across embedded platforms | https://github.com/k2-fsa/sherpa-onnx |
| C3 | Tool-call approval cards as a UI primitive | https://github.com/assistant-ui/assistant-ui |
| C4 | Schema-first, validated and retried model output | https://github.com/567-labs/instructor |
| C5 | Externalised, reviewable policy for agent actions | https://github.com/open-policy-agent/opa |
| C6 | Explainability with quality metrics and certification | https://github.com/Trusted-AI/AIX360 |
| C7 | Disaggregated error/fairness/counterfactual assessment | https://github.com/microsoft/responsible-ai-toolbox |
| C8 | Structured explanation objects with method metadata | https://github.com/SeldonIO/alibi |
| C9 | Open, offline advisory provenance for component versions | https://github.com/google/osv-scanner |
| C10 | Local SBOM, secrets and misconfiguration in one binary | https://github.com/aquasecurity/trivy |
| C11 | Replayable typed event history and a local MCP-shaped bridge | https://github.com/katabase-ai/katakit |
| C12 | Confirmation, repair and undo for voice actions | https://github.com/VoiceUI-js/JSVoice |
| C13 | Local, durable archive of cited sources | https://github.com/ArchiveBox/ArchiveBox |
| C14 | Criteria-driven "overseer" eval for conversational dark patterns | https://github.com/esbenkc/DarkGPT |

### Slice 8
| ID | Candidate | Source URL |
| --- | --- | --- |
| C8-01 | vite-plugin-pwa | https://github.com/vite-pwa/vite-plugin-pwa |
| C8-02 | FormatJS | https://github.com/formatjs/formatjs |
| C8-03 | rtl-css-js | https://github.com/kentcdodds/rtl-css-js |
| C8-04 | Impact Framework (`if`) | https://github.com/green-software-foundation/if |
| C8-05 | SCI for OpenTelemetry (`sci-otel`) | https://github.com/green-software-foundation/sci-otel |
| C8-06 | LocalSend | https://github.com/localsend/localsend |
| C8-07 | expo-rich-haptics | https://github.com/hzblj/expo-rich-haptics |
| C8-08 | Brotli | https://github.com/google/brotli |
| C8-09 | lozad.js | https://github.com/apoorvsaxena/lozad.js |
| C8-10 | Qwik | https://github.com/qwikdev/qwik |
| C8-11 | Webrecorder pywb | https://github.com/webrecorder/pywb |
| C8-12 | DuckDB-Wasm | https://github.com/duckdb/duckdb-wasm |
| C8-13 | htmx | https://github.com/bigskysoftware/htmx |
| C8-14 | Realm JS | https://github.com/realm/realm-js |
| C8-15 | React Native for Web | https://github.com/necolas/react-native-web |
| C8-16 | PWA Asset Generator (evidence-only) | https://github.com/elegantapp/pwa-asset-generator |

## 3. The six incorporated mechanisms

Six agents (X-1..X-6) each incorporated one superior mechanism from the
registers above. "Incorporated" means the mechanism idea was re-derived locally
with stdlib/offline code; no repository code, package or service was copied,
installed or contacted. The incorporation records are
`evidence/component-analysis/incorporated-X1.md` … `incorporated-X6.md`.

| Agent | Candidate / source URL | Superior mechanism incorporated | Delivered surface | Evidence |
| --- | --- | --- | --- | --- |
| X-1 (honest-contrast) | `https://github.com/icjia/contrastcap-mcp` (S1-4) | Refuse an ambiguous contrast case: compute the WCAG ratio from declared colours and stamp a structured verdict instead of guessing. Pixel sampling, MCP server and hex fix suggestions were declined. | `engine/tokens/contrast.py` (new), wired into `engine/tokens/validate_tokens.py` as check C7 with `--contrast-threshold`. | `incorporated-X1.md` §Acceptance; `python3 -m unittest engine.tests.python.test_contrast -v` → 10 tests OK; `validate_tokens.py` exit 0 with C7 reported. |
| X-2 (deterministic-merge) | `https://github.com/automerge/automerge` (S2-1); `https://github.com/yjs/yjs` (S2-2) | LWW register per key with a total order over `(counter, actor, canonical value)`; content-addressed, replay-safe updates; equal-counter conflicts reported, never silently lost. | `engine/js/primitives/mergeable-state.js` + six `node:test` gates + `engine/evidence-bindings/mergeable-state.json`. | `incorporated-X2.md` §4; `node --test engine/tests/js/mergeable-state.test.mjs` → 6/6 pass; binding has 5 verbatim canon IDs. |
| X-3 (consent-effect realist) | `https://github.com/fabiodalez-dev/FAZ-Cookie-Manager` (S3-1) | Enforce consent *state*: withdrawal must delete the namespace and stop behaviours before an export can claim consent. Banner-only withdrawal is the isolated negative arm. | `engine/js/primitives/consent-effect.js` + seven `node:test` gates + `engine/evidence-bindings/consent-effect.json`. | `incorporated-X3.md` §4; `node --test engine/tests/js/consent-effect.test.mjs` → 7/7 pass; binding has 9 verbatim canon IDs. |
| X-4 (provenance-bookkeeper) | `https://github.com/aboutcode-org/scancode-toolkit` (S3-4); `https://github.com/licensee/licensee` (S3-5) | A licence position must be backed by a generated, machine-checkable inventory with an explicit allowlist and fail-closed promotion rules, not a prose assertion. | `scripts/hux_sbom.py` + twelve Python tests. | `incorporated-X4.md` §4; `python3 scripts/hux_sbom.py sbom --format text` exit 0; `test_sbom.py` → 12 tests OK. |
| X-5 (zero-identifiers ledger) | `https://github.com/electerious/Ackee` (S3-2) | Minimisation by construction: the smallest possible local data shape, with no visitor identifier at all; no cookie, fingerprint, timestamp or egress. | `scripts/hux_ledger.py` + four Python tests. | `incorporated-X5.md` §3; `test_ledger.py` → 4 tests OK; bare `hux_ledger.py ledger --report` exit 0, no ledger written. |
| X-6 (durable-offline packager) | `https://github.com/vite-pwa/vite-plugin-pwa` (S8-01); `https://github.com/green-software-foundation/if` (S8-04) | Offline support as a generated artifact from one declared input (manifest + named, versioned cache-only worker), and a parameterised energy vocabulary that states its model rather than claiming a measurement. | `scripts/hux_pwa.py`, `scripts/hux_energy.py` + ten Python tests. | `incorporated-X6.md` §4; `hux_pwa.py` against a local fixture wrote two files, exit 0; `hux_energy.py --bytes 1024` exit 0; `test_pwa_energy.py` → 10 tests OK. |

## 4. X-7 integration of the six deliverables

The six agent outputs are now reachable from the one public surface: the two
new primitives leave `engine/js/index.js` and mount declaratively from
`data-hux="merge"` / `data-hux="consent-effect"`; their binding files are merged
into `engine/evidence-map.json` (23 → 25 keys, 78 cross-checked source entries);
and the four new tools are invocable both from `scripts/hux.py verify` and from
five new fail-closed `just` targets. The handoffs with raw re-run output are in
`HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/X-01-handoff.md` …
`X-07-handoff.md`.

## 5. Honest limits

- This is implementation evidence only. No human test, rendered-page
  measurement, accessibility conformance verdict, energy measurement or
  usability outcome was produced.
- A mechanism was adopted, not a product. Hosted tiers, telemetry, CLA/AGPL and
  source-available licences named in the registers were explicitly declined.
- Whole-project `reuse lint` remains exit 1 for pre-existing gaps (4 invalid
  SPDX expressions and 11 unlicensed files, all outside this work); every file
  written here passes `reuse lint-file` with exit 0.
- Gates are unchanged: **GATE-1 NOT GREEN / GATE-2 blocked (0/6)**. No score is
  claimed without date and sample size; unsampled rows were not re-audited.

*End of component-incorporation.md. Report label: NOT PROVEN — advisory evidence, not a gate.*

## Dated correction — REUSE status (2026-11-29)

Earlier X-handoffs recorded `reuse lint` exit 1 while the incorporated files themselves were lint-clean. Subsequent metadata fixes (sidecars and REUSE-Ignore regions) brought the whole project to `reuse lint` exit 0 with 417/417 files licensed. The earlier exit-1 lines are historical snapshots; this line is the current status.
