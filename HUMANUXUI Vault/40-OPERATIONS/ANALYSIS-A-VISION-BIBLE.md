<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# ANALYSIS-A-VISION-BIBLE — strategy gap analyst (Analyst A)

**Date:** 2026-11-29 · **Recipe:** strategy gap analyst — read the vision and the Bible as a product specification; name capabilities the platform still cannot deliver, never documentation.
**Sources read in full:** `HUMANUXUI Vision.md`; `10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md`; `40-OPERATIONS/GATE-STATUS.md`; `40-OPERATIONS/ENGINE-BUILD-PLAN.md` §1–§2 (plus read-only inspection of the tree, `CONSTRUCTION-EXCEPTION.md`, `REVIEWER-ENGINE.md`, `SUPERVISOR-ENGINE.md`, `ENGINE-DECISIONS.md`, `docs/user-test/round-1-record.md`, `canon/data/*.jsonl` keys).
**Recorder status:** analysis only. No gate run, no gate greened, no corpus or canon file edited, no measurement, no claim. Gate truth is quoted from `GATE-STATUS.md` §10/§12: **GATE-0 GREEN (caveated) · GATE-1 NOT GREEN · GATE-2 blocked (0/6)**.

---

## 0. Diagnosis before recommendation

The platform is strong at **provenance, evidence, packaging and offline discipline** and weak at the four things the founder actually cares about:

