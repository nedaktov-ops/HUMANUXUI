# HUMANUXUI Engine v0.1 — Corrective Build Plan (E-01 … E-08)

> **Status:** AUTHORITATIVE EXECUTION PLAN for the corrective build. Planned, **not** built, **not** proven. No gate is green by this document.
> **Date:** 2026-11-29 · **Owner:** Ned Aktov (project principal; IA with the recorded independence caveat) · **PM role:** convert spec into testable packets, never assert completion.
> **Vault:** `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/` · **Project root:** `/home/nedaktov/Desktop/HUMANUXUI/`
> **Authority order (unchanged):** `HUMANUXUI Vision.md` → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 (sole build plan) → Johari P0/P1/P2 → `governance/ACTION-ROADMAP.md` → specialist notes → certified research corpora (evidence, **not** instructions). This plan is subordinate to that order and adds no new default stack decision; it packages already-decided Stage 1/Stage 2-triggered items into an installable Engine.

---

## 0. Why this is a corrective build

The owner rejected demo pages as the output. The three prototypes in `prototypes/` (`calm-completion`, `honest-wait`, `consent-symmetry`) and the three tools in `tools/` (`dark_pattern_lint.py`, `real_at_protocol/`, `calm_instrument/`) are **unvalidated prototypes and source-scanning aids**, not a product. The corrective build extracts their best parts plus the certified research into **importable code, a CLI, tests and one working consumer example**:

> **CUSTOM RECIPE — product-over-catalogue manager.** The deliverable is a package that a designer can install, import and run against their own project. Documentation is the *residue* of the build (README, evidence map, handoffs), never the deliverable itself. A standalone HTML marketing or demo page is **forbidden as the primary artefact**; the only permitted HTML is a test harness inside the working example (E-05), and it must import the real core module rather than reimplement it.

This plan deliberately does **not** re-audit, re-write or re-certify the 78 certified corpus files, and does **not** add any claim of "wow", "validated", "accessible", "certified" or 100× improvement. Per bible §0.6 and §11.1, those remain open until measured with raw logs and an independent reviewer.

---

## 1. Product definition — HUMANUXUI Engine v0.1

**HUMANUXUI Engine v0.1** is a **local-first toolkit plus CLI** that lets a designer (a) import evidence-backed **interaction primitives** into their own project and (b) **audit a project directory** against the same evidence, entirely offline.

- **Installable:** `pip install -e engine/python` exposes `import hux_engine` and the `hux-engine` console script; the JS half is an ESM package at `engine/js` consumable via relative import or `node --test`. No build step, no lockfile of paid dependencies, no network at runtime.
- **Importable:** primitives are pure functions / small state machines with **no DOM access at import time**; the canon query API is a stdlib-only Python module over the existing `canon/data/*.jsonl`.
- **Auditable:** `hux-engine audit <path>` scans source text, emits a labelled JSON + text report, and exits non-zero on findings — reusing the seeded rule vocabulary of `tools/dark_pattern_lint.py` without relabelling any third-party checker.
- **Local-first:** no analytics, no telemetry, no CDN, no tracking, no credential read, no network call in any Engine code path. All state is the caller's files and (optionally) `localStorage` inside the example only.
- **Evidence-bound:** every primitive maps to real finding IDs in `canon/data/findings.jsonl` (E-06). The map is **advisory**: it records the finding's own confidence, replication status and `audit_verdict`; it never upgrades a `PARTIAL`/`SINGLE_STUDY` finding into a validated rule.

### 1.1 The five interaction primitives (E-01 vocabulary)

Each primitive ships with an explicit, named **negative-control arm** used only by tests. The default arm is always the evidence-backed one.

| Primitive | Behaviour contract (default arm) | Grounding (finding IDs to bind in E-06) |
| --- | --- | --- |
| `verifiedCompletion` | Show "done" only after a write succeeds **and** a read-back returns the exact bytes; one explicit "stop" path that requires nothing further; no optimistic done | `P21-F09`, `P21-F10`, `P21-F11`, `P19-F05`, `P19-F06`, `P18-F07`, `P18-F16`, `P24-F05` |
| `honestProgress` | Progress value = completed real work units ÷ declared total; elapsed time is shown as wall-clock only and never drives the bar; cancel discards partial work; no timer-driven completion | `P19-F01`, `P19-F03`, `P19-F05`, `P19-F06`, `P19-F13`, `P19-F15`, `P19-F16`, `P20-F01`, `P20-F06` |
| `symmetricConsent` | Deliver value before the ask; accept and reject each one click with identical class weight; one unchecked checkbox per optional purpose; withdrawal in the same place with immediate real local effect | `P17-F13`, `P17-F14`, `P17-F15`, `P07-F22`, `P02-F07`, `P02-F08`, `P04-F25`, `P07-F19` |
| `blamelessError` | Attribute failure to a specific changeable state/condition, not the person; preserve input; one clear next action; high-standards + confidence frame; no person-blaming copy | `P18-F01`, `P18-F06`, `P18-F08`, `P18-F14`, `P18-F16`, `P18-F20`, `P18-F21`, `P03-F15` |
| `adaptiveDepth` | Competence-adaptive detail: worked example before empty form; annotation layer that fades on demonstrated success; user-controlled detail dial; persistent sensory/motion/density settings with OS defaults | `P09-F04`, `P09-F05`, `P09-F11`, `P09-F12`, `P09-F14`, `P01-F02`, `P12-F08`, `P12-F11`, `P12-F12` |

