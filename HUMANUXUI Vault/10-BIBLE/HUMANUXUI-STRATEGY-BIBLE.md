# HUMANUXUI — Strategy Bible

> **Version:** 1.0 · **Date:** 2026-11-29 · **Status:** Authoritative strategy; execution planned, not performed.
> **Vault:** `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/`
> **Project root:** `/home/nedaktov/Desktop/HUMANUXUI/`

---

## 0. How to use this bible

1. **This is the single human-facing authority for the whole project.** The founding vision is the tie-breaker; `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 is the sole *build plan*; this bible is the *strategy and operating manual* that explains every wave, task, role, gate and handoff. If a specialist note disagrees with this bible, the authority order in §1.2 decides.
2. **Evidence over assertion.** No task is "done" because someone said so. Every task ends with named raw evidence pasted into the log. A check that cannot run is reported **NOT PROVEN**, never PASS.
3. **Gates are hard.** No Wave 1 task starts before GATE-0 is green; no Wave 2 task starts before GATE-1 is green. Schedule pressure never advances a gate.
4. **Corpus is sacred.** The 78 certified files in `research/`, `psychology-research/` and `future-stack/` (plus the root vision files) are byte-for-byte protected in the first commit. Every later change is a separate, reviewed, checksum-proven commit.
5. **The 26 `fs-*.md` files are evidence, not instructions.** Builders follow `RECONCILIATION-ADR.md` §D1 only. All 22 conflicts are closed; do not reopen them.
6. **The "wow" demand is open.** No interaction concept has yet earned the founder's bar. Wave 2 commissions, measures and audits it; it is never claimed in advance.
7. **Obsidian navigation:** start at [[README|00-START/README]], then [[HUMANUXUI-STRATEGY-BIBLE|this bible]], the role cards in `20-ROLES/` (including [[04-NEDAKTOV-OPS-CHARTER|nedaktov-ops]]), the [[PACE-DECISION-FRAMEWORK|PACE decision log]] in `40-OPERATIONS/`, and [[SOURCE-INDEX|30-EVIDENCE/SOURCE-INDEX]].
8. **Operating mandate:** `nedaktov-ops` (authenticated GitHub owner) applies **Primary / Alternate / Contingency / Emergency** to every material step, protects provenance first, and records every decision in the vault before advancing. No credentials are read, printed or stored by the operating identity.

---

## 1. Founding constant and authority

### 1.1 The vision (verbatim substance — `HUMANUXUI Vision.md`)

- Create a system bringing together best-case industry UX/UI practices.
- Humans need better ways to interact with the internet; most of it is being optimised for AI to collect and use data.
- Build an **open-source GitHub repo** helping designers bring the newest technologies and open-source tools into their projects — with the paramount emphasis that **outcomes are designed for humans**.
- Completely out-of-the-box thinking; no recycled recipes; results must be "holy shit this is impressive".
- Re-design, re-vision, re-imagine interaction; make the impossible feel magical; **100x improve** what was done well; never repeat mistakes done badly.
- Really understand what humans **dislike** experiencing with tools, then design elegant, intelligent, creative, unseen-before solutions that make interaction pleasurable and new.
- Challenge dogma and standards; move UX/UI into a new dimension.
- Tie-breaker: **design for humans first, with modern open-source technology serving that goal — never the reverse.**

### 1.2 Authority order (non-negotiable)

| Rank | Source | Role |
| ---: | --- | --- |
| 1 | `HUMANUXUI Vision.md` | Founding constant; resolves every value conflict |
| 2 | `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 §D1/§D2/§D3/§D4 | Sole build plan; all 22 conflicts resolved; two off-vision substitutions closed |
| 3 | `governance/JOHARI-ANALYSIS.md` (P0 → P1 → P2) | Priority ordering of work |
| 4 | `governance/ACTION-ROADMAP.md` (20 actions, 9 conflict resolutions) | Authoritative executable synthesis |
| 5 | `governance/next-steps/01…10` | Specialist evidence and detail; subordinate to 1–4 |
| 6 | `research/`, `psychology-research/`, `future-stack/research/` | Certified evidence; **not** build instructions |

### 1.3 Vision-clause index (ratification item)

The ADR uses a proposed V1–V9 vocabulary that is **not yet ratified**. Until ADR-0001 ratifies it, use this working mapping and record it as a decision:

| ID | Clause | Source line |
| --- | --- | --- |
| V1 | Humans first; technology is the servant | Vision 14, 26 |
| V2 | Open-source GitHub repo for designers | Vision 14 |
| V3 | Newest technology and tools, genuinely open | Vision 14, stack spec |
| V4 | Out-of-the-box; no recycled recipes | Vision 16 |
| V5 | "Holy shit this is impressive" | Vision 16 |
| V6 | Re-imagine interaction; make the impossible magical | Vision 16–18 |
| V7 | 100x improve what was good | Vision 16 |
| V8 | Never repeat what was bad; learn from it | Vision 16 |
| V9 | Understand disliked experience; challenge dogma | Vision 18, 20 |

---

## 2. Current state — the asset we are protecting

### 2.1 Inventory (as of 2026-11-29, before vault creation: 90 files)

