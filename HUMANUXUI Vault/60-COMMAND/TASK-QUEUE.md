<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-TASK-QUEUE-DQUEUE-20261129 -->

# TASK-QUEUE — owner slots for every outstanding ID and every researched component

**Recorder:** AGENT D-QUEUE (traceability recorder). **Date:** 2026-11-29.
**Status:** `NOT PROVEN — advisory index, not a gate, not a certification, not a build plan`.
**Cost: 0.** No git write, no credential, no gate run or advance, no corpus/canon/baseline
edit, no dependency, no hosted service. This file assigns *slots and dispositions*;
it does not close work, green a gate, or duplicate a first-hand record.

## 0. Source basis and slot authority

**Files read:** `40-OPERATIONS/OUTSTANDING-TASKS.md` (in full);
`evidence/component-analysis/slice-1.md` … `slice-8.md`;
`evidence/component-incorporation.md`; `50-AGENT-TEAMS/TEAM-REGISTRY.md` (remit
index); and the machine/human fleet pair in this folder, `FLEET.md` and
`fleet.yaml`, which **were created concurrently during this recording** and are
now the authoritative source for slot IDs, queue states and variables. Where the
recorder's first pass and the fleet manifest differ, **the fleet manifest wins**;
this file was reconciled to it before completion.

Authority order (from `FLEET.md` header, unchanged): `HUMANUXUI Vision.md` →
`RECONCILIATION-ADR.md` v1.0 §D1 → bible §3.4/§10 → `AGENT-TEAMS.md` →
`OUTSTANDING-TASKS.md` → slice registers (advisory only). Gate truth is quoted,
not re-certified: GATE-0 **GREEN (caveated)** · GATE-1 **NOT GREEN** · GATE-2
**blocked (0/6)**. `[NAMED HUMAN — to be confirmed]` stays the placeholder; no
person is invented.

### Slot index (verbatim remit from FLEET.md §2)

| Slot | Recipe stance | Domain | Enabled |
| --- | --- | --- | --- |
| F-01 | Pure-primitive minimalizer | primitives | true |
| F-02 | Delegating adapter builder | DOM adapters / runtime | true |
| F-03 | Fail-closed CLI implementer | CLI tools | true |
| F-04 | Local-first storage realist | storage / offline | true |
| F-05 | Consent-enforcement realist | privacy / consent | true |
| F-06 | Honest-boundary auditor | accessibility / contrast | true |
| F-07 | Measurement-readiness builder (unrun) | measurement / ledger | true |
| F-08 | Fail-closed evidence-binding validator | evidence bindings / validator | true |
| F-09 | One-import discoverability scribe | docs / findability | true |
| F-10 | Freshness sentinel | watch / link health | true |
| F-11 | Budgeted-delivery guard | localisation / low-bandwidth | true |
| F-12 | Byte-identical integrator | integration / packaging | true |
| PM-01 | PM / record keeper (TEAM-GOVERN stance): intake, weakest-verdict merge, PACE `D-NNN`, release bundle | — | — |
| SUP-01 | Supervisor (AS-1 stance, advisory): value / vision | — | — |
| REV-01 | Reviewer (AS-2 stance, advisory): correctness / coherence | — | — |
| HUMAN OWNER | Non-delegable decision or artefact; never filled by a slot, proxy or agent | — | — |

**Component-ID crosswalk:** §2 below uses each slice's native labels. `FLEET.md`
§1 / `fleet.yaml` → `component_id_scheme` normalise them to `CA-S<slice>-<NN>`
with **identical ordering**, so `S1-4 = CA-S1-04`, `C-14` of slice 4 =
`CA-S4-14`, `C8-16 = CA-S8-16`. No row is added or lost by the normalisation.

---

## 1. Outstanding ID → slot map (20 of 20)

Statuses are **copied, not re-judged**, from `OUTSTANDING-TASKS.md` §1/§2/§4.
Owner slots and queue states follow `FLEET.md` §3 (primary / support); O-01…O-06
are never assigned. O-14/O-15 are queued for **build only**; their run/claim
paths are held behind GATE-1/GATE-2. Evidence pointers are verbatim sections
from that audit and the records it cites. A `DONE` value exists in the protocol
but **no O-ID carries it**: completed work is itemised in record §5/§7 and is
not re-listed here.