> The IDs above are drawn from the sampled canon (627 findings). E-06 must verify every ID **exists** in `canon/data/findings.jsonl` at build time; an unresolved ID is a hard failure, never a silently dropped citation.

### 1.2 Non-goals (explicit)

No marketing site. No new corpus. No live resolver in the Engine. No hosted service. No AI/LLM feature. No analytics or A/B harness. No accessibility conformance claim. No "wow"/100× assertion. No rebinding of an axe-core/Lighthouse result as an original finding. No framework or site generator introduced by this plan (MkDocs remains at its existing trigger and is not part of the Engine).

---

## 2. Grounding — what was actually read, and what is extracted

| Source | Section used | Extracted into this plan |
| --- | --- | --- |
| `HUMANUXUI Vision.md` | lines 10–26 | Humans first; open-source repo for designers; no recycled recipes; "wow" is an **open demand**, not a claim. Tie-breaker V1–V9. |
| `HUMANUXUI Vault/10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` | §10.1 layout, §10.2 data contracts, §10.3 first code, §3.4 handoff, §8 gates | Generated-vs-authoritative rule; JSONL + SQLite canon, UUIDv5, frozen namespace; resolver behind one interface; author→supervisor→reviewer→architect→implementer chain; raw evidence only. |
| `future-stack/STACK-DECISION-REPORT.md` | §5.1–§5.5 | Stage 0/1 boundary; JSON Schema 2020-12; MADR; Apache-2.0/MIT code, CC BY-SA prose, CC0 data, DCO; `just` 1.59.0, Python 3.15.2 target; JS/TS 7.0.x on Node 26.13.1 LTS **only at shipped-CLI trigger** (met here); SQLite 3.54.1; axe-core 4.14.1 smoke only; APCA advisory; rejected foundations stay rejected. |
| `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` | §9 playbook A–E + §9.1 | The five primitives and their anti-patterns; claim register with source + confidence + replication; zero false positives requirement; "whose goal?" test; no person-blaming copy; calm/digest, sound budget, equal-prominence consent, fade-on-success depth. |
| `canon/data/findings.jsonl` (627 rows) + `canon/data/repos.jsonl` (1,566 rows) | sampled rows incl. `P01-F01/F02/F03`, `P18-F01…F23`, `P19-F01…F16`, `P17-F01…`, `P09-F01…`, `P12-F01…` | Real finding IDs, `verb_tags`, `confidence`, `replication_status`, `audit_verdict`, `source_provenance`; repo rows carry `audit_verdict=WEAK`, `link_status=UNVERIFIED` offline — never claim PASS. |
| `scripts/canon_etl.py`, `scripts/hux.py`, `scripts/verify_structure.py`, `scripts/compare_metadata.py`, `scripts/controls.py`, `scripts/linkcheck.py` | read in full / sampled | Reuse existing read-only, deterministic, fail-closed idioms. Do not modify these files. |
| `prototypes/{calm-completion,honest-wait,consent-symmetry}/app.js` | read in full | Extract behaviour contracts and the negative-control pattern (`?arm=control`); do **not** copy the HTML as a deliverable. |
| `tools/dark_pattern_lint.py`, `tools/calm_instrument/calm_instrument.py`, `tools/real_at_protocol/` | read / sampled | Reuse rule vocabulary (`DP-*` IDs, five families) for E-03; reuse the "UNVALIDATED — NOT A CLAIM" stamping discipline for all Engine output; AT protocol stays a separate tool, not Engine scope. |
| `justfile`, `tests/verify_meta.bats` | read | Existing aggregate `verify` has a five-line contract that must not be silently changed; engine checks are new invocable targets wired through `hux.py verify` (E-08). |
| `HUMANUXUI Vault/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` | §1–§4, standing register | Primary/Alternate/Contingency/Emergency for every packet; §7 below extends it with D-E01…D-E08. |

---

## 3. Global variables, versions and restrictions

Variables below are literal; every acceptance command uses `$ROOT` so it runs from any cwd.

```bash
ROOT=/home/nedaktov/Desktop/HUMANUXUI
VAULT="$ROOT/HUMANUXUI Vault"
ENGINE="$ROOT/engine"                     # new top-level package (does not touch corpus)
JS="$ENGINE/js"                            # E-01 ESM core + package.json
PY="$ENGINE/python"                        # E-02/E-03 hux_engine + pyproject.toml
TOKENS="$ENGINE/tokens"                   # E-04
MAP="$ENGINE/evidence-map.json"            # E-06
TESTS="$ENGINE/tests"                      # E-07
EXAMPLE="$ROOT/examples/tidy-note"         # E-05
HANDOFFS="$VAULT/30-EVIDENCE/reviews/handoffs"
FINDINGS="$ROOT/canon/data/findings.jsonl"
REPOS="$ROOT/canon/data/repos.jsonl"
SCHEMAS="$ROOT/canon/schemas"
```

**Pinned/verified versions — re-verify and pin at adoption** (bible §10.2 pin policy; never assert a single unverified number):

