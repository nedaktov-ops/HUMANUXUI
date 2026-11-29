<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Reverse-engineering incorporation register — re-slice-1..8

**Date:** 2026-11-29. **Agent:** CODE AGENT RE-I7 (single-surface integrator).
**Status:** NOT PROVEN — advisory research residue, not a gate, not a conformance
claim and not proof that any parked mechanism works. **Cost: 0.** No network call,
git write, credential, corpus/canon edit or dependency was made in this pass.

This register accounts for **every innovation enumerated in the eight RE research
documents** under `evidence/reverse-engineering/re-slice-1.md` .. `re-slice-8.md`.
A row marked ADOPTED is one whose mechanism was actually incorporated by
RE-I1..RE-I6; every other row is PARKED with a reason code from the legend.
The URLs are the source citations recorded by those research documents; no
package was installed, imported, downloaded or invoked here.

## 1. Count reconciliation

| Research document | Enumerated innovations | Evidentiary anchor in that document |
| --- | ---: | --- |
| `evidence/reverse-engineering/re-slice-1.md` | 18 | Summary — one row per innovation (18 rows) |
| `evidence/reverse-engineering/re-slice-2.md` | 15 | §3 "Fifteen innovations" (3.1–3.15) |
| `evidence/reverse-engineering/re-slice-3.md` | 16 | §2 Innovation index (rows 1–16) |
| `evidence/reverse-engineering/re-slice-4.md` | 19 | Summary index R-01..R-19 |
| `evidence/reverse-engineering/re-slice-5.md` | 20 | numbered sections 1–20 (stale prose says 18) |
| `evidence/reverse-engineering/re-slice-6.md` | 15 | Innovation 1..15 |
| `evidence/reverse-engineering/re-slice-7.md` | 15 | Index of innovations (15) |
| `evidence/reverse-engineering/re-slice-8.md` | 19 | §4 Innovations (19), RE8-01..RE8-19 |
| **Total** | **137** | 18+15+16+19+20+15+15+19 = 137 |

The slice-5 prose says "All 18 innovations" but the document enumerates **20**
numbered mechanisms; the count above uses the enumerated rows, which is what
reconciles to the brief's 137. The discrepancy is recorded, not silently fixed.

Adopted rows: **10** distinct innovation rows (folded into **6** incorporation
records RE-I1..RE-I6). PARKED rows: **127**. 10 + 127 = 137.

## 2. The six adopted incorporations (source URLs and evidence files)

| Record | Research rows adopted | Source URL(s) | Mechanism taken | Evidence file(s) |
| --- | --- | --- | --- | --- |
| RE-I1 | slice-3 #1, #3 | `https://github.com/orestbida/cookieconsent`, `https://github.com/EFForg/privacybadger` | default-deny gate over behaviour execution; GPC/DNT as data | `engine/js/primitives/consent-gate.js`, `engine/js/primitives/dnt-signal.js`, `engine/evidence-bindings/consent-gate-dnt.json`, `evidence/reverse-engineering/incorporated-RE-I1.md` |
| RE-I2 | slice-1 #1 | `https://github.com/guidepup/guidepup` | closed transcript shape for a real-AT claim, never the driver | `scripts/at_transcript.py`, `engine/tests/python/test_at_transcript.py`, `evidence/reverse-engineering/incorporated-RE-I2.md` |
| RE-I3 | slice-2 #1, #2 | `https://github.com/yjs/yjs`, `https://github.com/syncthing/syncthing` | canonical replayable update wire; explicit matching device confirmation | `engine/js/primitives/delta-encoding.js`, `engine/js/primitives/trusted-pairing.js`, `engine/evidence-bindings/delta-pairing.json`, `evidence/reverse-engineering/incorporated-RE-I3.md` |
| RE-I4 | slice-6 #2 | `https://github.com/GoogleChrome/lighthouse`, `https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md` | publish dispersion beside a result; one green run proves nothing | `scripts/hux_variance.py`, `engine/tests/python/test_variance.py`, `evidence/reverse-engineering/incorporated-RE-I4.md` |
| RE-I5 | slice-7 #1, #4 | `https://github.com/huggingface/transformers.js`, `https://github.com/alphacep/vosk-api` | explicit local model + local runtime, or refuse; no cloud fallback | `scripts/hux_infer.py`, `engine/tests/python/test_infer.py`, `evidence/reverse-engineering/incorporated-RE-I5.md` |
| RE-I6 | slice-2 #3, slice-8 RE8-01 | `https://github.com/ipfs/kubo`, `https://github.com/vite-pwa/vite-plugin-pwa` | hash-named bytes with a scheme stamp; generated artifact pair plus static audit | `scripts/hux_content_id.py`, `scripts/hux_offline_audit.py`, `engine/tests/python/test_content_offline.py`, `evidence/reverse-engineering/incorporated-RE-I6.md` |

