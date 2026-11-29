# N09 — Publishable knowledge structure for HUMANUXUI

**Role:** publishable-knowledge architect (next-step agent N09)
**Date:** 2026-11-29
**Status:** proposal. This document designs the human-facing surface of the project. It changes **no certified source file**: the three corpora, the two FINAL-REPORTs, the reconciliation ADR, the supervisor/auditor reports and all `fs-*.md` files stay byte-identical. Every path below is a nav rule, a generated index page, or a thin hand-written wrapper — never an edit to a certified table.

**Design target (stated once, used throughout):** a designer who has never seen this repo finds one verified practice, reads its named mechanism, and knows how much to trust it, **in under a minute**. That target is not a claim of success; it is the acceptance test in §9, which has never been run (JOHARI §3 "Research asset unusable without a product shell"; FINAL-REPORT §9 "test findability with 5–10 real designers").

---

## 1. Source constraints this design must respect

| Constraint | Source | Consequence for the docs tree |
| --- | --- | --- |
| CommonMark 0.31.2 + GFM pipe tables; **no vendor extensions in stored files**; zero frontmatter on day one | ADR-RC-000 §D1 Stage 0; fs-11 scope + Stage 1 | Day-one `docs/` contains plain `.md` only. No MDX, no admonitions, no per-page `title` frontmatter. |
| MkDocs NG 1.11.3 + NG Material 9.8.2 is the day-one publisher, chosen from measurement of a 47-file, 5,604-pipe-line, zero-frontmatter corpus | ADR C-01; fs-11 r1–r3 | Offline client-side search, `llms.txt` + per-page `.md` twins, GFM tables render natively. No hosted search, no CDN, no analytics. |
| Stage 2 imposes Diátaxis **through `nav:` before moving files**; every file in exactly one nav section; redirects on later moves | fs-11 adoption path Stage 2 | The tree in §3 is the *target*; the adoption order in §8 is nav-first, move-second. |
| The reconciliation ADR is the **single authoritative build plan**; all 26 `fs-*.md` are evidence, not instructions | ADR "AUTHORITATIVE RESOLUTION"; JOHARI known knowns | Docs must visually separate "build plan" from "evidence", with `SUPERSEDED — see RECONCILIATION-ADR.md` notes visible on superseded rows. |
| Certification must never outrun evidence: publish score + date + sample size + "unsampled not re-audited" | JOHARI §3; psych §11.2 item 9; research §9.4 item 6 | Every evidence page carries a generated status strip, not a bare "CERTIFIED" badge. |
| Filenames are inconsistent (`P01-cognitive-architecture`, `P12-neurodiversity`, `P02…P25`, `p16…`) | JOHARI known unknown | Normalise **at the display/slug layer** (nav titles + Stage-3 `title` frontmatter + redirects), not by renaming certified bytes. |
| `MASTER-RESEARCH-TABLE.md` is a static concatenation that silently desynchronises | JOHARI known unknown | Generate it from sources; never hand-edit; add it to the build's parity check. |

Reality check carried forward from ADR §D1 Stage 0: there is no git, no README, no CI today. §8 starts at Stage 0; nothing here assumes an existing site.

---

## 2. The organising idea

Three layers, strictly separated:

1. **Certified source** (read-only). The 50-path research files, the 25 psychology domain files, the two FINAL-REPORTs, the audits, the reconciliation ADR and the `fs-*.md` evidence files. Kept as-is.
2. **Generated views** (rebuildable from layer 1). Index pages, finder tables, certification strips, folklore register, gap list, `llms.txt`, `.md` twins, sitemap, the master-table regeneration. If a generated view disagrees with the source, the view is wrong and the build fails.
3. **Hand-written surface** (small, deliberately human). README, the one-page "start here", Diátaxis quadrant intros, the ADR authority landing page, the designer playbook entry points. These are the only pages a human edits for tone.

A designer should be able to enter at any of the three and reach a practice in one click. No layer may duplicate a certified number by hand.

---

## 3. Proposed `docs/` tree

Staged target (nav-first moves into these directories happen only after review, per fs-11 Stage 2; Stage 0 copies files preserving names and bytes):

