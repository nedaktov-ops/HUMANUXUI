# HUMANUXUI — Sequenced Execution Plan (N01)

**Produced by:** NEXT-STEP AGENT N01 (delivery management)
**Date:** 2026-11-29
**Status:** Ready for task board. This is an execution plan, not a vision document.

---

## 0. Governing rule (non-negotiable)

> **P1 does not start until GATE-0 is green and recorded. P2 does not start until GATE-1 is green and recorded.** A gate is green only when its checks have been *run* and their raw output is pasted into the task board. "We think it is fine" is not a gate. No task may be marked done on assertion.

The build plan is **one document**: `future-stack/reviews/RECONCILIATION-ADR.md` (v1.0, authoritative). All 26 `fs-*.md` files are **evidence, not instructions**. Do not re-litigate C-01/C-02/C-03. A builder who needs a decision reads §D1/§D2; a builder who needs background reads an `fs-*.md`.

## 1. What the source documents actually require (verbatim anchors)

| Priority | Exact requirement | Source |
| --- | --- | --- |
| P0 | "`git init`, first commit with all 78 files unchanged; README, LICENSE(S) (Apache-2.0/MIT code, CC BY-SA-4.0 prose, CC0-1.0 data), CONTRIBUTING with DCO 1.1, SECURITY.md, AGENTS.md, ADR-0000." | Johari §P0.1 |
| P0 | "Declare `RECONCILIATION-ADR.md` the sole build plan in README; state that fs-*.md are evidence." | Johari §P0.2 |
| P0 | "Normalise filenames; add a script that regenerates `MASTER-RESEARCH-TABLE.md`." | Johari §P0.3 |
| P0 | "**Bootstrap sequence:** `git init` → README → LICENSE(S) → CONTRIBUTING → SECURITY → AGENTS.md → ADR-0000 → commit both corpora **unchanged**. **No framework, no site generator, no backend, no database before this exists.**" | ADR §D1 Stage 0 |
| P0 | "GitHub primary … Codeberg as a git-level `git push --mirror` mirror only; Forgejo self-host as the exit ramp." | ADR §D1 / C-02 |
| P1 | "Implement the Stage 1 evidence gate (`just verify`): DOI/PMID resolver with metadata matching, negative controls, ≥80% rubric, independent reviewer, random spot-check — the project's first real code." | Johari §P1.4 |
| P1 | "Publish the MkDocs NG skeleton with the corpus unchanged; user-test finding a specific repo/finding." | Johari §P1.5 |
| P1 | "Add licence fields + SPDX scan for catalogued tools; add a watch-signal cron for versions and governance." | Johari §P1.6 |
| P1 | "Roll the re-audit: ≥36 psychology findings/cycle; clear the research corpus maintenance backlog." | Johari §P1.7 |
| P1 | "Keep the **≥80% accuracy bar** and the rubric … `(PASS + 0.5×WEAK)/total` … Require an **independent re-auditor** … re-audit after every material change." | Research FINAL-REPORT §9.4 |
| P1 | "DOI/link resolver check in CI … fail on 404 or metadata mismatch … Keep a local cache … ≥3 per domain per cycle, ≥36 per full cycle … Never let a badge outrun the evidence." | Psych FINAL-REPORT §11.2 |
| P2 | "Commission the four HIGH psychology gaps and the invention sprint; measure the three named interaction patterns." | Johari §P2.8 |
| P2 | "Build the missing original tools (dark-pattern lint, real-AT test protocol, calm instrument) rather than relabelling existing ones." | Johari §P2.9 |
| P2 | "Quarterly replication/watch review; keep the certification gate on every phase." | Johari §P2.10 |
| P2 | Four HIGH gaps: aesthetics/"wow"; joy/positive pleasure; clinical/addiction; AT in depth. "Test each [pattern] … **Do not claim it is validated until it is measured.**" | Psych FINAL-REPORT §10.1 / §11.4 |

**Explicitly out of scope for this plan** (do not schedule): Astro island site, backend/API, hosted analytics, AI features, release automation — all Stage 2+ with named triggers in ADR §D1. Scheduling them now is scope creep.

