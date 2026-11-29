# HUMANUXUI — Future-Stack Decision Report

**Date:** 2026-11-29
**Status:** Final integration report. The decisions in this report are governed by `reviews/RECONCILIATION-ADR.md` v1.0 (Accepted — authoritative, 2026-11-29). Fleet certification: **FINAL GATE: CERTIFIED** (`reviews/reviewer-consistency.md`, final line).
**Author:** Final report author, HUMANUXUI future-stack programme. No new research was performed here; every number was recomputed from the files named below.

---

## 1. Executive summary

### What was asked

The initiator demanded a future-proof stack: "the latest technology and tools", "open source", "the best, most recent programming language and technology" — but the founding constant of `HUMANUXUI Vision.md` is that **outcomes are designed for humans first, with modern open-source technology serving that goal, never the reverse** (Vision lines 14, 16, 26). `future-stack/00-spec.md` translated this into a contract: every recommendation must be verified live on 2026-11-29, declare its current version and status, separate "best recent" from "best durable foundation for THIS project", name licence and governance, and mark pre-release or experimental items explicitly. The starting reality was stated plainly: **two certified Markdown corpora, no git repository, no code, no README, no LICENSE, no CI** (`00-spec.md` §12).

### What was delivered

| Deliverable | Result |
| --- | --- |
| Domain research | **26** domain-specialist files, `research/fs-01.md` … `fs-26.md`, each with the exact nine-column recommendation table and all six required sections |
| Recommendations | **457** counted recommendation rows (recomputed from the tables, not from agent self-reports) |
| Vision gate | `reviews/supervisor-vision-check.md`: **26 HIGH VALUE / 0 MEDIUM / 0 LOW / 0 OFF-VISION**, verdict ON_TRACK (conditional) |
| Consistency gate | `reviews/reviewer-consistency.md`: **22 conflicts** (3 foundation blockers, 9 substantive, 10 version/status), 12 overstatements, 10 unsupported assumptions, 12 factual risks, 0 structural defects — initially **NEEDS WORK** |
| Reconciliation | `reviews/RECONCILIATION-ADR.md` v1.0: one authoritative stack by stage, full conflict register D2, off-vision substitutions D3, 15 banned conflict classes D4 |
| Correction fleets | A **19-file** correction fleet applying the ADR override index (scope stated at `reviewer-consistency.md` "FINAL RE-REVIEW"), then a second **9-agent** close-out pass whose R-01…R-12 fixes are visible in the current file text (the "19+9" fleet composition comes from the programme brief; no single file counts the second pass) |
| Final certification | **FINAL GATE: CERTIFIED — all 22 conflicts closed, 0 blockers, 0 off-vision recommendations; one coherent day-one stack in `RECONCILIATION-ADR.md` §D1** |

### Headline numbers (counted from files)