| ID | Owner slot (primary → support) | Status | Queue state | Evidence file |
| --- | --- | --- | --- | --- |
| O-01 | HUMAN OWNER — never assigned | BLOCKED | n/a (non-delegable) | `OUTSTANDING-TASKS.md` §1 O-01, §2; `40-OPERATIONS/GATE-STATUS.md` §2 #8/§11; `docs/user-test/round-1-record.md:17` (0/5) |
| O-02 | HUMAN OWNER (IA, non-author) — never assigned | BLOCKED | n/a (non-delegable) | `OUTSTANDING-TASKS.md` §1 O-02, §2; `GATE-STATUS.md` §1 #7/§2 #5/§6.1 #7 |
| O-03 | HUMAN OWNER + named EE (`[NAMED HUMAN — to be confirmed]`) — never assigned | BLOCKED | n/a (non-delegable) | `OUTSTANDING-TASKS.md` §1 O-03, §2; `GATE-STATUS.md` §2 #4 |
| O-04 | HUMAN OWNER / LEG + IA sign-off — never assigned | OPEN | n/a (non-delegable) | `OUTSTANDING-TASKS.md` §1 O-04, §2; `40-OPERATIONS/RESEARCH-D2.md` §3.5/§181; `GATE-STATUS.md` §2 #9 |
| O-05 | HUMAN OWNER (premise acceptance) — never assigned | BLOCKED | n/a (non-delegable) | `OUTSTANDING-TASKS.md` §1 O-05, §2; `GATE-STATUS.md` §2 #10, §3 constraint 5 |
| O-06 | HUMAN OWNER (exception scope) — never assigned | BLOCKED | n/a (non-delegable) | `OUTSTANDING-TASKS.md` §1 O-06, §2; `40-OPERATIONS/CONSTRUCTION-EXCEPTION.md` §2/§5 |
| O-07 | F-09 → F-02 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-07; `40-OPERATIONS/SUPERVISOR-FLEET1.md` §5 G3 |
| O-08 | F-02 → F-09 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-08; `SUPERVISOR-FLEET1.md` §5 G4; `ANALYSIS-C-CODE.md` ranked #9 |
| O-09 | F-04 (technical evidence only; decision = GOVERN) | OPEN | QUEUED (evidence) | `OUTSTANDING-TASKS.md` §1 O-09; `SUPERVISOR-FLEET1.md` §5 G5; `engine/js/adapters/storage.js:6-19` |
| O-10 | F-05 → F-04 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-10; `40-OPERATIONS/ANALYSIS-A-VISION-BIBLE.md` §1 #6 |
| O-11 | F-03 → F-06 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-11; `ANALYSIS-A-VISION-BIBLE.md` §1 #7 |
| O-12 | F-08 → F-03 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-12; `40-OPERATIONS/ANALYSIS-B-RESEARCH.md` §2 C10 |
| O-13 | F-11 → F-03 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-13; `ANALYSIS-B-RESEARCH.md` §2 C8/C11 |
| O-14 | F-05 → F-07 | OPEN (build); run BLOCKED | QUEUED (build) / HOLD (run) | `OUTSTANDING-TASKS.md` §1 O-14; `ANALYSIS-B-RESEARCH.md` §2 C9; `CONSTRUCTION-EXCEPTION.md` (c)/(f) |
| O-15 | F-07 → F-08 | OPEN (build); run/claim BLOCKED | QUEUED (build) / HOLD (claim) | `OUTSTANDING-TASKS.md` §1 O-15; `ANALYSIS-A-VISION-BIBLE.md` §1 #5/#10/#11 |
| O-16 | F-06 → F-09 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-16; `ANALYSIS-A-VISION-BIBLE.md` §1 #12; `evidence/axe-smoke.md:3,90` |
| O-17 | F-12 → F-03 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-17; `ANALYSIS-A-VISION-BIBLE.md` §1 #8 |
| O-18 | F-10 → F-09 | OPEN | QUEUED | `OUTSTANDING-TASKS.md` §1 O-18; `GATE-STATUS.md` §2 #10; `evidence/watch/report.md:8,10` |
| O-19 | F-01 → F-12 | BLOCKED | **HOLD — blocked by O-06** | `OUTSTANDING-TASKS.md` §1 O-19, §3; `ANALYSIS-A-VISION-BIBLE.md` §1 #3/#4; `CONSTRUCTION-EXCEPTION.md` §2 |
| O-20 | F-12 → F-10 | WATCH | QUEUED | `OUTSTANDING-TASKS.md` §1 O-20, §4; `GATE-STATUS.md` §6/§9/§10 |