All six records are dated 2026-11-29 and carry the `NOT PROVEN` advisory label.
The RE-I7 integration made these ten adopted rows reachable from the one public
barrel and the one `hux verify` entry point; it did not adopt any new row.

## 3. PARKED reason legend

| Code | Reason |
| --- | --- |
| R2 | Needs a real browser, DOM, assistive-technology driver, device/sensor or host runtime; the Engine is stdlib-only and offline. |
| R3 | Depends on a third-party package, npm/Vite toolchain or hosted service; no vendoring, install or network call is permitted. |
| R4 | Would create a measurement, telemetry or outcome claim that exceeds the `NOT PROVEN` advisory scope (including surveillance/telemetry exclusions). |
| R5 | Overlaps a primitive or checker that already exists in the Engine; no new surface is justified in this pass. |
| R6 | Retained as research residue with no owner, acceptance gate or integration task assigned in RE-I1..RE-I7; deferred, not disproved. |

## 4. Full register (137 rows)

`ID` is the row identifier in the named research document. `Reason` is a code
from the legend; ADOPTED rows name their incorporation record instead.

| # | Research doc | ID | Innovation (verbatim label, shortened) | Status / reason |
| ---: | --- | --- | --- | --- |
| 1 | re-slice-1 | 1 | One API drives NVDA/Orca/VoiceOver; assert on spokenPhraseLog() | ADOPTED — RE-I2 |
| 2 | re-slice-1 | 2 | Opt-in anonymised issue-frequency telemetry explicitly meant to steer standards/rules | PARKED — R4 |
| 3 | re-slice-1 | 3 | Automated checks registered into an existing test runner; explicit human-judgement boundary | PARKED — R2 |
| 4 | re-slice-1 | 4 | Zero-dep synchronous runAudit(doc) with structured violations, configureRules, 16 ms chunking | PARKED — R2 |
| 5 | re-slice-1 | 5 | Perceptually uniform step generation with maxDeltaE, real gamut mapping, used by axe | PARKED — R2 |
| 6 | re-slice-1 | 6 | Structured visual diff: AA detection, ignore regions, reason enum, bbox from diff lines/cols | PARKED — R2 |
| 7 | re-slice-1 | 7 | DTCG conformance validate(tokens) and a stated roadmap to severity + multi-error passes | PARKED — R3 |
| 8 | re-slice-1 | 8 | Date-versioned spec compliance (2025.10) with "zero dependencies" principle | PARKED — R3 |
| 9 | re-slice-1 | 9 | Carbon budget as a first-class design constraint with country grid-intensity data | PARKED — R4 |
| 10 | re-slice-1 | 10 | "connect not collect": machine-readable disclosure at a well-known path per domain | PARKED — R4 |
| 11 | re-slice-1 | 11 | High-fidelity browser crawling that captures executed page state, API-driven and schedulable | PARKED — R2 |
| 12 | re-slice-1 | 12 | Authoritative per-country field-requiredness + validation data, not flag-based guessing | PARKED — R6 |
| 13 | re-slice-1 | 13 | FOCUS/SELECT/CANCEL abstraction + dwell calibrated from host-labelled undo/abandon, fail-closed consent | PARKED — R2 |
| 14 | re-slice-1 | 14 | Dictation layered onto existing controlled fields + server-held keys + role="alert" errors | PARKED — R2 |
| 15 | re-slice-1 | 15 | Bounded-memory streaming path proven equivalent to full-file run; adaptive pre-buffer; diarization merge | PARKED — R2 |
| 16 | re-slice-1 | 16 | Pattern-grouped replacement tables with explicit cultural-context caveat | PARKED — R6 |
| 17 | re-slice-1 | 17 | CRDT + compact format + sync protocol explicitly for local-first; ~10× memory reduction | PARKED — R5 |
| 18 | re-slice-1 | 18 | Machine-readable budget assertion objects + honest flakiness guidance for single runs | PARKED — R2 |
| 19 | re-slice-2 | 1 | yjs/yjs — CRDT updates as commutative, idempotent, content-addressed deltas with state-vector diffing | ADOPTED — RE-I3 |
| 20 | re-slice-2 | 2 | syncthing/syncthing — peer-to-peer continuous sync with a ranked "safety before convenience" contract | ADOPTED — RE-I3 |
| 21 | re-slice-2 | 3 | ipfs/kubo — content addressing (CID/DAG) as the portable identity of a record | ADOPTED — RE-I6 |
| 22 | re-slice-2 | 4 | dexie/Dexie.js — schema versioning and bulk operations at the local IndexedDB boundary | PARKED — R3 |
| 23 | re-slice-2 | 5 | photoprism/photoprism — local index derived from files, with metadata merge and file-level access | PARKED — R2 |
| 24 | re-slice-2 | 6 | bluesky-social/atproto — portable identity and a schema-defined personal data repository | PARKED — R6 |
| 25 | re-slice-2 | 7 | nostr-protocol/nips — addressable replaceable events and set reconciliation for offline peers | PARKED — R6 |
| 26 | re-slice-2 | 8 | TiddlyWiki/TiddlyWiki — the portable single-file document | PARKED — R6 |
| 27 | re-slice-2 | 9 | rrweb-io/rrweb — snapshot plus incremental mutations as a serializable, replayable log | PARKED — R4 |
| 28 | re-slice-2 | 10 | rt2zz/redux-persist — versioned persistence with explicit migrations and a state reconciler | PARKED — R5 |
| 29 | re-slice-2 | 11 | html5lib/html5lib-python — portable parsing pinned to a living standard with an external conformance corpus | PARKED — R3 |
| 30 | re-slice-2 | 12 | matomo-org/matomo — self-hosted analytics whose data stays in the owner's database and is reachable by API | PARKED — R4 |
| 31 | re-slice-2 | 13 | terrastruct/d2 — deterministic text-as-source with browser-free multi-format export | PARKED — R3 |
| 32 | re-slice-2 | 14 | shssoichiro/oxipng — lossless portable-file optimisation with a "safe" metadata policy and a pre-commit gate | PARKED — R3 |
| 33 | re-slice-2 | 15 | kobotoolbox/kpi — portable form schema (XForm) plus a machine-readable schema endpoint | PARKED — R6 |
| 34 | re-slice-3 | 1 | consent — script gating before consent | ADOPTED — RE-I1 |
| 35 | re-slice-3 | 2 | consent — per-category rule execution | PARKED — R5 |
| 36 | re-slice-3 | 3 | consent — machine-readable opt-out signals | ADOPTED — RE-I1 |
| 37 | re-slice-3 | 4 | self-hosted analytics — cookieless | PARKED — R4 |
| 38 | re-slice-3 | 5 | data minimisation — retention cleanup | PARKED — R4 |
| 39 | re-slice-3 | 6 | local encryption — no user identifiers | PARKED — R6 |
| 40 | re-slice-3 | 7 | local ownership — content-addressed store | PARKED — R6 |
| 41 | re-slice-3 | 8 | local-first workspace — self-hosted data | PARKED — R6 |
| 42 | re-slice-3 | 9 | local encryption — server-side encryption | PARKED — R6 |
| 43 | re-slice-3 | 10 | supply chain — signed commits, CI allowlist | PARKED — R6 |
| 44 | re-slice-3 | 11 | secret scanning — verified detection, fail code | PARKED — R6 |
| 45 | re-slice-3 | 12 | local enforcement — pre-commit hooks | PARKED — R6 |
| 46 | re-slice-3 | 13 | SBOM — full-text licence comparison | PARKED — R5 |
| 47 | re-slice-3 | 14 | data minimisation — local-first schemas | PARKED — R6 |
| 48 | re-slice-3 | 15 | data minimisation — participant-controlled donation | PARKED — R6 |
| 49 | re-slice-3 | 16 | identity — user-controlled identifiers | PARKED — R6 |
| 50 | re-slice-4 | R-01 | MDN prefers-reduced-motion: replace the vestibular trigger, do not only stop it | PARKED — R2 |
| 51 | re-slice-4 | R-02 | usePrefersReducedMotion: live subscription plus SSR-safe default | PARKED — R2 |
| 52 | re-slice-4 | R-03 | d3 easing: time distortion as the control surface | PARKED — R2 |
| 53 | re-slice-4 | R-04 | FLIP: transform-only, and the measured cost of will-change | PARKED — R2 |
| 54 | re-slice-4 | R-05 | View Transitions: snapshot-and-morph with an honest scope limit | PARKED — R2 |
| 55 | re-slice-4 | R-06 | Tone.js Transport: sample-accurate time instead of JS callback time | PARKED — R2 |
| 56 | re-slice-4 | R-07 | Monophony as a budget primitive: one voice, explicit allocation | PARKED — R2 |
| 57 | re-slice-4 | R-08 | Capacitor Haptics: semantic feedback with a guaranteed no-op | PARKED — R2 |
| 58 | re-slice-4 | R-09 | Amplitude-pattern haptics: shape, not just duration | PARKED — R2 |
| 59 | re-slice-4 | R-10 | Vibration cost: support check, cancel, and battery as a first-class budget | PARKED — R2 |
| 60 | re-slice-4 | R-11 | regl: one frame loop, shared state removed, overhead compiled away | PARKED — R6 |
| 61 | re-slice-4 | R-12 | Potree: level of detail as an explicit point budget | PARKED — R6 |
| 62 | re-slice-4 | R-13 | mind-ar-js: GPU/WebGL plus a worker as a declared performance bargain | PARKED — R2 |
| 63 | re-slice-4 | R-14 | Partytown: main-thread budget as a stated philosophy | PARKED — R6 |
| 64 | re-slice-4 | R-15 | HyperList: a hard bound on rendered nodes | PARKED — R6 |
| 65 | re-slice-4 | R-16 | size-limit: express cost as execution time on a cheap device | PARKED — R6 |
| 66 | re-slice-4 | R-17 | Firefox Profiler: frame evidence and assistive-technology testing | PARKED — R6 |
| 67 | re-slice-4 | R-18 | Spectrum CSS: context-scoped custom properties (and an archived warning) | PARKED — R6 |
| 68 | re-slice-4 | R-19 | Simple WebXR Teleporter: render a preview only while the input is held | PARKED — R2 |
| 69 | re-slice-5 | 1 | DTCG token source compiled to several deterministic targets | PARKED — R3 |
| 70 | re-slice-5 | 2 | Two-tier tokens with a build-time AA guard across themes | PARKED — R5 |
| 71 | re-slice-5 | 3 | Compiler flattens styled components into plain elements plus atomic CSS | PARKED — R3 |
| 72 | re-slice-5 | 4 | Self-hosted, version-locked open font packages | PARKED — R3 |
| 73 | re-slice-5 | 5 | Unstyled, state-machine primitives with cross-framework parity | PARKED — R5 |
| 74 | re-slice-5 | 6 | Prop getters and a state reducer as the extension seam | PARKED — R5 |
| 75 | re-slice-5 | 7 | Low-level positioning plus exhaustive visual snapshot matrix | PARKED — R5 |
| 76 | re-slice-5 | 8 | Pluggable CSS lint with shareable configs and autofix | PARKED — R3 |
| 77 | re-slice-5 | 9 | Named design lint rules that distinguish raw, spectral and wrong-role tokens | PARKED — R6 |
| 78 | re-slice-5 | 10 | Offline, strict, fragment-capable HTML validation with generated tests | PARKED — R3 |
| 79 | re-slice-5 | 11 | AST-level a11y lint with component-to-DOM semantic mapping | PARKED — R3 |
| 80 | re-slice-5 | 12 | Data-driven language rules with generated docs and structured messages | PARKED — R6 |
| 81 | re-slice-5 | 13 | Stories become executable tests with snapshot hooks and CI that refuses new snapshots | PARKED — R3 |
| 82 | re-slice-5 | 14 | Real-user metrics captured with buffered observation | PARKED — R6 |
| 83 | re-slice-5 | 15 | Grammar generated from the reference implementation | PARKED — R3 |
| 84 | re-slice-5 | 16 | Spec in Markdown, linted and link-checked, with a separate conformance suite | PARKED — R3 |
| 85 | re-slice-5 | 17 | Machine-readable accessibility manifest with a definition of done and drift-only reporting | PARKED — R5 |
| 86 | re-slice-5 | 18 | SIG-owned contribution policy with generated governance docs | PARKED — R6 |
| 87 | re-slice-5 | 19 | Secret prevention at three commit boundaries with explicit false-positive handling | PARKED — R5 |
| 88 | re-slice-5 | 20 | Deterministic compiler with measured output as the acceptance criterion | PARKED — R3 |
| 89 | re-slice-6 | 1 | tri-state exit taxonomy with a distinct "technical fault" bucket | PARKED — R4 |
| 90 | re-slice-6 | 2 | report measurement dispersion, not a single lucky number | ADOPTED — RE-I4 |
| 91 | re-slice-6 | 3 | baseline snapshots with an explicit update ritual and a partial-suite warning | PARKED — R6 |
| 92 | re-slice-6 | 4 | fuzz corpus plus a second-implementation parity oracle | PARKED — R6 |
| 93 | re-slice-6 | 5 | an instrumented runner arm recorded in the evidence | PARKED — R4 |
| 94 | re-slice-6 | 6 | inline UNRESOLVED markers and provisional status | PARKED — R6 |
| 95 | re-slice-6 | 7 | maturity ladder with a flake-free window and open-defect veto | PARKED — R6 |
| 96 | re-slice-6 | 8 | seeded golden output with an explicit data-presence failure | PARKED — R4 |
| 97 | re-slice-6 | 9 | honest per-component maturity labels | PARKED — R4 |
| 98 | re-slice-6 | 10 | cross-cutting audits executed inside the real harness | PARKED — R6 |
| 99 | re-slice-6 | 11 | replayable failure evidence captured on first retry/failure | PARKED — R4 |
| 100 | re-slice-6 | 12 | a dedicated performance-regression budget beside correctness tests | PARKED — R4 |
| 101 | re-slice-6 | 13 | reproducible transformation verified by dual builds | PARKED — R6 |
| 102 | re-slice-6 | 14 | evidence anchors required for every finding, with consensus rollback | PARKED — R4 |
| 103 | re-slice-6 | 15 | external adversarial negative-vector corpus | PARKED — R6 |
| 104 | re-slice-7 | 1 | local inference / remote-off switch | ADOPTED — RE-I5 |
| 105 | re-slice-7 | 2 | local inference / usable-by-humans API | PARKED — R6 |
| 106 | re-slice-7 | 3 | provenance / model registry + log-derived lineage | PARKED — R6 |
| 107 | re-slice-7 | 4 | local inference / offline-only, small footprint | ADOPTED — RE-I5 |
| 108 | re-slice-7 | 5 | eval harness / human trade-off, refusal to auto-score | PARKED — R4 |
| 109 | re-slice-7 | 6 | provenance / exact explanations, editable by experts | PARKED — R6 |
| 110 | re-slice-7 | 7 | eval harness / regression budgets + diff | PARKED — R6 |
| 111 | re-slice-7 | 8 | provenance / experiment + prompt lineage (self-hosted) | PARKED — R6 |
| 112 | re-slice-7 | 9 | approval-adjacent / turn-taking, self-hosted, event tests | PARKED — R4 |
| 113 | re-slice-7 | 10 | approval events / step-by-step control, MCP export | PARKED — R4 |
| 114 | re-slice-7 | 11 | provenance / signed append-only log, quorum, local-only data | PARKED — R6 |
| 115 | re-slice-7 | 12 | provenance / strict schema + standalone validation | PARKED — R6 |
| 116 | re-slice-7 | 13 | anti-surveillance / cookieless, anonymised, self-hosted | PARKED — R4 |
| 117 | re-slice-7 | 14 | provenance / durable local snapshots, local-only mode | PARKED — R6 |
| 118 | re-slice-7 | 15 | local inference / on-device dark-pattern classification | PARKED — R4 |
| 119 | re-slice-8 | RE8-01 | vite-plugin-pwa (PWA / offline) | ADOPTED — RE-I6 |
| 120 | re-slice-8 | RE8-02 | Electric: checkpointed local-first sync (offline / durability) | PARKED — R3 |
| 121 | re-slice-8 | RE8-03 | vue-i18n (i18n / durable message catalogs) | PARKED — R3 |
| 122 | re-slice-8 | RE8-04 | cldr-json (durable, versioned locale data) | PARKED — R3 |
| 123 | re-slice-8 | RE8-05 | WriteFreely (RTL / non-Latin durability) | PARKED — R6 |
| 124 | re-slice-8 | RE8-06 | Impact Framework (carbon estimation vocabulary) | PARKED — R3 |
| 125 | re-slice-8 | RE8-07 | SCI for OpenTelemetry (carbon vocabulary, pre-draft) | PARKED — R3 |
| 126 | re-slice-8 | RE8-08 | vanilla-lazyload (low bandwidth / offline retry) | PARKED — R6 |
| 127 | re-slice-8 | RE8-09 | Turbo (low bandwidth / less custom JS) | PARKED — R3 |
| 128 | re-slice-8 | RE8-10 | expressjs/compression (low bandwidth / honest negotiation) | PARKED — R3 |
| 129 | re-slice-8 | RE8-11 | pywb (durable archives / replay) | PARKED — R6 |
| 130 | re-slice-8 | RE8-12 | PeerTube (durable distribution / no vendor lock-in) | PARKED — R3 |
| 131 | re-slice-8 | RE8-13 | system-font-css (durable typography / zero font bytes) | PARKED — R3 |
| 132 | re-slice-8 | RE8-14 | google/fonts (self-hostable, license-labelled font data) | PARKED — R3 |
| 133 | re-slice-8 | RE8-15 | ODK Central (offline field data / open protocols) | PARKED — R6 |
| 134 | re-slice-8 | RE8-16 | Logseq (durable plain files) | PARKED — R6 |
| 135 | re-slice-8 | RE8-17 | Delta Chat Desktop (cross-platform adapters / local data) | PARKED — R3 |
| 136 | re-slice-8 | RE8-18 | Quasar (one codebase, many targets, offline docs) | PARKED — R3 |
| 137 | re-slice-8 | RE8-19 | dark-mode (persistent user preference) | PARKED — R3 |

## 5. Honest limits

PARKED means "not adopted in this pass", not "wrong" and not "tested and
rejected". The research documents record fetched URLs and quoted text; those
quotes were not re-fetched here (the restrictions forbid network use). No
upstream licence, version or capability is asserted beyond what those
documents recorded. No mechanism from a PARKED row was copied into code.

*End of reverse-engineering-incorporation.md. 137 registered / 10 adopted /
127 parked. Report label: NOT PROVEN — advisory evidence, not a gate.*