```
docs/
├── index.md                          # H  project front door; 5-second test; links to start-here
├── start-here.md                     # H  the one-page designer flow (§7)
├── about.md                          # H  vision in one screen; tie-breaker rule; licence map
│
├── decisions/                        # H landings + G mirror; MADR 4.0.0 ADRs (ADR §D1 Stage 0)
│   ├── index.md                      # H  AUTHORITY BANNER: this folder decides; fs-*.md are evidence
│   ├── 0000-vision-and-constants.md  # H  founding constant, tie-breaker, DOCX provenance note
│   ├── 0001-canonical-forge.md       # H  "canonical" recorded socially; fs-07 governance warning
│   └── ADR-RC-000.md                 # G  generated mirror of the canonical RECONCILIATION-ADR.md
│
├── reference/                        # the certified corpus, browsable
│   ├── index.md                      # G  "look it up" hub: all three corpora + counts + cert strips
│   ├── paths/
│   │   ├── index.md                  # G  50-path finder (path → practice → source file + anchor)
│   │   ├── paths-01-05.md … paths-46-50.md   # S  unchanged sources; deep-linked by anchor
│   │   └── 00-master-plan.md         # S  unchanged shared specification
│   ├── psychology/
│   │   ├── index.md                  # G  25-domain finder (domain → findings/tools → source anchor)
│   │   ├── P01 … P25                 # S  unchanged sources; display titles normalised, slugs redirected
│   │   ├── verbs.md                  # G  six-verb cross-cut index (think/feel/act/react/interact/behave)
│   │   └── folklore.md               # G  folklore register generated from psych FINAL-REPORT §7
│   ├── tools/
│   │   └── index.md                  # G  332 tools derived from the tools tables, cross-linked to domains
│   ├── master-research-table.md      # G  regenerated from sources; never hand-edited
│   └── certification/
│       ├── research.md               # G  96.4% / 94.4% conservative / 0 FAIL / 2026-11-28 / sampled
│       ├── psychology.md             # G  154/154 re-verified / ~98% est. / unsampled not re-audited
│       └── stack.md                  # G  CERTIFIED / 22 conflicts closed / 2 off-vision substitutions
│
├── how-to/                           # H  task guides, one need per page
│   ├── find-a-practice.md            # H  the 60-second lookup, worked example
│   ├── read-a-repo-row.md            # H  the five columns; the "named mechanism" column; WEAK rows
│   ├── read-a-finding.md             # H  finding ID (P09-F11), DOI, confidence, caveat, audit verdict
│   ├── contribute-a-row.md           # H  primary source + mechanism + folklore status + vision clause
│   └── verify-a-corpus-change.md     # H  independent re-auditor, negative control, ≥80% floor
│
├── tutorials/                        # H  first-run walkthroughs
│   ├── first-look.md                 # H  from README to one verified mechanism
│   └── follow-one-path.md            # H  e.g. Path 03 → Path 41, end to end
│
├── explanation/                      # H  why-decisions; governance narrative
│   ├── methodology.md                # H  fleet architecture, two-stage gate, why audits exist
│   ├── authority-and-evidence.md     # H  why the ADR wins and fs-*.md are not instructions
│   ├── johari-analysis.md            # S  governance mirror (JOHARI-ANALYSIS.md, unchanged)
│   └── gaps-and-open-challenges.md   # G  honest short-count notes + four HIGH psych gaps + invention gap
│
├── evidence/                         # S/G  audits and research evidence, bannered
│   ├── research/
│   │   ├── supervisor-audit.md       # S  71.0%, FAIL — kept as historical evidence
│   │   ├── supervisor-reaudit.md     # S  96.4%, CERTIFIED
│   │   └── FINAL-REPORT.md           # S  file index = source of the paths finder
│   ├── psychology/
│   │   ├── supervisor-monitoring.md  # S
│   │   ├── auditor-verification.md   # S  93.2%, NEEDS WORK
│   │   ├── auditor-recertification.md# S  154/154, CERTIFIED
│   │   └── PSYCHOLOGY-FINAL-REPORT.md# S  file index = source of the domain finder
│   └── future-stack/
│       ├── fs-01.md … fs-26.md       # S  each carries SUPERSEDED / banner notes from ADR §Correction
│       ├── reviewer-consistency.md   # S  22 conflicts
│       └── supervisor-vision-check.md# S  two off-vision substitutions
│
└── _build/                           # ignored by git; generated only
    ├── llms.txt                      # G  AI discovery, from nav + generated indexes
    ├── sitemap.xml                   # G
    └── search-index/                 # G  offline Material search; no reader query leaves the machine
```

