<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# SUPERVISOR-FLEET1 — usability layer, product-value monitor

**Date:** 2026-11-29 · **Role:** Fleet 1 supervisor (usability layer) · **ROOT:** `/home/nedaktov/Desktop/HUMANUXUI`
**Custom recipe (product value monitor):** score every deliverable on whether it makes the engine **usable on a real page** or **queryable from a terminal**. Reject proprietary deps, CDN, analytics, surveillance, reimplementation of primitive logic, and any `validated` / `wow` claim.

**Gate truth (unchanged, quoted not re-certified):** GATE-0 GREEN (caveated) · **GATE-1 NOT GREEN** · **GATE-2 blocked (0/6)**. This report greened no gate, ran no measurement, published no badge, and made no conformance, accessibility or impressiveness claim. All scores below are **code-grounded observations with sample size**, not human-outcome results.

**Sources read in full:** `ENHANCEMENT-PLAN.md` (Fleet 1 = steps 1–4); `ANALYSIS-A-VISION-BIBLE.md`; `ANALYSIS-B-RESEARCH.md`; `ANALYSIS-C-CODE.md`; `AGENTS.md`.
**U-1..U-4 handoffs/reports: NOT PRESENT.** The only handoff files in the checkout are `30-EVIDENCE/reviews/handoffs/C-01..C-07` and `E-01..E-08`; no `U-*` file exists anywhere. Per-agent verdicts below are therefore attributed **by deliverable from the code and test evidence**, not from agent self-reports; no handoff claim was available to ratify.

---

## 1. Evidence re-run (commands executed in ROOT today)

| # | Command | Observed result | Exit |
| --- | --- | --- | ---: |
| 1 | `node --test engine/tests/js/dom-adapters.test.mjs` | 7 tests, **7 pass / 0 fail** | 0 |
| 2 | `node --test engine/tests/js/runtime.test.mjs` | 3 tests, **3 pass / 0 fail** | 0 |
| 3 | `node --test engine/tests/js/storage.test.mjs` | 8 tests, **8 pass / 0 fail** | 0 |
| 4 | `node --test engine/tests/js/*.test.mjs` (aggregate) | **30 tests, 30 pass / 0 fail** | 0 |
| 5 | `PYTHONPATH=engine/python python3 -m unittest discover -s engine/tests/python` | **Ran 13 tests — OK** (baseline count unchanged: no new Python tests) | 0 |
| 6 | `python3 scripts/hux_engine.py stats` | 627 findings / 1,566 repos, verbatim distributions, `label: NOT PROVEN — advisory evidence, not a gate` | 0 |
| 7 | `python3 scripts/hux_engine.py findings --limit 2` | full verbatim rows sorted by id, confidence/verdict copied unchanged | 0 |
| 8 | `python3 scripts/hux_engine.py find calm` | 19 finding IDs + repo IDs, one matched-field snippet each | 0 |
| 9 | `python3 scripts/hux_engine.py repos --text pagefind --limit 2` | verbatim `REPO-R38-38.01-0011`; `audit_verdict=WEAK`, `link_status=UNVERIFIED`, `enabler_only=true`, `mechanism=null`, `licence=null` — **no WEAK→PASS upgrade** | 0 |
| 10 | `python3 scripts/hux_engine.py path 07` | verbatim `### PATH 07 — Privacy-Respecting Design` block from `research/00-master-plan.md` | 0 |
| 11 | audit probes: clean file / dirty file / missing path | **0 / 1 / 2** — original `audit` exit-code contract unchanged | — |
| 12 | fail-closed probes: bad verb, bad confidence, empty query, no-match query, path 99, `--limit 0` | **2 / 2 / 2 / 3 / 2 / 2** — closed-enum and no-match semantics hold | — |
| 13 | module-scope DOM grep over `engine/js/**/*.js` | only `dom.js:40-41` (inside `requireDoc()`) and `runtime.js:220` (inside `bootHux()`); all other hits are comments. **No module-scope DOM**; `runtime.test.mjs` proves zero `document` reads at import via a global spy. | — |
| 14 | egress-token grep over all 7 new JS files | **clean** — no `fetch`, `XMLHttpRequest`, `WebSocket`, `sendBeacon`, `gtag`, analytics vendor, tracking pixel or URL. Sole `telemetry` hit is `storage.js:19`, a comment stating none is used. | — |
| 15 | `grep '"analytics"' cli.py` vs `git show HEAD:...` | present in **HEAD line 76**, current line 83: pre-existing dark-pattern **detection vocabulary** copied from `tools/dark_pattern_lint.py`, not analytics code and not added by Fleet 1. | — |
| 16 | `python3 scripts/manifest.py --out /tmp/hux-manifest-current.txt` | `manifest: lines=78 expect=78`, **78 lines** | 0 |
| 17 | `sha256sum -c evidence/baseline-current.sha256` | **78 OK / 0 FAILED**, exit 0 | 0 |
| 18 | regenerate-vs-baseline manifest diff | **empty** — zero corpus bytes rewritten | 0 |
| 19 | `sha256sum -c evidence/canon_manifest.sha256` | exit 0 | 0 |
| 20 | `git diff -- research/ psychology-research/ future-stack/ canon/ <two vision roots>` | **0 lines** — corpus clean | — |
| 21 | `git status --porcelain justfile` + `grep -c '^verify' justfile` | justfile unmodified; **8 verify recipes intact** | — |