| Area | Files | Certified content |
| --- | ---: | --- |
| Root | 2 | `HUMANUXUI Vision.md` (canonical) + `.docx` (historical, unedited wording) |
| `research/` | 15 | 50 paths, 150 practices, **1,566 verified repo entries**, 151 practice tables |
| `psychology-research/` | 30 | 25 domains, **627 findings**, **332 tools**, six-verb coverage |
| `future-stack/` | 31 | 26 domain files, **457 recommendations**, authoritative ADR, two review gates |
| `governance/` | 12 | Johari analysis, ten next-step plans, authoritative action roadmap |
| `HUMANUXUI Vault/` | new | This bible and its role/evidence notes |

### 2.2 Certified baselines (sampled judgements, not censuses)

| Corpus | Result | Gate history |
| --- | --- | --- |
| Repo research | 1,566 entries @ **96.4%**, 0 FAIL, 70/70 links live + 2/2 fake controls 404 | First audit 71.0% FAIL → 8 files corrected → independent re-audit CERTIFIED |
| Psychology | 627 findings / 625 unique DOIs; **154/154** re-verified at final certification (~98% fleet estimate; ~473 unsampled) | First audit 93.2% NEEDS WORK (2 false DOIs, 6 relevance stretches) → 12-agent correction → 36-finding spot-check → one author error fixed → CERTIFIED |
| Future stack | 457 recommendations (315 HIGH / 129 MEDIUM / 13 LOW); **22 conflicts closed**, 2 off-vision substituted | Reviewer NEEDS WORK → ADR → 19-file correction → 12 residuals → 9-agent close-out → FINAL GATE CERTIFIED |

**Always publish:** score + date + sample size + "unsampled rows not re-audited". Historical failures (71.0%, 93.2%, 22 conflicts) stay visible.

### 2.3 What does not exist yet

No git repository, no code, no `just verify`, no ETL, no MkDocs build, no licence scan, no user test, no invention sprint, no measurement, no deployment, no analytics. Every "done" in this bible is a **definition of done**, not a report of completion.

---

## 3. Governance — the three defined sub-agent roles

These roles are *operational functions* to be invoked as sub-agents with custom recipes at defined points in the waves. Their full invocation cards live in `20-ROLES/`; the responsibilities below are binding.

### 3.1 Custom-Recipe Reviewer Sub-Agent — `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`

**Purpose:** independent correctness-and-coherence certification. It is the gate that stopped three separate fleets from shipping errors.

**Custom recipe (built-in behaviour):** default verdict **NEEDS WORK**; never accept a confidence label, honesty note, or "correction applied" claim without reopening the file and re-resolving the source. Four failure modes: FALSE CITATION, OVERCLAIM, FOLKLORE, RELEVANCE STRETCH. A source that exists but does not support the claim is a failure. A contested effect honestly flagged as contested is not.

**Specific responsibilities:**
1. Cross-reference every deliverable against other deliverables; maintain a conflict register with severity (B/S/N), better-evidenced source and a recommended resolution.
2. Compare each claim cell to its own honesty notes; flag overstatements.
3. Flag recommendations that silently assume a repo, code, cloud account, domain or server the project does not have.
4. Verify structural contracts (column counts, section presence, contiguous numbering, row counts).
5. Run risk-based samples plus **random spot-checks** (≥3 per file, ≥36 per cycle) specifically to find errors the targeted fix list missed.
6. Require negative controls in every gate; a control that does not fail invalidates the run.
7. Append dated verdict sections to the review file; never certify on a claim, only on opened text.
8. Enforce independence: the reviewer must never be the author of what it audits.

**When invoked:** before GATE-0 (correction annotations), before GATE-1 (evidence gate + docs + user test), before GATE-2 (invention + original tools), and on every quarterly review.

**Output contract:** `reviews/reviewer-consistency.md` style — executive verdict, conflict register, overstatement list, assumption list, structural defects, factual risks, reconciliation recommendation, final CERTIFIED/NEEDS WORK line.

### 3.2 Custom-Recipe Supervisor Sub-Agent — `20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md`

**Purpose:** vision-alignment and value monitoring. It asks "does this work serve the founding constant and the project as achieved so far?"

**Custom recipe (built-in behaviour):** default scepticism; "newest" is not automatically best; volume is not value. Score against the vision clauses V1–V9, currency discipline (verified versions, honest pre-release labels) and coherence with what has already been achieved. Flag off-vision tools, latest-over-durable choices, wasted effort and coverage gaps. Honesty flags written by researchers are claims, not proof — mark them for the reviewer.

**Specific responsibilities:**
1. Score every research file and every proposed deliverable; verdict HIGH / MEDIUM / LOW / OFF-VISION VALUE.
2. Identify every recommendation that conflicts with the vision (proprietary SaaS, data collection, AI-training clauses, closed formats, lock-in, surveillance analytics) with file + rec number + exact conflict.
3. Map recommendations to known gaps (dark-pattern detection, real AT testing, calm metric, recommendation override, link rot, owner drift) so the highest-value work is visible.
4. Maintain the six-verb coverage matrix (think / feel / act / react / interact / behave) and flag thin areas.
5. Produce a shortlist of claim clusters that must be independently audited by the reviewer.
6. Issue ON_TRACK / NEEDS_WORK with confidence levels, and a gap list that feeds the next wave's commissioning briefs.

**When invoked:** after a research fleet completes, after a major deliverable, and before each gate as the *value* counterpart to the reviewer's *correctness* gate.

