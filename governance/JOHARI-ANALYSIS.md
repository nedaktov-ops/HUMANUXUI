# HUMANUXUI — Johari / Rumsfeld Project Analysis

**Date:** 2026-11-29
**Scope:** all **78 files** in `/home/nedaktov/Desktop/HUMANUXUI/` and its subdirectories
**Framework:** known knowns · known unknowns · unknown unknowns
**Focus areas used** (none were enumerated in the request, so the project's own constants were used): human-first UX/UI doctrine; latest open-source technology; verified evidence integrity; readiness to become the open-source GitHub repo the vision demands.

> **Previous pass (47 files, before the future-stack programme):** the known-known cluster was the two certified corpora and the quality-gate process; the known-unknown cluster was operationalisation (no repo, no code, no metrics); the unknown-unknown cluster was decay of evidence and the absence of any measurement of human outcomes. That pass was delivered in conversation and is preserved here as the baseline. This document is the current, expanded pass.

---

## Inventory

| Area | Files | Content | Status |
| --- | ---: | --- | --- |
| Root | 2 | `HUMANUXUI Vision.md` (canonical), `HUMANUXUI Vision.docx` (original, unedited wording) | Founding constant |
| `research/` | 15 | 50 paths, 150 practices, 1,566 verified repo entries, master table, 2 audits, final report | Certified 96.4%, 0 FAIL |
| `psychology-research/` | 30 | 25 domains, 627 findings, 332 tools, 2 audits, final report | Certified 154/154 |
| `future-stack/` | 31 | Spec, 26 domain files (457 recommendations), supervisor, reviewer, authoritative ADR, final report | CERTIFIED, 22 conflicts closed |
| Repo scaffolding | — | No git, code, README, LICENSE, CI | Stage 0 not executed |

---

## 1. Known knowns — established, documented, verified

| Item | Where | Evidence | Management action |
| --- | --- | --- | --- |
| Founding vision | Root MD | Human-first, open-source GitHub repo, 100x, challenge dogma, technology as servant | Keep as tie-breaker; mark DOCX as historical source |
| Three certified corpora | Both FINAL-REPORTs, `STACK-DECISION-REPORT.md` | 1,566 entries @ 96.4%; 627 findings @ 154/154; 457 stack recommendations @ 315 HIGH / 129 MEDIUM / 13 LOW | Treat as the project's sole asset; never rewrite from scratch |
| One authoritative build plan | `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 | Resolves all 22 conflicts; 26 files explicitly subordinate to it | Builders follow the ADR only; fs-*.md are evidence, not instructions |
| Coherent staged stack | ADR §D1 | Stage 0 bootstrap → Stage 1 evidence gate → Stage 2 trigger-earned layers | Adopt as-is; do not re-litigate C-01/C-02/C-03 |
| Two off-vision tools struck | ADR §D3 | Open WebUI (fs-15 r4), Copilot review (fs-26 r13) substituted | Enforce as banned classes in contribution policy |
| Proven quality-gate pattern | All three audit pairs | Research 71% → 96.4%; psych 93.2% → 154/154; stack 22 conflicts → CERTIFIED (twice withheld) | Codify as permanent policy: independent auditor, negative controls, no self-certification |
| Concrete day-one checks | ADR §D1 Stage 1 | Crossref → OpenAlex → PubMed; title + author surnames + year matching; ≥80% floor; ≥3 random findings/file | This is the first code to write |
| Zero-frontmatter corpus measured | fs-11 | 47 files, 5,604 pipe-table lines, zero frontmatter → MkDocs NG chosen with no rewrite | Preserve the corpus unchanged through first commit |

---

## 2. Known unknowns — documented gaps

| Gap | Where | Why it matters | Action |
| --- | --- | --- | --- |
| No git repo, code, README, LICENSE, CI | Observed; ADR Stage 0 | Every decision is theoretical; the vision's "GitHub repo" does not exist | Execute Stage 0 exactly: `git init` → README → LICENSE(S) → CONTRIBUTING → SECURITY → AGENTS.md → ADR-0000 → commit corpora unchanged |
| Stack recommendations are decisions, not builds | `STACK-DECISION-REPORT.md` §10 | No tool installed, no build run, no site deployed | Build one thin end-to-end skeleton and verify before claiming anything |
| Version snapshots decay | fs-01…26 verified 2026-11-29 | TS 7.0.x, Node 26.13.1, MkDocs NG 1.11.3, Semgrep/CodeQL snapshots are perishable | Re-verify and pin at adoption; keep ADR snapshot-neutral wording |
| Standards vs proposals ambiguity | fs-14, fs-16, fs-08, fs-17, fs-18 | llms.txt v2.1, WebMCP, DTCG 2025.10, WCAG 3.0, APCA, SPDX-vs-ISO are not final standards | Keep labelled as watch/proposal; never make them CI gates |
| ~473 psychology findings unsampled; 112 WEAK research entries; 47 short tables | Psych §10.2; Research §8 | Certification was sampled; honest tail remains | Rolling re-audit ≥36 findings/cycle; publish short tables as open challenges |
| Four HIGH psychology gaps + generative/"wow" gap | Psych §10.1; Supervisor §6 | Fleet is defensive, not inventive — the vision's most demanded outcome is unmet | Commission aesthetics, joy, addiction, AT-depth research and an invention sprint |
| No user testing of the knowledge base itself | All reports | Designers and AT users have never been consulted | Test the repo/docs with 5–10 real designers and AT users before publishing as a resource |
| No "calm" metric; no dark-pattern scanner; no recommendation override; AT testing thin | Research §8 | Named gaps now converted into build tasks | Implement as first original contributions, not relabelled tools |
| Inconsistent filenames (`P01-cognitive-architecture`, `P12-neurodiversity`, `P02…P25`, `p16…`) | Observed | Scripts and DOI resolvers will miss files | Normalise to `P01…P25` / `fs-01…fs-26`; update cross-references |
| `MASTER-RESEARCH-TABLE.md` is a static concatenation | 2,821 lines vs 2,783 source lines | Editing sources silently desynchronises it | Generate from sources; never hand-edit |
| DOCX/MD wording divergence | Compared | "Verbatim" is true in substance only | Record transformation in provenance/CHANGELOG |
| Stale notes in prior corpus; 1,566 links checked one day | Research §8 items 6–13 | Trust erodes; link rot begins immediately | One maintenance pass plus scheduled resolver checks |
| Survey instrument licensing (PANAS, SUS, PERMA, CSAT) | fs-24, fs-23 | Tool catalogue records no licences; some instruments have commercial terms | Add licence/attribution fields before shipping starter kits |

---

## 3. Unknown unknowns — risks not yet visible

| Latent risk | Why invisible | Discovery method |
| --- | --- | --- |
| The invention gap is total | No file proposes a single unseen-before interaction concept; ADR declares it open | Run an invention sprint: three named patterns (calm completion, honest wait, consent symmetry), built and measured against task success/calm |
| "Latest" becomes abandoned | Deno→Cloudflare, Bun→Anthropic, Astro→Cloudflare, Electric→Databricks were caught; future shifts will not be | Quarterly watch-signal review per ADR §D2; SLOs for maintainer health and licence changes |
| GitHub Actions is proprietary SaaS | fs-05 flagged the tension with "open source at every layer"; no exit built | Keep CI as portable plain scripts + `just` so a self-hosted runner can execute them |
| Hidden licence conflicts across 1,566 catalogued repos | Only a handful of licences verified in fs-09 | Automated SPDX/REUSE scan of the catalogue before publishing starter kits |
| Subtle errors in unsampled rows | "Fan & Chen" error found only by random spot-check | Permanent ≥36-finding random spot-check per cycle; assume more exist |
| Following two reports at once breaks the build | 22 conflicts existed; 3 were blockers | ADR is the single builder entry point; enforce in CONTRIBUTING |
| Research asset unusable without a product shell | No site, no search, no navigation, no frontmatter | Build the MkDocs NG skeleton early; user-test findability of a specific finding |
| Founding premise untested | "Internet switching toward AI data collection" assumed, never measured | Commission a dedicated evidence check — challenging dogma includes challenging your own premise |
| Certification badge outruns evidence | Scores are sampled judgements, not censuses | Always publish score + date + sample size + "unsampled not re-audited" |
| No provenance or rollback | Still no git; a silent edit to any of 78 files is undetectable | Git is the only defence; Stage 0 is not cosmetic |

---

## Prioritised recommendations

**P0 — execute Stage 0 now (nothing else before this)**
1. `git init`, first commit with all 78 files unchanged; README, LICENSE(S) (Apache-2.0/MIT code, CC BY-SA-4.0 prose, CC0-1.0 data), CONTRIBUTING with DCO 1.1, SECURITY.md, AGENTS.md, ADR-0000.
2. Declare `RECONCILIATION-ADR.md` the sole build plan in README; state that fs-*.md are evidence.
3. Normalise filenames; add a script that regenerates `MASTER-RESEARCH-TABLE.md`.

**P1 — next cycle**
4. Implement the Stage 1 evidence gate (`just verify`): DOI/PMID resolver with metadata matching, negative controls, ≥80% rubric, independent reviewer, random spot-check — the project's first real code.
5. Publish the MkDocs NG skeleton with the corpus unchanged; user-test finding a specific repo/finding.
6. Add licence fields + SPDX scan for catalogued tools; add a watch-signal cron for versions and governance.
7. Roll the re-audit: ≥36 psychology findings/cycle; clear the research corpus maintenance backlog.

**P2 — build phase**
8. Commission the four HIGH psychology gaps and the invention sprint; measure the three named interaction patterns.
9. Build the missing original tools (dark-pattern lint, real-AT test protocol, calm instrument) rather than relabelling existing ones.
10. Quarterly replication/watch review; keep the certification gate on every phase.

---

## Bottom line

The known knowns are substantial and unusually well-audited: three certified corpora and one authoritative reconciled stack. The known unknowns have narrowed from "what technology should we use?" to "execute Stage 0 and commission the invention layer." The unknown unknowns remain concentrated in time-decay (versions, licences, links, vendor governance) and in the one thing no fleet has produced: an actually new, measured, human-first interaction that earns the founder's "holy shit" bar.
