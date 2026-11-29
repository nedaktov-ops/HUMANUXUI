<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# TEAM-REGISTRY — three teams, outstanding IDs, escalation chain

> **Set:** `VAULT/50-AGENT-TEAMS/` · **Purpose:** single index of the operating-manual team cards and paste-ready prompts.
> **Authority:** [[HUMANUXUI-STRATEGY-BIBLE|bible]] §3 / §3.4; [[PACE-DECISION-FRAMEWORK|PACE]] §1–§2; `40-OPERATIONS/GATE-STATUS.md` (gate truth, read-only).
> **Status:** index only. No gate is run or claimed green by this registry. Gate truth as recorded: GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)**, Wave 2 **closed** under a scoped construction exception (PACE D-032); read `40-OPERATIONS/GATE-STATUS.md` §7/§10/§12 before relying on any earlier snapshot.

## 1. Team index

| Team | Card | Paste-ready prompt | Standing function |
| --- | --- | --- | --- |
| **TEAM-BUILD** | [[TEAM-BUILD\|TEAM-BUILD.md]] | [[prompt-build\|prompt-build.md]] | Implement allowlisted artefacts against ADR §D1; paste raw acceptance output; no gate claim. |
| **TEAM-ASSURE** | [[TEAM-ASSURE\|TEAM-ASSURE.md]] | [[prompt-assure\|prompt-assure.md]] | Supervisor value check → Reviewer correctness certification → IA non-author sign-off; advisory only. |
| **TEAM-GOVERN** | [[TEAM-GOVERN\|TEAM-GOVERN.md]] | [[prompt-govern\|prompt-govern.md]] | Single live build plan, ADR amendments, PACE `D-NNN` records, owner decisions, escalation. |

All three cards bind every member to the same hard rule: **no git, no credentials, no gate claim**; evidence over assertion; `NOT PROVEN` when a check cannot run.

## 2. Outstanding task IDs by owner team

IDs below are copied from the dated, file-backed records named in the source column. This registry assigns them to a team by remit; it does **not** close, advance or re-status any of them. A gate item stays at its recorded status until `nedaktov-ops` pastes raw output after human confirmation.

### TEAM-BUILD — implement and hand off

| Outstanding IDs | What they are | Source |
| --- | --- | --- |
| `C-01` … `C-07` | Three unvalidated prototypes + three original tools + integration packaging, under the construction exception (non-negotiables (a)–(g), banner `UNVALIDATED PROTOTYPE — NOT A CLAIM`). | `40-OPERATIONS/CONSTRUCTION-PLAN.md` §2; `CONSTRUCTION-EXCEPTION.md`; PACE D-032 |
| `ZB-A01` … `ZB-A06` | Canon ETL, fail-closed `verify-live`, free axe smoke, volunteer protocol, Codeberg mirror prep, consolidated proof; each recorded `NOT PROVEN — Cost: 0`. | `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md` §3.2/§5.2; PACE D-015…D-020 |
| `W0-A01` … `W2-A13` | Wave packets; the build-artefact rows (provenance, evidence gate, canon, docs, watch, licensing, gate bundles). `W2-A12`/`W2-A13` stay **released only under the construction exception** — Wave 2 is otherwise closed. | `40-OPERATIONS/PM-EXECUTION-BOARD.md` §2/§7; bible §5–§7 |
| `T-2` | Current operating-manual build task: this `50-AGENT-TEAMS/` file set (three team cards, three prompts, this registry, one README pointer). | Parent-session task assignment; this file set |

### TEAM-ASSURE — independently check

| Outstanding IDs | What they are (recorded status) | Source |
| --- | --- | --- |
| `GATE-0 #1` / `UNTRACKED-1` | PARTIAL: disposition of three untracked proof files to be recorded by `nedaktov-ops`/PM. | `40-OPERATIONS/GATE-STATUS.md` §1 #1, §10 |
| `GATE-1 #4` | NOT PROVEN: fresh `(PASS + 0.5×WEAK)/total ≥ 0.80` recomputation; live PASS is evidence only, not a certification gate. | `GATE-STATUS.md` §2 #4; PACE D-022 |
| `GATE-1 #5` | NOT PROVEN: named non-author re-auditor sign-off + `REVIEWER-WAVE1-RECERT.md`; "correction applied" rejected as proof. | `GATE-STATUS.md` §2 #5; §7 |
| `GATE-1 #6` | Row PARTIAL / bundle cleared by comparator fix: persisted ≥36-finding spot-check log with independent zero-MISMATCH verdict; 40/40 sampled comparison is `AUDIT-COMPLETE`, not a certification gate. | `GATE-STATUS.md` §2 #6, §8; `GATE-1-EVIDENCE-BUNDLE.md` |
| `GATE-1 #8` | NOT RUN / NOT PROVEN: five volunteer AT sessions (0/5); axe stays `NOT PROVEN (smoke only)`; volunteer refusal recorded. | `GATE-STATUS.md` §2 #8, §11; PACE D-024, D-028 |
| `GATE-1 #9` / `REUSE-1` | PARTIAL: separately required `reuse lint-file` artefact and LEG holder string; `reuse lint` exit 0 corrected only a stale note. | `GATE-STATUS.md` §2 #9, §10 |
| `GATE-1 #10` / `LINK-001` | NOT PROVEN: real watch `--dry-run` output, triage of two `LINK-001` misses, backlog clearing, premise check commissioned. | `GATE-STATUS.md` §2 #10 |
| `COUNT-1`, `GATE-ID-1`, `D2-R`, `D4` | Open reviewer defects/advisories (counting convention, gate numbering, programme-wide scope, exception advisory). | `REVIEWER-FINAL-BUILD.md` §3; `DEFECT-REGISTER-CONSTRUCTION.md`; `reviewer-defect-register.md` |
| Reviewer + Supervisor cycles | Per-packet `ON_TRACK`/`NEEDS_WORK` (value) then `CERTIFIED`/`NEEDS WORK` (correctness) before any gate consideration. | bible §3.1/§3.2/§3.4; `20-ROLES/01…02` |