| Item | Value to declare | Note |
| --- | --- | --- |
| Python | `3.15.2` (target) / stdlib only for runtime | Observed interpreter printed, target not asserted; `unittest` only — no pytest dependency. |
| Node | `26.13.1 LTS` | `node --test` is built in; no test framework dependency. |
| TypeScript | `7.0.x` | Optional only; default Engine JS is plain ESM to keep zero build step. |
| JSON Schema | `2020-12` | Existing canon schemas are authoritative; no schema edited to make a check pass. |
| SQLite | `3.54.1` target | Existing `canon/canon.sqlite`; Engine reads JSONL, never rewrites SQLite. |
| `just` / `bats` | `1.59.0` / `1.14.0` | Existing justfile pins; no workflow YAML authored. |
| axe-core | `4.14.1` | Smoke only; not in Engine scope, not a conformance result. |
| REUSE / SPDX | `3.3` / `6.3.0` | Metadata only (E-08); no new badge. |
| License | code `Apache-2.0 OR MIT`; prose `CC BY-SA-4.0`; data `CC0-1.0` | Per stack §5.1; DCO 1.1, no CLA. |

**Restrictions — apply to all eight packets, every lane, and every agent**

1. **Open source only.** No proprietary SDK, hosted API, closed format, or source-available/"fauxpen" dependency. No paid tier of any tool. All new files carry SPDX headers.
2. **No network at runtime or in tests.** No CDN, no font CDN, no analytics, no telemetry, no tracking pixel, no cookie, no surveillance. Nothing phones home; tests must pass with networking disabled.
3. **No corpus rewrite.** The 78 certified files (`research/`, `psychology-research/`, `future-stack/`, two root vision files) and `canon/data/*.jsonl`, `canon/*.sqlite`, `canon/schemas/*` are **read-only**. Builds never edit them; drift is an Emergency (§7).
4. **No claim without measurement.** No "wow", "validated", "certified", "accessible", 100×, or "human-validated" wording in code, README, reports or handoffs. Every report line carries a stamp: `NOT PROVEN — advisory evidence, not a gate`.
5. **No HTML demo as the primary deliverable.** Importable code + CLI + tests are the product. HTML appears only as E-05's harness, which must import the E-01 module.
6. **No git, no push, no gate by implementing agents.** Agents write files only. Gates and git actions stay with `nedaktov-ops` after human confirmation.
7. **No floating source.** Every primitive → finding binding cites a real ID verified against `findings.jsonl`; every lint rule cites its `Pxx-fN` or `DP-*` source token.
8. **Fail closed.** Missing input, missing checker, corrupted fixture, unresolved ID or non-zero child → hard non-zero. No `--skip`, no cached green, no fail-open default.
9. **No scope creep.** Do not add a docs site, backend, database, CI workflow, LLM feature, measurement product or new stack layer. Existing files not named as deliverables are untouched.

---

## 4. Packet order and supervision

```
E-01 (JS core) ─┬─ E-06 (evidence map) ─┐
E-02 (py canon) ─┴─ E-03 (CLI audit)    ├─ E-07 (tests) ── E-08 (integration + packaging)
E-04 (tokens) ───── E-05 (example) ─────┘
```

- E-01 and E-02 may run in parallel (no shared file). E-04 may run in parallel with them.
- E-06 requires E-01 + E-02; E-03 requires E-02; E-05 requires E-01 + E-04; E-07 requires E-01…E-06; E-08 requires all.
- **After every packet:** author → Supervisor (value/vision, ON_TRACK / NEEDS_WORK) → Reviewer (correctness/coherence, CERTIFIED / NEEDS WORK) → Architect (record decision, single live default) → next packet. Handoff path: `$HANDOFFS/E-XX-handoff.md`. A check is never "pass" until raw output is pasted there. See §6.

---

## 5. Build packets

### E-01 — JS core module with five interaction primitives

**Exact agent recipe — `Importable Primitive Minimalizer`.** "A primitive that needs the DOM to be imported is a demo, not a primitive." Write pure-function-first ESM modules; each primitive is one file exporting one named factory/reducer plus its negative-control variant. No framework, no bundler, no build step, no `window`/`document` reference at module scope. Invariants are asserted by tests, not by comments. Prefer three plain lines over an abstraction. Importing the barrel must work in Node with zero environment setup.

**Variables / APIs / versions**
- Package: `$JS` (`engine/js`), ESM (`"type": "module"`), Node 26.13.1 LTS target, no dependencies.
- Barrel: `$JS/index.js` exporting `verifiedCompletion`, `honestProgress`, `symmetricConsent`, `blamelessError`, `adaptiveDepth` and `CONTROL_ARMS`.
- Each primitive exports a deterministic core: e.g. `verifiedCompletion({write, readBack})` returns a state transition result; `honestProgress({units, completed})` returns `{value, max, label}`; `symmetricConsent({purposes, decisions})` returns `{granted, effects}`; `blamelessError({condition, nextAction, input})` returns a message object; `adaptiveDepth({demonstrated, level})` returns `{depth, fade}`. Signatures are fixed by E-07 tests; agents may refine names only with an Architect-recorded decision.
- Negative controls export with a `Control` suffix and are never reachable from the default export path.

**Restrictions:** no HTML deliverable; no global mutable state; no network/clock at import; no `localStorage` outside the caller-supplied adapter; no third-party import; no claim strings beyond the fixed stamp.