**Output contract:** `reviews/supervisor-vision-check.md` style — executive verdict, per-file scores, off-vision list, latest-vs-durable concerns, gap-closure map, missing coverage, ON_TRACK/NEEDS_WORK.

### 3.3 Project Architect Sub-Agent — `20-ROLES/03-PROJECT-ARCHITECT.md`

**Purpose:** keeper of the single build plan and the staged architecture. It adjudicates conflicts and keeps decisions reversible.

**Custom recipe (built-in behaviour):** decide, do not re-research. Precedence: vision → ADR → Johari P0/P1/P2 → best-evidenced specialist plan. Never leave two live defaults. Every displaced decision stays in §Alternatives with its reason. No framework, site generator, backend or analytics before its named trigger.

**Specific responsibilities:**
1. Own `RECONCILIATION-ADR.md` v1.0: status, §D1 staged stack, §D2 conflict register, §D3 off-vision substitutions, §D4 banned classes, override index, amendment procedure.
2. Adjudicate any new conflict between plans or files using the authority order; record the resolution with rationale and watch signal.
3. Maintain the Stage 0 / Stage 1 / Stage 2 boundary and the named trigger for every Stage 2 layer.
4. Define implementation contracts for coders: file layout, data schemas, interface boundaries, generated-vs-authoritative rules, pin policy.
5. Run the five-step amendment procedure (proposal → evidence → supervisor → reviewer → record/version) and never hand-edit a superseded decision silently.
6. Ensure the first commit stays byte-identical and that later corpus changes have their own checksum proof.
7. Keep the Forgejo/Hugo exit ramps and reversibility documented.

**When invoked:** at wave kickoff, on any conflict or change request, at ADR amendments, and before implementation handoff.

**Output contract:** ADR-format record with Status, Context, Decision, Consequences, Alternatives, Compliance, and an explicit override index.

### 3.4 Handoff contract between roles

```
Author (researcher / engineer)
  → Supervisor: value + vision check        (ON_TRACK / NEEDS_WORK)
    → Reviewer: correctness + coherence      (CERTIFIED / NEEDS_WORK)
      → Architect: record decision / ADR amendment (single live default)
        → Implementer: code against ADR §D1 only
          → Reviewer + Supervisor again at the gate
```

- An author may never approve their own work (branch protection: ≥2 approvals, most-recent-push approver different from pusher).
- AI review is advisory only and never counts as an approval.
- "Correction applied" is never proof; the reviewer reopens the file.
- Each role's output is a dated, file-backed artefact — never a chat assertion.

---

## 4. Wave architecture

| Wave | ADR stage | Johari priority | Actions | Gate | Calendar |
| --- | --- | --- | ---: | --- | --- |
| **Wave 0 — Provenance** | Stage 0 | P0 | 1–6 | **GATE-0** (8 checks) | Week 1–4 |
| **Wave 1 — Evidence & shell** | Stage 1 + first publish | P1 | 7–16 | **GATE-1** (10 checks) | Week 4–12 |
| **Wave 2 — Invention** | Stage 2 (triggered) | P2 | 17–20 | **GATE-2** | Week 12–18 |

Capacity model: part-time volunteers, 1 day ≈ 6 focused hours, ≈2 days/week per contributor, 3–5 people wearing two hats each. Total ≈45–60 focused days ≈12–18 calendar weeks. **If a wave slips, later waves slip; no gate is advanced to recover time.**

Role codes used in task tables: **PM** delivery manager · **LM** lead maintainer · **EE** evidence engineer · **IA** independent auditor · **DP** docs/publishing · **RC** research commissioner · **UL/AT** UX-invention lead / assistive-tech tester · **LEG** legal/compliance reviewer.

---

## 5. Wave 0 — Provenance (actions 0.1–0.6)

**Objective:** create the repo and prove the asset is unchanged before anything else. **No framework, site generator, backend, database, CI workflow, lockfile, analytics or SPDX tag on any of the 78 corpus files.**

### Action 0.1 — Decision freeze
- **Owner:** PM + LM · **Effort:** 0.5 d
- Steps:
  1. Assign a named human to every task in `governance/ACTION-ROADMAP.md` §2; unsigned task = not assigned.
  2. Record in writing that C-01 (docs foundation), C-02 (forge), C-03 (language) and all 22 conflicts are closed; do not reopen.
  3. Declare `RECONCILIATION-ADR.md` v1.0 the sole build plan; record that `fs-*.md` are evidence only.
  4. Name the **IA**, explicitly distinct from every author.
  5. Ratify or explicitly defer the working V1–V9 clause index (§1.3).
- **DoD:** signed task board; authority recorded in writing; IA named; no open "which stack?" question.
- **Next gate:** PM sign-off on board.