## 2. Team and capacity assumption

Durations assume **part-time volunteers**, not a funded team. `1 day = ~6 focused hours`; a contributor gives **~2 days/week**. Roles are hats, not headcount — expect 3–5 people wearing 2 hats each.

| Role | Hat label | Owns |
| --- | --- | --- |
| Lead maintainer | LM | git repo, forge, CI, pins, release of gates |
| Evidence engineer | EE | schema, resolver, rubric, ETL, generator scripts |
| Independent auditor | IA | re-audits and sign-off — **must never be the author of the thing audited** |
| Docs/publishing volunteer | DP | MkDocs NG skeleton, user testing, content findability |
| Research commissioner | RC | the four HIGH-gap domains, correction annotations |
| UX/invention lead + AT tester | UL / AT | patterns, measurement, dark-pattern lint, AT protocol, calm instrument |
| Delivery manager | PM | this board, gate evidence, blocker escalation |

**Calendar reality check:** P0 ≈ 1.5–2.5 calendar weeks; P1 ≈ 4–6 calendar weeks; P2 ≈ 6–10 calendar weeks. Total ≈ 12–18 calendar weeks at stated capacity. If P0 slips, P1 slips — do not parallelise to recover time; parallelise only where the dependency graph allows.

---

## 3. Dependency graph (text)

```
P0 — REPO BOOTSTRAP
T0.1 decision freeze + roles
   └─> T0.2 git init + first commit (78 files UNCHANGED)
          └─> T0.3 governance docs (README/licences/CONTRIBUTING/SECURITY/AGENTS/ADR-0000/ADR-0001)
                 └─> T0.4 forge setup (GitHub primary + Codeberg mirror + DCO check + portable CI skeleton)
                        ├─> T0.5 filename normalisation + cross-ref rewrite
                        │      └─> T0.6 MASTER-RESEARCH-TABLE generator
                        └─> T0.7 mechanical correction fleet (SUPERSEDED notes + banners + D3 substitutions)
   T0.5, T0.6, T0.7 all complete  ===>  [GATE-0]  ===> P1 may start

P1 — EVIDENCE GATE / DOCS / AUDITS / NAMING
T1.1 canon schema + stable IDs + de-dup
   └─> T1.2 resolver (Crossref → OpenAlex → Europe PMC/PubMed) + negative controls
          └─> T1.3 rubric scorer + ≥80% floor
                 └─> T1.4 independent re-auditor protocol + random spot-check
                        └─> T1.5 CI wiring (just + mise + SHA-pinned actions + Dependabot only)
T1.5 ─┬─> T1.6 MkDocs NG skeleton (corpus unchanged, zero frontmatter rewrite)
      │      └─> T1.7 findability user test (5–10 designers + AT users)
      └─> T1.9 watch-signal cron (versions, ToS, link rot, claim register)
T0.3 ─────> T1.8 licence fields + SPDX/REUSE scan + instrument licences
T1.4 ─────> T1.10 re-audit roll (≥36/cycle) + research §8 backlog
   T1.6, T1.7, T1.8, T1.9, T1.10 complete  ===>  [GATE-1]  ===> P2 may start

P2 — INVENTION / ORIGINAL TOOLS
T2.1 aesthetics/"wow"   ┐
T2.2 joy/awe/wonder     ├─ parallel, each independently audited (RC + IA)
T2.3 addiction/clinical ┤
T2.4 AT in depth        ┘
T2.5 three pattern specs (calm completion / honest wait / consent symmetry)
   ├─> T2.6 measure patterns (T2.1 + T2.2 + T1.4 protocol as inputs)
   └─> T2.7 dark-pattern lint (T1.3 rubric + T1.5 CI as inputs)
T1.8 + T2.4 ─> T2.8 real-AT test protocol (T1.6 site as test subject)
T1.8 ────────> T2.9 calm instrument (psychometric check, not a relabel)
T2.6, T2.7, T2.8, T2.9 ─> T2.10 quarterly replication/watch review
   ===> [GATE-2]
```

