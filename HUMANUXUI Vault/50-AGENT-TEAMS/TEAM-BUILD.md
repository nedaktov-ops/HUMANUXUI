<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Team Card — TEAM-BUILD (implementers)

> **Set:** `VAULT/50-AGENT-TEAMS/` · **Index:** [[TEAM-REGISTRY]] · **Invocation:** [[prompt-build|prompt-build.md]]
> **Authority:** [[HUMANUXUI-STRATEGY-BIBLE|bible]] §3.4 / §10; `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 §D1 (sole build plan); `40-OPERATIONS/CONSTRUCTION-PLAN.md` §2.
> **Status:** operating-role definition only. This card runs no gate and claims no gate green.

## Purpose

Turn an authorised packet into file-backed artefacts against the **single live build plan** — `RECONCILIATION-ADR.md` §D1 — and nothing else. TEAM-BUILD writes the smallest runnable thing that the named ADR trigger permits, preserves byte-level provenance of the 78 certified files, and hands raw acceptance output to [[TEAM-ASSURE]]. It does **not** re-research settled evidence, does not adjudicate conflicts ([[TEAM-GOVERN]] owns those), and never calls a gate, a measurement or a "wow"/"accessible"/"validated" claim green. Work under the construction exception (`40-OPERATIONS/CONSTRUCTION-EXCEPTION.md`, PACE D-032) is `UNVALIDATED PROTOTYPE — NOT A CLAIM` by construction.

## Standing PACE lanes

Source: [[PACE-DECISION-FRAMEWORK|PACE-DECISION-FRAMEWORK.md]] §1–§2; every lane change is logged there with date, reason and evidence. Invariants apply to **all** lanes: 78 files byte-identical in the first commit; no PASS without pasted raw output; no credentials read/printed/stored; no framework, site generator, backend, database, CI workflow or analytics before its named ADR trigger; 22 conflicts stay closed; ADR v1.0 is the sole build plan.

| Lane | TEAM-BUILD behaviour | Move to next lane when |
| --- | --- | --- |
| **Primary (P)** | Implement the exact allowlisted paths for packet `{TASK_ID}` from the ADR §D1 contract; run only the acceptance command; paste raw output into `{HANDOFF_PATH}` with `Cost: 0` and the honest limitation label. | Primary blocked by a verified external condition (tool absent, owner confirmation missing, input file absent). |
| **Alternate (A)** | Same outcome, different mechanism, no integrity trade-off — e.g. emit JSONL only, or standalone documented command instead of a `just` target; log the deferral and keep it reversible. | Alternate blocked or would weaken the evidence gate / add a banned class. |
| **Contingency (C)** | Degraded but safe — write guardrails and `NOT PROVEN` strips only; freeze corpus edits; no measurement, no badge, no gate advance. | Emergency condition appears (integrity failure, licence red-line, data egress, dignity violation). |
| **Emergency (E)** | Freeze all writes/pushes, quarantine affected artefacts, open a dated incident note in `40-OPERATIONS/`, notify the human owner; never self-resolve, never "fix forward". | Human owner authorises a recorded recovery plan. |

## Task intake

A TEAM-BUILD task is executable **only** when the PM/owner releases all of these; an incomplete intake is refused and recorded as `NOT PROVEN`, not guessed:

1. **Packet ID** — one of `W0-A01…W2-A13` (`40-OPERATIONS/PM-EXECUTION-BOARD.md` §2), `ZB-A01…ZB-A06` (`ZERO-BUDGET-PM-PLAN.md` §3.2), `C-01…C-07` (`CONSTRUCTION-PLAN.md` §2), or the current operating-manual task `T-2`.
2. **Named implementer role** (role code + human placeholder `[NAMED HUMAN — to be confirmed]` until confirmed — no person invented).
3. **Allowlisted file paths** and an explicit read-only corpus list (the 78 certified files).
4. **Governing build-plan section** (normally ADR §D1; construction work also cites the exception non-negotiables (a)–(g)).
5. **Exact acceptance command(s)** with a raw-output destination (`{HANDOFF_PATH}`), plus a Definition of Done.
6. **PACE lane** chosen and recorded, with rationale; a banned-class check confirming no trigger was crossed.

Intake source for the current manual: [[TEAM-REGISTRY]] (outstanding-ID ownership table).

## Output artefacts

- The allowlisted artefact files only (code, prototype, tool scaffold, template or vault record), each with an SPDX header where it is a new file.
- A dated handoff/proof note at `{HANDOFF_PATH}` containing: packet ID, role, chosen PACE lane, `Cost: 0` (or stated trade-off), the **verbatim** acceptance command output, exit codes, honest limitation label (`NOT PROVEN` / `UNVALIDATED PROTOTYPE — NOT A CLAIM` / `SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT` as applicable), and the file list.
- No verdict, no gate status, no certification badge. Raw output is evidence for [[TEAM-ASSURE]], not a pass claim by this team.

## Stop conditions

Stop work and escalate to [[TEAM-GOVERN]] / the owner if any of the following is requested or observed:

- any edit to a certified corpus file, or a zero-rewrite claim not measured against the re-anchored baseline (`4cedb0b`);
- a framework, site generator, backend, database, CI workflow, lockfile or analytics before its named ADR trigger;
- a credential, token, key or secret to read, print, store or hard-code;
- a measurement, score, participant session, "wow"/100×, "accessible", "validated" or certification claim on an unvalidated artefact;
- an instruction to run a gate, push/publish, or mark a gate green;
- an acceptance command that cannot run → report **NOT PROVEN** with the failure pasted, never PASS;
- a dignity violation, banned class or data egress → Emergency lane, freeze and notify.

## Members (role → file pointer)

| Member / role code | Remit in this team | File pointer |
| --- | --- | --- |
| Implementer (EE / LM / DP / UL-AT as assigned per packet) | Write allowlisted artefacts; paste raw acceptance output; observe exception labels | `20-ROLES/03-PROJECT-ARCHITECT.md` (coder contracts §Responsibilities 4); `40-OPERATIONS/CONSTRUCTION-PLAN.md` §2 (C-01…C-07) |
| PM (delivery intake, packet release) | Release packet IDs, owners, allowlists and handoff paths; record dispositions | `40-OPERATIONS/PM-EXECUTION-BOARD.md` §2; `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md` §3.2 |
| Build-plan contract (read-only for this team) | `RECONCILIATION-ADR.md` §D1 staged stack, §D4 banned classes, pin policy | `10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` §10.1–§10.3 |
| Provenance constraint (read-only) | 78-file byte-identical baseline; re-anchor at `4cedb0b` | `40-OPERATIONS/GATE-STATUS.md` §4 |
| Invocation prompt (paste-ready) | Exact sub-agent prompt with `{BRACES}` variables | `50-AGENT-TEAMS/prompt-build.md` |
| Gate boundary (read-only) | Gates are run only by `nedaktov-ops` after human confirmation | `20-ROLES/04-NEDAKTOV-OPS-CHARTER.md` |

**Handoff:** TEAM-BUILD → [[TEAM-ASSURE]] (value + correctness) → [[TEAM-GOVERN]] (decision record) → TEAM-BUILD, per bible §3.4. No team member approves their own artefact; AI review is advisory only.