**Status reconciliation:** OPEN 13 (O-04, O-07…O-18 except O-19) · BLOCKED 6
(O-01, O-02, O-03, O-05, O-06, O-19) · WATCH 1 (O-20) · DONE 0 = **20/20**.
**Queue reconciliation:** 6 non-delegable (O-01…O-06) + 14 fleet-queued
(O-07…O-20), of which O-19 is `HOLD` and O-14/O-15 are build-only = **20/20**.

---

## 2. Component register — all 120 enumerated rows, by slice

Dispositions and reason codes are assigned by this recorder **from the caveats and
exclusion notes actually written in each slice and in `component-incorporation.md`
§3**; no new exclusion, no invented row and no upgraded confidence is introduced.
`ADOPTED` names the `incorporated-Xn.md` record; `PARKED` carries one of the four
required reasons (`dependency`, `paid`, `surveillance`, `gate-blocked`); `WATCH`
means keep observing, do not build. Reason-code key: **dependency** = mechanism
re-derived in stdlib/offline code, package/framework/credential not adopted or
blocked by the Stage-0 freeze; **paid** = paid/commercial tier, hosted-only or
non-open licence excluded; **surveillance** = telemetry, hosted analytics,
egress or biometrics excluded; **gate-blocked** = the claim needs GATE-1/GATE-2
human evidence before it can be made. IDs are native; the `CA-S<n>-<NN>`
normalisation is the one-to-one crosswalk in §0.

### Slice 1 — Accessibility and human judgement (16 rows: 1 ADOPTED / 12 PARKED / 3 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| S1-1 Guidepup | PARKED | gate-blocked — real AT evidence needs GATE-1 #8 (O-16); optional dependency only |
| S1-2 Accessibility Insights | PARKED | surveillance — opt-in Microsoft telemetry out of scope; manual-check structure only |
| S1-3 React Spectrum / React Aria | PARKED | dependency — external library; focus/reduced-motion pattern re-derived locally |
| S1-4 contrastcap | ADOPTED | `evidence/component-analysis/incorporated-X1.md` — `engine/tokens/contrast.py`, check C7 |
| S1-5 Magpie / user-research-assistant | PARKED | gate-blocked — whole-study human research; human seats are GATE-1, no synthetic rows |
| S1-6 ODK Collect | PARKED | dependency — optional Google/Mapbox/Carto key flows excluded; offline form shape only |
| S1-7 gametime-longitudinal | PARKED | gate-blocked — longitudinal human-outcome measurement is GATE-2 blocked |
| S1-8 readabilityCheckerCLI | PARKED | dependency — external CLI; local Flesch re-derivation only |
| S1-9 Swiss Post Design System | PARKED | dependency — external design system; tokens/guidance pattern only |
| S1-10 Headless UI | PARKED | dependency — external component library; behaviour pattern only |
| S1-11 W3C WCAG | WATCH | MEDIUM, not among 15 fetched — verify criterion text before adoption |
| S1-12 Radix Colors | PARKED | dependency — external colour package; step-semantic pairing note only |
| S1-13 AT Framework for Android | PARKED | dependency — external framework; machine-vs-human-judgement split only |
| S1-14 Privacy Badger | WATCH | MEDIUM, not fetched — verify licence and mechanism before adoption |
| S1-15 Consent-O-Matic | WATCH | MEDIUM, not fetched — verify licence before adoption |
| S1-16 Koko Analytics (free core) | PARKED | paid — paid "Pro" tier/premium excluded; free GPL core count-only pattern only |