**Cross-phase hard stops:** T1.2 requires the unchanged first commit (T0.2) and the normalised/annotated corpus (T0.5/T0.7) — running the resolver against a corpus that is about to be renamed wastes the run. T1.6 requires T0.5 — the publisher must not index filenames that will later change. T2.8 requires T2.4 — an AT protocol written without the AT domain is a relabel, which the brief forbids.

---

## 4. Task cards

Every card: **Owner · Input · Output · Estimate · Definition of Done · Gate**.

### P0 — Repo bootstrap (GATE-0 must be green before P1)

- [ ] **T0.1 — Decision freeze and role assignment**
  - **Owner:** PM + LM · **Input:** Johari §P0, ADR §D1/§D2, `HUMANUXUI Vision.md` line 14 · **Output:** task board with named role holders; short note recording that C-01/C-02/C-03 are closed and will not be reopened.
  - **Estimate:** 0.5 day.
  - **DoD:** every task T0.1–T2.10 has a named human; every role-hat assigned; no open "which stack?" question left on the board.
  - **Gate:** PM signs the board; ADR declared sole build plan in writing.

- [ ] **T0.2 — `git init` + first commit, corpus unchanged**
  - **Owner:** LM · **Input:** all 78 files on disk · **Output:** git repo, one commit containing all 78 files byte-for-byte.
  - **Estimate:** 0.5 day.
  - **DoD:** `git status --porcelain` empty; file count = 78; sha256 of each file matches pre-commit manifest; commit carries DCO sign-off.
  - **Gate:** manifest comparison pasted into board. **No normalisation, no annotation, no frontmatter in this commit** — provenance first.

- [ ] **T0.3 — Governance and licence documents**
  - **Owner:** LM + legal reviewer · **Input:** ADR §D1 licences (code Apache-2.0/MIT, prose CC BY-SA-4.0, data CC0-1.0, DCO 1.1 no CLA, REUSE spec 3.3/CLI 6.3.0) · **Output:** `README.md`, `LICENSES/`, `CONTRIBUTING.md`, `SECURITY.md`, `AGENTS.md`, `docs/decisions/ADR-0000.md`, `docs/decisions/ADR-0001.md`.
  - **Estimate:** 1–1.5 days.
  - **DoD:** README explicitly says *"RECONCILIATION-ADR.md is the sole build plan; fs-*.md are evidence"*; ADR-0001 records GitHub as canonical with fs-07 governance warning attached; CONTRIBUTING requires DCO 1.1 and forbids the D4 banned classes; REUSE lint reports 0 unlicensed files.
  - **Gate:** `reuse lint` output clean, pasted to board.

- [ ] **T0.4 — Forge + portable CI skeleton**
  - **Owner:** LM · **Input:** T0.3 · **Output:** GitHub primary repo, branch protection, DCO check, Codeberg `git push --mirror`, plain-script + `just` CI entry point.
  - **Estimate:** 0.5–1 day + mirror latency.
  - **DoD:** a test commit appears on both GitHub and Codeberg; CI is a plain script invokable without GitHub Actions (exit-ramp requirement); no framework/site generator/backend/database installed.
  - **Gate:** URLs of both repos and one `just` CI run logged. Watch signal recorded: GitHub ToS/AI-training change (C-02).

- [ ] **T0.5 — Filename normalisation + cross-reference rewrite**
  - **Owner:** LM · **Input:** T0.4, Johari §2 "Inconsistent filenames" · **Output:** consistent `P01…P25` / `fs-01…fs-26`; all internal links updated; transformation logged in CHANGELOG/provenance (DOCX/MD wording divergence also recorded).
  - **Estimate:** 1 day.
  - **DoD:** a link-check script reports 0 broken internal references; old→new mapping committed; no orphaned citation.
  - **Gate:** link-check output = 0 failures. This is a separate reviewed commit from T0.2 so provenance stays reconstructable.