**Sample-size note:** the 18 new JS tests were all re-run, 13 Python tests all re-run, 5 CLI subcommands and 9 CLI exit-code probes were exercised, and all 78 certified files were checksum-verified. Unsampled rows (e.g. browser behaviour in a real DOM, real IndexedDB drivers, real user sessions) were **not** re-audited and remain `NOT PROVEN`.

---

## 2. Per-agent / per-deliverable verdicts

| Agent | Deliverable (Enhancement Plan step) | Product-value score | Verdict |
| --- | --- | --- | --- |
| **U-1** | DOM adapters — `engine/js/adapters/dom.js` (+ `engine/tests/js/dom-adapters.test.mjs`) | **Usable on a real page: PASS (capability).** Five `mount*` functions accept a caller root, touch DOM only via `root.ownerDocument` at call time, use semantic `<section>/<progress>/<fieldset>`, ARIA live regions, keyboard-operable buttons and `prefers-reduced-motion`, and render the primitive's own stamp. Default arm calls the real primitive; `Control` arms reachable only via `control: true`. | **PASS (code)** — with advisory gap G3/G4 below |
| **U-2** | Single-script runtime — `engine/js/runtime.js`, `engine/js/hux.js` (+ `runtime.test.mjs`) | **Usable on a real page: PASS (capability).** One `<script type="module">import { bootHux } from './engine/js/hux.js'; bootHux();</script>`; `[data-hux]` discovery for all five behaviours; idempotent `mount()`, `destroy()` restoring original children, `state()`; import-safety proven by a `document` spy with zero accesses. | **PASS (code)** — with advisory gaps G3/G4 below |
| **U-3** | Local-first storage — `engine/js/adapters/storage.js` (+ `storage.test.mjs`) | **Usable on a real page: PASS with caveat.** `createStorage()` → `{ write, readBack, clear }`; IndexedDB(sync bridge) → localStorage → memory; namespaced keys, corruption detection, no remote transport; round-trip proven against the real `verifiedCompletion` primitive (done / pending / no-false-done). Caveat G5: real browser IndexedDB is async, so without an injected sync bridge a real page uses localStorage. | **PASS (code)** — caveat G5 recorded |
| **U-4** | CLI research queries — `engine/python/hux_engine/cli.py`, `scripts/hux_engine.py`, `engine/python/README.md` | **Queryable from a terminal: PASS.** All five subcommands run offline from a terminal, return verbatim canon rows with WEAK/UNVERIFIED/SINGLE_STUDY labels intact, exit 0/2/3, and leave `audit` at 0/1/2. | **PASS (code)** — with gaps G1/G2 below |

No U-handoff existed to ratify, so none of these verdicts inherits an agent self-certification.

---

## 3. Rejection-criteria audit (the custom recipe's stop list)

| Banned class | Finding | Result |
| --- | --- | --- |
| Proprietary dependency | `engine/js/package.json` `dependencies: {}`, `devDependencies: {}`; Python remains stdlib-only; no new stack layer, no lockfile. | **Not present** |
| CDN | No CDN URL in any new file; runtime explicitly never injects a stylesheet (consumer links `tokens.css`). | **Not present** |
| Analytics / telemetry / surveillance | No egress token in the seven new JS files; sole `telemetry` string is a "none is used" comment; `analytics` in `cli.py` is pre-existing detection vocabulary. Query commands are read-only, open no socket and write nothing. | **Not present** |
| Reimplementation of primitive logic | `dom.js` imports all five default arms from `../index.js` and all five `Control` arms from their primitive files, then delegates; it copies no primitive body. `storage.js` imports `verifiedCompletion` for its contract test and delegates storage I/O to injected drivers. | **Not present** |
| `validated` / `wow` claim | Every rendered state carries `NOT PROVEN — advisory, not a validated outcome`; CLI `stats` and `audit` carry `NOT PROVEN — advisory evidence, not a gate`. The only `validated`/`accessible`/`wow` strings are negations ("no … claim is made", "deliberately no 'validated' accessor", "never claim … validated"). No measurement, no score, no badge, no human-outcome result. | **Not present** |
| Corpus / canon edit | 78-file manifest unchanged, `baseline-current.sha256` 78 OK, canon manifest exit 0, corpus `git diff` 0 lines. | **Not present** |

**Nothing on the stop list was found; no deliverable is rejected on those grounds.**

---

## 4. OFF-VISION list

