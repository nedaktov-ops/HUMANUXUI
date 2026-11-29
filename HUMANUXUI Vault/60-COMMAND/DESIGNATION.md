<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-DESIGNATION-20261129 -->

# DESIGNATION — authoritative agent designation record

> **Set:** `VAULT/60-COMMAND/` · **Machine form of the fleet:** [[FLEET|`FLEET.md`]] / `fleet.yaml`
> **Command cards:** [[PM|`PM.md`]] · [[SUPERVISOR|`SUPERVISOR.md`]] · [[REVIEWER|`REVIEWER.md`]]
> **Date:** 2026-11-29 · **Status:** standing designation record. Authorisation comes from the owner's signature (§9), not from this file. This record runs no gate, no git command and no credential; it claims no gate green.
> **Gate truth (quoted from `40-OPERATIONS/GATE-STATUS.md`, never re-certified):** GATE-0 **GREEN (caveated)** · GATE-1 **NOT GREEN** · GATE-2 **blocked (0/6)**; Wave 2 stays under the dated, time-boxed construction exception (ends 2026-12-13). A contradiction is reported, never silently repainted.

This is the single place where the operating identities are bound to sub-agent types and recipes. When another vault file names `PM-01`, `SUP-01`, `REV-01` or `F-01…F-12`, this record defines what that name means. A type without its custom recipe is not a member (`40-OPERATIONS/AGENT-TEAMS.md` §0 invariant 3).

---

## 1. Named designations

| ID | Sub-agent type | Custom recipe / function | Command card | Verdict vocabulary |
| --- | --- | --- | --- | --- |
| **PM-01** | `senior-project-manager` | *Accountable delivery manager* — operating under `nedaktov-ops`. Owns intake, the task board, the dependency graph, delegation packets, supervision cadence, weakest-verdict merge, PACE decision entries and the release bundle. Defines authority and gates; writes no product code. | `VAULT/60-COMMAND/PM.md` · `VAULT/60-COMMAND/prompts/pm.md` | Packet states `DISPATCHED / HANDIN / HOLD / REWORK / RELEASED`; assurance stance = weakest of SUP-01/REV-01. Never a gate verdict. |
| **SUP-01** | `agents-orchestrator` | *Value gatekeeper* — vision/value alignment, V1–V9 scoring, off-vision list, gap map, audit shortlist. The orchestrator's build/QA pipeline, gate advancement and retry fan-out are disabled; it produces one file-backed value artefact. | `VAULT/60-COMMAND/SUPERVISOR.md` · `VAULT/60-COMMAND/prompts/supervisor.md` | `ON_TRACK / NEEDS_WORK` (advisory). Never `CERTIFIED`. |
| **REV-01** | `reality-checker` | *Correctness-and-coherence gatekeeper* — default `NEEDS WORK`; reopens files, re-runs acceptance commands, re-resolves sources; conflict register B/S/N; negative controls; spot-checks. Independent of every author. | `VAULT/60-COMMAND/REVIEWER.md` · `VAULT/60-COMMAND/prompts/reviewer.md` | `CERTIFIED / NEEDS WORK` (advisory). Per-check outcomes are `PASS / PARTIAL / NOT PROVEN`. |
| **F-01 … F-12** | See `FLEET.md` §2 / `fleet.yaml` | Twelve configurable implementer slots, each with one distinct stance, one bounded context, one `enabled` flag and one task queue. No generic worker; a slot never takes a second recipe in the same packet. | `VAULT/60-COMMAND/FLEET.md` | Implementation handoff only: raw output + exit codes + limitation label. No verdict, no gate. |

The slot registry is configuration, not identity-by-memory: `F-01` `backend-architect` (pure-primitive minimalizer) … `F-12` `minimal-change-engineer` (byte-identical integrator). PM-01 may flip `enabled` and empty/reassign a disabled slot's queue before dispatch; all twelve ship `enabled: true`. Slot switching is a PM action performed in `fleet.yaml`, never an agent self-assignment (`FLEET.md` §0 invariant 3).

---

## 2. Authority order (non-negotiable)

**Documentary authority** — when sources conflict, the higher rank wins; an operating card can never override a higher source:

