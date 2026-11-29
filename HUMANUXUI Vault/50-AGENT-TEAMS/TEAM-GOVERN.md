<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Team Card — TEAM-GOVERN (architect · PM · operating identity)

> **Set:** `VAULT/50-AGENT-TEAMS/` · **Index:** [[TEAM-REGISTRY]] · **Invocation:** [[prompt-govern|prompt-govern.md]]
> **Authority:** [[HUMANUXUI-STRATEGY-BIBLE|bible]] §1.2 / §3.3 / §13; role cards `20-ROLES/03-PROJECT-ARCHITECT.md` and `04-NEDAKTOV-OPS-CHARTER.md`; [[PACE-DECISION-FRAMEWORK|PACE-DECISION-FRAMEWORK.md]].
> **Status:** operating-role definition only. This card runs no gate and claims no gate green; `nedaktov-ops` runs a gate only after human confirmation.

## Purpose

Keep the **one live build plan** and the decision record: adjudicate conflicts by the authority order, run the five-step ADR amendment procedure, log every material step as a PACE `D-NNN` entry, record owner decisions, and own escalation. TEAM-GOVERN decides from evidence already gathered — it does not re-research, does not leave two live defaults, and never moves a gate for schedule pressure. Displaced decisions stay in §Alternatives with a reason and a watch signal.

## Standing PACE lanes

Source: [[PACE-DECISION-FRAMEWORK|PACE-DECISION-FRAMEWORK.md]] §1–§2 / §3 template; invariants bind all lanes: 78 files byte-identical; no PASS without pasted raw output; no credentials; no banned class before its named trigger; 22 conflicts stay closed; ADR v1.0 sole build plan.

| Lane | TEAM-GOVERN behaviour | Move to next lane when |
| --- | --- | --- |
| **Primary (P)** | Apply authority order (vision → ADR → Johari P0/P1/P2 → action roadmap → specialist evidence), choose ONE decision, record rationale + watch signal in ADR and a dated `D-NNN` PACE entry. | Primary blocked by a verified external condition or missing human confirmation. |
| **Alternate (A)** | Same outcome, different mechanism, no integrity trade-off (e.g. role-code placeholder confirmed later, local-only init, deferred remotes); reversible and logged. | Alternate blocked or would weaken the evidence gate. |
| **Contingency (C)** | Degraded but safe: keep the vault authoritative, freeze corpus edits, publish `NOT PROVEN`, hold the outcome and never advance a gate. | Emergency condition appears (integrity failure, licence red-line, data egress, dignity violation). |
| **Emergency (E)** | Freeze all writes/pushes, quarantine affected artefacts, open a dated incident note in `40-OPERATIONS/`, notify the owner; never self-resolve. `nedaktov-ops` may freeze immediately, then record and notify. | Human owner authorises a recorded recovery plan. |

## Task intake

A governance task is accepted when one of these triggers arrives with file-backed context:

1. Wave kickoff or implementation handoff (confirm no ADR trigger crossed; bible §10).
2. Any conflict between plans, files or recommendations (file + recommendation numbers required).
3. Any ADR amendment — five steps: proposal → evidence → supervisor (value) → reviewer (correctness) → record/version.
4. Any owner decision, gate-status change, or untracked-file disposition (`UNTRACKED-1`).
5. Construction-exception governance (`40-OPERATIONS/CONSTRUCTION-EXCEPTION.md`, PACE D-032): scope, time box, non-negotiables (a)–(g) and stop conditions.

Every accepted task produces a dated `D-NNN` PACE entry with all four lanes written down, a chosen lane and rationale, evidence required to close, a `NOT PROVEN` result until raw output is pasted, and a follow-up/unblock condition. Human owner confirmation is required before `nedaktov-ops` executes any owner action; no person is invented (`[NAMED HUMAN — to be confirmed]` until supplied).

## Output artefacts

- ADR-format record: Status · Context · Decision · Consequences · Alternatives · Compliance + explicit override index and dated version; no silent hand-edit of a superseded decision.
- A PACE `D-NNN` entry in `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (four lanes, chosen lane, evidence to close, result, follow-up).
- Owner-decision / incident / escalation notes in `40-OPERATIONS/`, each dated with raw evidence pasted where available.
- Gate results recorded by `nedaktov-ops` with raw output only; never a gate green claim by an agent.

## Stop conditions

Stop and escalate to the owner if asked to:

- reopen any of the 22 settled conflicts, treat `fs-*.md` as instructions, or follow a plan other than ADR v1.0;
- leave two live defaults, or hand-edit a superseded decision without recording it in §Alternatives;
- introduce a framework/site generator/backend/database/CI workflow/lockfile/analytics before its named ADR trigger;
- advance a gate, publish a badge, or call a "wow"/"accessible"/"validated" claim proven without raw evidence and human sign-off;
- read, print, store or hard-code a credential, or push/publish without the specific human confirmation;
- change a certified corpus file without a checksum-proven commit, or claim zero-rewrite against the stale pre-re-anchor baseline;
- fabricate a named human, sign-off or participant.

## Members (role → file pointer)

| Member / role code | Remit in this team | File pointer |
| --- | --- | --- |
| Project Architect (sub-agent) | Single build plan, conflicts, §Alternatives, five-step amendment, coder contracts | `20-ROLES/03-PROJECT-ARCHITECT.md`; bible §3.3 / §13 |
| PM (delivery manager) | Packet release, task board, dispositions, gate log ownership | `40-OPERATIONS/PM-EXECUTION-BOARD.md`; `40-OPERATIONS/DECISION-FREEZE.md` |
| `nedaktov-ops` (operating identity) | Owner actions only after confirmation; records raw output; Emergency freeze | `20-ROLES/04-NEDAKTOV-OPS-CHARTER.md` |
| Owner (Ned Aktov) | Decision authority, IA acceptance with caveat, human confirmation for every owner action | `40-OPERATIONS/OWNER-DECISIONS.md` §1/§2/§3/§5/§6 |
| PACE record (read + append) | `D-NNN` entries D-001…D-032 | `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` §1–§16 |
| Escalation inputs (read-only) | Gate truth, defect register, construction exception | `40-OPERATIONS/GATE-STATUS.md`; `40-OPERATIONS/DEFECT-REGISTER-CONSTRUCTION.md`; `40-OPERATIONS/CONSTRUCTION-EXCEPTION.md` |
| Invocation prompt (paste-ready) | Exact sub-agent prompt with `{BRACES}` variables | `50-AGENT-TEAMS/prompt-govern.md` |

**Handoff:** receives escalation from [[TEAM-BUILD]] and [[TEAM-ASSURE]]; returns a single live decision; routes gate runs to `nedaktov-ops` after human confirmation. No gate is advanced by this team.