**Legend:** `S` = certified source, byte-identical, read-only · `G` = generated from `S` by the build · `H` = hand-written surface.

Two deliberate omissions: no `mkdocs.yml` in this proposal's scope beyond the `markdown_extensions: [tables, toc]` plus `nav:` that fs-11 Stage 1–2 specifies, and no `frontmatter` before Stage 3. Adding either early would break the zero-rewrite guarantee.

---

## 4. Exact README opening structure

The README must pass the 5-second test (fs-11 Stage 0): *what this is / why it matters / how to read it*. Use this opening verbatim in structure and order; only the counts and dates are regenerated when the corpus changes.

```markdown
# HUMANUXUI

**Human-first UX/UI practice and evidence for designers — open source, no surveillance, local control.**

> This is a certified **research corpus**, not a shipped product. The single build plan is
> [RECONCILIATION-ADR.md](future-stack/reviews/RECONCILIATION-ADR.md); the `fs-*.md` files are
> evidence, not instructions.

| Corpus | Status (score + date + sample) |
| --- | --- |
| Practice research | CERTIFIED 2026-11-28 — 96.4% (94.4% conservative), 0 FAIL; 1,566 repo entries sampled, not exhaustive |
| Psychology | CERTIFIED 2026-11-28 — 154/154 re-verified, ~98% estimated fleet-wide; ~473 findings unsampled |
| Future stack | CERTIFIED — 22 conflicts closed, 2 off-vision recommendations substituted |

## Start here

- **I need a practice or a tool** → [Practice finder](docs/reference/paths/index.md) — 50 paths, 150 best practices, 1,566 verified repos.
- **I need the evidence about how humans think, feel and dislike things** → [Psychology domains](docs/reference/psychology/index.md) — 25 domains, 627 findings, 332 tools.
- **I need to know what I can trust** → [Certification status](docs/reference/certification/index.md) — scores, dates, sample sizes, open gaps.
- **I need to build or contribute** → [Authoritative build plan](docs/decisions/index.md) — read the ADR, then the contribution rule.
- **I just want the 60-second tour** → [Start here](docs/start-here.md).

## What this is

The internet is increasingly optimised for AI to collect data. HUMANUXUI gathers the best
human-first UX/UI practices and the open-source tools that implement them, so a designer can
choose a verified mechanism instead of a recycled recipe. The tie-breaker when any decision is
ambiguous: *design for humans first, with modern open-source technology serving that goal —
never the reverse.*

## How to read a row

Every practice row names a concrete **mechanism** — an API, property, hook, CLI command, file
format or workflow — tied to a human outcome (calm, dignity, local control, reversibility, no
surveillance). A row without a mechanism is either an honestly labelled **WEAK** enabler or not
in the corpus. Short tables are deliberate: "only N verified relevant repos found — quota
intentionally not padded".

## Licensing

Code Apache-2.0 or MIT · prose CC BY-SA-4.0 · data CC0-1.0 · DCO 1.1, no CLA.
```

Why this order: the status block appears *before* any navigation so the reader cannot mistake a sampled judgement for a census; "Start here" offers four intent-based doors instead of a directory dump; "How to read a row" teaches the one column the audits actually scored (FINAL-REPORT §6).

---

## 5. Making 50 paths and 25 domains browsable without rewriting the corpus

### 5.1 The mechanism

Do **not** split the certified tables into 50 or 25 new files. Generate thin index pages that point into the existing files by anchor (`toc` extension supplies the slugs from each practice/domain heading):