1. `HUMANUXUI Vision.md` — founding constant; resolves every value conflict (bible §1.2).
2. `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 §D1–§D4 + override index — sole build plan; 22 conflicts closed, 2 off-vision substitutions closed.
3. `governance/JOHARI-ANALYSIS.md` (P0 → P1 → P2) — priority ordering.
4. `governance/ACTION-ROADMAP.md` — authoritative executable synthesis.
5. `governance/next-steps/01…10` — specialist detail, subordinate to 1–4.
6. `research/`, `psychology-research/`, `future-stack/research/` — certified evidence **only**, never build instructions.

**Operational overlays, in force order:** bible §3 (roles) / §3.4 (handoff) / §8 (gate checklists) / §10 (implementation handoff) / §13 (amendment); `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` §1–§2 (lanes and invariants); `40-OPERATIONS/AGENT-TEAMS.md` §0 / §6 (invariants and human-only decisions); `40-OPERATIONS/OUTSTANDING-TASKS.md` (20 tasks, 6 human-blocked); `40-OPERATIONS/GATE-STATUS.md` (gate truth, copied verbatim); `evidence/component-analysis/slice-1.md … slice-8.md` and `evidence/component-incorporation.md` (120 advisory candidates, six incorporated mechanisms — candidates, **not** ratifications).

**Command authority chain** (who may direct whom for one packet):

| Rank | Holder | May decide / do | May never |
| ---: | --- | --- | --- |
| 1 | **Human owner** (`nedaktov-ops` acts only on the specific confirmation) | Every §3 human-only decision; gate sign-off; exception scope; credentials; publish. | Delegate or pre-sign a §3 decision to an agent. |
| 2 | **nedaktov-ops** | Execute only the human-confirmed git/gate/publish action; paste raw output. | Act on an agent verdict or an assumed confirmation. |
| 3 | **PM-01** | Intake, task board, dependency graph, slot assignment and switching, PACE lane selection, packet release, weakest-verdict merge, re-decomposition, `HOLD`, PACE `D-NNN` entries, release bundle, escalation. | Override a `NEEDS_WORK` with `ON_TRACK`, certify, run git/gates, touch credentials, edit corpus, widen exception. |
| 4 | **F-01…F-12** (implementers) | Write only allowlisted files + own handoff with pasted raw output. | Audit own work, decide gates, share scope files, run git. |
| 5 | **SUP-01** (value) / **REV-01** (correctness) | Independent advisory artefacts; defect rows. Each is independent of the author and of the other. | Approve, advance a gate, edit the audited artefact, claim a human sign-off. |

**Merge rule (fail-closed):** the final assurance stance on a packet is the **weakest** of `SUP-01` and `REV-01`. One `NEEDS_WORK` holds the packet at `NEEDS WORK`; PM-01 re-decomposes once, then re-audits — max 3 loops, plateau → owner. Retry loops never "fix forward" past a stop condition (`FLEET.md` §4).

---

## 3. Never delegated — human-owner decisions

The following are reserved to the human owner (`40-OPERATIONS/AGENT-TEAMS.md` §6; `OUTSTANDING-TASKS.md` §2 and O-01…O-06; PACE §9 records). No agent — including PM-01, SUP-01, REV-01 or any slot — may decide, substitute, coerce, pre-sign or mark them complete on an AI verdict or a self-report:

| # | Human-only decision | Why it cannot be delegated |
| --- | --- | --- |
| 1 | **IA sign-off / independence acceptance** (10 signed annotations, zero misses; dated non-author sign-off) | IA named by the owner; caveat accepted, not waived; the artefacts are human artefacts. AI verdicts are advisory only. |
| 2 | **Volunteers / user-test participation** (five real sessions S1–S5, raw logs) | "recruit later, keep building"; refusal to attend is a decision, not a defect. No agent, proxy, synthetic participant or invented person may fill a seat; recruiting others needs explicit owner authorisation. |
| 3 | **Credentials / tokens / SSH keys / secrets** | Only the human's authenticated session configures or uses a secret; no agent reads, prints, stores, transmits or hard-codes it; never paste tokens into chat. |
| 4 | **Premise acceptance** (founding-premise check) | Must be published even if it weakens the narrative; a dedicated human-owned check, not an agent assertion. |
| 5 | **Gate sign-off (GATE-0 / GATE-1 / GATE-2)** | Gates advance only on pasted raw output plus a named, non-author human sign-off; ≥2 approvals, most-recent-push approver different from pusher. AI review never counts as an approval. |
| 6 | **Payment / spend / volunteer compensation** | No agent signs up, promises remuneration, issues a gift card or selects a paid tier. |
| 7 | **Construction-exception scope / time box** (ends 2026-12-13) | The dated owner instruction overrides board order only for the scoped exception; an agent cannot widen it. O-19 stays `HOLD` until renewed. |
| 8 | **Forge / repo / publish actions** (GitHub, Codeberg, Pages) | `nedaktov-ops` executes only after the specific human confirms the action; push success needs raw output, never an inferred mirror. |

**Do not work around these.** No agent books a session, signs as a non-author auditor, invents an EE/LEG holder, accepts the premise, widens the exception, or performs a push. `GATE-1` stays NOT GREEN and `GATE-2` stays blocked (0/6) until the relevant human artefacts are pasted.

---

## 4. PACE rule (binding on every designation)

Source: `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` §1–§2; every lane change is logged there with date, reason and evidence.

> **No material step is executed until all four lanes — Primary, Alternate, Contingency, Emergency — are written down and logged with a chosen lane and rationale.**

| Lane | Standing meaning for the command set |
| --- | --- |
| **Primary (P)** | ADR-governed, evidence-first path. Preserves provenance and record-keeping. |
| **Alternate (A)** | Same outcome, different mechanism, no integrity trade-off; reversible and logged. |
| **Contingency (C)** | Degraded but safe — preserve the asset and provenance, defer the outcome, publish `NOT PROVEN`. **Never advances a gate.** |
| **Emergency (E)** | Freeze all writes/pushes, quarantine affected artefacts, open a dated incident note in `40-OPERATIONS/`, notify the human owner; **never self-resolve**, never "fix forward". |

Invariants that apply in **all** lanes: 78 certified files byte-identical in the first commit and sha256 manifest of 78 lines with before/after `diff` exit 0; no check reported PASS without raw output pasted; no credentials read, printed or stored; no framework, site generator, backend, database, CI workflow or analytics before its named ADR trigger; all 22 conflicts stay closed; ADR v1.0 stays the sole build plan. PM-01 selects and records the lane in a PACE `D-NNN` entry before releasing a packet; `Result` stays **NOT PROVEN** until raw output is pasted by `nedaktov-ops` after human confirmation.

---

## 5. Hard boundary — no gate, no git, no credentials

Every designation in §1 is subject to the same boundary (`AGENT-TEAMS.md` §0, `FLEET.md` §0, `20-ROLES/04-NEDAKTOV-OPS-CHARTER.md`):

1. **No agent advances, colours or claims a gate.** Gates are run and recorded only by `nedaktov-ops` after the specific human confirmation, and close only at the named non-author human sign-off. A build PASS, a live-registry PASS, a DCO self-sign-off, an AI `CERTIFIED`/`ON_TRACK`, or a correction applied is evidence — never a gate. Any `PASS` without pasted raw output is `NOT PROVEN`.
2. **No agent runs git or pushes.** No `git init/add/commit/push/tag/remote`, no `gh`, no mirror push, no lockfile or CI workflow, from any ID. `nedaktov-ops` is the sole git actor and only on explicit human instruction.
3. **No agent touches credentials.** No token, SSH key, password, secret or contact value is read, printed, stored, transmitted or hard-coded; environment variables are referenced by **name only**.
4. **No corpus / canon / baseline edit.** The 78 certified files, canon JSONL, `evidence/baseline-current.sha256` and gate records are read-only to agents; any byte change is an Emergency trigger.
5. **No invented people or synthetic evidence.** Use role codes and the literal `[NAMED HUMAN — to be confirmed]` until the owner supplies a name; no synthetic participant, proxy sign-off or fabricated raw output.
6. **No claim words or measurement before gate.** No `wow`/100×/`accessible`/`validated`/conformance/certification-badge claim; no measurement before GATE-1 green; sampled judgements are never upgraded to a census.

Violation of any item is an **Emergency** condition: halt, write a dated incident note, quarantine the affected artefacts, notify the owner. Exit labels remain `NOT PROVEN — advisory evidence, not a gate`.

---

## 6. Record, observability and amendment

- Every artefact produced under this designation carries a line-1 SPDX header (`SPDX-License-Identifier: CC-BY-SA-4.0` + `SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors`) and a shared `Trace:` line carried from the packet (`HUX-PM-<TASKID>-<YYYYMMDD>`, `HUX-SUP-…`, `HUX-REV-…`, `HUX-F<NN>-…`). Generated artefacts without a comment slot get a sibling `.license` sidecar.
- Outputs are dated, file-backed artefacts, never chat assertions. PM-01 maintains the task board, dependency graph, delegation packets, trace index and release bundle; SUP-01 and REV-01 append their own artefact sections; slots write their own handoffs.
- Changes to this record (ID ↔ type ↔ recipe bindings, slot registry, authority order) require a **dated owner decision** recorded in `40-OPERATIONS/OWNER-DECISIONS.md` and a PACE `D-NNN` entry. No agent rewrites a designation or a superseded decision silently (bible §13 five-step amendment).

---

## 7. Files bound by this record

| File | Role |
| --- | --- |
| `VAULT/60-COMMAND/DESIGNATION.md` | This record — authoritative bindings, authority order, boundaries. |
| `VAULT/60-COMMAND/PM.md` | PM-01 operating card (intake, board, dependency graph, packets, cadence, escalation). |
| `VAULT/60-COMMAND/prompts/pm.md` | PM-01 paste-ready invocation prompt. |
| `VAULT/60-COMMAND/SUPERVISOR.md` / `prompts/supervisor.md` | SUP-01 value gate. |
| `VAULT/60-COMMAND/REVIEWER.md` / `prompts/reviewer.md` | REV-01 correctness gate. |
| `VAULT/60-COMMAND/FLEET.md` / `fleet.yaml` | F-01…F-12 slot registry, queue and component-ID scheme (`CA-S<slice>-<NN>`). |

---

## 8. Sources read (this record quotes, does not re-certify)

`10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` §1.2, §3, §4, §8; `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` §1–§2 and decision appendices; `40-OPERATIONS/OUTSTANDING-TASKS.md` §1–§3; `40-OPERATIONS/AGENT-TEAMS.md` §0–§8; `50-AGENT-TEAMS/TEAM-BUILD.md` and `prompt-build.md`; `evidence/component-analysis/slice-1.md … slice-8.md` (skimmed; 120 enumerated advisory candidates per `evidence/component-incorporation.md` §1); `60-COMMAND/FLEET.md`, `SUPERVISOR.md`, `REVIEWER.md`, `prompts/reviewer.md` (concurrent sibling cards).

---

## 9. Owner signature block — effective on signature

| Field | Value |
| --- | --- |
| **Designation recorded** | 2026-11-29 |
| **Owner / principal** | Ned Aktov — owner name supplied in `OWNER-DECISIONS.md` §3 addendum; operating git identity `nedaktov-ops` / `nedaktov@gmail.com`. No person is invented by this record. |
| **Scope accepted on signature** | PM-01 (`senior-project-manager`, under `nedaktov-ops`), SUP-01 (`agents-orchestrator`), REV-01 (`reality-checker`) and the configurable fleet F-01…F-12 with PM-controlled slot switching (§1), plus the authority order (§2), human-only list (§3), PACE rule (§4) and hard boundary (§5). |
| **Owner signature** | `[OWNER — paste dated signature here; no agent signs on the owner's behalf]` |
| **Date signed** | `[to be entered by the owner]` |
| **Status until signed** | **UNSIGNED — not an approval.** This is a designation record: it advances no gate, authorises no git command or credential use, and supplies no human sign-off. |

*End of DESIGNATION.md — binding record only; no gate claimed green, no git run, no credential touched.*
