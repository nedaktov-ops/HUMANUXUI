<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Governance

**Status:** adopted decision-rights record. This file states who may decide; it does not claim a gate is green and it does not appoint any human. Unfilled human roles are the literal placeholder `[NAMED HUMAN - to be confirmed]`.

## 1. Authority order

When sources conflict, the first applicable line wins:

1. `HUMANUXUI Vision.md` — the founding constant (human-first, anti-surveillance, local control, reversibility, open source at every layer).
2. `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 — **the sole build plan**; all 22 closed conflicts stay closed.
3. `docs/decisions/` — MADR 4.0.0 decision records (`ADR-0000.md`, `0001-licensing.md`, …), in numeric order; a later record supersedes an earlier one only by explicit status change.
4. `AGENTS.md` — agent operating rules; role cards in `HUMANUXUI Vault/20-ROLES/`.
5. This file, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` and `docs/reviews/independence-policy.md`.

`future-stack/research/fs-*.md` are **evidence**, never instructions. A config value is not a decision; a decision lives in an ADR.

## 2. Decision rights

| Class | Decides | May not decide |
| --- | --- | --- |
| Owner (project principal, `nedaktov-ops` acting under the owner's authenticated authority) | Owner-only list in §4; ratification of ADRs; gate green with pasted raw output | — |
| Independent Auditor (`IA`) | Independent re-audit verdicts and signed annotations; independence caveat accepted at sign-off | Authoring the artefact it audits; approving its own work |
| Re-auditors (`@HUMANUXUI/re-auditors`) | Per-file spot-check verdicts; must differ from the author | Self-certification; accepting "correction applied" as proof |
| Maintainers (`@HUMANUXUI/maintainers`) | Merge mechanics, routine housekeeping within a ratified ADR | Licence changes, gate green, corpus certification, role binding |
| AI agents (any supervisor, reviewer or code agent) | Draft text, run deterministic checks, post advisory findings | Any human act: approval, DCO sign-off for a person, role binding, contact appointment, gate claim |

Every code/artefact produced by an agent remains **unvalidated by construction** until human ratification. A check that cannot run is `NOT PROVEN`, never `PASS`.

## 3. ADR procedure

1. **Propose** — write `docs/decisions/<NNNN>-<slug>.md` from the MADR 4.0.0 template, status `Proposed`, naming the context, decision, consequences, alternatives rejected and the trigger that would reopen it. Every new decision cites the authority line it sits under.
2. **Evidence** — attach the file-backed evidence the decision relies on; `fs-*.md` rows are cited as evidence, not followed as commands. Record date and sample size for any figure.
3. **Review** — independent review is advisory. Apply `docs/reviews/independence-policy.md`: the author of an ADR does not approve it; AI output never counts as an approval.
4. **Ratify** — only the owner moves status to `Accepted` and records the decision with a date. A decision without a dated, file-backed ratification did not happen.
5. **Supersede, never delete** — a replacement ADR sets the old record's status to `Superseded` and links to the new one. Rejected ADRs are kept. Breaking changes, licence changes and reopened conflicts require an ADR before the change lands.

The RECONCILIATION-ADR's five-step amendment procedure governs amendments to the build plan itself; version-only snapshot skew is not evidence of a change in kind.

## 4. Owner-only decisions

These may **not** be taken by an agent, a reviewer, a maintainer or an AI model:

- Licence choice or relicensing, any CLA, copyright assignment, or the holder string (`O-04`).
- Appointment, replacement or acceptance of the Independent Auditor, re-auditors, the conduct reporting contact, and any other named human role — and the acceptance (not waiver) of the IA independence caveat.
- Gate green, gate exception, certification, "validated" / "accessible" / "wow" claims, and any construction exception overriding a gate.
- Spending, hiring, recruitment, payment, credentials, tokens and secrets; mirror pushes and other authenticated actions.
- Certified-corpus changes (the 78-file baseline), master-table regeneration commits and any SPDX tagging of certified files — only by checksum-gated, reviewed commit.
- Storage backend state changes (e.g. the local synchronous storage default) and any hosted network service that would change the AGPL/privacy analysis.
- Adoption of a banned-class item (`CONTRIBUTING.md` §5; ADR §D4): stop and ask rather than adopting it.
- Binding the role codes in `CODEOWNERS` and `/.github/CODEOWNERS` to real forge teams.

## 5. Role codes, not invented people

`IA`, `PM`, `LM`, `LEG`, `EE`, `UL`/`AT`, `@HUMANUXUI/re-auditors` and `@HUMANUXUI/maintainers` are **role codes**. Where a human has not been named, the record uses the literal `[NAMED HUMAN - to be confirmed]`. No agent may fill a slot, invent a name, sign for a person, or treat a DCO self-sign-off as a human approval.

## 6. Evidence and gate discipline

This governance text is a record, not a gate. Gate truth is authoritative in `HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md`; nothing here advances GATE-0, GATE-1 or GATE-2. Raw output, negative controls and a named non-author human sign-off are required before any green claim; AI review is advisory throughout.