### Slice 2 — Local-first / data (14 rows: 2 ADOPTED / 10 PARKED / 2 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| S2-1 Automerge | ADOPTED | `incorporated-X2.md` — `engine/js/primitives/mergeable-state.js` (with S2-2) |
| S2-2 Yjs | ADOPTED | `incorporated-X2.md` — same LWW/mergeable-state mechanism |
| S2-3 rocicorp/mono | PARKED | dependency — pattern only, not a dependency; upstream tests removed 2026-09-30 |
| S2-4 Open Data Kit Collect | PARKED | dependency — external Android app; offline intake pattern only |
| S2-5 ipfs/kubo | PARKED | dependency — pattern only; no dedicated maintainer after 2026-09-30 |
| S2-6 Prisma | PARKED | paid — Prisma 8 release candidate; Prisma Postgres/Compute hosting not adopted |
| S2-7 in-toto/attestation | PARKED | dependency — stdlib provenance pattern; no signing keys or credentials |
| S2-8 llama.cpp | PARKED | dependency — export-snapshot portability pattern; no inference or hosted model |
| S2-9 Bluesky AT Protocol | PARKED | paid — hosted AppView/PDS services not adopted; Lexicon/repository pattern only |
| S2-10 Nostr NIPs | PARKED | dependency — public-domain specs; set-reconciliation/erasure pattern only |
| S2-11 Yup | PARKED | dependency — installing changes `dependencies: {}`; port pattern only |
| S2-12 Hocuspocus | PARKED | dependency — self-host relay pattern; Tiptap Collab cloud not adopted |
| S2-13 pre-commit | WATCH | MEDIUM — slice JSON mechanism text only, not among 15 fetched |
| S2-14 semantic-release | WATCH | MEDIUM — slice JSON mechanism text only, not among 15 fetched |

### Slice 3 — Consent and anti-surveillance (14 rows: 4 ADOPTED / 9 PARKED / 1 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| S3-1 FAZ Cookie Manager | ADOPTED | `incorporated-X3.md` — `engine/js/primitives/consent-effect.js` |
| S3-2 Ackee | ADOPTED | `incorporated-X5.md` — `scripts/hux_ledger.py` (zero-identifier ledger) |
| S3-3 TruffleHog | PARKED | surveillance — verification sends candidate secrets to provider APIs; local `--no-verification` only |
| S3-4 scancode-toolkit | ADOPTED | `incorporated-X4.md` — `scripts/hux_sbom.py` (with S3-5) |
| S3-5 licensee | ADOPTED | `incorporated-X4.md` — allowlist/fail-closed promotion pattern |
| S3-6 actions/attest | PARKED | surveillance — hosted/Sigstore issuance conflicts with no-egress; verification-only |
| S3-7 lefthook | PARKED | dependency — committed-config hook pattern; no hosted service, no new dependency |
| S3-8 anonaddy | PARKED | paid — hosted service dependency excluded; self-host pattern only |
| S3-9 chatmail/core | PARKED | dependency — licence not asserted; no new transport dependency |
| S3-10 Pi-hole | PARKED | dependency — network-level blocking needs system integration; local vocabulary only |
| S3-11 Deno | PARKED | dependency — MEDIUM; pattern only, not a new runtime dependency |
| S3-12 Ajv | PARKED | dependency — do not add `ajv`; stdlib closed-schema validator |
| S3-13 remark-lint | PARKED | dependency — AST-rule pattern re-derived stdlib; no suppression relaxation |
| S3-14 DIDKit | WATCH | MEDIUM — archived parent fetched; successor `ssi` not fetched; verify before adoption |

### Slice 4 — Motion, immersion, budgeted feedback (14 rows: 0 ADOPTED / 13 PARKED / 1 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| C-01 three.js | PARKED | dependency — external WebGL framework; single frame-loop pattern only |
| C-02 d3-transition | PARKED | dependency — external library; retarget-from-current pattern only |
| C-03 ZingTouch | PARKED | dependency — external library; gesture lifecycle/forgiveness pattern only |
| C-04 react-native-adaptive-haptics | PARKED | dependency — external RN package; off-switch pattern only |
| C-05 MotionCalm | PARKED | dependency — external package; asymmetric-smoothing pattern only |
| C-06 react-window | PARKED | dependency — external library; degrade-fidelity pattern only |
| C-07 Workbox | PARKED | dependency — external library; declared caching-policy pattern only |
| C-08 focus-trap | PARKED | dependency — external library; focus-stack/timed-handoff pattern only |
| C-09 Svelte | PARKED | dependency — compiler/framework; compile-time-guarantee pattern only, no runtime |
| C-10 tsParticles | PARKED | dependency — external library; pause-control/opt-in-heaviness pattern only |
| C-11 react-inp-blame | PARKED | dependency — external package; phase-attribution pattern only |
| C-12 bundlesize | PARKED | dependency — stale package itself not adopted; budget-number pattern promoted |
| C-13 notistack | PARKED | dependency — external package; single-queue deferred-dismissal pattern only |
| C-14 react-native-swipeable-list | WATCH | MEDIUM — grounded in slice summary only; verify before adoption |

