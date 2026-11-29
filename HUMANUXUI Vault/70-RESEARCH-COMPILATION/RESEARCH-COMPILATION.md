<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 Ned Aktov -->

# HUMANUXUI — Compiled and Categorised Research

**Date:** 2026-11-29 · **Scope:** every saved file under `/home/nedaktov/Desktop/HUMANUXUI/` excluding `.git` — **942 files**.
**Method:** full tree inventory, then grouping by purpose. Groups are logical, not physical: a file has one primary group here even if it is referenced elsewhere. Counts are recomputed from disk, not remembered.

> **Important context:** the original human-attested gates were retired by owner decision on 2026-11-29. All quality statements below mean "evidence checks passed under the amended rules" — machine-generated, advisory evidence only, with a permanent **NO-HUMAN-EVIDENCE** limitation. No validity, accessibility, outcome or "wow" claim is made.

---

## At a glance

| # | Group | Primary location | Files | What it answers |
| ---: | --- | --- | ---: | --- |
| 0 | Founding constant and identity | root | ~12 | What the project is for; who owns it |
| 1 | UX/UI practice and tool research | `research/` | 30 | Which open-source tools implement good practice |
| 2 | Human psychology research | `psychology-research/` | 60 | How people think, feel, act, react, interact, behave |
| 3 | Future technology and stack | `future-stack/` | 62 | Which languages, hosting, security and standards to use |
| 4 | Link scans and component mining | `evidence/` | 182 | What GitHub repos actually contain and what was adopted |
| 5 | Quality gates, audits and evidence | `evidence/`, `future-stack/reviews/`, vault `40-OPERATIONS/` | 58+ | Was the work checked, and what was actually proven |
| 6 | Strategy, PACE, roles and agent teams | vault `40-OPERATIONS/`, `20-ROLES/`, `50-AGENT-TEAMS/`, `60-COMMAND/`, `governance/` | 58+24+7+6 | Who decides, in what order, with what authority |
| 7 | Machine-readable canon | `canon/` | 15 | Single source of truth for findings, repos and licences |
| 8 | Research embodied as code | `engine/`, `scripts/`, `tools/`, `labs/`, `examples/`, `prototypes/`, `tests/` | ~300 | How to use the research in a browser or terminal |
| 9 | Documentation and publishing | `docs/`, root site files | 26+ | How a person discovers and runs the work |
| 10 | Licensing, privacy and governance records | `LICENSES/`, `PRIVACY.md`, `privacy/`, `CITATION.cff`, `.reuse/dep5` | ~12 | What may be reused and what data is not collected |
| 11 | Invention and measurement planning | `invention/` | 13 | What "unseen-before" would mean and how it would be measured |
| 12 | Agent handoffs and trace records | vault `30-EVIDENCE/reviews/handoffs/` | 49 | Proof that each delegated task actually ran |

---

## Group 0 — Founding constant and identity

**Read first:** `HUMANUXUI Vision.md`.

The original brief: an open-source GitHub repo that helps designers use the newest technology while keeping outcomes designed for humans, not for data collection. Its demands: out-of-the-box thinking, no recycled recipes, 100x improvement, never repeating past mistakes, understanding what people dislike, challenging dogma, and "holy shit" results.

Supporting identity files: `HUMANUXUI Vision.docx` (unedited original wording), `README.md`, `AGENTS.md`, `CITATION.cff` (holder: Ned Aktov), `GOVERNANCE.md`, `CODE_OF_CONDUCT.md`, `CODEOWNERS`, `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`, `CHANGELOG.md`.

**Status:** active constraint. Every group below is judged against it.

---

## Group 1 — UX/UI practice and tool research

**Location:** `research/` — 15 Markdown files.

| File | Contents |
| --- | --- |
| `00-master-plan.md` | 50 practice paths, 3 best practices each, vision-derived standing rule |
| `paths-01-05.md` … `paths-46-50.md` | Ten researcher files, 151 practice tables, **1,566 verified repo entries** |
| `MASTER-RESEARCH-TABLE.md` | Generated concatenation of the ten files (2,820 lines) |
| `FINAL-REPORT.md` | Synthesis: 96.4% relevance accuracy, 0 FAIL, 70/70 sampled links live |
| `supervisor-audit.md` / `supervisor-reaudit.md` | First audit 71.0% FAIL → correction → independent re-audit 96.4% CERTIFIED |

**Key facts:** 1,566 tool entries; 47 tables deliberately short of 10 repos with honest notes; 112 WEAK entries remain as "open challenges".

---

## Group 2 — Human psychology research

**Location:** `psychology-research/` — 60 files (30 Markdown reports plus licence sidecars).

- 25 domain files, `P01`–`P25`, covering attention, decision-making, emotion, motivation, habits, social behaviour, persuasion, HCI, cognitive load, neuroscience, personality, neurodiversity, lifespan, culture, perception, sound/haptics, trust, errors, waiting, interruption, well-being, collaboration, play, narrative, anthropology.
- **627 findings**, **332 tools**, six-verb coverage (think/feel/act/react/interact/behave).
- `PSYCHOLOGY-FINAL-REPORT.md` — the main synthesis: folklore register, playbook, gaps.
- `supervisor-monitoring.md`, `auditor-verification.md`, `auditor-recertification.md` — 93.2% first audit → 154/154 re-verified final.