**Deliverables**
- `$JS/index.js`; `$JS/primitives/{verified-completion,honest-progress,symmetric-consent,blameless-error,adaptive-depth}.js`; `$JS/package.json` (name `hux-engine-js`, `0.1.0`, `Apache-2.0 OR MIT`, `exports` map, zero `dependencies`); `$JS/README.md` (residue only: import examples, not a landing page).
- Handoff: `$HANDOFFS/E-01-handoff.md`.

**Acceptance commands**
```bash
test -f "$JS/index.js" && test -f "$JS/package.json"
grep -rEn '\b(window|document|fetch|XMLHttpRequest|localStorage)\b' "$JS/primitives" && exit 1 || true   # import-time DOM/network forbidden
node --input-type=module -e 'import("*").catch(()=>{}); import(process.argv[1]).then(m=>{const k=["verifiedCompletion","honestProgress","symmetricConsent","blamelessError","adaptiveDepth"]; const miss=k.filter(x=>!(x in m)); if(miss.length){console.error("missing",miss);process.exit(1)} console.log("E-01 imports OK:",k.join(","))})' "file://$JS/index.js"
```
Raw output pasted into the handoff; no green claim until then.

---

### E-02 — Python package with canon query API

**Exact agent recipe — `Stdlib Canon Query Fundamentalist`.** "A query that rewrites the canon is a rumour with a UUID." Read `findings.jsonl` / `repos.jsonl` read-only; validate row counts (627 / 1,566) and schema-required fields against `canon/schemas/*.json` using the stdlib subset already demonstrated in `scripts/canon_etl.py`; expose a small deterministic query API. No ORM, no pip, no SQLite write, no network, no corpus edit. Fail closed on missing files, malformed JSONL, duplicate IDs or count drift.

**Variables / APIs / versions**
- Package: `$PY` → `hux_engine/` with `__init__.py`, `canon.py`, `query.py`, `version.py` (`__version__ = "0.1.0"`).
- Public API: `load_findings(root=...)`, `load_repos(root=...)`, `get_finding(id)`, `search_findings(query="", verb=None, domain=None, confidence=None)`, `findings_for_ids(ids)`, `stats()`, `canon_counts()`. All return plain dict/list; deterministic ordering by `id`.
- CLI-free library only in this packet (CLI is E-03). Python 3.15.2 target, stdlib only.
- Data paths default to `$ROOT/canon/data`, overridable by a `--root`-style argument function parameter for isolated regression sandboxes (never a relaxation switch).

**Restrictions:** do not import `canon_etl.py` as a side effect; do not regenerate JSONL/SQLite; do not soften `audit_verdict=WEAK`/`link_status=UNVERIFIED`; do not expose a "validated" accessor.

**Deliverables**
- `$PY/hux_engine/{__init__,canon,query,version}.py`; `$PY/pyproject.toml` (metadata only: name `hux-engine`, `0.1.0`, license `Apache-2.0 OR MIT`, `requires-python = ">=3.11"`, **empty runtime dependencies**, optional console script reserved for E-03); `$PY/README.md` (residue).
- Handoff: `$HANDOFFS/E-02-handoff.md`.

**Acceptance commands**
```bash
PYTHONPATH="$PY" python3 -c 'import hux_engine as h; s=h.stats(); print(s); assert s["findings"]==627 and s["repos"]==1566; assert h.get_finding("P18-F01")["id"]=="P18-F01"; assert all(len(h.findings_for_ids(["P01-F01","missing-id"]))==1 for _ in [0])'
PYTHONPATH="$PY" python3 -c 'import hux_engine as h; r=h.search_findings(verb="act",confidence="HIGH"); print("hits",len(r)); assert r==sorted(r,key=lambda x:x["id"])'
```
Raw output + count proof pasted into the handoff.

---

### E-03 — CLI audit command

**Exact agent recipe — `Fail-Closed Offline Auditor`.** "An auditor that returns 0 on a missing input is a liar." Implement `hux-engine audit <path>` as a read-only source-text scanner. Reuse the `DP-*` rule vocabulary of `tools/dark_pattern_lint.py` by importing it or by a documented, cited restatement — never relabel a third-party checker's output as an original finding. Exit codes are part of the interface: `0` = no findings, `1` = findings present, `2` = input/usage error. Emit both a JSON report and a compact text report to stdout, each stamped `NOT PROVEN — advisory evidence, not a gate`.

**Variables / APIs / versions**
- Entry: `$PY/hux_engine/cli.py` with `main(argv)`; console script `hux-engine` declared in `$PY/pyproject.toml`; thin wrapper `$ROOT/scripts/hux_engine.py` following house style (`--root`, no git, no network).
- Subcommand: `hux-engine audit <path> [--rules $PY/hux_engine/rules.json] [--format json|text] [--report <file>]`.
- Rules: `$PY/hux_engine/rules.json` carries the five families (nagging, obstruction, sneaking, hustle, disguised ads) with rule IDs and `P07-fN`/`DP-*` source tokens; structural checks (pre-ticked box, prominence asymmetry, fake progress) mirror the existing linter's documented checks.
- Uses E-02 `search_findings` to attach advisory finding IDs to each rule hit; unresolved IDs → exit 2.

**Restrictions:** read-only on the target; no fix/rewrite mode; no network; no HTML rendering; no "score" or certification badge; no accept/reject suppression flag; no caching of results; no credential handling.

**Deliverables**
- `$PY/hux_engine/{cli,rules}.py` + `$PY/hux_engine/rules.json`; `$ROOT/scripts/hux_engine.py`; `$PY/pyproject.toml` updated with the console script; `$PY/README.md` updated with CLI usage (residue).
- Handoff: `$HANDOFFS/E-03-handoff.md`.