- **Paths finder** (`reference/paths/index.md`) — generated from `research/FINAL-REPORT.md` §4 (50-path table) and §5 (per-file entry counts). Columns: `Path # | Path name | 3 practices (condensed) | Source file + anchor to the practice heading | Entries | Honest note | Cert strip`. One row per path, 50 rows; each row is one click to the unchanged table.
- **Domain finder** (`reference/psychology/index.md`) — generated from `PSYCHOLOGY-FINAL-REPORT.md` §4 (25 files, findings/tools counts) and §12 (index descriptions). Columns: `P01…P25 | Domain | Findings | Tools | Focus | Source file + anchor | Audit verdict`. Plus a six-verb cross-cut page and a generated folklore register from §7.
- **Tools index** — generated from each domain's tools table; cross-links back to the finding that justifies the tool. No tool appears without a source finding.
- **Practice/finding anchors** — MkDocs Material permalink-on-heading gives a stable URL for "41.3" or "P09 f11" without touching the row. Stable IDs planned in psych §11.1 (`P09-F11`) are added as *link targets in generated pages*, not rewritten into certified rows.
- **Gap/open-challenge pages** — generated from the honest short-count notes (47 short practice tables, 34 explicit notes), psych §10.1's four HIGH gaps, the dark-pattern-scanner / calm-metric / override / real-AT absences, and the ADR's declared generative/"wow" gap. Presented as *open work*, not defects.

### 5.2 What "without rewriting" means in practice

| Temptation | Why it fails | Allowed alternative |
| --- | --- | --- |
| Split `paths-01-05.md` into five per-path pages | Edits certified bytes; breaks the 1,566-entry count and both audits | Generated index + anchored deep links into the unchanged file |
| Add `title:` frontmatter to all 25 domain files on day one | Violates zero-frontmatter Stage 0/1 | Nav `title:` overrides now; Stage-3 codemod derives `title` from the first `#` heading (fs-11 Stage 3) |
| Rename `p16-…` → `P16-…` on disk | Breaks cross-references in certified files | Normalise display titles; add redirects for old slugs at the move step |
| Hand-maintain `MASTER-RESEARCH-TABLE.md` | Silently desynchronises (2,821 vs 2,783 source lines) | Regenerate from sources; parity check in the build |
| Copy corrected numbers into a hand-written README | Badge outruns evidence | Generate the status strip from audit files with score + date + sample |

The corpus-level numbers (1,566 / 96.4% / 154/154 / 627 / 332 / 457) are quoted **from** the reports, never re-derived in docs prose.

---

## 6. Presenting the ADR and governance files

### 6.1 ADR — the authority layer

`docs/decisions/index.md` is hand-written and opens with an unmissable banner:

> **This is the build plan.** `ADR-RC-000` (RECONCILIATION-ADR.md v1.0, 2026-11-29) is the single authoritative resolution. Where any `fs-*.md` conflicts, this ADR wins. A builder reads this document only; the 26 research files are evidence.

Below it: the override index (fs-01…fs-26 with superseded rec numbers), the conflict register C-01…C-22 as a generated table, the D3 off-vision substitutions (Open WebUI → MIT Llama Chat; Copilot review → delete or self-hosted local model), the D4 banned-class list, and the amendment procedure (evidence → independent reviewer → vision check → record → reversibility). The canonical ADR stays in `future-stack/reviews/`; `docs/decisions/ADR-RC-000.md` is a **generated mirror** so a reader never has to leave `docs/`, and the mirror is checksum-checked against the source by the build.

Superseded `fs-*.md` pages are not hidden — they live under `evidence/` with the exact note `SUPERSEDED — see RECONCILIATION-ADR.md` at the start of the named recommendation cells, and banner-only clarifications (Stage 2+ opt-in, maintainer-stated dates) rendered as distinct callouts. A reader can see *what was rejected and why* (§Alternatives), which is the reversibility story.

### 6.2 Governance — the explanation layer