### Slice 5 — Component / token system (17 rows: 0 ADOPTED / 15 PARKED / 2 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| C-01 vanilla-extract | PARKED | dependency — typed token contract pattern; no framework at Stage 0 |
| C-02 Anima design-token-validator | PARKED | paid — archived 2026-05-18; README markets commercial Anima product; mechanism only |
| C-03 chakra-ui/zag | PARKED | dependency — framework-agnostic state-machine pattern only |
| C-04 mui/base-ui | PARKED | dependency — governed contribution contract pattern only |
| C-05 chakra-ui/ark | PARKED | dependency — tone/changeset gate pattern only |
| C-06 Design-Lint Figma Plugin | PARKED | dependency — named-rules + suppression-report pattern; no plugin |
| C-07 eslint-plugin-jsx-a11y | PARKED | dependency — authoring-time a11y rules; no eslint dependency |
| C-08 html-validate | PARKED | dependency — HTML contract + ignore file; no CI dependency at Stage 0 |
| C-09 AccessLint | PARKED | dependency — core + thin adapters + source-only audit pattern only |
| C-10 Playwright | PARKED | dependency — **DEFERRED** (new dependency, Stage-0 freeze); ADR amendment first |
| C-11 cypress-audit | PARKED | dependency — budget beside test pattern; no cypress dependency |
| C-12 Vitest | PARKED | dependency — checked-in snapshots via `node:test`; do not add Vitest at Stage 0 |
| C-13 Storybook test-runner | WATCH | archived 2026-11-19, support ended in Storybook 11; monitor only |
| C-14 patternlab-node | WATCH | deprecated/archived 2026-05-13, no patches; monitor only |
| C-15 GOV.UK Design System | PARKED | dependency — guidance/code separation pattern only |
| C-16 get-alex/alex | PARKED | dependency — named prose rules pattern; Vale not proposed as dependency |
| C-17 vale-cli/readability | PARKED | dependency — golden file + clean rewrite pattern; stdlib re-derivation |

### Slice 6 — Measurement and deterministic verification (15 rows: 0 ADOPTED / 15 PARKED / 0 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| S6-1 GoatCounter | PARKED | surveillance — hosted service exists; self-hosted, cookie-free path only |
| S6-2 Umami | PARKED | surveillance — cloud tier out of scope; self-host only |
| S6-3 SurveyJS Form Library | PARKED | dependency — JSON survey instrument pattern; reject `id`/`email`/`tracking` fields |
| S6-4 Quince | PARKED | paid — GPL-3.0 plus hosted database dependency; direct adoption unsuitable |
| S6-5 RUXAILAB | PARKED | surveillance — Firebase default backend; reject biometrics/transcription fields |
| S6-6 axe-core | PARKED | gate-blocked — conformance needs GATE-1 #8; advisory `incomplete`-bucket pattern only |
| S6-7 pa11y-ci | PARKED | gate-blocked — conformance runner needs GATE-1; advisory fail-closed pattern only |
| S6-8 static-a11y-check | PARKED | gate-blocked — self-validating measurement; measurement forbidden before GATE-1 green |
| S6-9 Speedometer | PARKED | dependency — aggregation-honesty/perf-budget pattern; no browser suite dependency |
| S6-10 webpack-bundle-analyzer | PARKED | dependency — diffable artifact-size report pattern; no bundler dependency |
| S6-11 WebPageTest.api-nodejs | PARKED | paid — public hosted instance excluded; self-host mandatory; no credential |
| S6-12 jest-image-snapshot | PARKED | paid — CLA caveat; hosted reporting removed; no Jest dependency |
| S6-13 DVC | PARKED | dependency — local experiment ledger; remotes optional; no hosted service |
| S6-14 attest-build-provenance | PARKED | surveillance — Sigstore/hosted CI issuance; GitHub-Actions-only caveat |
| S6-15 cookieconsent | PARKED | dependency — default-deny consent gate pattern; stdlib re-derivation |