- [ ] **T0.6 — `MASTER-RESEARCH-TABLE.md` generator**
  - **Owner:** EE · **Input:** normalised source tables · **Output:** deterministic script that regenerates the 2,821-line master table from sources.
  - **Estimate:** 0.5 day.
  - **DoD:** generated output is byte-identical to the committed file; header states "generated — do not hand-edit"; rerun twice gives same hash.
  - **Gate:** two identical hashes pasted to board.

- [ ] **T0.7 — Mechanical correction fleet**
  - **Owner:** RC, checked by IA (not the same author) · **Input:** ADR §Correction instructions (override index + banner table), D3 substitutions · **Output:** exact string `SUPERSEDED — see RECONCILIATION-ADR.md` (or the D3 form) on every listed rec; banners on banner-only files; Open WebUI and Copilot review struck.
  - **Estimate:** 1–2 days.
  - **DoD:** every row in the ADR override index and correction table is annotated; fs-23 trailing meta-paragraph removed; IA spot-checks 10 annotations against the ADR with 0 misses.
  - **Gate:** IA sign-off recorded.

#### GATE-0 — P0 exit (hard stop)
All checks must be pasted to the board: (1) `git status` clean + file manifest; (2) `reuse lint` clean; (3) README declares ADR sole build plan; (4) both forges live and mirrored; (5) link-check = 0 broken refs; (6) generator byte-identical twice; (7) correction annotations signed by IA; (8) **no framework, generator, backend or database present**. **If any item is not green, P1 does not start.**

### P1 — Evidence gate, docs skeleton, audits, naming (GATE-1 must be green before P2)

- [ ] **T1.1 — Canon schema, stable IDs, de-duplication**
  - **Owner:** EE · **Input:** T0.5/T0.7 corpus; psych §11.1 · **Output:** JSON Schema 2020-12 contract; canonical entry fields (claim, DOI/URL, confidence, replication status, six-verb tags, vision clause, design implication, audit verdict, `last-verified`); UUIDv5 (RFC 9562) stable IDs; one evidence owner for each of ~15 duplicated findings.
  - **Estimate:** 2–3 days.
  - **DoD:** schema validates a 20-entry sample; ~15 duplication pairs each have a single owner with cross-links; archive retains retired rows; a finding with no resolvable DOI/URL cannot be published.
  - **Gate:** schema validation output + duplication owner table.

- [ ] **T1.2 — Resolver + `just verify` core (first real code)**
  - **Owner:** EE · **Input:** T1.1, ADR §D1 Stage 1, psych §11.2 · **Output:** Crossref → OpenAlex → Europe PMC/PubMed resolver comparing **title + author surnames + year**, local cache, `NOT_FOUND`/`NO_MACHINE_ID` quarantine, mandatory negative controls, never fail open.
  - **Estimate:** 3–4 days.
  - **DoD:** resolver catches the two known planted errors (P03 f9, P18 f4); negative controls fail as expected; a deliberately mismatched author/year is rejected; cached rerun works offline.
  - **Gate:** raw output showing planted errors caught + negative controls failing + offline rerun.

- [ ] **T1.3 — Rubric scorer and ≥80% floor**
  - **Owner:** EE · **Input:** T1.2 · **Output:** PASS/WEAK/FAIL classification with `(PASS + 0.5×WEAK)/total`; score printed with date and sample size.
  - **Estimate:** 1 day.
  - **DoD:** ≥80% floor enforced in code, not policy prose; badge string includes score + date + sample size + "unsampled not re-audited"; no ≥10-per-practice quota reinstated.
  - **Gate:** scorer output on one domain incl. badge string.

- [ ] **T1.4 — Independent re-auditor protocol + random spot-check**
  - **Owner:** IA (different from every author) · **Input:** T1.3, research §9.4, psych §11.2 · **Output:** written protocol: ≥3 findings/file, ≥36/cycle, "correction applied" never accepted as proof, change-triggered re-audit, sign-off template.
  - **Estimate:** 1 day to set up; then 2–3 days/cycle.
  - **DoD:** sign-off from a non-author recorded on a real sample; 36 findings spot-checked with verdicts logged; claim register has templates for retiring 7±2 / ego-depletion / growth-mindset style claims.
  - **Gate:** signed protocol + first sign-off.