- `explanation/johari-analysis.md` is a mirror of the Johari/Rumsfeld analysis: known knowns (certified corpora, one ADR, zero-frontmatter measurement), known unknowns (Stage 0, filename drift, unsampled tail, no user testing), unknown unknowns (time-decay, invention gap, certification badge outrunning evidence).
- The two FINAL-REPORTs sit under `evidence/` as sources, not as prose to be re-told. Their status strips are generated; their file indexes become the navigation data for §5.
- Supervisor/auditor reports are presented in sequence with their verdicts **unchanged** — including the FAIL (71.0%), NEEDS WORK (93.2%) and the re-certifier's warning "Do not mistake 'all mandated fixes passed' for 'the corpus is error-free.'" This is the project's credibility: the docs must not sand off the failed gates.
- `explanation/authority-and-evidence.md` states the one rule a new contributor most needs: you may amend the ADR only through its amendment procedure; you may not amend a superseded `fs-*.md` row and claim it live.

---

## 7. One-page "start here" flow for a designer

`docs/start-here.md` — one screen, no scrolling to decide, target ≤60 seconds:

1. **(10 s) Check the promise and the honest status.** Read the three status strips at the top. Note the date and the word *sampled*.
2. **(10 s) Pick your door.** *Practice/tool* → Practice finder. *Why humans dislike X / is this folklore?* → Psychology domains or Folklore register. *What can I trust?* → Certification status. *Build/contribute?* → ADR.
3. **(15 s) Jump to one row.** From the finder, click the path or domain row to land on the exact practice heading or finding in the unchanged source file.
4. **(15 s) Read the mechanism, not the summary.** In a practice row read the **Contribution to HUMANUXUI vision** column (named mechanism + human outcome); in a psychology finding read the claim, DOI, confidence label and audit verdict. Ignore row numbers as rankings — they are audit identifiers.
5. **(10 s) Check the caveats.** Is the row WEAK / "enabler, not an implementation"? Does it carry an honest short-count note, an "ETHICAL WARNING ONLY" / "BACKGROUND LENS" label, or an `archived` flag? If so, that is a marked limitation — and often an open challenge.
6. **Done.** Copy the mechanism into your own context, or open one issue per row using the five-column template. Never present a short table as if it were padded.

Add one explicit reassurance: *if you cannot find a tool for a practice, that is a documented gap, not your search failure* — the corpus deliberately retired the ≥10-repos quota and records where no production-grade tool exists (dark-pattern scanner, calm metric, recommendation override, real AT testing).

---

## 8. Navigation, search and findability

- **`nav:` before moves.** Stage 2 adds a `nav:` grouping every one of the 47 (then full) files under Tutorials / How-to / Reference / Explanation. Acceptance: each file in exactly one section, zero orphan pages (fs-11 Stage 2). Only after review move files into the §3 directories and add redirects for old paths.
- **Intent-based entry, not directory-based.** README and `start-here.md` lead with *what the reader wants*, not with folder names. The Practice finder and Domain finder are the two workhorses.
- **Offline search only.** Material's client-side search indexes the rendered HTML locally; no DocSearch, no analytics, no CDN-only assets. A reader's query never reaches a vendor (ADR D4 banned classes; fs-11 r2/r3).
- **Agent-visible twins.** Generated `llms.txt` plus per-page `.md` alternates and `sitemap.xml` (ADR §D1 Stage 2 Discovery; `llms.txt` labelled an informal proposal v2.1, never a standard or CI gate).
- **Certification strip on every evidence page** with score + date + sample size + unsampled caveat, generated from the audit files. No bare badge.
- **Deep links.** Heading permalinks for practices and findings; stable-ID link targets for generated views; redirects for normalised slugs.
- **Findability test (the real gate).** Give 5–10 designers a specific finding (e.g. "P18 f6: feedback aimed at the self can reduce performance") and a specific repo row; measure time-to-locate and whether they read the mechanism rather than the summary. Target <60 s. This is JOHARI §3 and FINAL-REPORT §9's untested requirement; it is **not proven yet** and must not be claimed until run.
- **Build evidence, not assertion.** `mkdocs build --strict` exits 0; HTML page count equals source count; a script counts identical pipe-table rows in source and rendered HTML (fs-11 Stage 1); lychee runs on a schedule with caching (not every commit) to avoid GitHub rate-limit false failures (fs-11 Stage 4); no internal-link errors.