**Acceptance commands**
```bash
PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" --help
PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit "$ROOT/tools/fixtures/dark_pattern_seeded/positive" --format json > /tmp/hux-audit-positive.json; test $? -eq 1 && grep -q 'DP-' /tmp/hux-audit-positive.json && grep -q 'NOT PROVEN' /tmp/hux-audit-positive.json
PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit "$ROOT/tools/fixtures/dark_pattern_seeded/negative" --format text; test $? -eq 0
PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit /nonexistent/path; test $? -eq 2
```
The positive fixture must be detected and the negative fixture must produce **zero** findings (zero false positives); a swapped result is a defect, not a tuning opportunity.

---

### E-04 — Design tokens + CSS

**Exact agent recipe — `Token Constraint Keeper`.** "One system, one family, no CDN." Define tokens once in JSON, project them into CSS custom properties, and make the primitives' semantics (sound budget, density, motion, calm) expressible as tokens. System font stack only; no external asset; `prefers-reduced-motion` rest state; WCAG 2.2 AA is a **design floor**, not a claim. Tokens are watch-aligned with DTCG but do not make DTCG a CI gate.

**Variables / APIs / versions**
- Files: `$TOKENS/tokens.json` (source of truth), `$TOKENS/tokens.css` (generated projection, header says "generated — do not hand-edit"), `$TOKENS/README.md` (residue: mapping to primitives and `P12-F*`/`P16-F*`).
- Token groups: `color`, `space`, `type` (system stack), `motion` (with `reduced`), `density`, `sound-budget`, `status` (calm/attention). Every token carries a `source` string citing a primitive or finding ID.
- No build tool: a tiny stdlib generator `$TOKENS/render_tokens.py` regenerates CSS byte-identically on two runs.

**Restrictions:** no CDN URL, no `@import`, no remote font, no analytics script, no "accessible" wording; generated CSS must not be hand-edited; no new icon/illustration family.

**Deliverables**
- `$TOKENS/{tokens.json,tokens.css,render_tokens.py,README.md}`; handoff `$HANDOFFS/E-04-handoff.md`.

**Acceptance commands**
```bash
python3 "$TOKENS/render_tokens.py" --tokens "$TOKENS/tokens.json" --out /tmp/hux-tokens-1.css
python3 "$TOKENS/render_tokens.py" --tokens "$TOKENS/tokens.json" --out /tmp/hux-tokens-2.css
cmp /tmp/hux-tokens-1.css /tmp/hux-tokens-2.css && cmp /tmp/hux-tokens-1.css "$TOKENS/tokens.css"
! grep -rEni '(https?://|@import|gtag|analytics)' "$TOKENS/tokens.css"
grep -q 'prefers-reduced-motion' "$TOKENS/tokens.css"
```

---

### E-05 — Working example app using the core

**Exact agent recipe — `Example Consumer Realist`.** "An example that reimplements the core proves nothing." Build the smallest local consumer of E-01 and E-04: a note-tidying page that calls `verifiedCompletion`, `honestProgress` where applicable, `symmetricConsent`, `blamelessError` and `adaptiveDepth` **by import** from `$JS/index.js`. Its job is to prove the primitives are usable by a third party; it is **not** the product and **not** a marketing page. HTML is permitted here only as the harness.

**Variables / APIs / versions**
- Location: `$EXAMPLE/`; files `index.html` (harness only), `app.js` (imports `../../engine/js/index.js`), `example.test.mjs` (in E-07 scope, may be authored here), `README.md` (residue).
- Import must be a real ESM import of the barrel; no copied primitive bodies. `?arm=control` exposes each primitive's negative control only in the harness, labelled on screen.
- Consumes `$TOKENS/tokens.css` via relative link; no external stylesheet.

**Restrictions:** no networking, no CDN, no analytics, no persistence outside caller-supplied adapter; no reimplementation of primitive logic; no claim of user validation; the example must not become the README's centrepiece.

**Deliverables**
- `$EXAMPLE/{index.html,app.js,example.test.mjs,README.md}`; handoff `$HANDOFFS/E-05-handoff.md`.

**Acceptance commands**
```bash
grep -q 'engine/js/index.js' "$EXAMPLE/app.js"
! grep -qE '(fetch\(|XMLHttpRequest|https?://)' "$EXAMPLE/app.js"
grep -q 'tokens.css' "$EXAMPLE/index.html"
node --test "$EXAMPLE/example.test.mjs"
```
A structural check in E-08 additionally asserts the example imports, not duplicates, the core.

---

### E-06 — Evidence map binding primitives to finding IDs

**Exact agent recipe — `Evidence-Binding Guardian`.** "An unmappable citation is a failed build, not a footnote." Produce a machine-readable map from each primitive and each audit rule to finding IDs in `canon/data/findings.jsonl`, copying each finding's own `confidence`, `replication_status`, `audit_verdict` and `source_provenance` verbatim. The map is **advisory**: it must state that findings are sampled, that `PARTIAL`/`SINGLE_STUDY` are not validated rules, and that no human test or "wow" measurement has been run. No new finding IDs, no invented DOIs, no re-scoring.