**Key facts:** the folklore register dismantled 7±2, dopamine-as-pleasure, 10% brain, universal colour psychology, growth-mindset overclaims, "21 days", digital natives, collective intelligence and more. This is the evidence base for "challenge dogma".

---

## Group 3 — Future technology and stack

**Location:** `future-stack/` — 62 files.

- `research/fs-01.md` … `fs-26.md` — 26 domain files, **457 recommendations** (315 HIGH / 129 MEDIUM / 13 LOW), 764 unique source URLs.
- `STACK-DECISION-REPORT.md` — synthesis and the one coherent staged stack.
- `reviews/RECONCILIATION-ADR.md` — authoritative build plan; 22 conflicts closed, 2 off-vision tools substituted.
- `reviews/supervisor-vision-check.md`, `reviews/reviewer-consistency.md` — 26/26 HIGH VALUE, FINAL GATE CERTIFIED.
- `00-spec.md` — output contract for the fleet.

**Key facts:** the chosen stack is deliberately boring — Python stdlib, vanilla JS ESM, plain files, free forge — because research found no free alternative that clearly beat it. This is the recorded "bicycle" decision.

---

## Group 4 — Link scans and component mining

**Location:** `evidence/` — 182 files.

| Sub-area | Files | What it holds |
| --- | ---: | --- |
| `component-analysis/` | 14 | 120 superior components from 1,109 GitHub links; 6 adopted with source URLs |
| `reverse-engineering/` | 14 | 137 innovations from 949 `research/` links, inspected from real GitHub content; 6 incorporated |
| `future-stack-analysis/` | 15 | 457-row disposition matrix, 6 link slices, 6 row-coverage reports, coverage reconciliation |
| Inventories | ~10 | GitHub link inventories, future-stack inventory, licence census, watch reports |
| Other evidence | ~40 | Build proofs, comparator fix, privacy checks, outcome samples, simulation fixtures |

**Key facts:** every link in both corpora was inventoried; every recommendation row has a disposition (implemented / partial / neglected / superseded / watch / do-not-adopt). Nothing was silently dropped.

---

## Group 5 — Quality gates, audits and evidence

**Where:** `future-stack/reviews/`, `evidence/`, vault `40-OPERATIONS/` (58 Markdown files).

- Three original audits: repo research 96.4%, psychology 154/154, future stack 22 conflicts closed.
- Post-build reviewer reports: `REVIEWER-FINAL-BUILD.md`, `REVIEWER-COMPONENTS.md`, `REVIEWER-MOONSHOT.md`, `REVIEWER-FUTURE-STACK-COMPLETE.md`, `REVIEWER-AMENDED-GATES.md`.
- `GATE-STATUS.md` §14 — **owner-amended policy**: human referee and five-volunteer requirements demolished; two-agent-type AI review; permanent NO-HUMAN-EVIDENCE limitation.
- `REVIEWER-AMENDED-GATES.md` final line — CERTIFIED-UNDER-AMENDED-RULES.

**Key fact:** assurance is explicitly lower than the original blueprint. Machine checks prove code-level behaviour, not human delight.

---

## Group 6 — Strategy, PACE, roles and agent teams

**Where:** vault `40-OPERATIONS/` (58), `20-ROLES/` (4), `50-AGENT-TEAMS/` (7), `60-COMMAND/` (6), `governance/next-steps/` (10).

- `JOHARI-ANALYSIS.md` — known knowns / known unknowns / unknown unknowns.
- `ACTION-ROADMAP.md`, `ENHANCEMENT-PLAN.md`, `MOONSHOT-BUILD-PLAN.md`, `OWNER-MANDATE.md`, `OWNER-DECISIONS*.md` — the sequenced work.
- `PACE-DECISION-FRAMEWORK.md` — Primary / Alternate / Contingency / Emergency, with D-001…D-044.
- `PM.md`, `SUPERVISOR.md`, `REVIEWER.md`, `FLEET.md`, `fleet.yaml`, `TASK-QUEUE.md` — the standing operating model.
- `BIBLE` at `10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` — the single strategy document.

**Key fact:** human-owner decisions are never delegated; agents execute and report, humans decide.

---

## Group 7 — Machine-readable canon

**Location:** `canon/` — 15 files.

| File | Rows | Role |
| --- | ---: | --- |
| `data/findings.jsonl` | 627 | Authoritative findings with confidence, replication, verdict, provenance |
| `data/repos.jsonl` | 1,566 | Authoritative repo entries with summary and mechanism |
| `data/licence-census.jsonl` | 1,566 | Derived licence overlay: 1,250 resolved, 316 UNKNOWN |
| `schemas/*.json` | 2 | JSON Schema 2020-12 contracts |
| `canon.sqlite`, `canon/data/*.jsonl` | — | Generated rebuildable canon |

