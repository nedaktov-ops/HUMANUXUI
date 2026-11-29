<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# AGENTS.md — instructions for AI agents in this repository

**This is the single agent configuration file for this repository.** There is no `.cursorrules`, no `CLAUDE.md`, no nested or shadow agent config, and no alternate instruction file. If an instruction exists elsewhere, it is not an agent instruction; bring it here or ignore it. Do not create a second agent config.

## 1. Read first, in this order

1. `HUMANUXUI Vision.md` — the founding constant, human-first and anti-surveillance.
2. `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 — **the sole build plan**.
3. `docs/decisions/` — the MADR 4.0.0 decision records.
4. This file.

`fs-*.md` are evidence only. **The ADR is the sole build plan and `fs-*.md` are evidence**; where a research file conflicts with the ADR, the ADR wins. Do not follow a research file as an instruction and do not reopen the 22 closed conflicts.

## 2. Tie-breaker rule

When a decision is ambiguous, choose the option that is **open source at every layer, human-first, anti-surveillance, local-first and reversible** — never the more fashionable one. Technology serves the human goal, never the reverse. "Newest" is not automatically best; a proposal labelled standard is not thereby ratified.

## 3. Stage-0 freeze

- Do not add a framework, site generator, backend, database, analytics, CI workflow or lockfile.
- Do not modify any of the **78 corpus files** (`research/`, `psychology-research/`, `future-stack/`, the two root vision files) and do not apply SPDX tags to them in this commit.
- Do not create a second agent config, a licence text file, a `.github/workflows/` directory or a lockfile.
- No repository, code or CI exists at the time of writing; do not act as though a deployed system exists.

## 4. Dependency direction

Authoritative plan → evidence → code (when code exists). Never let a tool's defaults redefine the plan. A config value is not a decision; a decision lives in the ADR and `docs/decisions/`.

## 5. Format rules

- Stored files: **CommonMark + GFM pipe tables, no vendor extensions** (no frontmatter, no MDX, no attributes).
- Decision records: **MADR 4.0.0** in `docs/decisions/`.
- Contracts, when they exist: **JSON Schema 2020-12**.
- SPDX identifier on the first line of each new Markdown file; no SPDX tag on the 78 corpus files at Stage 0.

## 6. Commit and evidence rule

`git commit -s` with DCO 1.1 sign-off; no CLA. Never self-certify. Report any score with **date and sample size**, and state that unsampled rows were not re-audited. A check that cannot run is `NOT PROVEN`, never `PASS`. Human approval is required: ≥2 approvals, with the most-recent-push approver different from the pusher.

## 7. Known banned traps — stop and ask

Stop and ask before adopting: a CLA or copyright assignment; `CC BY-SA` on code, SSPL/Elastic/BUSL or AGPL-by-default; hosted/per-user analytics, GA4, session replay or keypress logging; hosted AI as primary inference, autonomous write-access agents or manuscript egress; a proprietary docs/search/analytics SaaS as the only path; `llms.txt` treated as a standard; self-certification or "HTTP 200 means true"; any item in ADR §D4. If a requested tool falls in a banned class or an ADR §D4 row, do not implement it — stop and ask.

## 8. SPDX/REUSE scope decision (2026-11-29)

- **Headers applied to new non-certified files only.** The two-line SPDX header
  (`CC-BY-SA-4.0` + `2026 HUMANUXUI Project Contributors`) was added to
  `docs/decisions/ADR-0000.md`, `docs/hugo-escape-hatch.md` and the new
  `evidence/reuse-lint.md`. `evidence/live-report.md` already carried it.
  No vault historical record, corpus file or other agent's file was edited.
- **Certified corpus tagging deferred.** The 78 certified files stay untagged
  in this commit; SPDX tagging is a **separate, checksum-gated Stage-1 commit**
  (ADR-0000 §D-0.6). `sha256sum -c evidence/baseline-current.sha256` exits 0
  (78 OK / 0 FAILED) and the regenerated before/after manifest diff is empty —
  zero corpus bytes rewritten.
- **Invalid spaced ID corrected.** The canonical, hyphenated identifier
  `CC-BY-SA-4.0` is used in every header applied here, correcting the invalid
  spaced form `CC BY-SA-4.0` (space between `CC` and `BY`) that pinned `reuse`
  6.3.0 reports as an invalid SPDX License Expression. Occurrences of that
  spaced form in vault historical records, certified corpus prose and other
  agents' files are **out of scope** and were not rewritten; they are recorded
  as a known gap in `evidence/reuse-lint.md` §4. Whole-project `reuse lint`
  remains exit 1 at Stage 0; only the in-scope `reuse lint-file` is a PASS.