### Slice 7 — Human-first AI (14 rows: 0 ADOPTED / 13 PARKED / 1 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| C1 web-llm | PARKED | dependency — on-device inference + SRI integrity pattern; no model installed |
| C2 sherpa-onnx | PARKED | dependency — offline speech pattern; no model/audio dependency |
| C3 assistant-ui | PARKED | surveillance — optional `assistant-cloud` telemetry/persistence excluded; local Ollama/OpenCode path |
| C4 instructor | PARKED | paid — hosted non-Ollama providers excluded; validated-output pattern only |
| C5 OPA | PARKED | dependency — in-process policy pattern; no hosted policy service; Stage 0 stdlib |
| C6 AIX360 | PARKED | dependency — MEDIUM; Python-version pinning caveat; quality-metric pattern only |
| C7 responsible-ai-toolbox | PARKED | dependency — disaggregated assessment pattern only |
| C8 alibi | PARKED | dependency — structured explanation-metadata pattern only |
| C9 osv-scanner | PARKED | dependency — offline advisory provenance; no egress, no dependency |
| C10 Trivy | PARKED | dependency — local SBOM/secrets/misconfiguration binary; no new dependency |
| C11 katakit | WATCH | MEDIUM — 2-star seed, MCP App WIP; `scripts/watch.py` WebMCP watch-only/gate=none |
| C12 JSVoice | PARKED | dependency — MEDIUM; README version inconsistency; repair/undo pattern only |
| C13 ArchiveBox | PARKED | dependency — local archive pattern; archive.org submission disabled for local-only |
| C14 DarkGPT | PARKED | surveillance — hosted OpenAI/Gemini evaluators excluded; criteria/overseer pattern only |

### Slice 8 — Platform architecture (16 rows: 2 ADOPTED / 13 PARKED / 1 WATCH)

| ID | Disposition | Reason / pointer |
| --- | --- | --- |
| C8-01 vite-plugin-pwa | ADOPTED | `incorporated-X6.md` — `scripts/hux_pwa.py` (with C8-04) |
| C8-02 FormatJS | PARKED | dependency — locale/i18n pattern; no framework dependency |
| C8-03 rtl-css-js | PARKED | dependency — logical-direction alias pattern only |
| C8-04 Impact Framework (`if`) | ADOPTED | `incorporated-X6.md` — `scripts/hux_energy.py`, model stated not measured |
| C8-05 sci-otel | PARKED | surveillance — hosted OTel/telemetry path excluded; energy vocabulary only, no hosted API |
| C8-06 LocalSend | PARKED | dependency — local peer-transfer pattern; no account |
| C8-07 expo-rich-haptics | PARKED | dependency — MEDIUM; low maturity; haptics pattern only |
| C8-08 Brotli | PARKED | dependency — open standard; precompression pattern only, no paid runtime |
| C8-09 lozad.js | PARKED | dependency — lazy-media pattern only |
| C8-10 Qwik | PARKED | dependency — MEDIUM v2-beta; budget + deferred-boot discipline, not the framework |
| C8-11 Webrecorder pywb | PARKED | dependency — GPL-3.0 caveat; local archive pattern re-derived, not vendored |
| C8-12 DuckDB-Wasm | PARKED | dependency — local query-engine pattern; no embedded dependency |
| C8-13 htmx | PARKED | dependency — version conflict recorded; minimal-JS pattern only |
| C8-14 Realm JS | PARKED | surveillance — MEDIUM; default egress explicitly rejected |
| C8-15 React Native for Web | PARKED | dependency — MEDIUM maturity caveat; cross-platform component pattern only |
| C8-16 PWA Asset Generator | WATCH | evidence-only — not fetched, summary only; monitor, do not adopt |