- **26 research files · 457 recommendations · 30 files total** in `future-stack/`.
- Confidence by the leading label of the 457 recommendation cells: **315 HIGH · 129 MEDIUM · 13 LOW** (23 cells carry two labels, e.g. "HIGH (version) / MEDIUM (governance)"; counted by their leading label).
- **22 conflicts**: 3 foundation blockers (C-01 docs foundation, C-02 canonical forge, C-03 primary language), 9 substantive, 10 version/status nits — plus 3 candidates checked and dismissed as false positives.
- **12 residual defects** (R-01…R-12) after the first correction pass; R-01 was a newly introduced four-way pin contradiction, subsequently closed with snapshot-neutral adopt-time wording in `fs-09` r10/r11 and `fs-10` r4/r5.
- **2 off-vision recommendations** struck or substituted (supervisor §3A / ADR §D3): Open WebUI (fs-15 r4) and GitHub Copilot code review (fs-26 r13). Both confirmed closed.
- **15 banned conflict classes** carried forward unchanged (ADR §D4, from supervisor §3B).
- Inherited certified baselines this stack must protect: **1,566 verified repo entries at 96.4% relevance, 0 FAIL** (`research/FINAL-REPORT.md` §1, §7.3) and **627 findings / 625 unique DOIs, 154/154 re-verified at final certification** (`psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §1, §8.5).

### Final certification — stated exactly

> "FINAL GATE: CERTIFIED — all 22 conflicts closed, 0 blockers, 0 off-vision recommendations; one coherent day-one stack in RECONCILIATION-ADR.md §D1."
> — `reviews/reviewer-consistency.md`, final line

This is a certification of **decision coherence**, not of a built system. The one vision demand still explicitly unmet is the generative/"wow" interaction layer (§7 below); it is declared open, not claimed satisfied (ADR §D4 open conditions, Consequences).

---

## 2. Why a stack decision matters for THIS project

**This is not a generic "which framework in 2026" exercise.** The project's product is *verified, human-first knowledge*, and the stack decision is the bridge from two finished evidence corpora to a maintainable open-source project. Four pieces of context make that bridge unusually consequential:

1. **Two certified corpora already exist, and they are the whole asset.** `research/FINAL-REPORT.md` certifies 50 paths, 150 practices and 1,566 repo entries at 96.4% relevance accuracy with 0 FAIL and 70/70 live links plus 2/2 fake controls 404. `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` certifies 25 domains, 627 findings and 332 tools, closing at 154/154 re-verified sampled findings. Both certifications are dated 2026-11-28 and both were **sampled**, with named maintenance backlogs (FINAL-REPORT §8; PSYCHOLOGY-FINAL-REPORT §10.2). A stack that ignores this — that rebuilds from scratch, or treats the two reports as prose to be rewritten — destroys the asset. The reviewer's strongest finding is that the evidence-gate consensus (fs-05, fs-14, fs-20, fs-25, fs-26) is "genuinely strong and mutually consistent" and must be adopted unchanged (`reviewer-consistency.md` §1, §7).

2. **There is no git, code, README, LICENSE or CI today** (`00-spec.md` §12, restated in all 26 files). Every recommendation is therefore a *first-commit decision*, not a migration. That is why Stage 0 of the reconciled stack is bootstrap and licensing, and why the reviewer flagged `fs-05` r1's claim that the repo "is already a GitHub repo" as an overstatement (O-03) requiring rewrite. There is nothing to integrate with yet; the first decision becomes the default everyone inherits.

3. **The vision names GitHub and demands open source at every layer.** "An open source **GitHub** repo that is helping designers bring the newest technologies and open source tools to their projects" (Vision line 14) fixed the forge question (C-02) against fs-07's Codeberg-canonical preference. The same clause chain — open licence, foundation governance, no paid-only runtime, no surveillance — drove the two off-vision substitutions and the 15 banned conflict classes. Where a tool was fashionable but failed the test (Mojo, Bun as foundation, Vercel Hobby's AI-training clause, hosted AI inference, GA4/session replay, CLA copyright assignment), the fleet declined it explicitly.

4. **The known-unknown cluster is operationalisation, not discovery.** The supervisor of the psychology programme found the fleet "defensive over generative" (PSYCHOLOGY-FINAL-REPORT §8.1): excellent at naming what not to do, thin on "unseen-before" interactions. The future-stack supervisor likewise found that **no research file proposes a single unseen-before interaction concept** (`supervisor-vision-check.md` §6.1). The reconciliation ADR records this as the vision's sharpest unmet demand (§D4 open conditions, Consequences). In Johari terms: the gaps the team already knew about — dark-pattern detection, real assistive-technology testing, "calm" measurement, user-facing recommendation override, link rot, canonical-owner drift — are the **known unknowns that have now been operationalised** into concrete checks and tools (supervisor §5 gap-closure map). The remaining blind spot is the **unknown unknown of invention**: what a genuinely new, delightful human interaction looks like. The stack is built to protect the evidence while that invention is commissioned; it does not pretend to have invented it.

---

## 3. Fleet architecture and method

### 3.1 Method, in order

1. **Shared contract.** `00-spec.md` fixed the vision, the reality, the output contract (scope paragraph; exact nine-column recommendations table; "do not use / retire"; adoption path; "what would break this"; honesty notes) and the currency rule (verify live on 2026-11-29).
2. **26 domain-specialist researchers**, each with a custom recipe, wrote one file and were forbidden to dump the whole catalogue into context. Every file starts from "two Markdown corpora, no git, no code, no README, no LICENSE, no CI".
3. **Supervisor vision check** (`supervisor-vision-check.md`): mission-alignment gatekeeper, default scepticism, scored VF / Currency Discipline / Coherence With Achievement. Result: 26 HIGH VALUE, ON_TRACK conditional. It found two off-vision recommendations (§3A) and three un-ratified integration splits (§6.3).
4. **Independent consistency review** (`reviewer-consistency.md` §1–§6): cross-file claim comparison, claim-vs-honesty-note comparison, structural check, and assumption check against the actual disk. Result: NEEDS WORK — 22 conflicts, of which 3 would break a builder who followed two reports at once.
5. **Reconciliation architect** (`RECONCILIATION-ADR.md` v1.0): adjudicated all 22 conflicts, defined the one coherent stack by stage (D1), closed the supervisor's two findings (D3), carried forward the banned classes (D4), and issued an exhaustive override index and correction instructions.
6. **Correction fleet of 19 files** applying exact `SUPERSEDED — see RECONCILIATION-ADR.md` notes and first-line banners, followed by a **second 9-agent close-out pass** landing R-01…R-12. The landed edits are visible in the current file text (e.g. fs-03 line 11 now "ADR-reconciled", fs-07 line 46 now "GitHub is canonical for tooling", fs-09/fs-10 now snapshot-neutral).
7. **Final certification.** The reviewer opened every corrected file, verified the override notes and the four-way pin fix, and appended the CERTIFIED line. The history is preserved honestly: certification was withheld twice — first for 22 conflicts, then for 12 residuals including a newly introduced contradiction — before being granted.

### 3.2 The 26 researchers (counts recomputed from the recommendations tables)

| # | File | Agent speciality (custom recipe) | Domain | Recs |
| ---: | --- | --- | --- | ---: |
| 1 | fs-01.md | F01 — architecture future-proofing; "boring, standard, replaceable core so the experience can be astonishing" | System architecture | 18 |
| 2 | fs-02.md | F02 — language-selection evaluator; anti-hype rule separating "best recent" from "best foundation" | Language choice | 15 |
| 3 | fs-03.md | F03 — frontend-architecture specialist; novelty ranked explicitly last | Frontend / rendering | 16 |
| 4 | fs-04.md | F04 — backend/runtime specialist; "no backend needed" as a legitimate answer | Runtime / backend | 18 |
| 5 | fs-05.md | F05 — automation specialist; gate must compare metadata to claim, never "HTTP 200 means true" | CI/CD evidence gate | 20 |
| 6 | fs-06.md | F06 — deployment specialist; "can be hosted on a €50 single-board computer" as a feature | Hosting / deployment | 15 |
| 7 | fs-07.md | F07 — git-workflow specialist; burden on maintainer/CI, not first-time contributor | Version control / contribution | 18 |
| 8 | fs-08.md | F08 — supply-chain security specialist; "proportionate provenance" | Supply chain | 19 |
| 9 | fs-09.md | F09 — defensive SecOps; no user-data scope, so DLP/PII controls deliberately out of scope | Security controls | 23 |
| 10 | fs-10.md | F10 — secure-SDLC specialist; LINDDUN to stop HUMANUXUI becoming a data collector | Secure SDLC | 18 |
| 11 | fs-11.md | F11 — docs-as-code specialist; measured all 47 corpus files before choosing a publisher | Docs-as-code | 17 |
| 12 | fs-12.md | F12 — knowledge-data specialist; canon with stable IDs and one label per finding | KB data modelling / pipelines | 16 |
| 13 | fs-13.md | F13 — local-first data specialist; declared pro-local bias, "no database needed yet" | Local-first / embedded data | 15 |
| 14 | fs-14.md | F14 — agent-interoperability researcher (domain per supervisor §2) | Agent interoperability | 19 |
| 15 | fs-15.md | F15 — human-first AI-architecture specialist; no cloud account, no silent decision | AI tooling | 20 |
| 16 | fs-16.md | F16 — agent-discovery specialist; "discoverable ≠ harvestable" | Agent discovery / crawler policy | 19 |
| 17 | fs-17.md | F17 — accessibility gatekeeper; "automated = smoke test, never proof" | Accessibility tooling | 17 |
| 18 | fs-18.md | F18 — design-token/component researcher (domain per supervisor §2) | Tokens / components | 17 |
| 19 | fs-19.md | F19 — performance/sustainability specialist; enforceable budgets, no visitor tracking | Performance / sustainability | 17 |
| 20 | fs-20.md | F20 — testing specialist; "default to finding what is untested"; tests protect evidence claims | Testing stack | 19 |
| 21 | fs-21.md | F21 — reproducibility specialist; proportionate baseline, Nix/Bazel opt-in | Reproducible dev environments | 20 |
| 22 | fs-22.md | F22 — decision governance; V1–V9 clause index and `human-outcome-test` | ADR / governance | 18 |
| 23 | fs-23.md | F23 — open-source governance specialist; three-lane licence architecture, DCO not CLA | Licensing / governance | 21 |
| 24 | fs-24.md | F24 — privacy specialist, DPO stance; default-off, aggregate-by-design, no session replay | Privacy measurement | 15 |
| 25 | fs-25.md | F25 — reliability specialist; 12 SLOs for evidence freshness, no self-certification | Long-term integrity | 14 |
| 26 | fs-26.md | F26 — review-and-quality-gate specialist; author independence encoded in branch protection | Review gates | 13 |
| | | | **TOTAL** | **457** |

All 26 tables use the exact nine canonical columns and contiguous numbering 1..N (verified programmatically). The reviewer found **0 structural defects**; min 13 (fs-26), max 23 (fs-09).

---

## 4. The certified corpus

### 4.1 Exact count and per-file table

**457 recommendations.** Counts and confidence labels below were recomputed by parsing each recommendations table by its canonical header and counting the last (Confidence) cell. A "mixed" cell carries two labels; the primary count uses the leading label.

| File | Domain | Recs | HIGH | MEDIUM | LOW |
| --- | --- | ---: | ---: | ---: | ---: |
| fs-01 | System architecture | 18 | 15 | 3 | 0 |
| fs-02 | Language choice | 15 | 8 | 6 | 1 |
| fs-03 | Frontend / rendering | 16 | 9 | 6 | 1 |
| fs-04 | Runtime / backend | 18 | 12 | 5 | 1 |
| fs-05 | CI/CD evidence gate | 20 | 14 | 6 | 0 |
| fs-06 | Hosting / deployment | 15 | 6 | 8 | 1 |
| fs-07 | Version control / contribution | 18 | 13 | 5 | 0 |
| fs-08 | Supply chain | 19 | 16 | 3 | 0 |
| fs-09 | Security controls | 23 | 18 | 5 | 0 |
| fs-10 | Secure SDLC | 18 | 15 | 2 | 1 |
| fs-11 | Docs-as-code | 17 | 12 | 5 | 0 |
| fs-12 | Knowledge-base canon | 16 | 11 | 4 | 1 |
| fs-13 | Local-first data | 15 | 9 | 6 | 0 |
| fs-14 | Agent interoperability | 19 | 11 | 7 | 1 |
| fs-15 | AI tooling | 20 | 10 | 10 | 0 |
| fs-16 | Agent discovery / crawler policy | 19 | 14 | 3 | 2 |
| fs-17 | Accessibility tooling | 17 | 12 | 4 | 1 |
| fs-18 | Tokens / components | 17 | 13 | 4 | 0 |
| fs-19 | Performance / sustainability | 17 | 12 | 5 | 0 |
| fs-20 | Testing stack | 19 | 13 | 6 | 0 |
| fs-21 | Reproducibility | 20 | 16 | 3 | 1 |
| fs-22 | ADR / governance | 18 | 11 | 5 | 2 |
| fs-23 | Licensing / governance | 21 | 16 | 5 | 0 |
| fs-24 | Privacy measurement | 15 | 7 | 8 | 0 |
| fs-25 | Long-term integrity | 14 | 10 | 4 | 0 |
| fs-26 | Review gates | 13 | 12 | 1 | 0 |
| | **TOTAL** | **457** | **315** | **129** | **13** |

### 4.2 What HIGH / MEDIUM / LOW mean here

The spec defines them (`00-spec.md` §34): **HIGH** = official source plus stable release; **MEDIUM** = official but pre-release/rapidly changing or context-dependent; **LOW** = early/experimental/single-source. The supervisor's Currency Discipline mean was 10.0/10 (§2), but the labels themselves carry important hedges:

- **The 13 LOW items are deliberate watch items, not shipped foundations**: Mojo as project language (fs-02 r9), Qwik 2 RC (fs-03 r14), Arweave (fs-06 r15), gitsign version (fs-08 r11), LINDDUN GO (fs-10 r2), Kuzu (fs-12 r13), APCA (fs-17 r16), WebMCP (fs-14 r17, fs-16 r18), Nix flakes (fs-21 r19), adr-tools and ISO/IEC/IEEE 42010 (fs-22 r6, r18). The reviewer explicitly calls these "models of honesty, not defects" (`reviewer-consistency.md` §3 note).
- **23 cells carry two labels** — e.g. fs-16 r18 "LOW (WebMCP) / MEDIUM (MCP)", fs-08 r11 "HIGH (SSH) / LOW (gitsign version)", fs-07 r17 "MEDIUM / HIGH". These are compound decisions; the ADR keeps the primary pin and the watch item in one sentence rather than pretending a single label covers both.
- **A label is not a licence or a truth claim.** Twelve overstatements were found where the table outran its own honesty note (reviewer §3): Pydantic's unverified MIT licence (O-01), SPDX 3.0 mislabelled ISO/IEC 5962:2021 (O-02), "already a GitHub repo" (O-03), PGlite "stable pre-1.0" (O-05), WASM 3.0 presented as a W3C Recommendation (O-08), "150M+ users claimed" in a version cell (O-12), and others. All were corrected by the ADR override index; the pattern was that **the honesty note already contained the correction — the table cell had not been updated to match it** (reviewer §6).

### 4.3 What was retired or excluded

All 26 files carry a "Do not use / retire" section. The exclusions fall into four groups:

1. **The 15 permanent banned conflict classes** (ADR §D4, incorporating supervisor §3B unchanged): Vercel Hobby's AI-training/arbitration clause (fs-06); GA4/adtech, session replay, per-user heatmaps, cookie walls and personal data in analytics `props` (fs-24); hosted AI APIs as primary inference, engagement analytics, webcam emotion inference, openwashed Llama 4/Gemma terms, autonomous write-access agents (fs-15); copyright-assignment CLAs, SSPL/Elastic/BUSL, Hippocratic-as-open-source, CC BY-SA on code, AGPL as default (fs-23); vendor-proprietary tool formats and closed hosted vector indexes (fs-14); Cloudflare AI Labyrinth, blanket AI-crawler blocks, robots.txt as enforcement, `llms-full.txt`, trusting UA strings (fs-16); closed paid-only link-monitor SaaS, HTTP-200-as-live, the ≥10-per-practice quota, single archival copies, self-certification (fs-25); axe/Lighthouse as dark-pattern or real-AT detectors, auto-merge on green, Crossref Metadata Plus, bare `curl -I` as authority (fs-05); Next.js as default, RSC for static content, closed site builders, WCAG 3 as conformance claim (fs-03); hosted docs/search SaaS, Docusaurus as default, MDX as default authoring (fs-11); Netlify old-free-tier budgeting, Cloudflare Pages as default, "IPFS = permanent", Arweave as only host (fs-06); Vercel Speed Insights, GA4 recipe, Sentry/Datadog RUM, LHCI `temporary-public-storage` (fs-19, flagged); proprietary token registry/Figma as only copy, `forced-color-adjust: none`, paid a11y SaaS as gate, Storybook 11 beta (fs-18); Cypress paid dashboard, cloud-only link/screenshot services that upload the corpus, `test.skip` (fs-20); hosted decision platforms as canonical record, GitHub Releases as only changelog, permanent `0.y.z`, lowercase `must` in normative docs (fs-22).

2. **Two off-vision recommendations struck/substituted** (D3): Open WebUI (fs-15 r4) and Copilot code review (fs-26 r13) — see §6.3.

3. **Rejected foundations retained only as alternatives** (ADR Alternatives): Astro as day-one publisher, Hugo as primary, Codeberg-canonical, clean TS 7 single version, Go/Python as primary implementation language, dual bots, and the two off-vision picks. Each is kept with its reason so reversal is cheap (ADR Amendment procedure step 5).

4. **Three false positives explicitly checked and dismissed** (reviewer §2 candidates; ADR "Rejected"): MCP 2026-07-28 vs 2025-11-25 (no live conflict — the older revision appears only as legacy), llms.txt proposal vs standard (every file calls it an informal proposal), and Vercel Hobby disqualification vs deployment recommendations (no file recommends Vercel as a host).

---

## 5. The ONE coherent stack (ADR §D1), by stage

### 5.1 Stage 0 — bootstrap, day one, no code yet

Everything here is agreed by all 26 files; it is the undisputed core.

- **Stored source of truth:** **CommonMark 0.31.2 + GFM 0.29 pipe tables** in **Git 2.56.1**, with **no vendor extensions in stored files**; **JSON Schema 2020-12** contracts; **MADR 4.0.0** ADRs in `docs/decisions/` (fs-01 r6, fs-11 r1/r10, fs-12 r3, fs-22 r1).
- **Licensing / governance:** code **Apache-2.0 or MIT**, prose **CC BY-SA-4.0**, data **CC0-1.0**; **DCO 1.1, no CLA**; **REUSE spec 3.3 / CLI 6.3.0** (fs-07 r9, fs-23 r6–r10, C-07).
- **Forge:** **GitHub primary** with Actions as enforcement substrate (Vision line 14; 8 of 26 reports depend on GitHub-native controls); **Codeberg as a git-level `git push --mirror` mirror only**; **Forgejo self-host as exit ramp**. "Canonical" is a social record in ADR-0001, with fs-07's governance warning attached (C-02).
- **Bootstrap sequence, in this order:** `git init` → README → LICENSE(S) → CONTRIBUTING → SECURITY → AGENTS.md → ADR-0000 → **commit both corpora unchanged**. **No framework, no site generator, no backend, no database before this exists.**
- **Publisher decided here, installed at first publish:** **MkDocs NG 1.11.3 + NG Material 9.8.2** — zero content rewrite of the 47-file, ~10,383-line, **5,604-pipe-line, zero-frontmatter** corpus; Node-free, offline search, built-in `llms.txt` and per-page Markdown twins (fs-11's measurement adopted as evidence for C-01).

**Why first:** the project currently has no home and no licence, and its value is the corpus. Ownership, provenance and reversibility must exist before any tool can be chosen without becoming the keeper of the data. The vision's tie-breaker (V9) and the psychology playbook's "whose goal?" test (P02 f7–f10, P07 f17–f18) are governance acts, not code acts.

### 5.2 Stage 1 — the evidence gate (strongest cross-file consensus; adopt unchanged)

- **One `just verify` command**; `just` 1.59.0 + `mise` 2026.11.14; GitHub Actions with SHA or workflow-lockfile-pinned actions (fs-05 r5/r6, fs-20, fs-21 r7/r14).
- **Resolver chain:** **Crossref → OpenAlex → Europe PMC/PubMed**. Compare **title + author surnames + year** against the in-file claim — **never "HTTP 200 means true"**. Mandatory **negative controls**; `NOT_FOUND` / `NO_MACHINE_ID` quarantined; **never fail open** (fs-05 §3, fs-26 G2/G3). The three real historical errors are the fixtures: P03 f9 false DOI, P18 f4 sepsis DOI, P19 f10/f11 "Fan & Chen" author string.
- **Relevance floor:** **≥80%** via `(PASS + 0.5 × WEAK) / total`; **independent re-auditor who is not the author**; **≥3-finding-per-file random spot-check**; "correction applied" is never proof (FINAL-REPORT §9.4, PSYCHOLOGY-FINAL-REPORT §11.2, fs-25 SLO-9/SLO-10, fs-26 G0/G3).
- **Derived rebuildable canon:** JSONL + **SQLite 3.54.1** (`@sqlite.org/sqlite-wasm@3.54.1-build1`, C-22), stable **UUIDv5** IDs (RFC 9562), **Parquet** snapshots; **Python 3.15.2 + Pydantic 2 + markdown-it-py** ETL (fs-12; Pydantic's licence claim withdrawn — verify before redistribution, O-01/F-01).
- **Supply-chain floor at first lockfile:** **CycloneDX 1.7** primary / **SPDX 3.0.1** export; **SLSA v1.2** Build L2 with the achieved level stated honestly (C-05/C-06); **Dependabot** default, **Renovate 45.4.0** only for multi-forge/grouped updates, **never both** (C-09).

**Why second:** the product is *verified claims*, and the three errors that the historical audits caught all passed author self-verification. If the gate is built after the site rather than before it, every later contribution can silently invalidate the certification the project exists to protect. This stage is the operationalisation of the known-unknown cluster named in §2.

### 5.3 Stage 2 — optional layers, each earned by a named trigger

| Layer | Decision | Named trigger | Sources |
| --- | --- | --- | --- |
| Docs publisher | MkDocs NG 1.11.3 + NG Material 9.8.2; static first, JS as progressive enhancement | First publication | fs-11 (C-01) |
| Interactive island site | **Astro 7.4.x**, optional only; **Hugo 0.170.1** as 10-year single-binary escape hatch | A real interactive-UI requirement, or a reversibility drill | fs-01, fs-04, fs-06 (C-01/C-19) |
| Site basics | **WCAG 2.2 AA** floor; axe-core 4.14.1 = smoke test only (~57%); real AT (NVDA 2026.3.1 / Orca 51.2 / VoiceOver via Guidepup) mandatory before any "accessible" claim; **APCA advisory only** | Any accessibility claim | fs-03, fs-17, fs-18 (C-12) |
| Discovery | `robots.txt` RFC 9309; Atom 1.0 RFC 4287; sitemap; `/llms.txt` **v2.1 as an informal proposal**; `.md` alternates; JSON-LD 1.1 + schema.org 30.1 | First public site | fs-14, fs-16 |
| JS/TS tooling | **TypeScript 7.0.x** on **Node 26.13.1 LTS**; `typescript@6.x` only as a transitive peer inside Astro/Vite; Vitest 5.1.2 / Playwright 1.65.1 | A real interactive island or shipped CLI | fs-02, fs-04, fs-20 (C-03/C-04) |
| Compiled helper | **Go 1.27.4** single binary — not the primary language | Measured profiler result: >2 s routine command | fs-01 r15 (reworded), fs-02, fs-04 |
| Local data / sync | None → Dexie / SQLite WASM 3.54.1-build1 + OPFS → Yjs 13.6.x or Automerge 3.5.0 → self-hosted Electric only if Postgres shapes are needed | User-visible interactive state / offline collaboration | fs-04, fs-13 (C-10/C-22) |
| Hosting | GitHub Pages primary; Caddy 2.11.9 self-host proof; Codeberg/GitLab mirrors | Publication; domain + DNS acquired as a Stage-1 prerequisite cost | fs-06 (A-02) |
| Agent access | **MCP 2026-07-28** stateless stdio server, read-only tools, `AGENTS.md`; WebMCP/A2A watch only | User demand for agent queries | fs-14, fs-15, fs-16 |
| AI features | Local Ollama / llama.cpp / GGUF, per-checkpoint Apache-2.0 verification, **OSAID 1.0** gate, **AG-UI approval events**, **MIT Llama Chat** as shipped reference; no hosted inference by default | A named human-first AI feature | fs-15 (D3) |
| Measurement | **None at launch**; if needed, self-hosted Plausible CE 3.2.2, opt-in Formbricks / LimeSurvey, aggregate-only | A named decision the metric informs | fs-19, fs-24 (C-20) |
| Long-term integrity | Software Heritage SWHIDs (ISO/IEC 18670:2025), local ArchiveBox / WARC (ISO 28500), freshness SLOs, signed tags, restic; **no self-certification** | Certification published at all | fs-25 |

**Why trigger-gated:** 26 reports each proposed a "default", and following two at once would break the project (that was the definition of the three foundation blockers). The vision's "no recycled recipes" clause (V5) and anti-surveillance constant (V2/V9) require that a server, an analytics script or an AI feature be *earned* by a named human outcome, not adopted because it is fashionable. This is also why C-20 (no backend vs server-dependent recommendations) was resolved as a **scope difference**, not a contradiction: fs-04/fs-13 scope to day-one value; the others scope to Stage 2+.

### 5.4 Deferred (no day-one decision)

- **OpenAPI contract:** publish **3.1.2** as day-one contract, **3.2.1** as a named watch item — but Stage 0 has no HTTP API, so the whole decision is deferred until a named external consumer appears (C-11; fs-04 r16, fs-14 r14 superseded).
- **Release automation:** the release-please vs semantic-release choice is deferred until a real package is published; the human-reviewed release PR (fs-05/fs-07) is preferred on reversibility grounds (C-16/C-21).
- **Codeberg-canonical, Nix/Bazel, Docusaurus, hosted docs SaaS, Starlight/MDX codemod, network-service model** — deferred or watch-only.

### 5.5 Rejected (do not adopt)

False positives checked and not live conflicts: MCP 2026-07-28 vs 2025-11-25; llms.txt proposal vs standard; Vercel Hobby disqualification vs deployment. Rejected as foundations: **Rust/Zig/Mojo/Bun/Deno "for prestige"** (fs-02 anti-hype rule), **Next.js as default**, **WCAG 3 as conformance target**, **APCA as gate**, **WASM 3.0 / WASI 0.3 as foundation**, **llms.txt as standard**, **hosted proprietary docs/search SaaS**, **cloud-only BaaS** (ADR "Rejected", §D4).

---

## 6. Conflict resolution story

### 6.1 The arc, with exact numbers

```
22 conflicts (3 foundation blockers · 9 substantive · 10 version/status)
   + 12 overstatements + 10 unsupported assumptions + 12 factual risks + 0 structural defects
        ↓  reconciliation ADR v1.0 adjudicates all 22; D3 closes 2 off-vision items
19-file correction fleet applies the override index and banners
        ↓  re-review: 16 conflicts closed, 4 partial, 2 NOT closed, 2/2 off-vision closed
        ↓  review finds 12 residuals R-01…R-12; R-01 is a NEW four-way pin contradiction
second 9-agent close-out pass lands the residuals in the actual file text
        ↓  final gate re-opens fs-09 r10/r11 and fs-10 r4/r5
12 residuals → R-01 closed → FINAL GATE: CERTIFIED
```

The reviewer never accepted a `SUPERSEDED` note at face value: it re-opened every corrected row, verified the exact note string and checked that substitutes landed in the actual recommendation cells (`reviewer-consistency.md` "Override-index verification"). The final gate line is the end of a two-step withhold, not a rubber stamp.

### 6.2 Before/after for the three foundation blockers

| Blocker | Before (incompatible claims) | After (ADR §D2) |
| --- | --- | --- |
| **C-01 docs foundation** | Four incompatible primaries: **Astro 7.4.13** (fs-01 r3/r4, fs-03 r1, fs-04 r1, fs-12 r15), **Hugo 0.170.1** as primary (fs-06 headline/r3), **MkDocs NG 1.11.3** primary with Starlight as "day-one alternative" (fs-11 r2/r6). Different runtimes (Node vs Python), different content preparation, different CI. Better evidenced: **fs-11**, the only file that measured the 47-file, 5,604-pipe-line, zero-frontmatter corpus. | **MkDocs NG 1.11.3 + NG Material 9.8.2** day-one publisher; **Astro 7.4.x** optional island site; **Hugo 0.170.1** escape hatch; **no Starlight/MDX codemod**. fs-03's "Choose X" rewritten as a conditional. Watch: a real interactive-UI requirement, or a failed reversibility drill. |
| **C-02 canonical forge** | **Codeberg-canonical, GitHub mirror-only** (fs-07 r2/r3, §3) vs **GitHub-primary with native security/CI/review** (fs-05, fs-06, fs-09, fs-10, fs-20, fs-22, fs-26). fs-07's choice would strand 8 of 26 reports' enforcement stack; the Vision names GitHub. fs-05 r1's "already a GitHub repo" was factually false (O-03). | **GitHub primary** + Actions; **Codeberg `git push --mirror` mirror**; **Forgejo exit ramp**; "canonical" recorded socially in ADR-0001 with fs-07's governance warning. fs-05 r1 rewritten as a future-state gate. Watch: GitHub ToS/AI-training change, or repo moved off GitHub. |
| **C-03 primary language** | **TypeScript 7.0.2 on Node 26 LTS** (fs-02) vs **Go for compiled tooling** (fs-01 r15) vs **Python-only for a "Python-scale corpus"** (fs-11 r2) vs **mixed TS 6/7 toolchain** (fs-04 r3). | **TypeScript 7.0.x on Node 26.13.1 LTS** for JS/TS tooling; **Python 3.15.2** for corpus ETL; **Go 1.27.4** conditional single-binary option; no Rust/Zig/Mojo/Bun/Deno for prestige. C-04 adds the coexistence sentence: pin `typescript@7.0.x` for our tool, allow `typescript@6.x` as a transitive peer inside Astro/Vite — a coexistence requirement, not a rollback bridge. |

### 6.3 The two off-vision substitutions (D3)

| File / rec | Before | After — confirmed closed in file text |
| --- | --- | --- |
| **fs-15 r4** | **Open WebUI v0.13.5** as shipped designer-facing reference UI. Licence is `NOASSERTION` — a source-available "Open WebUI License" with a branding-preservation clause (not OSI open source); v0.13.x agent/Tether features route through user-connected computers and hosted agents (data egress). | **llama.cpp's MIT-licensed Llama Chat** is the shipped reference (v1.1.0, voice messages, cancel control, Agent Trace); version cell states Open WebUI v0.13.5 is **not adopted**; Open WebUI retained only as a private, non-shipped study of approval UX with Tether/hosted agents disabled. Residual R-12 (adoption step 4 still defaulting to Open WebUI) was also corrected. |
| **fs-26 r13** | **GitHub Copilot code review** as an advisory ruleset: proprietary and paid, and it sends PR content — HUMANUXUI doctrine manuscript text — to a vendor. "Advisory" does not cure the egress. | Row struck and substituted with a **self-hosted local model** (Ollama/llama.cpp + GGUF), **never counted as an approving review**; Copilot appears only in "Do not use" and as a superseded record. Checkpoint licences must still pass OSAID 1.0. AI review never counts toward the two required human approvals. |

### 6.4 What the corrections did *not* do

The two substitutions are closed and the 22 conflicts are closed, but the re-review was explicit that flag-level tensions remain **allowed under spec §47** because their warnings are stated: GitHub Actions as proprietary SaaS with portable YAML/artifacts; Cloudflare/Netlify preview tiers (their AI-training terms were **not** re-verified — a recorded blind spot); gitsign unpinned; Sigstore's public Rekor log as published metadata; TruffleHog's live verification egress; Renovate's AGPL-3.0; MCP Registry preview; Ollama/OpenCode cloud features and OpenCode's shipped `*:* → allow` default; copyleft analytics servers; Figma/token registries. These are monitored at adoption, not superseded (ADR §D3 note, supervisor §3C).

---

## 7. Vision alignment

### 7.1 What the supervisor found

- **26/26 HIGH VALUE**, 0 MEDIUM, 0 LOW, 0 OFF-VISION files; mean VF ≈ 9.9, Currency Discipline = 10.0, Coherence With Achievement ≈ 9.3 (`supervisor-vision-check.md` §2). Verdict **ON_TRACK**, conditional on an integration pass.
- Every file reads the vision and both certified corpora, starts from the stated no-git reality, uses the exact nine-column table with ≥12 entries, separates "best recent" from "best durable foundation", and declines fashionable options (Mojo, Zig, Bun, Deno as foundations; Next.js as default; WCAG 3 as conformance target; WASM 3.0/WASI 0.3 as foundation; APCA as gate; llms.txt as standard).
- **Two individual off-vision recommendations** were found and are now closed (§6.3). The supervisor's post-correction closure note verifies both in the actual file text.
- **Banned conflict classes:** 15 classes (ADR §D4), covering 14 source files, carried forward as permanent exclusions. They are exclusions, not recommendations — they do not reduce the 457.
- **Gap-closure map (supervisor §5)** shows the known unknowns operationalised: canon de-duplication and stable IDs (fs-12), real AT testing for gap 41.3 (fs-17), "calm" measurement (fs-24 with an honest construct-validity caveat), link rot and DOI decay (fs-25's 12 SLOs), archived-repo drift (fs-05/fs-20/fs-25), and the evidence gate (fs-05/fs-20/fs-25/fs-26). One gap is only adjacent: **user-facing recommendation override (20.3)** — the specific control still has to be designed.

### 7.2 Where the vision remains unmet

The supervisor's sharpest finding stands in §6.1 and §7: **the generative / "wow" layer is almost entirely unmet.** "No research file proposes a single unseen-before interaction concept." fs-01 ("delight lives in swappable edges"), fs-14 (MCP Apps "wow" review) and fs-18 (tokens encode calm) describe *infrastructure for* delight, not delight. The psychology programme independently rates aesthetics/beauty and design-for-joy as HIGH-priority gaps (PSYCHOLOGY-FINAL-REPORT §10.1 #1–2) and calls for a *HUMANUXUI interaction patterns* document with testable concepts — *calm completion ritual, honest wait with real work, consent symmetry panel, blameless error recovery, competence-adaptive depth dial, sound-budget status language* (§11.4). The ADR's Consequences say it plainly: this stack makes the project **safe and durable, not yet "holy shit this is impressive"**.

Two supervisor conditions also remain open: ratify the **AI-training policy** with a named owner, date and artefact (natural home: `AGENTS.md` and ADR-0001; fs-16 correctly leaves "cite yes / train no" to the initiator), and **verify Cloudflare/Netlify ToS for AI-training clauses** before adopting any preview/mirror tier.

---

## 8. How this turns research into a buildable project — first 10 actions

Each action preserves the evidence gate and the human-first bar, and ties to a file or a certified psychology finding.

1. **Write ADR-0000 and ratify the V1–V9 clause index first** (`fs-22` r1/r5, `RECONCILIATION-ADR.md` §D1). Adopt MADR 4.0.0 full template plus the three local front-matter keys (`vision-clauses`, `human-outcome-test`, `supersedes`); require a `### Confirmation` section and a Decision Driver quoting a vision clause verbatim. This makes "design for humans first" checkable before any code (Vision V9; psychology §9 A/§9 C — claim register and mechanism-first discipline).
2. **Create the repo in the right order and place** (`fs-07` r2/r3, `fs-23`, C-02): GitHub primary with Actions, Codeberg as `git push --mirror`, Forgejo exit ramp; DCO 1.1 sign-off, no CLA; three-lane licence (code Apache-2.0/MIT, prose CC BY-SA-4.0, data CC0-1.0); REUSE 3.3 / CLI 6.3.0 headers. Commit the vision and both corpora **unchanged**; add `AGENTS.md` stating "never invent evidence; cite the source file" (`fs-14` r16). Path 49 (community governance) and path 07 (anti-surveillance) start here.
3. **Freeze the canonical format and the count manifest** (`fs-01` r6/r9, `fs-11` r1/r10, `fs-12` r3, `fs-20`): CommonMark 0.31.2 + GFM 0.29 pipe tables with no vendor extensions; JSON Schema 2020-12 row contracts; `evidence/manifest.json` holding the authoritative counts (1,566 repo entries, 151 tables, 627 findings, 625 DOIs, 154/154 re-verified). No frontmatter codemod on day one.
4. **Stand up the three day-one checks in one command** (`fs-20` Stage 0; `fs-05` r5, `fs-21` r7): `just verify` running (a) Markdown parse and count recomputation, (b) schema validation, (c) link checks with the two fake control URLs that must 404. No framework, no rendered site, no cloud dependency. A check that cannot run reports NOT PROVEN, never PASS.
5. **Build the real evidence gate before the site** (`fs-05` §3, `fs-26` G2/G3): Crossref → OpenAlex → Europe PMC/PubMed; compare title + author surnames + year; seed negative controls from the three historical errors — P03 f9's false DOI, P18 f4's sepsis DOI, P19 f10/f11's "Fan & Chen" string (PSYCHOLOGY-FINAL-REPORT §8.2, §8.4, §8.5). Fixed seed for PR regression, rotating seed for scheduled drift; `NOT_FOUND`/`NO_MACHINE_ID` quarantined; never fail open; ≥80% floor recomputed, never asserted.
6. **Encode independence in the forge, not in goodwill** (`fs-26` G0/G1; FINAL-REPORT §9.4 item 3): CODEOWNERS route `research/**` and `psychology-research/**` to named re-auditors; branch protection requires two approvals, code-owner review, approval of the most recent push by someone other than the pusher, stale-approval dismissal, no admin bypass; a second ruleset layers the same rule. Vale House rules ban the documented bad strings; `vale test --coverage` tests the rules themselves. AI review never counts as an approval (D3).
7. **Build the de-duplicated canon with one label per finding** (`fs-12` §3; PSYCHOLOGY-FINAL-REPORT §11.1–11.2): stable UUIDv5 `evidence_key`, one `canonical_owner` per domain, `duplicate_of` for aliases, closed confidence enum plus a preserved `source_confidence_label` and note (the `MEDIUM-HIGH → MEDIUM + note` rule), audit verdict enum, `last_verified` date. ETL: Python 3.15.2 + markdown-it-py + Pydantic 2 (re-verify Pydantic's licence — O-01). Path 01 and the psychology folklore register become typed records, not prose.
8. **Publish with zero rewrite and an honest accessibility floor** (`fs-11` r2/r3, `fs-06` r1/r3, `fs-17`): MkDocs NG 1.11.3 + NG Material 9.8.2, `mkdocs build --strict`, no CDN, no analytics; WCAG 2.2 AA target with an W3C-generated accessibility statement; axe-core as smoke test only (~57%); real AT matrix (NVDA 2026.3.1 / Orca 51.2 / VoiceOver via Guidepup) and manual keyboard/zoom passes before any "accessible" claim (paths 03 and 41.3; psychology §10.1 #4).
9. **Commission the missing generative layer before promising "wow"** (`supervisor-vision-check.md` §6.1–6.2; PSYCHOLOGY-FINAL-REPORT §11.4; `fs-01` r1): produce the *HUMANUXUI interaction patterns* document with concrete, testable concepts — calm completion ritual, honest wait with real work, consent symmetry panel, blameless error recovery, competence-adaptive depth dial, sound-budget status language. Ground each in certified findings (P03 f22 peak-end; P18 f1/f6/f14 error attribution; P09 f11–f12 expertise reversal; P16 f11/f20 sound budget; P17 f13–f15 consent symmetry). Test in-browser with PsychoPy/jsPsych/Gorilla or browser experiments; **do not claim validated until measured** (psychology §9 E). No file has done this; it is the vision's sharpest gap.
10. **Keep the certification fresh and the measurement at zero** (`fs-25` §3/SLO-1…SLO-12; `fs-24` Stage 1; `fs-19`): scheduled SWHID archival (ISO/IEC 18670:2025), local WARC/ArchiveBox copies, restic backups with restore drills, signed tags, dated badge with sample size and independent re-auditor. Ship with **zero analytics**; if measurement is ever justified, self-host Plausible CE 3.2.2, opt-in Formbricks/LimeSurvey with UMUX-Lite + SEQ plus a voluntary calm item, aggregate-only — never session replay, GA4, or personal data in `props` (paths 46/50; psychology §9 A.1 — ban engagement KPIs, measure calm/task success/dignity).

---

## 9. Risks and watch signals

### 9.1 Fast-moving versions and snapshot skew

Every version is a 2026-11-29 snapshot; the reviewers did not re-fetch any claim, and version-only drift is **not** evidence of a change in kind (ADR Amendment procedure step 1). Concrete skews already resolved by wording rather than by guessing a "current" version: Semgrep 1.186.0 vs 1.187.0 and CodeQL CLI 2.27.5 vs 2.27.6 (C-13/C-14 → "v1.x / v2.x — re-verify and pin at adoption"); Cosign 3.1.4 official / 3.1.6 Homebrew / 3.1.5 aggregator (C-08 → "v3.x — pin what you install"); Renovate 45.3.2 tracker / 45.1.0 releases / 45.4.0 corroborated (C-09); REUSE 6.2.0 vs 6.3.0 (C-07 → pin 6.3.0); scorecard-action 2.5.0 vs 2.6.0 (C-15 → pin 2.6.0). llms.txt changed to v2.1 on **2026-11-28, one day before verification**; mise ships calendar releases several times a week; Ollama, llama.cpp, promptfoo and the agent-UI packages move weekly. Watch signal: any pin more than one release behind its official source at adoption.

### 9.2 Standards versus proposals

The fleet was unusually disciplined about status, but the boundary is thin:

- **llms.txt v2.1** is an informal proposal by one author, not a standard; no vendor documents that publishing it causes citation; Google says no new machine-readable file is needed for AI Overviews (`fs-16` §1.1, honesty notes).
- **WebMCP** is a Chrome-origin-trial proposal explicitly "not on the W3C Standards Track", with a documented disagreement between Chrome's Declarative API docs and the `webmachinelearning/webmcp` README (`fs-14` r17, `fs-16` §1.1).
- **DTCG 2025.10** is a stable Final Community Group Report, **not** a W3C Recommendation; calling it "the W3C design token standard" would be inaccurate (`fs-18` r1).
- **WCAG 3.0** is a Working Draft on the Recommendation track with the contrast algorithm "yet to be determined"; **APCA** (`apca-w3` 0.1.9, beta, non-OSI Limited W3 License) is advisory only and must never be a conformance claim (`fs-17` r15/r16).
- **SPDX**: 3.0.1 is the current community spec, but **ISO/IEC 5962:2021 names 2.2.1** and Edition 2 is under publication — the earlier claim that SPDX 3.0 *is* ISO/IEC 5962:2021 was deleted (C-06). **SCI** is described by GSF as "ISO-recognised", but no ISO catalogue number was verified — claim only the GSF wording (`fs-19` r14). **WASM 3.0** is a spec release, not a confirmed W3C Recommendation (O-08/F-05).
- **IETF aipref / `__usage_ai-training` / Content Signals** are Internet-Drafts or vendor conventions; the individual training-token draft explicitly states it "has no formal standing in the IETF standards process"; robots.txt is a request, not enforcement (RFC 9309) (`fs-16`).

### 9.3 Vendor-governance changes

- **Astro**: MIT and OpenCollective-funded, but fs-04 reports the team joined **Cloudflare** in Jan 2026 (MEDIUM — confirm); watch Cloudflare licence/deployment changes (C-19).
- **Deno**: in a **Cloudflare** transition with explicitly limited long-term maintenance; "until October 2027" withdrawn; **not a sole runtime** (C-18). **Bun** acquired by **Anthropic** and rewritten from Zig to Rust in 1.4 — watch only, never foundation.
- **Electric** joined **Databricks/Neon** (2026-08-11); **Electric Cloud is winding down** with no published shutdown date; self-host the Apache-2.0 engine or avoid (fs-04 r18, fs-13 r9).
- **PGlite** is pre-1.0 and its maintainer's parent organisation changed; npm 0.6.1 vs GitHub "latest" 0.5.17 skew unexplained (C-10). **MkDocs NG** has a bus factor of 1 and support only "stated until at least 2028-12-31" by the maintainer; upstream Material for MkDocs is EOL 2027-05-05 — accepted with the Hugo escape hatch. **shadcn** shows "Built by shadcn at Vercel" and **Radix** shows WorkOS maintainer metadata; both are observations, not verified acquisitions.
- **GitHub** itself remains corporate-owned with AI-training/data-egress concerns; the Codeberg mirror and Forgejo exit ramp are the mitigation, watch GitHub ToS/AI-training changes (C-02). Cloudflare/Netlify preview-tier ToS were **not** re-verified for AI-training clauses — a recorded blind spot.

### 9.4 What would invalidate the stack

1. A material change to the Vision, especially V2 (anti-surveillance), V5 (no recycled recipes) or V9 (human-first tie-breaker) — the V1–V9 index must be re-ratified immediately (fs-22 watch signal).
2. GitHub changing ToS/AI-training terms, or the repo moving off GitHub — 8 of 26 reports' enforcement stack becomes inapplicable; Codeberg/Forgejo path must be exercised (C-02, A-08).
3. MkDocs NG crossing its 90-day-unmaintained threshold, or a real interactive-UI requirement appearing — the C-01 trigger would activate the Astro island site; a failed Astro↔Hugo reversibility drill invalidates the escape hatch.
4. A named external consumer requiring an OAS 3.2.x-only feature — the deferred OpenAPI decision would be reopened (C-11).
5. WCAG 3 reaching Recommendation with a changed conformance model, or EN 301 549/regional law adopting a different baseline (C-12, fs-17 §6).
6. Registries systematically disagreeing with primary text — the gate must report `NOT PROVEN` more often; that is a feature, and a signal to re-invest in human re-audit (fs-05 §6).
7. The ≥80% relevance floor failing on any new batch, or a certification badge outrunning its evidence — no ship claim until an independent re-auditor signs off (FINAL-REPORT §9.4; fs-25 SLO-10).
8. A required capability existing only in a hosted model with no acceptable local alternative — surface it as an explicit opt-in ADR, never add the dependency silently (fs-15 "What would break", whole-policy row).

---

## 10. Limitations

- **No build was executed.** No repository exists, no dependency was installed, no command in any adoption path has been run, no code was tested, and no gate was proven green. The reviewer's structural checks were `grep`/`awk` over Markdown; the supervisor's scores are mission-alignment judgements under a rubric, not measurements.
- **No user testing was performed.** No screen reader was driven, no page was rendered, no human participant was observed. fs-17 states this twice: no conformance claim is made for any artefact; a green automated run is the beginning of evidence, never the end.
- **No claim in this programme was independently re-researched by the reviewers.** The 26 researchers verified versions against live official sources on 2026-11-29; the supervisor judged alignment, currency discipline and coherence; the reviewer audited coherence and reopened corrected files, but states "No claim in this review was re-researched against a live external source" (`reviewer-consistency.md` §7 basis). The ADR likewise adjudicates existing evidence only. This report re-counts files; it re-verifies nothing.
- **The certified corpora remain sampled and dated.** 1,566 links were checked with 70 real fetches plus 2 fake controls; 154 of 627 findings were re-verified with roughly 473 unsampled; estimates of ~98% fleet-wide accuracy are estimates, not a census (FINAL-REPORT §8, PSYCHOLOGY-FINAL-REPORT §10.2).
- **Legal and governance observations are not legal advice.** fs-23 and fs-24 both state this explicitly; licence compatibility, database rights, consent and DSA/GDPR applicability are jurisdiction-dependent and need counsel.
- **This is evidence and decisions, not a shipped system.** The generative/"wow" layer is declared unmet, Cloudflare/Netlify ToS for AI-training clauses remain unverified, and the user-facing recommendation override (20.3) still has to be designed.

---

## 11. Full file index — everything in `/home/nedaktov/Desktop/HUMANUXUI/future-stack/` (30 files)

| # | File | One-line description |
| ---: | --- | --- |
| 1 | `00-spec.md` | Shared contract for the 26 researchers: vision, reality (no git/code/CI), exact nine-column output contract, confidence rubric and quality rules. |
| 2 | `research/fs-01.md` | System architecture: modular monolith, ports and adapters, static-first delivery, open formats, Git as source of truth, ADRs — 18 recs. |
| 3 | `research/fs-02.md` | Language choice: TS 7.0.2 on ECMA-2026/Node 26 LTS as foundation; Rust/Go/Gleam/Zig/Mojo/WASM/WASI as evidence-gated watch — 15 recs. |
| 4 | `research/fs-03.md` | Frontend/rendering: islands, zero-JS progressive enhancement, Web Components/Lit, WCAG 2.2 AA; Next.js/RSC declined — 16 recs. |
| 5 | `research/fs-04.md` | Runtime/backend: "no backend needed" Stage 0, Caddy self-hosting, SQLite/PGlite/CRDTs, sync only on trigger; edge/Bun/Deno/Electric flagged — 18 recs. |
| 6 | `research/fs-05.md` | CI/CD evidence gate: GitHub Actions, `just`/`mise`, Crossref/OpenAlex/PubMed resolvers, negative controls, fixed vs rotating seeds, concrete job designs — 20 recs. |
| 7 | `research/fs-06.md` | Hosting/deployment: GitHub Pages primary, Caddy/Podman Pi fallback, git-level Codeberg mirror, IPFS/Arweave archival; Vercel Hobby retired — 15 recs. |
| 8 | `research/fs-07.md` | Version control/contribution: trunk-based Git, Conventional Commits, DCO not CLA, SSH signing, PR templates, beginner path — 18 recs. |
| 9 | `research/fs-08.md` | Supply chain: CycloneDX/SPDX SBOMs, Syft/Grype/OSV, SLSA v1.2, keyless signing, Dependabot default, proportionate provenance — 19 recs. |
| 10 | `research/fs-09.md` | Security controls: forge-native secret scanning/push protection, CodeQL/Semgrep CE, licence inventory, zizmor, rulesets, least-privilege tokens — 23 recs. |
| 11 | `research/fs-10.md` | Secure SDLC: Threat Dragon and LINDDUN GO before code, ASVS L1, local-first SAST/SCA, reviewdog, ZAP for demo apps — 18 recs. |
| 12 | `research/fs-11.md` | Docs-as-code: measured 47-file/zero-frontmatter corpus; MkDocs NG + NG Material day one, Zensical/VitePress/Starlight/Docusaurus as alternatives — 17 recs. |
| 13 | `research/fs-12.md` | Knowledge-base canon: JSON/JSONL, JSON Schema 2020-12, UUIDv5 stable IDs, dedup and `duplicate_of`, DuckDB/Parquet/SQLite, concrete schema sketches — 16 recs. |
| 14 | `research/fs-13.md` | Local-first data: no database yet; Dexie, SQLite WASM + OPFS, PGlite, Yjs/Automerge, Electric self-hosted, open-format export — 15 recs. |
| 15 | `research/fs-14.md` | Agent interoperability: MCP 2026-07-28 stateless stdio, read-only tools, human-selected prompts, `AGENTS.md`, llms.txt as proposal, WebMCP/A2A watch — 19 recs. |
| 16 | `research/fs-15.md` | AI tooling: all inference local/on-device, Apache-2.0 per-checkpoint licensing, OSAID 1.0, AG-UI approval events; Open WebUI substituted with MIT Llama Chat — 20 recs. |
| 17 | `research/fs-16.md` | Agent discovery/crawler policy: standards-vs-proposals ledger, "discoverable ≠ harvestable", per-vendor crawler splits, robots.txt/Atom/JSON-LD, no honeypots — 19 recs. |
| 18 | `research/fs-17.md` | Accessibility tooling: axe ~57% smoke test, real AT via Guidepup/NVDA/Orca/VoiceOver, WCAG 2.2 AA only, APCA/WCAG 3 watch — 17 recs. |
| 19 | `research/fs-18.md` | Tokens/components: DTCG 2025.10, Style Dictionary + Terrazzo lint, Radix/Base UI + shadcn, OS preference wins via CSS media queries — 17 recs. |
| 20 | `research/fs-19.md` | Performance/sustainability: CWV/INP budgets enforced in CI, no visitor tracking, sharp/self-hosted fonts, SWDM v4/CO2.js/SCI/carbon.txt; RUM collectors flagged — 17 recs. |
| 21 | `research/fs-20.md` | Testing stack: tests protect evidence claims — certified-number manifest, negative controls, anti-surveillance assertion, "the gate itself is tested" — 19 recs. |
| 22 | `research/fs-21.md` | Reproducibility: proportionate baseline (Node LTS, Corepack, pnpm, mise, `just`), devcontainers, digest pins; Nix/Bazel explicitly opt-in — 20 recs. |
| 23 | `research/fs-22.md` | ADR/governance: MADR 4.0.0 template, V1–V9 vision-clause index, `human-outcome-test`, RFC gate, SemVer/Keep a Changelog/BCP 14 — 18 recs. |
| 24 | `research/fs-23.md` | Licensing/governance: three-lane licence architecture, SPDX/REUSE, DCO-only inbound, no CLA traps, DPG/FAIR attribution; not legal advice — 21 recs. |
| 25 | `research/fs-24.md` | Privacy measurement: DPO stance, default-off aggregate analytics, no session replay, consent only if necessary, UMUX-Lite/SEQ/GPC, Article 30 register — 15 recs. |
| 26 | `research/fs-25.md` | Long-term integrity: 12 freshness SLOs, SWHID/WARC/ArchiveBox/restic, "repo disappears" runbook, negative-control integrity, no self-certification — 14 recs. |
| 27 | `research/fs-26.md` | Review gates: PR templates, CODEOWNERS, author independence in branch protection, Vale/Danger lint, Crossref/OpenAlex/Europe PMC gate; Copilot substituted — 13 recs. |
| 28 | `reviews/supervisor-vision-check.md` | Vision-alignment gate: 26/26 HIGH VALUE, two off-vision findings, gap-closure map, missing coverage, conditional ON_TRACK verdict and closure note. |
| 29 | `reviews/reviewer-consistency.md` | Independent consistency audit: 22 conflicts, overstatements/assumptions/factual risks, final reconciliation, two re-reviews, final CERTIFIED gate line. |
| 30 | `reviews/RECONCILIATION-ADR.md` | Authoritative ADR v1.0: §D1 one stack by stage, §D2 all 22 resolutions, §D3 off-vision substitutions, §D4 banned classes, override index, amendment procedure. |

---

*Report basis: full read of the Vision, `00-spec.md`, both certified final reports, the supervisor review, the reviewer consistency review, the reconciliation ADR and all 26 research files. Recommendation, confidence and file counts were recomputed programmatically from the files' tables. No claim was re-verified against a live external source; no build, test or user study was performed.*