### TEAM-GOVERN — decide, record, escalate

| Outstanding IDs | What they are | Source |
| --- | --- | --- |
| `ADR-0001` / action 7 | Ratify-or-defer V1–V9 clause index; keep one live default, displaced text in §Alternatives. | bible §1.3; `DECISION-FREEZE.md`; `GATE-STATUS.md` §8 |
| `D2-R` | Programme-wide scope decision on D1/D2 header rollout; still open, not silently resolved. | `REVIEWER-FINAL-BUILD.md` §3; `GATE-STATUS.md` §8 |
| `UNTRACKED-1` disposition | PM records the disposition of three untracked proof files rather than silently committing them. | `GATE-STATUS.md` §1 #1; PACE D-003 |
| `D-032` / construction exception | Scope, time box, non-negotiables (a)–(g), stop conditions, and expiry on any measurement attempt without green GATE-1. | `40-OPERATIONS/CONSTRUCTION-EXCEPTION.md`; `GATE-STATUS.md` §12; PACE D-032 |
| `D-001` … `D-032` (log upkeep) | Every material step keeps a dated four-lane PACE entry; new decisions append the next unused `D-NNN`. | `40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` §1–§16 |
| Owner decisions `D-021` … `D-027`, refusal §11 | IA appointment with accepted-not-waived caveat; Codeberg mirror; live gate as evidence; recruitment deferral; Pages hosting; volunteer refusal. None advances a gate. | `40-OPERATIONS/OWNER-DECISIONS.md`; `GATE-STATUS.md` §5/§6/§11; PACE D-021…D-027 |

## 3. Escalation chain

```
Author / Implementer (TEAM-BUILD)
  -> PM intake confirms packet ID, allowlist, acceptance command, PACE lane
    -> Supervisor (TEAM-ASSURE): value + vision      [ON_TRACK / NEEDS_WORK]  (advisory)
      -> Reviewer (TEAM-ASSURE): correctness + coherence [CERTIFIED / NEEDS WORK]  (advisory)
        -> Architect / PM (TEAM-GOVERN): one decision, ADR + PACE D-NNN record
          -> Implementer resumes against the single live default
            -> Named non-author human sign-off (IA / owner)
              -> nedaktov-ops runs the gate ONLY after specific human confirmation, pastes raw output
                -> Owner accepts or rejects; badge published only with score + date + sample + unsampled caveat
```

Rules for the chain:

1. An author may never approve their own work; ≥2 approvals and the most-recent-push approver differs from the pusher. AI review (all three prompts) is **advisory only**.
2. "Correction applied", a green HTTP status, a cached result or a DCO self-sign-off is never gate evidence; the reviewer reopens the file.
3. A gate is never advanced to recover schedule; `Wave 0 → GATE-0 → Wave 1 → GATE-1 → Wave 2 → GATE-2` is hard except for the written, time-boxed construction exception (D-032), whose artefacts remain `UNVALIDATED` and are not gate evidence.
4. **Emergency:** any member seeing a corpus byte change, checksum mismatch, credential touch, banned class before its trigger, licence red-line, data egress, fabricated sign-off or dignity violation freezes writes/pushes, quarantines the artefacts, opens a dated incident note in `40-OPERATIONS/`, and notifies the owner. `nedaktov-ops` may freeze immediately, then record and notify; never self-resolve; resumption requires a recorded, owner-authorised plan.
5. Every escalation step must name the responsible human role (`[NAMED HUMAN — to be confirmed]` until supplied — no person invented) and point to a dated, file-backed artefact.

## 4. Maintenance

This registry is an index, not a second source of truth. When an ID closes, update the owning record in `40-OPERATIONS/` first with pasted raw output, then correct the row here with the date and pointer. Never claim a gate green from this file; read `40-OPERATIONS/GATE-STATUS.md` for current gate truth.