---

## 9. Generated vs hand-written — one table

| Artifact | Source of truth | Mode | Regeneration trigger |
| --- | --- | --- | --- |
| Practice finder (50 rows) | `research/FINAL-REPORT.md` §4/§5, `00-master-plan.md` | G | Any change to research corpus or report |
| Domain finder (25 rows), verbs page, folklore register | `PSYCHOLOGY-FINAL-REPORT.md` §4/§5/§7/§12 | G | Any change to psychology corpus or report |
| Tools index (332) | Domain tools tables | G | Tools table edit |
| Certification strips | Both audits + re-certification | G | Audit/verdict change |
| Gap / open-challenge page | Honest notes, §10 gaps, ADR open conditions | G | Corpus or ADR change |
| `MASTER-RESEARCH-TABLE.md` | Ten `paths-*.md` files | G (parity-checked) | Any research file edit |
| `llms.txt`, sitemap, `.md` twins, search index | nav + generated pages | G | Every build |
| ADR mirror in `docs/decisions/` | `RECONCILIATION-ADR.md` | G (checksum-checked) | ADR amendment |
| README, `index.md`, `start-here.md`, quadrant intros, playbook entry pages | Human judgement | H | Editorial change only |
| ADR authority landing, `authority-and-evidence.md`, Johari mirror banner | ADR + governance files | H (S mirrors unchanged) | Editorial / ADR amendment |

Rule: if a number appears in an `H` page, it must be a link to a `G` page that carries the date and sample — not a literal.

---

## 10. Adoption sequence and acceptance gates

Mapped to ADR §D1 / fs-11 adoption path; each step ends with printed evidence and is reversible.

| Step | Action | Evidence before proceeding |
| --- | --- | --- |
| 0 | `git init`; README (§4), LICENSE(S), CONTRIBUTING, SECURITY, AGENTS.md, ADR-0000; copy corpora into `docs/` **unchanged** | `git status --short`; `find docs -name '*.md' \| wc -l` = expected count |
| 1 | MkDocs NG + NG Material; `markdown_extensions: [tables, toc]`; no `nav`, no frontmatter; build | `mkdocs build --strict` exits 0; HTML page count = source count; pipe-row parity |
| 2 | Add `nav:` Diátaxis grouping; then move files into §3 dirs with redirects | Every source file in exactly one nav section; zero orphans |
| 3 | Generate the two finders, tools index, cert strips, gaps page, `llms.txt` | Generated rows = counted sources (50 / 25 / 332); strip dates match audit files |
| 4 | Hand-write README/start-here/ADR-landing; run the designer findability test | ≥5 designers; median <60 s; report raw results, not a pass claim |
| 5 | Frontmatter codemod + JSON Schema 2020-12, `jsonschema`, lychee, pre-commit/CI, mike versions | 47/47 (then all) parse; schema exits 0; zero internal-link errors; negative-control fixture fails the gate |

Never combine steps. Never re-open C-01/C-02/C-03 or re-litigate the 22 conflicts (ADR §Consequences). Do not add an interactive Astro island, hosted analytics, DocSearch, MDX codemod, or a frontmatter requirement before the named triggers in ADR §D1 Stage 2 fire.

---

## 11. Open questions for the owner (not blockers)

1. Copy the canonical ADR into `docs/decisions/` as a generated mirror, or move the canonical file there as a Stage-0 act? This proposal recommends **mirror + checksum** to keep certified bytes untouched.
2. Confirm the licence/attribution fields for catalogued survey instruments (PANAS, SUS, PERMA, CSAT) before any starter kit is published (JOHARI known unknown); the docs tree can host the fields but cannot invent them.
3. Approve the <60 s findability test as a ship gate for the docs surface (currently a declared gap, not a pass).

---

## Bottom line

The corpus is already the asset; the missing product is the **door**. Add a nav grouping, two generated finders, honest certification strips and a one-page designer flow on top of byte-identical sources, and a designer can reach a verified mechanism in under a minute — while the ADR remains the single build plan and every failed gate stays visible as evidence.
