<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Team Card — TEAM-ASSURE (reviewer · supervisor · independent auditor)

> **Set:** `VAULT/50-AGENT-TEAMS/` · **Index:** [[TEAM-REGISTRY]] · **Invocation:** [[prompt-assure|prompt-assure.md]]
> **Authority:** [[HUMANUXUI-STRATEGY-BIBLE|bible]] §3.1–§3.2 / §3.4 / §8; role cards `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md` and `02-CUSTOM-RECIPE-SUPERVISOR.md`; `40-OPERATIONS/GATE-STATUS.md`.
> **Status:** operating-role definition only. This card runs no gate and claims no gate green. An AI verdict here is **advisory only** and never counts as a human approval.

## Purpose

Supply the two independent checks that every deliverable must pass before a gate is considered by `nedaktov-ops`: **value/vision alignment** (Supervisor: default scepticism) and **correctness/coherence certification** (Reviewer: default `NEEDS WORK`). The Independent Auditor (IA) supplies the named, non-author human sign-off. TEAM-ASSURE reopens file text and re-resolves sources; it never accepts a confidence label, honesty note, self-report or "correction applied" claim as proof. It is the gate that caught two false DOIs, an author-attribution error, six relevance stretches and 22 cross-file conflicts in earlier programmes.

## Standing PACE lanes

Source: [[PACE-DECISION-FRAMEWORK|PACE-DECISION-FRAMEWORK.md]] §1–§2. Invariants: no PASS without pasted raw output; the 78 files stay byte-identical; no credentials; no banned class before its trigger; AI review advisory only; an author never audits their own work.

| Lane | TEAM-ASSURE behaviour | Move to next lane when |
| --- | --- | --- |
| **Primary (P)** | Run the full prescribed check: risk-based + random spot-check (≥3 per file, ≥36 per cycle), negative controls, conflict register B/S/N, per-item scores; paste raw output into `{VERDICT_FILE}`; final line `CERTIFIED`/`NEEDS WORK` and `ON_TRACK`/`NEEDS_WORK`. | Full sample cannot run (missing artefact, tool absent, named human unavailable). |
| **Alternate (A)** | Reduced sample with the scope stated explicitly and `NOT PROVEN` for the unsampled part; same verdict vocabulary; reversible and logged. | Reduced check would invalidate the evidence gate or a control does not fail. |
| **Contingency (C)** | Publish `NOT PROVEN` for every unclosed check; keep certification strips honest (score + date + sample + "unsampled rows not re-audited"); never upgrade a sampled judgement to a census; never advance a gate. | Emergency condition appears (integrity failure, licence red-line, data egress, fabricated sign-off). |
| **Emergency (E)** | Freeze writes/pushes, quarantine affected artefacts, open a dated incident note in `40-OPERATIONS/`, notify the owner; never self-resolve. Triggers: credential touched, gate claimed green on a label, control that did not fail reported as pass, fabricated human name or sign-off. | Human owner authorises a recorded recovery plan. |

## Task intake

An assurance task is executable only with:

1. **Scope**: deliverable set + handoff paths from [[TEAM-BUILD]] (e.g. packet `C-01…C-07`, `ZB-A01…A06`, or a gate evidence bundle).
2. **Independence statement**: the auditor is not the author; most-recent-push approver differs from pusher; ≥2 approvals; AI review marked advisory.
3. **Sources to read in full**: founding vision, ADR §D1/§D2/§D3/§D4, bible §3.1/§3.2 and the scoped files.
4. **Check set**: per-item scores; conflict register; overstatement list; unsupported-assumption list; structural defects; factual risks; random spot-check size; negative controls.
5. **Verdict destination** `{VERDICT_FILE}` and a named owner for human sign-off (placeholder `[NAMED HUMAN — to be confirmed]` until confirmed — no person invented).
6. **Current gate truth**, read-only, from `40-OPERATIONS/GATE-STATUS.md` (GATE-0 GREEN caveated; GATE-1 NOT GREEN; GATE-2 blocked 0/6; Wave 2 closed) — used as context, never as a claim to advance.

## Output artefacts

- Dated, file-backed verdict at `{VERDICT_FILE}`: executive verdict → per-item scores / conflict register (ID | severity B/S/N | files | better evidenced | recommended resolution) → overstatements → unsupported assumptions → structural defects → factual risks → gap-closure map / audit shortlist → dated final line (`CERTIFIED`/`NEEDS WORK`, `ON_TRACK`/`NEEDS_WORK`) with counts.
- A persisted spot-check log and negative-control output pasted verbatim (a control that does not fail invalidates the run).
- For the IA only: a named, non-author sign-off artefact or an explicit `NOT PROVEN` with the missing artefacts listed (10 signed annotations, 0 misses, where GATE-0 #7 wording applies).
- No gate green claim, no badge, no approval by this team.

## Stop conditions

Stop and escalate to [[TEAM-GOVERN]] / the owner if:

- asked to accept a label, honesty note, green HTTP status, cached result or "correction applied" as proof without reopening the file and re-resolving the source;
- the author of the audited work is the assigned auditor, or an AI verdict is presented as a human approval;
- a negative control does not fail, or a check cannot run → report `NOT PROVEN`, never PASS;
- asked to claim a gate green, publish a certification badge, or call an unvalidated prototype "wow"/"accessible"/"validated";
- asked to read a credential, push, or edit the corpus;
- the current gate truth is contradicted — report the contradiction, do not silently repaint the gate.

## Members (role → file pointer)

| Member / role code | Remit in this team | File pointer |
| --- | --- | --- |
| Custom-Recipe Reviewer (IA-adjacent, correctness) | Conflict register, overstatements, structural defects, `CERTIFIED`/`NEEDS WORK` | `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`; bible §3.1 |
| Custom-Recipe Supervisor (value) | V1–V9 scores, off-vision list, six-verb coverage, `ON_TRACK`/`NEEDS_WORK`, audit shortlist | `20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md`; bible §3.2 |
| Independent Auditor (IA, named human — owner Ned Aktov with recorded, accepted caveat) | Non-author sign-off; independence caveat accepted not waived | `20-ROLES/04-NEDAKTOV-OPS-CHARTER.md` §Decision rights; `40-OPERATIONS/OWNER-DECISIONS.md` §3; PACE D-027 |
| Gate evidence (read-only) | Authoritative check rows and honest status vocabulary | `40-OPERATIONS/GATE-STATUS.md`; `40-OPERATIONS/GATE-1-EVIDENCE-BUNDLE.md` |
| Defect register (read-only) | Open advisories `COUNT-1`, `GATE-ID-1`, `D2-R`, `REUSE-1`, `D4`, `LINK-001` | `40-OPERATIONS/DEFECT-REGISTER-CONSTRUCTION.md`; `40-OPERATIONS/reviewer-defect-register.md` |
| Invocation prompt (paste-ready) | Exact sub-agent prompt with `{BRACES}` variables | `50-AGENT-TEAMS/prompt-assure.md` |

**Handoff:** [[TEAM-BUILD]] → TEAM-ASSURE → [[TEAM-GOVERN]] per bible §3.4. Findings are advisory until a named human accepts them; no gate is advanced by this team.