- [ ] **T1.5 — CI wiring (portable)**
  - **Owner:** LM · **Input:** T1.4, ADR §D1 Stage 1 · **Output:** `just` 1.59 + mise 2026.11.14; GitHub Actions with SHA/workflow-lockfile pinned actions; Dependabot default only (never Renovate + Dependabot together); plain-script runner usable on a self-hosted runner.
  - **Estimate:** 1–2 days.
  - **DoD:** green `just verify` on a clean checkout; action SHAs pinned (not bare tags) with documented exception; `reuse`/SPDX scan in pipeline; no auto-merge on green (ADR D4 fs-05).
  - **Gate:** clean-checkout CI log + pinned-action list. Re-verify and pin Semgrep/CodeQL versions at adoption (C-13/C-14) — ADR snapshot is not a pin.

- [ ] **T1.6 — MkDocs NG skeleton, corpus unchanged**
  - **Owner:** DP · **Input:** T0.5, ADR C-01 (MkDocs NG 1.11.3 + NG Material 9.8.2) · **Output:** buildable static site, offline search, `/llms.txt` + `.md` twins labelled informal proposal (v2.1 — never a CI gate), robots.txt RFC 9309, Atom 1.0, sitemap, WCAG 2.2 AA floor.
  - **Estimate:** 2–3 days.
  - **DoD:** site builds from the 47-file / 5,604-pipe-line / zero-frontmatter corpus with **zero content rewrite**; axe-core 4.14.1 runs as smoke only; no "accessible" claim published (real AT is T2.8); Hugo kept as documented escape hatch.
  - **Gate:** successful build log + diff proving zero corpus rewrite.

- [ ] **T1.7 — Findability user test**
  - **Owner:** DP + UL · **Input:** T1.6 · **Output:** test record of 5–10 real designers and AT users locating one named finding/repo unaided.
  - **Estimate:** 1–2 days plus recruiting time.
  - **DoD:** ≥8/10 find the target unaided (adjust threshold before test, record it); failures logged as concrete navigation fixes; **knowledge base not published as a resource until this is done** (Johari §3 "Research asset unusable without a product shell").
  - **Gate:** test record + fix list.

- [ ] **T1.8 — Licence fields + SPDX/REUSE scan + instrument licences**
  - **Owner:** legal/compliance volunteer · **Input:** T0.3, ADR C-07/C-09 · **Output:** licence + attribution fields on catalogued tools; SPDX 3.0.1 export (ISO/IEC 5962:2021 = 2.2.1 — do not conflate, C-06); CycloneDX 1.7 primary; explicit licence/attribution for PANAS, SUS, PERMA, CSAT before any starter kit.
  - **Estimate:** 2 days.
  - **DoD:** scan clean on the shipped starter set; no AGPL/SSPL/Elastic/BUSL or `NOASSERTION` source-available item shipped; proprietary instruments flagged or substituted.
  - **Gate:** scan report + licence table for instruments.

- [ ] **T1.9 — Watch-signal cron**
  - **Owner:** LM · **Input:** ADR §D2 watch signals, fs-01…26 snapshots dated 2026-11-29 · **Output:** scheduled job that re-verifies/pins versions, checks GitHub/Cloudflare/Netlify ToS for AI-training clauses, runs link-rot resolver, updates claim register.
  - **Estimate:** 1 day.
  - **DoD:** job runs and reports; every "proposal" (llms.txt, WebMCP, WCAG 3, APCA, DTCG) is labelled watch/proposal and is not a gate; SLOs for maintainer health and licence changes defined.
  - **Gate:** first report pasted to board.

- [ ] **T1.10 — Re-audit roll + §8 backlog clearance**
  - **Owner:** IA + EE · **Input:** T1.4, research §8 items 6–13, psych §10.2 · **Output:** ≥36 psychology findings re-audited per cycle; research backlog items fixed (06–10 note, `patternlab-node` reconciliation, DeepSpeech/Coqui STT discontinued flag, owner drift dedupe, guidance/meta rows quarantined); per-file scores published.
  - **Estimate:** 2–3 days per cycle.
  - **DoD:** scores + date + sample size published; "unsampled findings not re-audited" stated on every badge; honest short-count tables preserved with note format.
  - **Gate:** IA sign-off + backlog diff.

