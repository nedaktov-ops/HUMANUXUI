<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-GOV-FS-I4-CHANGELOG-20261129 -->

# Changelog

All notable changes to this project are recorded here. The format follows **Keep a Changelog 1.1.0**; the project does **not** declare Semantic Versioning here and this file is **not** a release record.

> **Report label:** `NOT PROVEN — advisory record, not a gate`. This file is **additive**: it transcribes committed milestones and their evidence pointers from records already in the vault; it does not run git, create a commit, verify a hash, advance a gate, or invent an entry. Hashes below are exactly as written in the cited sources. No `Added` item here should be read as an approval, a validated result, a conformance claim or a "wow" claim.

## [Unreleased]

### Added

- `docs/decisions/0002-stack-runtime.md` — descriptive MADR record of the as-built Python 3 stdlib + zero-dependency vanilla JS ESM stack; owner ratification slot EMPTY; displaced options preserved in `Alternatives`.
- `docs/decisions/0003-vision-clause-index.md` — V1–V9 **working** index pairing the two conflicting mappings already on disk; owner ratification slot EMPTY; no owner choice invented.
- `tools/fixtures/governance/vision_clause_lint.py` — Python stdlib checker over `docs/decisions/*.md`: reports an ADR that claims an owner ratification without a signed slot (exit `0` clean, `1` violations, `2` input error).
- `evidence/governance-status.md` — status index stating explicitly that V1–V9 and the canon vocabulary remain **UNRATIFIED**.

### Changed

- Nothing. No existing ADR, canonical vocabulary file, corpus file, lockfile, workflow or gate record was edited by this packet.

## [2026-11-29] — recorded committed milestones

Milestones are listed in the order evidenced by the cited records. Ordering is **transcribed**, not recomputed by this agent (no git command was run). Every row carries an evidence pointer that a reader can open; where a source records only a short hash, the short hash is kept rather than expanded by guesswork.

### Added

| Commit (as recorded) | Milestone (subject as recorded) | Evidence pointer |
| --- | --- | --- |
| `01c1f8e` | `chore(stage-0): bootstrap repo, governance and ADR-0000; 78 corpus files unchanged` — first commit, full hash `01c1f8e7d36066cd8b19dfd748e48384f2e4dac6`, DCO sign-off recorded | `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.1–§2.2; `HANDOFF-BUILD.md` row 5; `GATE-0-SIGNOFF.md` §"bootstrap commit" |
| `5b415a2` | `chore(stage-0): normalise psychology filenames to P01-P25; update cross-references` | `REVIEWER-FINAL-BUILD.md` §2.1; `SUPERVISOR-WAVE1.md` §3 |
| `1f83d58` | `chore(stage-0): add deterministic master-table generator; regenerate table` | `REVIEWER-FINAL-BUILD.md` §2.1; `SUPERVISOR-WAVE1.md` §3 |
| `854330d` | `feat(stage-1): evidence gate, canon schema, docs skeleton, watch and licence inventory; baseline re-anchored` — first appearance of `mkdocs.yml` | `REVIEWER-FINAL-BUILD.md` §2.1; `GATE-0-SIGNOFF.md` §"item #8" |
| `b660630` | `proof(stage-1): mkdocs strict build 89 pages, zero corpus rewrite` | `REVIEWER-FINAL-BUILD.md` §2.1; `evidence/build-strict.md` |
| `526ff39` | `documented single corpus typo correction` | `SUPERVISOR-ZERO-BUDGET.md` D-4; `GATE-STATUS.md` §"Source of truth" |
| `4cedb0b` | `exclude REUSE sidecars from 78-file corpus manifest; re-anchor baseline` | `SUPERVISOR-ZERO-BUDGET.md` D-4; `evidence/baseline-current.sha256` |
| `af299c6` | `feat(zero-budget): …` — first appearance of `canon/canon.sqlite` (Stage-1 derived rebuildable canon) | `GATE-0-SIGNOFF.md` §"item #8"; `GATE-STATUS.md` §6.3 |
| `99c4cd2` | Comparator fix + 40/40 sampled live re-audit | `HUMANUXUI Vault/40-OPERATIONS/OUTSTANDING-TASKS.md` §5; `evidence/comparator-fix.md`; `evidence/live-audit-36.md` |
| `02e1bf2` | `ci(mirror): durable GitHub Actions mirror to Codeberg via repository secret` — full hash `02e1bf21f01725c96c181c42d554b5db53666c34` | `GATE-STATUS.md` §10; `OWNER-DECISIONS.md` §"Workflow provenance"; `REVIEWER-AUTO-MIRROR.md` |
| `934c92a` | Three unvalidated prototypes + three original tools (construction exception) | `OUTSTANDING-TASKS.md` §5; `evidence/prototype-check.json`; `evidence/axe-smoke.md` |
| `37e5c86` | Integration P-1…P-3 (prototype checker, site checker, single `hux` CLI, fail-closed guards) | `OUTSTANDING-TASKS.md` §5; `REVIEWER-INTEGRATION.md` |
| `e296f2f` | Engine E-01…E-08 (five pure primitives, canon API, audit CLI, tokens, evidence map, tests) | `OUTSTANDING-TASKS.md` §5; `HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md` |
| `3d0a048` | `feat(enhancement): DOM adapters, runtime, local storage, CLI queries, 6 new primitives, privacy/outcome/token tools` — recorded HEAD at `OUTSTANDING-TASKS.md` read time (full hash `3d0a048ed431b7f8d4438e3678b80be0ba785f5a`) | `OUTSTANDING-TASKS.md` header and §5; `REVIEWER-ENHANCEMENT-FINAL.md` |
| `0aef1d4` | Later review HEAD recorded by the reverse-engineering reviewer | `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-REVERSE-ENGINEERING.md` header (`HEAD: 0aef1d4`) |
| `56c0102` | Later review HEAD recorded by the components reviewer | `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-COMPONENTS.md` header (`HEAD: 56c0102`) |

**Current HEAD:** this agent ran no git command and therefore did not read `HEAD`. The latest HEAD values **recorded in the cited documents** are `0aef1d4` (`REVIEWER-REVERSE-ENGINEERING.md`) and `56c0102` (`REVIEWER-COMPONENTS.md`), both dated 2026-11-29; the broader outstanding-work audit recorded `3d0a048` at its read time. These are cited as recorded observations, not re-verified state. Any reader wanting the live value should run a read-only `git rev-parse HEAD` themselves.

### Changed

- Nothing in this file changes a gate verdict. Gate truth quoted from the cited records remains: **GATE-0 GREEN (caveated)**, **GATE-1 NOT GREEN**, **GATE-2 blocked (0/6)**. Quoted, not re-certified.

### Fixed

- Nothing fixed by this packet; this is a record, not a code change.

## Source discipline

- Milestone subjects are copied from the cited vault records; where a source used `…`, the ellipsis is preserved rather than completed.
- No per-entry licence census, instrument permission, human session count, accessibility conformance, impressiveness measurement or gate result is claimed here.
- No commit, push, tag, credential, corpus byte, canonical vocabulary or existing ADR was touched by this change.
- This file does not replace GitHub Releases and is not a commit-log diff pasted as a changelog; it is a curated pointer list in Keep a Changelog shape.