**Variables / APIs / versions**
- File: `$MAP` — JSON object with `version: "0.1.0"`, `label: "NOT PROVEN — advisory evidence, not a gate"`, `bindings: {<primitive|rule-id>: [{finding_id, confidence, replication_status, audit_verdict, role, note}]}`.
- Validator: `$ENGINE/validate_evidence_map.py` (stdlib) resolves every `finding_id` against `$FINDINGS` and every rule ID against E-03's `rules.json`; rejects unknown IDs, missing required fields, and any `validated`/`certified`/`wow` token in a claim field.
- Seed bindings: the ten rows in §1.1 plus `P07-F19`/`P07-F20` for the dark-pattern families; all IDs are sampled from the canon and are verified at build time, not assumed.

**Restrictions:** never edit corpus or canon; never upgrade a finding's label; never mark a binding "measured"; no synthetic IDs; no claim that the map constitutes user validation.

**Deliverables**
- `$MAP`; `$ENGINE/validate_evidence_map.py`; `$ENGINE/README.md` (residue: how to extend a binding, with the same standards); handoff `$HANDOFFS/E-06-handoff.md`.

**Acceptance commands**
```bash
python3 "$ENGINE/validate_evidence_map.py" --map "$MAP" --findings "$FINDINGS" --rules "$PY/hux_engine/rules.json"
python3 -c 'import json;d=json.load(open("'"$MAP"'"));print("bindings",len(d["bindings"]));assert d["label"].startswith("NOT PROVEN")'
! grep -rEini '"(validated|certified|wow)"' "$MAP"
```

---

### E-07 — Tests (node:test + unittest)

**Exact agent recipe — `Test-First Gate Keeper`.** "A gate that goes green on a corrupted fixture is a liar." Write failing tests before the implementation they cover where practical: one `node:test` file per primitive (including the negative-control arm asserting the default arm is never false), plus Python `unittest` for the canon API, CLI exit codes and evidence-map validation. Every test is offline and deterministic; no pytest, no test framework package, no network. Include a meta-test that corrupts a seeded fixture and asserts a non-zero result.

**Variables / APIs / versions**
- JS: `$TESTS/js/*.test.mjs` with `node --test` (Node 26.13.1 LTS target).
- Python: `$TESTS/python/test_*.py` with `python3 -m unittest discover -s "$TESTS/python"` (stdlib only).
- Coverage contract: 5 primitives × (default + control) = ≥10 JS tests; Python covers E-02 counts/order/unknown ID, E-03 exit codes 0/1/2 and zero-FP negative fixture, E-06 unresolved-ID rejection; ≥1 corrupted-fixture meta-test.
- Tests may override data roots via environment/argument only for isolated sandboxes — never to skip a check.

**Restrictions:** no `pytest` dependency; no snapshot of a green result reused as a pass; no disabled/skipped test left without a dated defect note; no test that asserts a "validated" outcome.

**Deliverables**
- `$TESTS/js/`, `$TESTS/python/`, `$TESTS/README.md` (residue); handoff `$HANDOFFS/E-07-handoff.md`.

**Acceptance commands**
```bash
node --test "$TESTS/js"
PYTHONPATH="$PY" python3 -m unittest discover -s "$TESTS/python" -v
# Meta-proof: a deliberately corrupted fixture must fail
cp -r "$ROOT/tools/fixtures/dark_pattern_seeded" /tmp/hux-bad-fixture && printf '<!-- EXPECT: DP-NAG-001 -->\n' > /tmp/hux-bad-fixture/negative/clean_prompt.html
PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit /tmp/hux-bad-fixture --format json >/dev/null 2>&1; test $? -ne 0
```

---

### E-08 — Integration into `hux verify` and packaging metadata

**Exact agent recipe — `Entry-Point Integrator + Packager`.** "A check that is not in the one command will not be run." Wire the Engine checks into the existing `hux.py verify` step list and add new **invocable** just targets; keep the existing `verify` aggregate's five-line contract byte-for-byte intact (no silent change). Add packaging metadata and SPDX headers. No workflow YAML, no lockfile of paid dependencies, no release automation, no publication.

**Variables / APIs / versions**
- `scripts/hux.py`: extend `cmd_verify` steps with (a) `just verify-engine`, (b) `node --test $TESTS/js`, (c) `python3 -m unittest discover -s $TESTS/python`; keep `doctor`, `build`, `status` unchanged; keep the `NOT PROVEN (offline fixtures)` label on every Engine step.
- `justfile`: add `verify-engine`, `verify-engine-js`, `verify-engine-py`, plus `_guard-engine` fail-closed guards (missing `$JS`, `$PY`, `$MAP`, `$EXAMPLE` or test dirs → non-zero). Do **not** add these as dependencies of the existing `verify` aggregate; document that choice in the justfile header and in the handoff (Architect records it; single live default).
- Packaging: `$PY/pyproject.toml` finalised (console script `hux-engine`, zero runtime deps, SPDX license); `$JS/package.json` finalised (`exports`, zero deps); top-level `$ENGINE/README.md` is the install/import/audit residue. New files carry `SPDX-License-Identifier` and `SPDX-FileCopyrightText`.
- Optional later ratification: owner may ask the Architect to amend the aggregate to include engine checks via the five-step ADR procedure (§6); not done by this packet.

**Restrictions:** no git command, no push, no published package, no workflow file, no CI badge, no version bump beyond `0.1.0`, no change to any existing script other than the explicitly named `scripts/hux.py` and `justfile`, no corpus/canon edit.