**Off-vision (reject-class) items observed: NONE.** No proprietary dep, CDN, hosted analytics, session replay, telemetry, surveillance path, primitive reimplementation, `wow`/`validated` claim, corpus rewrite, new gate greening or new `verify*` recipe was introduced.

**Out-of-scope / deferred items — NOT off-vision, but do not count as Fleet 1 value yet:**
- No real page or worked example was wired to `bootHux()`; `examples/tidy-note/app.js` still hand-imports the five barrel functions. The Analysis C "convert tidy-note to one-import example" step is not in the Enhancement Plan's Fleet 1 scope.
- No `docs/how-to/engine-on-your-site.md` and no `engine/js/README.md` update: the one-import contract is documented only in source comments.
- No new human-outcome measurement, foundry, challenge CLI or token validator — those are Fleet 2 steps 5–8, deliberately not started.
- No new `hux verify` integration — Fleet 3 step 9; the eight-recipe invariant is intact.

---

## 5. Gaps requiring follow-up (bounded, no architecture change)

| ID | Gap | Why it matters under this recipe | Required fix |
| --- | --- | --- | --- |
| **G1** | `findings`, `repos`, `find` and `path` emit **no `NOT PROVEN` stamp** (only `stats` and `audit` do). Verified by probing every subcommand. `scripts/hux_engine.py`'s docstring says "Every report is stamped NOT PROVEN", which is not true for four of the five new surfaces. | Analysis B §4 / Analysis C step 5 require every new surface to keep the stamp; an unstamped query row can be mistaken for a certified answer. | Emit `LABEL` on all four outputs (a stamp line in text mode, a `label` field in JSON mode) or explicitly amend the docstring and record the exception. No canon edit. |
| **G2** | **No new Python tests** for the five CLI subcommands — the suite is still 13 tests, and no `test_cli_research.py` exists. | Analysis C step 5 specified that file; the CLI is the Fleet 1 deliverable most likely to be reused, so it needs a fail-closed regression test. | Add `engine/tests/python/test_cli_research.py` covering 0/2/3 exits and verbatim WEAK/UNVERIFIED labels. Do not add a `verify-*` recipe. |
| **G3** | `engine/js/README.md` does not document `bootHux`, `[data-hux]`, the adapters or the storage contract. | "A design system a designer cannot use is a catalogue" — the capability exists but is discoverable only by reading source. | Add a one-import snippet to `engine/js/README.md`; still no conformance/validation claim. |
| **G4** | Product-value proof is **fake-DOM only**. Import safety is proven with a spy and mounts with hand-built stubs; no real browser page drives them. | Capability is proven, real-page usability is inferred. Must not be reported as browser-verified. | Wire at least one worked page (or a browser smoke using the existing `scripts/axe_smoke.mjs` harness) in a later fleet; keep the `NOT PROVEN` stamp. |
| **G5** | The IndexedDB backend needs a non-standard `indexedDB.syncStore(namespace)` synchronous bridge; real async IndexedDB is deliberately not awaited (would break `verifiedCompletion`). A real browser misses this backend and falls through to localStorage. | Documented honestly in `storage.js:13-19`, so not a hidden defect — but the Enhancement Plan's "IndexedDB→localStorage fallback" is only partially realised on a stock browser. | Record this as an accepted contract decision (or add a documented bridge adapter). Do not paper over it with a Promise. |
| **G6** | **U-1..U-4 handoffs/reports absent** — no agent report exists to cross-check. | Supervisor verdicts are code-grounded only; no independent per-agent evidence was available to ratify. | Supply the U-handoffs to the next reviewer, or explicitly record that Fleet 1 was verified from code alone. |

---

## 6. Verdict

# NEEDS_WORK

**Rationale:** every hard gate and every rejection criterion passed — 30/30 JS tests, 13/13 Python tests, all five CLI commands runnable from a terminal, audit exit codes unchanged at 0/1/2, module-scope DOM absent, no egress tokens, primitives imported not copied, no `wow`/`validated` claim, corpus manifest 78 unchanged with a clean diff. The four Fleet 1 deliverables therefore score **PASS on capability** under the product-value recipe. The verdict is held at **NEEDS_WORK** only because the surfaces are not yet fully usable *as shipped*: four CLI outputs are unstamped (G1), there is no regression test for the new CLI (G2), and the one-import path is undiscoverable without source reading and unproven on a real page (G3/G4). G5 and G6 are recorded caveats, not blockers.

**Conditions to flip to ON_TRACK:** close G1 + G2 + G3, re-run commands 1–12 above with the same or better results, and record G4/G5/G6 as dated, accepted residual notes. All fixes are additive and require no gate greening, no dependency, no corpus edit and no new `verify-*` recipe.

**No self-certification:** this is advisory supervisor evidence only. GATE-1 remains NOT GREEN and GATE-2 remains blocked (0/6). A human owner must disposition the untracked files and sign off before any commit or claim.

**Supervisor:** Fleet 1 supervisor (product-value monitor) · **Report time:** 2026-11-29 · **Status:** NEEDS_WORK (hard gates PASS; usability residue open)