| Demand | Vision clause | What exists today | What the vision demands but the platform cannot do |
| --- | --- | --- | --- |
| Generative / "wow" | V4, V5, V6 | Five evidence-bound primitives (E-01), three prototypes, one working example, an advisory evidence map; Bible §11.3 says **no research file proposes a single unseen-before interaction concept** | Generate or audition a candidate concept that is not a recycled recipe; produce "impossible-feeling" interaction; **measure** impressiveness (prohibited until GATE-1 green) |
| Human-outcome measurement | V1, V9 | Fixed-formula `tools/calm_instrument`, user-test protocol and blank record (0/5 sessions, 0 raw logs), `canon` carries `design_implication` / `vision_contribution` but **no queryable outcome lens** | Query canon and Engine by the human outcome protected; run a real, preregistered session with raw logs; compute a 100× comparison with baseline/ceiling/resolution/re-audit fields |
| Anti-surveillance / local-first | V1, V2, V3 | Engine is stdlib-only, zero-dependency, no network/telemetry by code review; `hux.py` is offline; `symmetricConsent` has a one-click withdrawal arm | **Mechanically prove** zero egress and no tracking tokens (today it is an assertion in comments); make withdrawal delete real local state; give the user an export/delete path |
| Challenge dogma | V8, V9 | Folklore register, 112 WEAK repo rows, comparator fix, sampled re-audit, watch template; premise check **commissioned, not done** (GATE-1 #10) | Ask `hux challenge <claim>` and get cited counter-evidence + falsification ledger, with the founding premise as first target; let a designer reject an advisory rule with a locally recorded reason |

**Ranking rule:** `score = vision centrality (1–5) × zero-budget feasibility (1–5)`. Centrality asks how directly the step serves the founding constant or the sharpest unmet demand; feasibility asks whether it can be built with the existing stdlib assets, no paid service, no new stack layer and no gate dependency. Ties are ordered by urgency of the unmet demand. **No step below is a documentation deliverable**; every one adds an executable capability with an acceptance command or observable behaviour.

**Current platform surface to build on (verified in the tree):** installable `engine/python/hux_engine` (canon query + offline `audit` CLI, exit 0/1/2, 66/66 finding refs), `engine/js` ESM barrel with five primitives and `CONTROL_ARMS`, `engine/tokens`, `engine/evidence-map.json` (17 bindings, `NOT PROVEN` label), `examples/tidy-note`, `canon/data/findings.jsonl` (627) and `repos.jsonl` (1,566, of which 1,566 `WEAK`-verdict rows are disclosed), `scripts/hux.py` (offline `doctor/verify/build/status`), eight `verify*` recipes in `justfile` (aggregate byte-for-byte unchanged), `tools/dark_pattern_lint.py` + seeded fixtures, `tools/calm_instrument`, `tools/real_at_protocol`, three labelled prototypes, `docs/generated/folklore-register.md`.

---

## 1. Ranked enhancement steps

### 1. No-Egress & Anti-Surveillance Verifier — `hux verify:privacy` — score 25 (5×5)

- **Vision clause:** V1 (humans first; technology is the servant), V2/V3 (open source, no data harvesting); Vision line 12 names AI data collection as the problem.
- **Capability added:** a fail-closed, additive check that (a) scans Engine, example, site config and prototypes for analytics, telemetry, tracking pixels, cookies, CDN font/script loads and credential reads; (b) runs the Engine's import + audit paths with network access denied; and (c) verifies that consent withdrawal removes the local namespace. It turns "no network at runtime" from a comment into raw output.
- **Builds on:** `scripts/hux.py verify` with its five fail-closed steps; `justfile`'s eight-recipe invariant; `engine/js/index.js` ("no DOM, no clock, no network"); `engine/python/hux_engine/cli.py` read-only auditor; `scripts/site_check.py`; `engine/js/primitives/symmetric-consent.js`.
- **Acceptance:** with a planted analytics-token/CDN string in an isolated copy the verifier exits non-zero, on a clean tree it exits 0 and prints the raw scan plus the `NOT PROVEN — advisory evidence, not a gate` label, and no runtime file is modified.
- **Green gate needed:** **No.** Additive invocable check only; the five-target `verify` aggregate and eight `verify*` recipes must remain byte-identical (`REVIEWER-ENGINE.md` §Final counts).
- **Flag:** the planted token must exist only in a test fixture string, never as runtime code (exception (c)); no result may be published as a certification badge.

### 2. Human-Outcome Query Lens — `hux outcome <outcome>` — score 25 (5×5)

- **Vision clause:** V1 ("outcomes of those designs are designed for humans" — the founder's paramount emphasis), V9 (understand what humans dislike).
- **Capability added:** a derived, read-only index that lets a designer ask "which evidence protects calm / dignity / agency / legibility / consent?" and returns the relevant finding IDs, repo entries, primitives and DP rules with verbatim `design_implication`, `vision_contribution` and `verb_tags`, plus the finding's own confidence and verdict. It answers the "whose goal?" test in code rather than prose.
- **Builds on:** `hux_engine/query.py` (`search_findings` by verb/confidence/id); `canon/data/findings.jsonl` (`verb_tags`, `design_implication`, `vision_clauses`, `confidence`, `replication_status`); `canon/data/repos.jsonl` (`vision_contribution`, `audit_verdict=WEAK`); `engine/evidence-map.json` bindings (17); `docs/generated/folklore-register.md`.
- **Acceptance:** `hux outcome calm` returns only canon-backed rows whose `design_implication` or `vision_contribution` actually mentions the outcome, prints each source ID and verdict verbatim, and exits 2 on an unknown outcome or unresolved ID.
- **Green gate needed:** **No.** This is a derived view, not a re-audit; keep the `NOT PROVEN` stamp and never upgrade `PARTIAL`/`SINGLE_STUDY` rows.
- **Flag:** the Bible §10.2 contract says "human-outcome tag" but the shipped `repos.jsonl` key is `vision_contribution` — build the lens from the shipped keys; do **not** edit canon or the 78 files to make the contract true (exception (d), Engine plan §3 restriction 3).

### 3. Generative Concept Foundry — `hux foundry <domain-a> <domain-b>` — score 20 (5×4)

- **Vision clause:** V4 (no recycled recipes), V5 ("holy shit this is impressive"), V6 (re-imagine interaction, make the impossible magical), V7 (100× what was good).
- **Capability added:** an offline recombination engine that forces cross-domain pairing of canon findings and emits **candidate** unseen-before interaction concepts, each as a behaviour contract + named negative-control arm + ≥3 distinct finding-ID bindings + an explicit "which prior recipe is this not?" check. It is the first mechanism that addresses the Bible §11.3 unmet demand; it does **not** claim impressiveness.
- **Builds on:** `engine/js/primitives/*.js` default-vs-control pattern; `hux_engine` canon query API; 627 findings / 1,566 repos; folklore register (mistakes not to repeat); E-01's "negative control arm" discipline.
- **Acceptance:** for two seeded unrelated domains the CLI emits ≥3 candidate contracts, each with ≥3 resolvable finding IDs, a falsifiable control arm and zero verbatim reuse of the five shipped primitive names; any unresolved ID or recycled named pattern makes it exit non-zero with the `NOT PROVEN` stamp.
- **Green gate needed:** **Build: no gate. Any "wow"/impressiveness measurement or claim: GATE-2** (Bible §8 GATE-2 #3 and §11.1). The novelty ledger is evidence of construction, not proof of "unseen-before" to a human.
- **Flag:** this is new Wave 2 construction beyond the exception's three-prototype/three-tool scope (`CONSTRUCTION-EXCEPTION.md` §2) — it needs a dated owner-written amendment or must be explicitly framed as an extension of the owner-ordered Engine corrective build; never skip that decision. No "wow"/100× wording, no synthetic participants, no measurement under exception (b)/(f).

### 4. Dogma-Challenge / Premise-Falsification CLI — `hux challenge <claim>` — score 20 (5×4)

- **Vision clause:** V8 (never repeat what was bad), V9 (challenge dogma and standards, new dimension of UX/UI).
- **Capability added:** a falsification engine that takes any named practice or standard — including the founding premise "the internet is switching toward AI data collection" — and returns a ledger of cited counter-evidence (WEAK/PARTIAL verdicts, folklore entries, conflicting findings, superseded rows) with a "published even if it weakens the narrative" mode. It operationalises Bible §6 action 1.10 and §11.3 instead of leaving the premise as an unexecuted commission.
- **Builds on:** `docs/generated/folklore-register.md`; 1,566 `WEAK` repo rows; `evidence/live-audit-36.md` (40/40 sampled, comparator fixed); `scripts/compare_metadata.py` verdict vocabulary; `scripts/watch.py` (currently TEMPLATE); `engine/evidence-map.json` advisory fields.
- **Acceptance:** for three seeded claims including the founding premise, the CLI prints only real finding/repo IDs with verbatim verdicts and states "NOT PROVEN — source-based challenge, not a gate"; unknown claim or unresolved ID exits 2.
- **Green gate needed:** **No** to run a source-based challenge; publishing the premise result as gate evidence belongs to **GATE-1 #10** (watch report + premise commissioned), which is currently NOT PROVEN.
- **Flag:** do not present the challenge output as a "result" about humans — that would be measurement under exception (f); no corpus edit to soften a finding (d).

### 5. Outcome Baseline/Ceiling Ledger (unscored) — score 20 (5×4)

- **Vision clause:** V7 (100× improve what was done well), V5 (impressive by measurement, not assertion).
- **Capability added:** a derived ledger that puts the four mandatory 100×-rule fields — baseline, ceiling, measurement resolution, independent re-audit — next to each candidate outcome, using only existing canon and audit artefacts, and refuses to emit a comparison while any field is empty. It makes the Bible's §2.2 publication rule executable before any measurement is allowed.
- **Builds on:** `canon/data/findings.jsonl` (confidence/replication), `evidence/live-audit-36.json` (sample size 40, unsampled rows disclosed), `evidence/config.json` (0.80 threshold), folklore register, `engine/evidence-map.json` advisory labels.
- **Acceptance:** the ledger generates one row per candidate outcome with all four fields either populated from named source artefacts or the literal `NOT PROVEN`, and exits 2 if a consumer requests a rendered comparison with any missing field.
- **Green gate needed:** **No** to build the empty-field ledger; emitting a PASS/100× number requires **GATE-1 green + GATE-2 #3** and an independent human re-audit.
- **Flag:** "unsampled rows not re-audited" must travel with every row; do not recompute or re-certify the inherited 96.4%/154-of-154 judgements (exception (d)).

### 6. Withdrawal with Real Local Effect + Export/Delete — score 20 (4×5)

- **Vision clause:** V1 (human control), V9 (consent symmetry, not a decorated button), anti-surveillance founding problem.
- **Capability added:** `symmetricConsent` gains a persistent withdrawal action that deletes every key in the caller's configured local namespace, stops any registered behaviour, and offers a deterministic export of caller-owned state — all local, no account, no server. Withdrawal becomes an effect, not a UI gesture.
- **Builds on:** `engine/js/primitives/symmetric-consent.js` (one-click accept/reject, same-place withdrawal), `examples/tidy-note/app.js` (only permitted localStorage use), `engine/tokens` reduced-motion/density defaults, existing negative-control arm `asymmetric-consent`.
- **Acceptance:** after withdrawal all namespaced keys are gone and re-import yields no state, the control arm fails the same test, and zero network calls occur in an offline run.
- **Green gate needed:** **No.** An interface change to an E-01 primitive needs a recorded Architect five-step decision (single live default), not a gate.
- **Flag:** no new storage backend, no analytics, no lockfile; keep the E-05 harness as test harness only (Engine plan §1.2/§3.5).

### 7. Dignity & Calm Lint Expansion — score 20 (4×5)

- **Vision clause:** V9 (understand disliked experience), V8 (do not repeat mistakes), V1.
- **Capability added:** extend `hux-engine audit` from dark-pattern detection to the other avoidable harms already grounded in canon — person-blaming error copy, timer-driven progress, unequal consent prominence, fixed-depth forms — using seeded positives/negatives and zero false positives.
- **Builds on:** `engine/python/hux_engine/rules.json` (12 rule-ID keys) and `cli.py` (exit 0/1/2, advisory finding IDs), `tools/dark_pattern_lint.py` + five positive/five negative fixtures, E-01 `CONTROL_ARMS` as the harm vocabulary, 66/66 evidence-map refs.
- **Acceptance:** the seeded harm set is flagged, the clean fixture set produces zero findings, each emitted rule cites a real `Pxx-fN`/`DP-*` token, and a corrupted fixture makes the run exit non-zero.
- **Green gate needed:** **No**; no third-party checker may be relabelled as an original finding and no score/certificate may be emitted.
- **Flag:** only additive rules in `rules.json`; do not change the eight-recipe verify invariant or the `verify` aggregate.

### 8. Designer Adapter Scaffold — `hux apply <primitive>` — score 16 (4×4)

- **Vision clause:** V2 (open-source repo that helps designers use open tools), V3 (newest genuinely open technology), V1.
- **Capability added:** a local scaffolder that injects a chosen primitive, its tests, its token subset and its finding-ID citations into a designer's own project directory, with no framework, network call or build step.
- **Builds on:** `examples/tidy-note` (working consumer that imports the real core), `engine/python/pyproject.toml`, zero-dependency `engine/js/package.json`, `engine/tokens/render_tokens.py`, `engine/evidence-map.json`.
- **Acceptance:** applying a primitive to an empty temp directory yields files that import and pass their tests offline with zero dependencies and carry the `NOT PROVEN` advisory stamp.
- **Green gate needed:** **No** gate; a new CLI surface needs an Architect record so it is not a second live default.
- **Flag:** Engine plan §3 restriction 9 bans scope creep and new stack layers — this must stay a file-writing adapter over the existing package, not a docs site, backend, database, CI workflow or LLM feature.

### 9. Local-First "Magical Moment" Primitive — score 15 (5×3)

- **Vision clause:** V6 (make the impossible feel magical), V5, V7.
- **Capability added:** one composable, offline "impossible-feeling" behaviour — deterministic step replay/instant undo that restores exact prior bytes from a local event log with a single action — shipped with a named control arm that fails. This is a candidate for the founder's bar, not a claim to have met it.
- **Builds on:** `verifiedCompletion` read-back contract, `blamelessError` (preserve input), `prototypes/calm-completion/app.js` default-vs-control pattern, E-01 import-safety rules.
- **Acceptance:** after N operations a single local action restores byte-identical prior state with no server or clock dependency, the control arm fails, and output carries `UNVALIDATED PROTOTYPE — NOT A CLAIM`.
- **Green gate needed:** **Build: no gate. Claim or impressiveness test: GATE-2**, and any measurement before GATE-1 green is forbidden.
- **Flag:** new prototype beyond the exception's named three → dated owner amendment required; visible banner mandatory (a); no "wow"/100×/validated wording (b).

### 10. Human-Outcome Measurement Harness (build now, run gated) — score 15 (5×3)

- **Vision clause:** V1 (design for humans first), V9 (really understand disliked experience), V5 (evidence behind wow).
- **Capability added:** a preregistered session runner that captures fixed-task success, capped time, anchored confidence and a labelled calm item per seat, refuses any synthetic/agent/proxy row, and emits a verbatim raw log plus a two-reviewer confirmation field.
- **Builds on:** `docs/user-test/protocol.md` and `round-1-record.md` (0/5 sessions, seats S1–S5 `NOT RUN`), `tools/calm_instrument/calm_instrument.py` (fixed formula + `SYNTHETIC SENTINEL ONLY` stamp), `scripts/axe_smoke.mjs` (smoke only), real-AT protocol.
- **Acceptance:** with a synthetic row injected the harness exits non-zero and never marks a seat RUN; with a complete raw log it emits the session record with null-free required fields and the `NOT PROVEN` label until human sign-off.
- **Green gate needed:** **Yes to run.** GATE-1 #8 is itself the human test and is NOT PROVEN, while exception (f) forbids measurement before GATE-1 green — a real catch-22 that only the owner can resolve by authorising these sessions as **GATE-1 gate work outside the construction exception**, or by deferring all measurement. The harness may be built unrun now.
- **Flag:** no invented person, no coerced participation, no agent/simulated substitute (exception (e)); do not relabel axe smoke as conformance.

### 11. Wow / 100× Claim Gatekeeper — score 15 (5×3)

- **Vision clause:** V5, V7 (impressive and 100× improved **with evidence**).
- **Capability added:** a claim-emission gate that refuses to print `wow`, `100×`, `validated`, `accessible` or certified wording unless baseline, ceiling, measurement resolution, sample size, date, unsampled disclosure and independent re-audit fields are all populated; otherwise it substitutes `NOT PROVEN`.
- **Builds on:** `engine/evidence-map.json` advisory label, `tools/calm_instrument` non-suppressible stamps, `scripts/controls.py` fail-closed verdicts, Bible §8 GATE-2 #3 and §11.1 "wow claimed without measurement" watch signal.
- **Acceptance:** a fixture with one missing field produces `NOT PROVEN` and exits 2; a fully populated fixture produces a labelled comparison only when invoked with an explicit gate-authorised flag that does not exist yet in this repo.
- **Green gate needed:** **Yes** for any positive claim — GATE-1 green first, then GATE-2 #3; building the refusal path needs no gate.
- **Flag:** under exception (b)/(f), running or presenting any score/result now is a stop condition; the gate-authorised flag must remain absent until a human signs the gate.

### 12. Real-AT Local Smoke Harness (three logs, no conformance) — score 12 (4×3)

- **Vision clause:** V1 (humans first, including AT users), V8 (learn from bad practice), V9.
- **Capability added:** a deterministic local harness that drives NVDA/Orca/VoiceOver checks through the existing protocol and emits three raw logs with `UNAVAILABLE` where a screen reader is absent, labelled smoke only.
- **Builds on:** `tools/real_at_protocol/` (`protocol.md`, `guidepup-runbook.md`, `session-log-template.md`), `scripts/axe_smoke.mjs` (`NOT PROVEN (smoke only)`), `docs/user-test/protocol.md` real-AT seat definitions, `just verify:prototypes`.
- **Acceptance:** three logs exist with tool/version/step/exit fields or explicit `UNAVAILABLE`, no log contains "accessible"/"validated", and a missing log makes the check exit non-zero.
- **Green gate needed:** **No** for smoke logs; any conformance/accessibility claim or human AT session as validation requires **GATE-1 #8 green**.
- **Flag:** automated smoke is not a participant and must never fill seats S1–S5; no synthetic participant (exception (e)).

---

## 2. Gate and construction-exception violation flags (read before implementing any step)

1. **Measurement freeze (exception (f)):** steps 3, 9, 10, 11 touch the "wow"/measurement area. While GATE-1 is NOT GREEN, no measurement, audit, score or "result" may be run or presented as validation. Building an unrun harness is permitted; running it is not, except where the owner explicitly scopes it as GATE-1 gate work outside the exception.
2. **Synthetic participants (exception (e)):** any agent, proxy, simulated user or invented session used to fill step 10 or 12 is a fabricated measurement → immediate freeze, quarantine, dated incident note, owner notification.
3. **Claim ban (exception (b)):** no `wow`, `100×`, `accessible`, `validated`, conformance claim or new badge in any artefact from these steps; every new prototype carries `UNVALIDATED PROTOTYPE — NOT A CLAIM` at a visible location (a).
4. **Surveillance ban (exception (c)):** no analytics, telemetry, tracking, cookie, CDN, paid service, hosted audit service, lockfile or proprietary runtime. Step 1's planted tracking tokens must stay inside isolated fixtures, never runtime code.
5. **Provenance ban (exception (d)):** the 78 certified files, `canon/data/*.jsonl`, `canon/*.sqlite` and `evidence/baseline-current.sha256` are read-only. Steps 2, 4 and 5 are derived views; no corpus or baseline edit to make an artefact look better. Note the ancestor commits `526ff39`/`4cedb0b` are the only sanctioned re-anchor; zero-rewrite claims are valid only against that baseline (`GATE-STATUS.md` §4).
6. **Banned-class trigger rule (exception (e)):** no framework, site generator, backend, database, CI workflow or analytics before its named ADR trigger. Steps 1, 7, 8, 12 must be additive invocable checks/adapters; the `verify` aggregate (line 64 of `justfile`) and the eight `verify*` recipes stay byte-identical, as certified in `REVIEWER-ENGINE.md`.
7. **Exception scope (§2):** only three prototypes + three original tools are permitted under the current exception; steps 3 and 9 (and any new Wave 2 tree beyond the corrective Engine) need a dated owner-written amendment or an explicit Engine-scope decision. Do not silent-expand.
8. **Gate-0 hygiene:** GATE-0 #1 remains PARTIAL (three untracked files) and #7 is PASS WITH CAVEAT (IA independence accepted, not waived). New untracked files from these steps must be dispositioned on the board, not quietly added to a "clean tree" claim.
9. **Gate-1/GATE-2 open rows:** #4 (0.80 recomputation), #5 (named non-author sign-off), #8 (0/5 sessions), #10 (watch/premise) remain NOT PROVEN; GATE-2 is 0/6. AI review is advisory only; an author may never approve their own work.
10. **No re-certification by this analysis:** `REVIEWER-ENGINE.md`'s certification covers the Engine implementation and offline evidence discipline only — explicitly not user validation, not accessibility and not wow. None of these steps inherits that certification.

---

## 3. Assumptions stress-tested (and what was rejected)

- **"More cataloguing closes the wow demand" — rejected.** Bible §11.3 and the vision demand a new interaction; steps 3 and 9 create candidate behaviour, not more tables. They still cannot prove impressiveness without a green GATE-1, which is stated rather than assumed away.
- **"Zero budget means no measurement" — partly rejected.** Sessions can be volunteer-cost-zero (`round-1-record.md` says cost 0), but the owner has refused the designated commitment and deferred recruiting, and the exception bans measurement before GATE-1 green. That is a governance blocker, not a funding blocker; step 10 is therefore scored low on feasibility, not low on importance.
- **"Local-first is already proven because the code has no network calls" — rejected.** Code review is not mechanical proof; step 1 supplies a runnable negative-controlled check.
- **"Human outcomes are already in the canon" — partly rejected.** Outcomes exist as prose in `design_implication`/`vision_contribution`, not as an indexable field or a query; step 2 adds the lens without rewriting canon.
- **"Challenge dogma is a documentation exercise" — rejected.** Step 4 is a CLI with seeded claims and fail-closed IDs; its first target is the founding premise, with publication allowed to weaken the narrative.
- **Deliberately not proposed:** a marketing/demo page (forbidden by Engine plan §0 and §1.2), a hosted analytics/A-B service, an LLM feature, a new corpus, a certification badge, or any "publish as validated" step. Documentation appears nowhere as a deliverable in the ranking.

---

*End of Analyst A report. No gate run, no gate advanced, no claim made. Gate truth remains GATE-0 GREEN (caveated) · GATE-1 NOT GREEN · GATE-2 blocked (0/6); Wave 2 stays under the recorded exception.*