**Deliverables**
- Edited `scripts/hux.py` and `justfile`; `$PY/pyproject.toml`, `$JS/package.json`, `$ENGINE/README.md`; handoff `$HANDOFFS/E-08-handoff.md`.

**Acceptance commands**
```bash
git --version >/dev/null 2>&1 && echo "note: git presence reported only; no git command run by agents"
just --justfile "$ROOT/justfile" verify-engine
python3 "$ROOT/scripts/hux.py" doctor
python3 "$ROOT/scripts/hux.py" verify 2>&1 | tee /tmp/hux-engine-verify.txt
grep -q 'verify-engine' /tmp/hux-engine-verify.txt && grep -q 'node --test' /tmp/hux-engine-verify.txt && grep -q 'NOT PROVEN' /tmp/hux-engine-verify.txt
python3 -c 'import tomllib,json; p=tomllib.load(open("'"$PY"'/pyproject.toml","rb")); j=json.load(open("'"$JS"'/package.json")); print(p["project"]["version"],j["version"]); assert p["project"]["version"]==j["version"]=="0.1.0"; assert not p["project"].get("dependencies") and not j.get("dependencies")'
```
`hux.py verify` must fail if any Engine step fails; a skipped step is an Emergency (§7).

---

## 6. Supervision protocol

Applies to every packet, with no exception for "small" packets.

```
Author (packet implementer — writes files only, no git/gate)
  → Supervisor: value + vision check (ON_TRACK / NEEDS_WORK)
    → Reviewer: correctness + coherence (CERTIFIED / NEEDS WORK)
      → Architect: record decision / ADR amendment (one live default only)
        → next packet implementer (code against this plan only)
          → Reviewer + Supervisor again at the packet gate
```

1. **Supervisor** (value role, bible §3.2): score the packet against V1–V9; flag any paid/proprietary dep, CDN, analytics, surveillance, recycled demo, latest-over-durable choice or off-vision layer; produce `ON_TRACK`/`NEEDS_WORK` with a gap list into `$HANDOFFS/E-XX-handoff.md`.
2. **Reviewer** (correctness role, bible §3.1): default verdict **NEEDS WORK**. Reopen every deliverable; verify IDs against `findings.jsonl`, counts (627/1,566), exit codes, negative controls, zero-FP claim, byte-identical regen, SPDX headers; require at least one seeded **negative control that actually fails** per gate. "Correction applied" is never proof.
3. **Independence:** the author never approves their own packet. Named human IA = Ned Aktov (owner) with the **recorded independence caveat** (PACE D-021/D-027); that acceptance does not itself supply the 10 signed annotations or a named non-author sign-off. AI review is advisory only. No person is invented; placeholders stay literal until the owner supplies a name.
4. **Evidence discipline:** every acceptance command's **raw output** is pasted into the handoff with timestamp and exit code; a check that cannot run is `NOT PROVEN`, never PASS. Gate truth remains copied verbatim from `GATE-STATUS.md` (GATE-0/1/2 **NOT GREEN**, Wave 2 closed); this corrective build does **not** advance any gate.
5. **Architect:** any change to signatures, paths, versions or the `verify` aggregate goes through the five-step amendment (proposal → evidence → supervisor → reviewer → record/version), with the displaced decision moved to §Alternatives. No two live defaults.
6. **PACE:** before each packet's material step, write one D-E entry (§7) with all four lanes and a chosen lane. A lane change is recorded with date, reason and evidence.
7. **Cadence:** weekly task-board review; supervisor check after each packet; reviewer gate before each packet is called done; watch report unchanged; no quarterly replication claim created here.

---

## 7. PACE register — D-E01 … D-E08

Lane definitions and invariants are unchanged from `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` §1–§2. This register extends it for the corrective build. **Common Contingency** for all packets: degraded but safe — keep the vault as the authoritative record, freeze corpus edits, publish `NOT PROVEN`, defer the outcome, never advance a gate. **Common Emergency** for all packets: freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `VAULT/40-OPERATIONS/`, notify the owner; never self-resolve. Emergency triggers: any of the 78 corpus files changed; `canon/data/*` drift; a paid/proprietary dependency, CDN, analytics or surveillance element introduced; a "wow"/validated/certified claim without measurement; an HTML demo promoted to the primary deliverable; a credential read or printed; a git write/push by an implementing agent; a check passed without pasted raw output.

### D-E01 — E-01 JS core
- **Date / actor:** 2026-11-29 / PM (plan only; no code written, no gate run).
- **Primary:** write `$JS` ESM primitives + zero-dep `package.json`; import proof via Node. **Alternate:** ship a single-file barrel with the same exports if per-file layout blocks import proof — same API, reversible, logged. **Chosen:** Primary. **Evidence to close:** three E-01 acceptance commands pasted raw; supervisor ON_TRACK + reviewer CERTIFIED in `E-01-handoff.md`. **Result:** NOT PROVEN.

### D-E02 — E-02 Python canon query API
- **Primary:** stdlib `hux_engine` over read-only JSONL with counts 627/1,566. **Alternate:** expose only `findings` API and defer `repos` query if time-boxed — same file set, no gate advance. **Chosen:** Primary. **Evidence:** E-02 import/count/order commands pasted raw; no corpus hash change. **Result:** NOT PROVEN.