#### GATE-1 — P1 exit (hard stop)
All pasted to board: (1) `just verify` green on clean checkout; (2) planted errors caught + negative controls failing; (3) ≥80% floor computed and printed; (4) independent non-author sign-off; (5) random spot-check ≥36 logged; (6) MkDocs build with zero corpus rewrite; (7) user test completed with fixes; (8) SPDX/REUSE scan clean incl. instrument licences; (9) watch cron first report; (10) backlog cleared. **No "accessible" or "validated" claim may be published before GATE-2.**

### P2 — Invention programme and original tools (GATE-2 must be green to claim completion)

- [ ] **T2.1–T2.4 — Commission the four HIGH psychology gaps (parallel, one owner each)**
  - **Owner:** RC per domain; IA audits each (never the author) · **Input:** psych §10.1, psych §11.3 · **Output:** four new domain documents:
    - T2.1 aesthetics / beauty / "wow" (3–4 days) — the vision's sharpest unmet demand.
    - T2.2 joy, awe, humour, wonder, savouring (2–3 days).
    - T2.3 clinical/behavioural addiction and problematic use, clinician-informed, vulnerability and minors (3–4 days).
    - T2.4 assistive technology in depth — screen readers, switch access, motor impairment, severe low vision, tested with **real AT** (3–4 days).
  - **DoD per domain:** every finding has DOI/URL, confidence and caveat; folklore status explicit; named vision clause; passes the GATE-1 evidence gate including independent re-auditor and negative controls; no causal overclaim from correlational data.
  - **Gate per domain:** IA certificate. A domain without a certificate is not commissioned.

- [ ] **T2.5 — Interaction-pattern specifications (three named patterns)**
  - **Owner:** UL · **Input:** Johari §3, psych §11.4, guardrail "never repeat mistakes" rules · **Output:** concrete, testable specs for **calm completion**, **honest wait with real work**, **consent symmetry panel** — each with named mechanism, vision clause, and a falsifiable hypothesis.
  - **Estimate:** 2–3 days.
  - **DoD:** each pattern is an unseen-before concept, not a relabelled existing component; mechanism named (not "feels nicer"); test plan written before measurement.
  - **Gate:** three specs reviewed against "no recycled recipe" test.

- [ ] **T2.6 — Measure the three patterns**
  - **Owner:** UL + statistician; IA checks reporting · **Input:** T2.1/T2.2 (aesthetics/joy framing), T2.5, T1.4 protocol · **Output:** measured outcomes against **task success and calm** — not engagement, time-on-site or data collection. Use PsychoPy / jsPsych / Gorilla / WebGazer from the catalogue.
  - **Estimate:** 3–5 days.
  - **DoD:** results published with sample size, limitations and raw data; explicit "not validated" label until measurement existed; no metric from the D4 banned list used as success.
  - **Gate:** IA check that every claimed outcome has a measured number.

- [ ] **T2.7 — Original tool: consolidated dark-pattern lint**
  - **Owner:** UL/engineer · **Input:** T1.3 rubric, T1.5 CI, psych §10.1 gap 8 (P02/P06/P07/P17) · **Output:** lint rules + review checklist + CI gate as one artefact.
  - **Estimate:** 3–4 days.
  - **DoD:** catches a seeded set of known dark patterns; zero false positives on the approved corpus; documented as new engineering artefact, not a relabel of axe-core/Lighthouse (ADR D4 fs-05 bans that claim).
  - **Gate:** seeded-pattern test output + zero-FP run.

- [ ] **T2.8 — Original tool: real-AT test protocol**
  - **Owner:** AT tester · **Input:** T2.4, T1.6 site as test subject · **Output:** executable protocol using NVDA / Orca / VoiceOver (Guidepup), with findings log and escalation path.
  - **Estimate:** 2–3 days.
  - **DoD:** protocol executed against all three ATs; results logged; no "accessible" claim allowed until this ran; axe-core remains smoke-only.
  - **Gate:** three AT run logs.