**Key fact:** `repos.jsonl` still has 1,566 null licence fields; the census overlay supplies verified values without editing the corpus.

---

## Group 8 — Research embodied as code

**Where:** `engine/` (154 files), `scripts/` (72), `tools/` (55), `labs/` (15), `examples/`, `prototypes/`, `tests/`.

- **18 interaction primitives** in `engine/js/primitives/` — verified completion, honest progress, symmetric consent, blameless error, adaptive depth, attention protection, sound budget, wait quality, recovery guarantee, information scent, locale readiness, mergeable state, consent effect, consent gate, DNT signal, delta encoding, trusted pairing, one job.
- `engine/python/hux_engine/` — canon query API and CLI: `audit`, `findings`, `repos`, `find`, `stats`, `path`.
- `scripts/hux.py` — one entry point: `doctor`, `verify`, `build`, `status`, plus opt-in lanes.
- Specialised checkers: privacy, outcome, ledger, PWA, energy, content ID, offline audit, variance, inference readiness, transcript validation.
- `tools/mcp/server.py` — read-only stdio server over the canon.
- `labs/interaction-lab/` — the runnable lab, including `impressive.html` (one import, one job, verified save and exact-match undo).

**Key fact:** this is where research became something a person can operate. It remains code-level only.

---

## Group 9 — Documentation and publishing

**Where:** `docs/` (26), root `index.md`, `atom.xml`, `sitemap.xml`, `llms.txt`, `robots.txt`, `mkdocs.yml`.

- `docs/start-here.md` — honest status strip with score, date, sample caveat and failed historical gates.
- `docs/generated/` — rebuildable finders for 50 paths, 25 domains, 332 tools and the folklore register.
- `docs/decisions/` — ADR-0000, 0001–0005, all ratified by Ned Aktov on 2026-11-29.
- `docs/how-to/` — run the lab, self-host the site, reproduce a verified link.
- `docs/IMPRESSIVE-TARGET.md` — the founder's target translated into an observable action.

**Key fact:** the public site is a demo host and documentation front door, not the product.

---

## Group 10 — Licensing, privacy and governance records

**Where:** `LICENSES/`, `.reuse/dep5`, `CITATION.cff`, `PRIVACY.md`, `privacy/`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `DATA.md`, `ACCESSIBILITY.md`.

- REUSE 3.3 compliance: every file licensed (sidecars where inline headers were impossible).
- Copyright holder: **Ned Aktov**, by owner decision 4.
- `PRIVACY.md` and `privacy/processing-register.md`: no user data, no analytics, no transfers.
- `ACCESSIBILITY.md`: WCAG 2.2 AA as design floor, axe smoke only, real AT sessions NOT RUN, no conformance claim.

---

## Group 11 — Invention and measurement planning

**Location:** `invention/` — 13 files.

- `preregistrations/` — calm completion, honest wait, consent symmetry.
- `patterns/` — five implemented interaction patterns with finding IDs and negative controls.
- `briefs/` — G1 aesthetics, G2 joy, G3 clinical, G4 assistive technology.
- `BACKLOG.md` — three deferred patterns.

**Key fact:** all measurement fields remain empty. The M-05 refusal kit (`hux prereg`, `hux capture`, `hux claim-gate`) prevents anyone from filling them without real evidence.

---

## Group 12 — Agent handoffs and trace records

**Location:** vault `30-EVIDENCE/reviews/handoffs/` — 49 Markdown files.

Each record names the agent, deliverables, acceptance commands, raw output from a read-only re-run, status `PROVEN — implementation only`, `Cost: 0`, and the gate limitation. Prefixes: `W0`, `W1`, `C`, `E`, `R`, `X`, `ZB`, `U`, `N`, `M`, `FS`, `A`.

**Key fact:** no delegated task is counted as done without a file-backed handoff.

---

## Cross-cutting rules found throughout the research

1. **Evidence over assertion** — a check that cannot run is NOT PROVEN.
2. **No self-certification** — the author never approves their own work.
3. **PACE** — every material decision has Primary, Alternate, Contingency and Emergency lanes.
4. **Zero budget** — no paid tool, hosted service or recruitment spend was adopted.
5. **Open source at every layer** — permissive licences, no lock-in, no surveillance.
6. **Corpus integrity** — the 78 certified files stay byte-identical; derived data lives elsewhere.
7. **Reduced assurance** — the amended gates prove machine-level behaviour, never human outcomes.

---

## Where to start, depending on your question

| Question | Read |
| --- | --- |
| What are we trying to do? | Group 0, then the Bible |
| What tools exist for a practice? | Group 1, group 7 |
| Why does a design rule exist? | Group 2, group 11 |
| What should we build with? | Group 3, group 10 |
| Was the work actually checked? | Group 5, group 12 |
| Who decides what? | Group 6 |
| Show me something I can use | Group 8, group 9 |
| What is still not done? | Group 5 (NO-HUMAN-EVIDENCE), group 11 (empty measurement fields) |