### D-E03 — E-03 CLI audit
- **Primary:** offline `hux-engine audit` with exit codes 0/1/2 and zero-FP negative fixture. **Alternate:** standalone `scripts/hux_engine.py` without console script if pyproject metadata conflicts — same behaviour, logged. **Chosen:** Primary. **Evidence:** all four E-03 commands pasted raw, including `test $? -eq 2` for a missing path. **Result:** NOT PROVEN.

### D-E04 — E-04 tokens + CSS
- **Primary:** JSON tokens + stdlib deterministic CSS projection. **Alternate:** ship tokens JSON only with CSS deferred and labelled — no design claim, reversible. **Chosen:** Primary. **Evidence:** two byte-identical regen commands + no-CDN/reduced-motion greps pasted raw. **Result:** NOT PROVEN.

### D-E05 — E-05 example consumer
- **Primary:** local harness importing E-01 + E-04. **Alternate:** Node-only console consumer if a browser harness is unavailable — same import proof, reversible. **Chosen:** Primary. **Evidence:** import grep + `node --test` pasted raw; reviewer confirms no reimplemented primitive bodies. **Result:** NOT PROVEN.

### D-E06 — E-06 evidence map
- **Primary:** JSON map with every ID resolved against canon and advisory stamp. **Alternate:** publish only the five primitive bindings and defer rule bindings — no validity upgrade, logged. **Chosen:** Primary. **Evidence:** validator output + resolved-ID count pasted raw; no `wow`/`validated` token. **Result:** NOT PROVEN.

### D-E07 — E-07 tests
- **Primary:** `node --test` + `unittest` with a corrupted-fixture meta-test. **Alternate:** reduce to one test per primitive if runtime is constrained, with the missing cases listed as open defects — never claim full coverage. **Chosen:** Primary. **Evidence:** both suite outputs and the non-zero corrupted-fixture exit pasted raw. **Result:** NOT PROVEN.

### D-E08 — E-08 integration + packaging
- **Primary:** extend `hux.py verify` + new just targets; existing `verify` aggregate untouched; packaging metadata final. **Alternate:** keep Engine checks as documented standalone commands if aggregate grammar conflicts — no hidden workflow, no silent gate change. **Chosen:** Primary. **Evidence:** `hux.py verify` output containing all Engine steps, version-consistency check, SPDX presence, all pasted raw. **Result:** NOT PROVEN.

**Standing PACE view for the corrective build**

| Packet | Primary | Alternate | Contingency | Emergency |
| --- | --- | --- | --- | --- |
| E-01 | Importable ESM primitives | Single-file barrel | JSON/spec record only, `NOT PROVEN` | DOM/network import or demo page as deliverable → freeze |
| E-02 | Stdlib query API | Findings-only API | Read-only vault record, no rebuild | Canon rewrite or count drift → freeze |
| E-03 | Offline CLI, exit 0/1/2 | Standalone wrapper only | Document rules only, no audit claim | Fail-open or false positive on negative → freeze |
| E-04 | JSON + CSS tokens | JSON only | No design claim | CDN/analytics/font egress → freeze |
| E-05 | Importing local harness | Node-only consumer | Spec only, no demo promoted | Reimplemented core or HTML as product → freeze |
| E-06 | Full advisory map | Primitive-only bindings | Unresolved IDs held, no citation claim | Invented ID / validation wording → freeze |
| E-07 | Both suites + meta-test | Reduced suite with open defects | `NOT PROVEN` suite record | Skipped green / corrupted fixture passing → freeze |
| E-08 | `hux verify` integration | Standalone documented checks | No gate integration claim | Silent aggregate change / workflow / push → freeze |

---

## 8. Definition of done for the corrective build

The corrective build is done **only** when all of the following hold with raw output pasted into the corresponding handoffs:

1. `import`/`require` of both language halves works from a clean checkout with zero install of paid or network dependencies.
2. `hux-engine audit` runs offline on a target directory, exits 0/1/2 correctly, prints advisory stamps, detects every seeded positive and **zero** seeded negatives.
3. `node --test` and `python3 -m unittest` both exit 0, and the corrupted-fixture meta-test exits non-zero.
4. Every primitive and rule ID resolves to a real finding ID; the evidence map carries sampled/confidence/replication metadata and the `NOT PROVEN` label.
5. The working example imports the core (grep + test proof), uses tokens, and is explicitly not the primary deliverable.
6. Generated CSS regenerates byte-identically; no CDN, analytics, telemetry or surveillance string appears anywhere in the Engine.
7. `hux.py verify` runs every Engine step and cannot skip one; the existing `verify` aggregate is unchanged; packaging versions agree at `0.1.0` with zero runtime deps and SPDX headers.
8. Supervisor and Reviewer verdicts are file-backed per packet; no gate is claimed green; no "wow"/validated/accessible/certified claim is published; GATE-0/1/2 truth stays as recorded in `GATE-STATUS.md`.

**Honesty statement:** This plan converts the owner's corrective instruction into eight testable packets; it does not execute them. The research is sampled, the prototypes are unvalidated, the tools are seeded source checks, and the founder's "impressive" demand remains open. Nothing here is a marketing page, a certification, a user test, or a proof of human outcomes. All such claims require measurement, raw logs and an independent reviewer before they can even be discussed.

*End of ENGINE-BUILD-PLAN.md. Amend via the five-step procedure in §6; never hand-edit a superseded decision.*