- [ ] **T2.9 — Original tool: calm instrument**
  - **Owner:** UL + psychometrician · **Input:** T1.8 instrument licences, research §8 gap "no dedicated open-source measure of calm" · **Output:** instrument with scoring, reliability/validity note, licence/attribution.
  - **Estimate:** 3–5 days.
  - **DoD:** not a relabel of web-vitals/Lighthouse/Sentry/PostHog proxies; reliability reported honestly; licence clear for redistribution.
  - **Gate:** reliability report + licence record.

- [ ] **T2.10 — Quarterly replication/watch review**
  - **Owner:** LM + IA · **Input:** T1.9 watch cron, claim register, all P2 outputs · **Output:** retired/downgraded claims per failed replications; updated badge with date + sample size; amendment note if any ADR row changed (via ADR §Amendment procedure, five steps).
  - **Estimate:** 1–2 days per quarter.
  - **DoD:** each phase re-checked against the certification gate; badge never outruns evidence; displaced decisions kept in ADR §Alternatives.
  - **Gate:** signed quarterly review.

#### GATE-2 — Programme exit
All pasted to board: (1) four HIGH domains each IA-certified; (2) three patterns measured with published data; (3) three original tools shipped with passing tests; (4) quarterly review completed; (5) certification gate green on every phase; (6) no banned-class tool adopted. **Only now may the project claim the vision's generative/"wow" layer is addressed — and only with the measurement attached, never as a badge alone.**

---

## 5. Top 3 derailers and mitigations

**1. The audit gate becomes theatre (self-certification, badge outruns evidence).**
*Why it derails:* the whole asset is credibility; one unverified claim discredits all three corpora, and the source reports explicitly caught exactly this failure mode.
*Mitigation:* IA is a named human who never authored the item; negative controls are mandatory in every run; badges print score + date + sample size + "unsampled not re-audited"; GATE-0/1/2 require raw pasted output, not assurances. If no independent auditor is available, pause the affected task — do not audit your own work.

**2. Volunteer capacity collapses and the team "recovers time" by skipping bootstrap or parallelising P1 into P0.**
*Why it derails:* skipping T0.2's unchanged commit destroys provenance; building the evidence gate before filenames are normalised means re-running it; installing a site generator before GATE-0 violates ADR Stage 0 and recreates the 22 conflicts.
*Mitigation:* hard stops at GATE-0 and GATE-1 with written evidence; scope is fixed at the tasks above (Astro/backend/AI/hosted analytics stay deferred with triggers); any slip is resolved by cutting optional polish, never by advancing a gate. PM publishes a one-line status each week: which tasks green, which gate is next, who is blocked.

**3. "Latest" decay and licence/off-vision drift silently reintroduce banned tools.**
*Why it derails:* all version snapshots are dated 2026-11-29 and perishable; proposals (llms.txt v2.1, WebMCP, WCAG 3, APCA) can be mistaken for standards and made CI gates; Open WebUI/Copilot review or an AGPL/SSPL dependency can re-enter through a starter kit.
*Mitigation:* ADR §D4 banned classes copied verbatim into CONTRIBUTING and into T1.8's scan; T1.9 watch cron re-verifies and pins at adoption (Semgrep/CodeQL/Cosign pinned to what was actually installed, not the ADR snapshot); ADR amendment procedure is the only way to change a decision, with a documented reversibility note; GitHub exit ramp (Codeberg mirror, Forgejo) stays exercised, not merely claimed.

---

## 6. PM note on honest expectations

This plan delivers a **verifiable, open-source, human-first knowledge repo with a working evidence gate and three measured interaction patterns** — not a validated product or a finished doctrine. The psychology report is explicit: the fleet is a *guardrail library plus first-pass doctrine*, ~473 findings unsampled, and four HIGH gaps open at the start of P2. Hold that line in all public copy. The vision's "holy shit" bar is met, if at all, by T2.5–T2.9 **with their measurement attached** — never by a licence badge, a tool catalogue, or an unmeasured pattern spec.
