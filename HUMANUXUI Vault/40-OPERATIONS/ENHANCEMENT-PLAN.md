<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# HUMANUXUI Platform Enhancement Plan — 2026-11-29

## Source analyses
- `ANALYSIS-A-VISION-BIBLE.md` — vision/Bible gaps (generative "wow", human outcomes, no-egress, challenge dogma).
- `ANALYSIS-B-RESEARCH.md` — 11 researched capabilities not yet in code, with finding IDs.
- `ANALYSIS-C-CODE.md` — code-grounded gaps: no DOM adapters, no single-script runtime, no local-first storage, CLI has only `audit`.

## Key enhancement steps (ranked)

1. **DOM adapters** — bind the five pure primitives to real elements (`engine/js/adapters/dom.js`).
2. **Single-script runtime** — `bootHux()` with declarative `data-hux-*` attributes (`engine/js/runtime.js`, `engine/js/hux.js`).
3. **Local-first storage adapter** — caller-supplied write/readBack with IndexedDB→localStorage fallback (`engine/js/adapters/storage.js`).
4. **CLI research queries** — `findings`, `repos`, `find`, `stats`, `path` over the 627/1,566 canon (`engine/python/hux_engine/cli.py`).
5. **New evidence-backed primitives** — `protectedAttention`, `soundBudget`, `waitQuality`, `recoveryGuarantee`, `informationScent`, `localeReadiness` (pure functions + tests + evidence bindings).
6. **No-egress verifier** — `hux privacy` fail-closed scan for network/telemetry/surveillance tokens (`scripts/hux_privacy.py`).
7. **Human-outcome lens** — `hux outcome <outcome>` query over canon, local only, no measurement claim (`scripts/hux_outcome.py`).
8. **Token validator** — contrast/reduced-motion/high-contrast and sound-budget checks (`engine/tokens/validate_tokens.py`).
9. **Tests + integration** — node:test and unittest for all additions; wire into `hux verify` via new invocable just targets; keep the existing aggregate contract intact.

## Rules (unchanged)
Open source, zero paid dependencies, no CDN/network/analytics/surveillance, no corpus rewrite, no "wow"/validated/accessible claim, GATE-1 NOT GREEN and GATE-2 blocked, construction exception still time-boxed. Every deliverable is real code with a runnable acceptance command; documentation is residue.

## Fleet sequence
- **Fleet 1 (usability):** steps 1–4.
- **Fleet 2 (new behaviour + assurance):** steps 5–8.
- **Fleet 3 (tests + integration):** step 9.
- Supervisor and reviewer gates after each fleet; fixes via targeted fleet; commit and push by nedaktov-ops.