**Register reconciliation:** slice counts 16 / 14 / 14 / 14 / 17 / 15 / 14 / 16 =
**120 rows**, matching `component-incorporation.md` §1 (which records the brief's
"122" figure as a two-row discrepancy, **not** resolved by inventing entries).
Dispositions: **ADOPTED 9** (S1-4; S2-1, S2-2; S3-1, S3-2, S3-4, S3-5; C8-01,
C8-04 — the six `incorporated-X1.md`…`incorporated-X6.md` mechanisms),
**PARKED 100**, **WATCH 11** = **120/120**.

---

## 3. Queue protocol

### 3.1 PM-01 selects the next task

1. Read `OUTSTANDING-TASKS.md` §1 as the only source of O-ID status; never
   re-colour a gate row. Do not select from §5 (complete/advisory) or §7 (DONE).
2. Eligible = status `OPEN` **and** `fleet.yaml` `queue: QUEUED`, excluding every
   `HUMAN OWNER` row, every `HOLD` row (O-19 until O-06 is owner-authorised) and
   the run/claim paths of O-14/O-15 (build only). This is `FLEET.md` §3 verbatim.
3. Check `enabled` for the primary slot. A slot with `enabled: false` receives
   nothing: PM-01 empties its `queue` and reassigns or `HOLD`s its IDs before
   dispatch (`fleet.yaml` → `disabled_slot_behaviour`). All twelve ship enabled.
4. Rank by `OUTSTANDING-TASKS.md` §6 (master blocker first), then unblocked
   dependency readiness, then free slot capacity. Ties go to the lower ID; no
   priority is invented. One packet names exactly one recipe stance (`FLEET.md`
   §0 invariant 4).
5. Emit a packet with O-ID, primary/support slot, first executable step (record
   §3), `SCOPE_FILES`, `ACCEPTANCE_COMMAND`, `PACE_LANE`, evidence pointer and the
   fixed `NOT PROVEN` stamp. No gate advance, credential, corpus/canon edit or
   measurement before GATE-1 green. Append a dated line to the owning record
   before updating this index; an ID changes status only when raw output is pasted.

### 3.2 Variable injection from `fleet.yaml`

`fleet.yaml` is present (`schema: hux-fleet/1.0`). PM-01 injects only the declared
non-secret variables; it never guesses an unset value and never invents a person:

- **Global** (`global_variables`): `ROOT`, `CORPUS_FILES` (78 files, **read-only,
  byte-identical**), `OWNER` (`[NAMED HUMAN — to be confirmed]`), `ADR_SECTION`
  (`RECONCILIATION-ADR.md` §D1), `LIMITATION_LABEL` (`NOT PROVEN — advisory
  evidence, not a gate`), `COST_LINE` (`Cost: 0`), `PACE_LANE` (chosen and recorded
  by PM-01; no silent lane switch), `STOP_CONDITIONS`, `HANDOFF_DIR`
  (`VAULT/30-EVIDENCE/reviews/handoffs`), `SPDX_HEADER`.
- **Per slot** (`slots[*].variables`): `SCOPE_FILES` (the allowlist actually read)
  and `ACCEPTANCE_COMMAND` (pasted verbatim, with exit code), plus each slot's
  declared fields only. Scope tokens are never passed between slots (`FLEET.md`
  §0 invariant 6).
- **No credential, token, key, secret or private-key variable exists in the
  manifest and none is injected or printed by this queue.** An unset variable
  fails closed to "no variable supplied": the packet stays `NOT PROVEN` and the
  gap is reported, not filled. A variable may not widen an allowlist, relax a
  stamp, flip `enabled`, change a gate row or bypass §3.3.

### 3.3 SUP-01 / REV-01 verdicts gate progression

The chain is `FLEET.md` §4 / `fleet.yaml` → `workflow`, with remit from
`TEAM-REGISTRY.md` §3:

```
enabled slot F-01…F-12  →  own handoff (raw acceptance output + exit code)
  → SUP-01  value / vision        [ON_TRACK | NEEDS_WORK]      advisory
    → REV-01  correctness / controls [CERTIFIED | NEEDS_WORK]  advisory
      → PM-01   weakest-verdict merge, intake ledger, PACE D-NNN, release bundle
                                   [RELEASE_READY | HOLD]
        → nedaktov-ops  commit/push and gate ONLY after specific human confirmation
          → named non-author human at the gate; no slot colours a gate
```