### Action 0.2 — First commit, corpus byte-identical
- **Owner:** LM + LEG · **Effort:** 1–1.5 d
- Exact sequence (run from `/home/nedaktov/Desktop/HUMANUXUI`):
  1. Snapshot corpus: `find research psychology-research future-stack -type f -print0 | sort -z | xargs -0 sha256sum > /tmp/hux-corpus-before.sha256` then append hashes of the two root vision files; `wc -l` must print **78**.
  2. `git init -b main`; set real DCO identity (`user.name`, `user.email`).
  3. Create skeleton dirs (`LICENSES`, `docs/decisions`) and exactly 11 new governance files: `.gitignore`, `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `README.md`, `SECURITY.md`, `docs/decisions/ADR-0000.md`, plus `LICENSES/Apache-2.0.txt`, `LICENSES/MIT.txt`, `LICENSES/CC-BY-SA-4.0.txt`, `LICENSES/CC0-1.0.txt`.
  4. Fetch verbatim SPDX texts from `spdx/license-list-data`; never hand-type; sanity-check non-empty.
  5. Pre-flight: regenerate sha256 manifest, `diff -u before precommit` must exit 0.
  6. Stage explicitly by path (never `git add .` blindly); inspect `git status --short`.
  7. First commit: `git -c core.hooksPath=/dev/null commit -s -m 'chore(stage-0): bootstrap repo, governance and ADR-0000; 78 corpus files unchanged'`.
  8. Post-commit proof: regenerate manifest, `diff -u before after` exits 0; paste `git log -1 --format=fuller` and `git show --stat`.
  9. Optional remotes after proof; **no push in this step**.
- **README must contain the exact sentence:** the ADR is the sole build plan and `fs-*.md` are evidence.
- **DoD:** manifest has 78 lines; diff clean; `Signed-off-by:` present; 11 governance files exist; no banned item added.
- **Next gate:** raw sha256 diff + DCO log + README sentence pasted to board.

### Action 0.3 — Filename normalisation + master-table generator
- **Owner:** LM + EE · **Effort:** 1.5 d · **Separate commit after 0.2, never inside it.**
- Steps:
  1. Rename `P01-cognitive-architecture.md`, `PP12-neurodiversity.md`, `p16-*.md`, `P02…P25` to canonical `P01…P25`; `fs-01…fs-26` already canonical.
  2. Commit an old→new `filename_map` and update all internal cross-references (ADR override index, reports, role notes).
  3. Write a generator that concatenates the 10 `research/paths-*.md` into `MASTER-RESEARCH-TABLE.md`; run twice and compare hashes.
  4. Log the transformation in CHANGELOG/provenance; record DOCX→MD wording transformation there too.
  5. Link-check: zero broken internal references.
- **DoD:** 0 broken links; two identical generator hashes; first commit still verifiably unchanged.
- **Next gate:** link-check output + two hashes.

### Action 0.4 — ADR correction-fleet annotation (mechanical)
- **Owner:** RC, checked by IA · **Effort:** 1–2 d
- Steps:
  1. Apply the ADR override index exactly: `SUPERSEDED — see RECONCILIATION-ADR.md` on every listed rec in fs-01…26 (fs-02 r1, fs-03 r1/r15, fs-04 r1/r16, fs-05 r1, fs-06 r3+headline, fs-07 r2/r3/r10/r15/step12, fs-08 r15/r18, fs-09 r6/r10/r11/r15/r23, fs-10 r4/r5/r16, fs-11 r2, fs-12 r4/r15, fs-13 r5/r8, fs-14 r14, fs-20 r10, fs-21 r13/r16, fs-24 r9).
  2. Apply D3 substitutions: Open WebUI → MIT Llama Chat (fs-15 r4 + adoption step 4); Copilot review → self-hosted local model or deleted (fs-26 r13).
  3. Apply first-line banners (fs-05 A-01, fs-21, fs-26) and accept the D3 note-form exception in ADR §Correction instructions.
  4. IA spot-checks 10 annotations with zero misses.
- **DoD:** every override-index row annotated; IA sign-off recorded.
- **Next gate:** IA sign-off.

### Action 0.5 — Forge + portable CI skeleton
- **Owner:** LM · **Effort:** 0.5–1 d + mirror latency
- Steps:
  1. Create GitHub remote (primary, per vision) and Codeberg remote.
  2. `git push --mirror` to Codeberg; verify a test commit on both.
  3. Configure DCO check, branch protection, ≥2 approvals, "different from pusher", no admin bypass, no auto-merge.
  4. Add a portable plain-script + `just` entry point runnable on a self-hosted runner; **no `.github/workflows/` file at Stage 0**.
  5. Record the Forgejo exit ramp and the GitHub-ToS watch signal (C-02) in ADR-0000.
- **DoD:** both forge URLs live; one `just` log; no framework/generator/backend/database/workflow file.
- **Next gate:** both URLs + `just` log.

### Action 0.6 — GATE-0 (hard stop)
- **Owner:** PM + IA · **Effort:** 0.5 d
- Eight checks, all with **pasted raw output**: clean tree + 78-file manifest; sha256 diff clean; README authority sentence; both forges live; link-check 0; generator identical twice; IA-signed corrections; no framework/generator/backend/database/analytics.
- **No Wave 1 task starts until all eight are green.**

---

## 6. Wave 1 — Evidence and shell (actions 1.1–1.10)

**Objective:** make the evidence gate runnable, the canon machine-readable, the docs findable, and the human-validity claim earned.

### Action 1.1 — Canon schemas and dedup
- **Owner:** EE · **Effort:** 2–3 d
- Steps: freeze UUIDv5 namespace; write JSON Schema 2020-12 contracts for finding and repo entry (from `fs-12.md` §3); define `content_hash` input rule distinct from `source_cell_sha256`; ratify `VOCABULARY.md` against V1–V9; normalise labels (`MEDIUM-HIGH → MEDIUM` with original preserved); identify ~15 duplicate pairs with one `canonical_owner` each and human approval; keep archive rows at 627/1,566.
- **DoD:** 20-entry sample validates; 0 schema errors on full set; two clean rebuilds byte-identical; 0 UUID collisions.
- **Gate:** schema validation + rebuild manifest.

### Action 1.2 — Evidence-gate offline MVP
- **Owner:** EE · **Effort:** 2 d (then 2–4 d live)
- Steps: create `just verify:structure`, `:compare`, `:controls`, `:meta`, and aggregate `just verify`; commit registry snapshots, `manifest.json`, `corrected-rows.json`, `negative-controls.json` as pure data; implement four verdicts (`MATCH`, `MISMATCH`, `NOT_FOUND`, `NO_MACHINE_ID`); quarantine ⇒ zero; title Jaccard **0.80** (ratify, not 0.85); `MISMATCH ⇒ FAIL`; fail closed (no `--skip-verification`); label reports `NOT PROVEN (offline fixtures)`.
- **DoD:** offline gate green; planted errors E1 (false P03 DOI), E2 (sepsis DOI resolves to wrong paper), E3 ("Fan & Chen" author list) all caught; corrupted fixture makes gate exit non-zero.
- **Gate:** raw gate + controls output.

### Action 1.3 — Live resolver chain
- **Owner:** EE · **Effort:** 2–4 d
- Steps: Crossref polite pool (≤8/s, concurrency 3) → OpenAlex (bulk ≤100, free key ≤30/s) → Europe PMC/PubMed for PMIDs; PII→DOI via `alternative-id`; compare title + all author surnames + year ±1; never cache 429 as success; five negative controls; fixed seed on PRs, rotating ISO-week seed on schedule; ≥80% recomputed floor; `evidence/report.json` + `.md`.
- **DoD:** live `just verify` green on clean checkout; controls fail as expected; no fail-open.
- **Gate:** raw output.

### Action 1.4 — Independence and CI wiring
- **Owner:** IA + LM · **Effort:** 2–3 d setup, 2–3 d/cycle
- Steps: CODEOWNERS to named re-auditors; ≥2 approvals; most-recent-push approver ≠ pusher; no admin bypass; SHA/workflow-lockfile-pinned actions; Dependabot only (never both bots); portable plain-script runner; live drill where author self-approval is rejected; re-verify Semgrep/CodeQL pins at adoption using snapshot-neutral wording.
- **DoD:** signed non-author re-audit on real sample; ≥36 findings spot-checked; drill rejects self-approval.
- **Gate:** signed protocol + CI log + drill output.

### Action 1.5 — Licensing architecture and catalogue audit
- **Owner:** LEG + IA · **Effort:** 2 d + 2–3 weeks manual queue
- Steps: ratify three lanes in `docs/decisions/0001-licensing.md` (code Apache-2.0/MIT, prose CC BY-SA-4.0, data CC0-1.0, DCO 1.1 no CLA); classify 1,566 repos + 332 tools by `asset_class`; SPDX scan with negative controls (Open WebUI as `NOASSERTION` control); `BLOCKED` for source-available/fauxpen; file instrument permissions (PANAS/SUS/PERMA/CSAT) before any starter kit; separate checksum-gated Stage-1 commit may add SPDX headers to the 78 files with transformation documented.
- **DoD:** counts 1,566/332; all controls pass; zero `BLOCKED` rows shipped; instrument table filed; header commit has its own sha256 proof.
- **Gate:** scan report + instrument table + checksum diff.

### Action 1.6 — MkDocs NG site skeleton
- **Owner:** DP · **Effort:** 2–3 d
- Steps: install MkDocs NG 1.11.3 + NG Material 9.8.2; `mkdocs build --strict` over the unchanged corpus; offline search; `/llms.txt` + `.md` twins labelled **informal proposal**; `robots.txt` RFC 9309; Atom 1.0; sitemap; WCAG 2.2 AA floor; axe-core 4.14.1 smoke only; document Hugo 0.170.1 escape hatch.
- **DoD:** strict build exits 0; zero-rewrite diff; no "accessible" claim published.
- **Gate:** build log + zero-rewrite diff.

### Action 1.7 — Generated views and hand-written surface
- **Owner:** DP · **Effort:** 2–3 d
- Steps: Diátaxis nav-first grouping; generated 50-path finder, 25-domain finder, 332-tool index, folklore register; certification strips (score + date + sample + "unsampled not re-audited") on every evidence page; regenerate `MASTER-RESEARCH-TABLE.md`; checksum-checked ADR mirror; hand-written README/`start-here`/ADR landing; keep failed audits (71.0%, 93.2%) visible.
- **DoD:** generated counts 50/25/332; strip dates match audit files; zero orphan pages; no number hand-copied into a hand-written page.
- **Gate:** parity check + zero internal-link errors.

### Action 1.8 — Human-validity round 1
- **Owner:** DP + UL/AT · **Effort:** 1–2 d + recruiting
- Steps: recruit five **paid** participants (designer, outsider developer, daily AT user, constrained-device user, paid neurodivergent co-researcher); fixed tasks — find Plausible entry + P21 f17, verify a finding (title+author+year), dry-run a correction via CONTRIBUTING/DCO; measures task success, capped time, anchored confidence, labelled 3-item calm scale; real AT protocol (NVDA/Orca/VoiceOver), keyboard, 200%/400% zoom on pipe tables, `prefers-reduced-motion`; no analytics/cookies/tracking; two-reviewer confirmation of findings; issues filed with regression checks.
- **DoD:** five sessions run; raw data logged; issues filed and triaged. **No "accessible" or "publishable as a resource" claim** until a second round of 5–10 meets threshold with no Blocker open.
- **Gate:** test record + fix list.

### Action 1.9 — Watch-signal cron and freshness
- **Owner:** LM · **Effort:** 1–2 d + ongoing
- Steps: schedule version/ToS re-verification; link-rot resolver; claim register; ratchet SLOs from measured baselines (SLO-3 89% → ≥95% → ≥99%); scheduled resolver/archive jobs; alert path (ntfy → GitHub issue); no corpus DOI minted until archival copies exist; keep proposals (llms.txt v2.1, WebMCP, WCAG 3, APCA, DTCG) labelled watch-only, never CI gates.
- **DoD:** first report pasted; every proposal labelled; two consecutive cron misses alert.
- **Gate:** first report.

### Action 1.10 — Re-audit roll and challenge the premise
- **Owner:** IA + EE + RC · **Effort:** 2–3 d/cycle
- Steps: re-audit ≥36 psychology findings per cycle; clear research §8 backlog (DeepSpeech/Coqui discontinued, `patternlab-node`, `06–10` stale note, owner drift, two fragile DOIs); publish 112 WEAK entries and 47 short tables as open challenges; dedicated check of the founding premise ("internet switching toward AI data collection") with publication even if it weakens the narrative.
- **DoD:** every badge prints score + date + sample size; backlog diff published; premise result published.
- **Gate:** IA sign-off + backlog diff.

### GATE-1 — hard stop
Ten items, raw output pasted: `just verify` green on clean checkout; three planted errors caught and controls failed; ≥80% recomputed; non-author sign-off; ≥36 spot-check logged; MkDocs strict build with zero rewrite; user test + fixes; SPDX/REUSE scan + instrument licences; watch report; backlog cleared. **No new "accessible", "validated" or certification badge published here.**

---

## 7. Wave 2 — Invention (actions 2.1–2.4)

**Objective:** close the vision's sharpest unmet demand with measured, audited invention — not more cataloguing.

### Action 2.1 — Commission four HIGH psychology gaps
- **Owner:** RC per domain + IA · **Effort:** 3–4 d each; G4 ≈10 d with participants
- Steps: commission G1 aesthetics/"wow", G2 joy, G3 clinical/behavioural addiction, G4 assistive technology in depth; each with preregistration, one-pass 4-hour corpus scan cap, finding IDs + confidence; clinician review for G3; five **paid** AT co-designers for G4; independent IA certificate per domain; no causal overclaim, no AT-conformance or clinical badge.
- **DoD:** each domain passes the GATE-1 evidence gate with an independent auditor.
- **Gate:** IA certificate per domain.

### Action 2.2 — Invention sprint (three named patterns)
- **Owner:** UL + statistician + IA · **Effort:** 10 working days
- Steps: preregister **calm completion**, **honest wait**, **consent symmetry** (the extra three from N10 — blameless error recovery, competence-adaptive depth dial, sound-budget status language — are a named follow-on backlog, not scheduled); build smallest runnable prototypes; n ≥ 24 counterbalanced pairs; five think-alouds each; negative control per pattern; independent re-audit; publish PASS/KILL with raw logs; apply the 100× publication rule (baseline, ceiling, measurement resolution, re-audit all present); dignity-violation stop conditions confirmed.
- **DoD:** three patterns measured or killed; every claimed outcome has a number; kills published as learnings; "wow" never claimed without measurement.
- **Gate:** IA check of every claimed number.

### Action 2.3 — Three original tools
- **Owner:** UL/AT + engineer · **Effort:** 8–12 d
- Steps: (a) dark-pattern lint with seeded set and zero false positives — not an axe-core/Lighthouse relabel; (b) real-AT test protocol via Guidepup with NVDA/Orca/VoiceOver and three run logs; (c) calm instrument with psychometric reliability note, clear licence, not a web-vitals/Sentry proxy.
- **DoD:** seeded-pattern output + zero-FP run; three AT logs; reliability report + licence record.
- **Gate:** three evidence artefacts pasted.

### Action 2.4 — GATE-2 and quarterly review
- **Owner:** LM + IA + RC · **Effort:** 1–2 d/quarter
- Steps: re-check every phase against the certification gate; retire/downgrade failed claims; publish badge with date + sample size; amend the ADR only via the five-step procedure; keep displaced decisions in §Alternatives; quarterly replication/watch review; programme exit only when four domains are IA-certified, three patterns measured with published data, three tools pass, signed quarterly review complete, and no banned-class tool adopted.
- **DoD:** GATE-2 signed; **only now may "wow" be addressed, with measurement attached.**

---

## 8. Gate checklists (paste raw evidence, never assert)

### GATE-0 — 8 checks
1. Clean tree + 78-file manifest (`wc -l` = 78).
2. `diff -u` before/after sha256 manifests exits 0.
3. README carries exact "sole build plan / fs-*.md are evidence" sentence.
4. Both forges live, test commit visible.
5. Link-check reports 0 broken internal refs.
6. Master-table generator byte-identical on two runs (two hashes).
7. IA-signed correction annotations (10 spot-checks, 0 misses).
8. No framework, site generator, backend, database, CI workflow, lockfile or analytics.

### GATE-1 — 10 checks
1. `just verify` green on a clean checkout.
2. E1 false DOI → `NOT_FOUND`; E2 sepsis DOI → `MISMATCH` despite HTTP 200; E3 author error caught.
3. Negative controls fail as expected; no fail-open path.
4. `(PASS + 0.5×WEAK)/total ≥ 0.80` recomputed.
5. Non-author re-auditor signed; "correction applied" rejected as proof.
6. ≥36-finding spot-check selection logged with zero `MISMATCH`.
7. `mkdocs build --strict` exits 0 with zero-rewrite diff.
8. Human-validity round 1 run, issues filed, no "accessible" claim.
9. SPDX/REUSE scan report + instrument licence table; zero `BLOCKED` shipped.
10. Watch report + re-audit backlog cleared; premise check commissioned.

### GATE-2 — 6 checks
1. Four HIGH gaps IA-certified with no causal overclaim.
2. Three patterns measured/killed with raw logs and negative controls.
3. 100× rule applied where all fields present; no bare "wow" claim.
4. Three original tools pass seeded/zero-FP/AT/reliability tests.
5. Quarterly replication/watch review signed.
6. No banned-class tool adopted; ADR amendments follow the five-step procedure.

---

## 9. Evidence ledger — where every claim comes from

| Claim in this bible | Source file |
| --- | --- |
| Founding constant and tie-breaker | `HUMANUXUI Vision.md` lines 10–26 |
| 50 paths / 150 practices / 1,566 entries / 96.4% | `research/FINAL-REPORT.md` §1, §4, §5, §7 |
| 12 known limitations and maintenance backlog | `research/FINAL-REPORT.md` §8 items 1–13 |
| 25 domains / 627 findings / 332 tools / 154/154 | `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §1, §4, §8 |
| Four HIGH gaps / folklore register / six-verb matrix | `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §5, §7, §10.1 |
| 457 recommendations / 315 HIGH / 22 conflicts / CERTIFIED | `future-stack/STACK-DECISION-REPORT.md` §1, §3, §6 |
| Stage 0/1/2 stack, D3 substitutions, D4 bans | `future-stack/reviews/RECONCILIATION-ADR.md` §D1–D4 |
| 20 actions, 9 conflict resolutions, 4/12-week view | `governance/ACTION-ROADMAP.md` §2–§4 |
| Johari P0/P1/P2, known/unknown/unknown-unknown | `governance/JOHARI-ANALYSIS.md` §1–§3 |
| Stage-0 commands and exclusions | `governance/next-steps/02-stage0-bootstrap.md` §3, §5, §6 |
| Evidence-gate verdicts, controls, MVP | `governance/next-steps/03-evidence-gate.md` §0–§2 |
| Canon schema, dedup, ETL | `governance/next-steps/04-canon-pipeline.md` §0–§6 |
| Invention patterns, 100× rule, kill criteria | `governance/next-steps/05-invention-programme.md` §1–§5 |
| User test protocol | `governance/next-steps/06-user-testing.md` §2–§9 |
| Licence architecture and blockers | `governance/next-steps/07-licensing-plan.md` §1–§5 |
| SLOs, runbook, certification publishing | `governance/next-steps/08-evidence-slo.md` §1–§8 |
| Docs tree, findability, honest strips | `governance/next-steps/09-docs-structure.md` §2–§10 |
| Courses taken and rejected | `governance/next-steps/10-strategic-courses.md` |

---

## 10. Implementation handoff — how this bible becomes code

### 10.1 Repository layout after Wave 0/1

```
HUMANUXUI/
├── HUMANUXUI Vision.md / .docx      # CERTIFIED SOURCE — untouched in first commit
├── research/                        # CERTIFIED SOURCE
├── psychology-research/             # CERTIFIED SOURCE
├── future-stack/                    # CERTIFIED SOURCE (ADR = build plan)
├── governance/                      # strategy + plans (this bible's on-disk basis)
├── HUMANUXUI Vault/                 # Obsidian bible (strategy surface)
├── docs/
│   ├── decisions/                   # MADR 4.0.0 ADRs (0000, 0001 licensing, ...)
│   ├── generated/                   # rebuilt from canon; never hand-edit
│   └── start-here.md                # hand-written
├── evidence/
│   ├── manifest.json                # counts
│   ├── corrected-rows.json
│   ├── negative-controls.json
│   ├── config.json                  # 0.80 threshold, quarantine policy (ratify)
│   └── report.json / report.md      # gate output
├── fixtures/registry-snapshots/     # crossref / openalex / europepmc JSON
├── scripts/                         # portable plain scripts (no framework gate)
├── canon/                           # generated JSONL / SQLite 3.54.1 / Parquet
├── mkdocs.yml                       # Wave 1 only
├── justfile                         # Wave 1 only
└── LICENSES/                        # four verbatim SPDX texts
```

### 10.2 Data contracts for coders

- **Finding record:** stable ID (UUIDv5), `content_hash`, `source_cell_sha256`, claim, DOI/URL, confidence label + original label, replication status, six-verb tags, vision clause, design implication, audit verdict, `last-verified`.
- **Repo-entry record:** stable ID, owner/repo, canonical URL (after redirects), licence + `asset_class`, named mechanism, human-outcome tag, archived flag, last push.
- **Generated vs authoritative:** the 78 files are authoritative; `canon/`, `docs/generated/` and `MASTER-RESEARCH-TABLE.md` are derived and must be rebuildable byte-identically. Hand-edits to generated files are a gate failure.
- **Interface boundary:** the resolver is behind one interface; the offline snapshot stub and the live Crossref/OpenAlex/EPMC implementation are interchangeable without changing verdict shapes or tests.
- **Pin policy:** numbers verified 2026-11-29 are re-verified and pinned at adoption; snapshot skew uses the "vX — re-verify and pin at adoption" wording, never a single asserted version.

### 10.3 First code to write

1. `scripts/verify_structure.py` (parse tables, counts, banned strings, headers).
2. `scripts/compare_metadata.py` (title + author surnames + year; four verdicts).
3. `scripts/controls.py` (five fixtures, expected verdicts, negative control).
4. `scripts/spotcheck.py` (fixed seed PRs, rotating seed scheduled, ≥3/file).
5. `justfile` aggregating `verify:structure`, `verify:compare`, `verify:controls`, `verify:meta`, `verify`.
6. Bats meta-tests proving the gate exits non-zero on a corrupted fixture.
7. ADR-0000 and `docs/decisions/0001-licensing.md`.

---

## 11. Risk register, watch signals, banned courses

### 11.1 Top risks and watch signals

| Risk | Watch signal | Owner |
| --- | --- | --- |
| Version/ToS decay (Astro/Cloudflare, Deno, Bun, Electric, Vercel terms) | Quarterly re-verification report; licence or governance change | LM |
| Link rot / repository archival | Weekly sweep; two consecutive cron misses alert | LM |
| Licence conflicts across 1,566 repos + 332 tools | SPDX scan; `NOASSERTION` or source-available flags | LEG |
| Certification badge outruns evidence | Badge without date/sample; unsampled rows claimed verified | IA |
| Self-certification / author self-approval | Drill where author approves own work | IA |
| "Wow" claimed without measurement | Any 100×/"holy shit" claim lacking baseline + ceiling + re-audit | UL + IA |
| Premise untested | Founding claim repeated without a dedicated check | RC |
| No provenance | Any corpus edit without a checksum-gated commit | LM |

### 11.2 Courses explicitly not taken

Rebuild the corpus from scratch; prestige frameworks (Rust/Zig/Mojo/Bun/Deno as foundation, Next.js default); analytics at launch; day-one MDX/frontmatter codemod; SEO/AI harvesting or llms.txt-as-standard; reopening the 22 conflicts; WCAG 3/APCA as conformance gate; hosted proprietary SaaS layers; product shell before the evidence gate; Astro islands, backend, AI features or release automation before their named triggers; Open WebUI/Copilot-style review as flagged additions; CLA, auto-merge, both Dependabot and Renovate, self-certification; corpus DOI mint before archival copies.

### 11.3 The unmet demand

No research file proposes a single unseen-before interaction concept. The ADR declares the generative layer open. The bible schedules its commissioning at Wave 2 with kill criteria; it never answers "research more" as if that closed the demand.

---

## 12. Operating cadence

| Ceremony | When | Output |
| --- | --- | --- |
| Task-board review | Weekly | Assigned tasks, blockers, evidence links |
| Supervisor value check | After each fleet/deliverable | `supervisor-vision-check.md` update, ON_TRACK/NEEDS_WORK |
| Reviewer correctness gate | Before every gate | `reviewer-consistency.md` verdict with raw evidence |
| Architect ADR review | On conflict or change request | ADR amendment or recorded rejection |
| Evidence re-audit | ≥36 findings per cycle | Scores + date + sample + backlog diff |
| Watch-signal report | Weekly/monthly | Version, ToS, link, licence changes |
| Replication/watch review | Quarterly | Signed ADR + certification badge with date |

---

## 13. Amendment procedure (ADR five steps)

1. **Proposal** — name the decision being changed and why; cite the vision clause.
2. **Evidence** — attach the new verified source or failing gate output.
3. **Supervisor** — vision-alignment check (ON_TRACK / NEEDS_WORK).
4. **Reviewer** — independent correctness/coherence certification (CERTIFIED / NEEDS WORK).
5. **Record** — bump ADR version + date, update §D1/§D2/override index, move the displaced decision to §Alternatives, update this bible, and **never leave two live defaults**.

Hand-editing a superseded decision, or changing a certified corpus without a checksum-proven commit, is a gate failure.

---

## 14. Honesty statement

This bible is **planned, not proven**. It synthesises ten planning documents and three certified, sampled research programmes. There is no git repository, no code, no build, no user test, no measurement and no deployment for HUMANUXUI as of 2026-11-29. The only certified things are the three inherited judgements dated 2026-11-28/29, each with a named sample and backlog. The ADR is authoritative as a *plan*, not as a system. Licence guidance is engineering guidance, not legal advice. V1–V9, the 0.80 threshold, the six-verb vocabulary, quarantine-capping and the SLO targets are ratification items. The founder's "holy shit" demand remains **unmet and explicitly scheduled**, not claimed.

---

*End of bible. Maintain it as the single strategy surface: update here first, then mirror changes into the ADR and the on-disk governance files.*