- **Merge rule: the weakest verdict wins** (fail-closed). One `NEEDS_WORK` holds
  the packet; `ON_TRACK`/`CERTIFIED` are advisory strings, never approvals, never
  gate evidence, never a `WEAK`/`PARTIAL` upgrade.
- Any hold → precise defect row → same slot re-scoped once → PM-01 re-decompose →
  re-audit; **max 3 iterations**, plateau exit on 2 unchanged verdicts, then
  escalate to the human (`FLEET.md` §0 invariant 8).
- "Correction applied", a cached result, a green HTTP status or an AI self-review
  never substitutes for the human sign-off. `HUMAN OWNER` rows O-01…O-06 in §1
  are never satisfied by a SUP-01/REV-01 pass.

### 3.4 Reviewer-triggered research fleet

A research fleet is opened only on a recorded trigger, never on a hunch, and it
uses the **existing enabled slots by domain** — it does not invent a slot:

1. **Trigger:** REV-01 (or SUP-01) identifies a row needing re-verification — a
   `WATCH` row in §2, a MEDIUM/unfetched row, a decayed citation (LINK-001, O-18)
   or a stale HEAD hash (O-20) — and writes a dated `RF-<YYYYMMDD>-<topic>` note
   in `40-OPERATIONS/` naming the exact `CA-S<n>-<NN>` rows in scope, a ≤15-fetch
   budget and the no-code/no-gate constraint.
2. **Open:** PM-01 assigns domain-matching enabled slots from F-01…F-11 (e.g.
   F-06 for accessibility/contrast, F-08 for evidence-binding decay, F-10 for
   watch/link health), each with a distinct question and disjoint evidence;
   **F-12 remains the byte-identical integrator** and may package the results,
   not conduct the research.
3. **Research:** each slot writes one new file under `evidence/component-analysis/`
   with a line-1 SPDX header plus a `.license` sidecar, copying URLs from the
   existing slice registers/fetched pages and stating where a page was not
   fetched. No vendored source, no dependency, no hosted service or credential,
   no corpus/canon/baseline edit, no gate claim.
4. **Close:** REV-01 re-checks the new file against the trigger; the result updates
   the relevant §2 row (`WATCH` → `PARKED` with a reason, or evidence for an
   `ADOPTED` pointer) with date and pointer. A finding that contradicts the
   register is published even if it weakens the narrative.

---

## 4. No silent drop — count reconciliation

Every researched item is either assigned an owner slot or carries an explicit
park/watch reason; none is silently dropped and none is double-counted.

| Ledger | Count | Reconciles to |
| --- | ---: | --- |
| Outstanding IDs mapped in §1 | 20 / 20 | O-01…O-20; OPEN 13 + BLOCKED 6 + WATCH 1 + DONE 0 |
| Outstanding IDs by queue state | 20 / 20 | 6 non-delegable + 14 fleet-queued (1 `HOLD`, 2 build-only) |
| Component rows registered in §2 | 120 / 120 | slice register headings: 16+14+14+14+17+15+14+16 |
| — ADOPTED | 9 | one pointer per adopted row to `incorporated-X1.md`…`X6.md` |
| — PARKED | 100 | each row carries one of dependency / paid / surveillance / gate-blocked |
| — WATCH | 11 | each row is named with its watch reason |
| Slice rows vs `component-incorporation.md` §1 | exact match | no row invented; brief's "122" recorded as discrepancy, not filled |
| Native IDs vs `CA-S<n>-<NN>` crosswalk | 120 → 120 | one-to-one, identical ordering (FLEET.md §1) |
| Completed work (record §5/§7) | excluded by design | cited, never re-listed as outstanding or as a fresh O-ID |

**Statement:** if a row cannot be reconciled to a first-hand file, it stays
`NOT PROVEN — advisory evidence` and is reported as unreconciled rather than
advanced, coloured green or removed. This index changed no gate: GATE-0
**GREEN (caveated)**, GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)** remain as
recorded in `40-OPERATIONS/GATE-STATUS.md` §7/§10/§12. No commit, credential,
corpus edit, gate run or gate claim was made by producing this file.

*End of TASK-QUEUE.md — 20/20 tasks slotted, 120/120 components dispositioned, nothing silently dropped.*
