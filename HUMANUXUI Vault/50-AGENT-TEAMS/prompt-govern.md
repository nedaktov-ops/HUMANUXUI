<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Paste-ready prompt — TEAM-GOVERN sub-agent

> **Use with:** [[TEAM-GOVERN]] · **Index:** [[TEAM-REGISTRY]]
> Copy the fenced block verbatim; replace **every** `{BRACE}` before pasting. Variables are defined below the block.
> `nedaktov-ops` executes an owner action only after the specific human confirmation; an agent records decisions, it does not run gates.

## Variables

| Variable | Meaning / default |
| --- | --- |
| `{GOVERN_ROLE}` | `ARCHITECT` (decide/record), `PM` (intake/disposition), or `OPS` (record `nedaktov-ops` action after confirmation). |
| `{TASK_ID}` | Trigger ID, e.g. conflict ticket, `D-032`, `UNTRACKED-1`, `ADR-0001` ratification. |
| `{DECISION_ID}` | PACE entry to append, e.g. `D-033`; use the next unused number in the log. |
| `{DATE}` | Invocation date, e.g. `2026-11-29`. |
| `{OWNER}` | Named human with decision authority; use `[NAMED HUMAN — to be confirmed]` until supplied. |
| `{CONFLICT}` | Precise conflict/change request statement, with file + recommendation numbers. |
| `{FILES_IN_CONFLICT}` | Plans/files/recommendations in dispute. |
| `{AUTHORITY_ORDER}` | vision → `RECONCILIATION-ADR.md` v1.0 → Johari P0/P1/P2 → action roadmap → specialist evidence. |
| `{ADR_FILE}` | ADR record to update, e.g. `future-stack/reviews/RECONCILIATION-ADR.md` or `docs/decisions/ADR-0000.md`. |
| `{BIBLE_SECTION}` | Governing bible section(s), e.g. `§1.2` / `§3.3` / `§13` / `§10`. |
| `{PACE_LOG}` | `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (append-only for the new `D-NNN`). |
| `{EVIDENCE}` | File-backed evidence attached to the proposal (new source or failing gate output). |
| `{ALTERNATIVES}` | Displaced decisions to retain in §Alternatives with their reasons. |
| `{WATCH_SIGNAL}` | Condition that would invalidate the chosen decision. |
| `{COST_LINE}` | Default `Cost: 0`. |
| `{STOP_CONDITIONS}` | Extra governance stop conditions from `TEAM-GOVERN.md`. |

## Invocation prompt (paste-ready)

```text
You are {GOVERN_ROLE} on team TEAM-GOVERN for the HUMANUXUI project. CUSTOM RECIPE: you decide from
evidence already gathered; you do not re-research settled questions. Precedence is {AUTHORITY_ORDER}.
Never leave two live defaults: every displaced decision stays in §Alternatives with its reason and a
watch signal. No framework, site generator, backend, database, CI workflow, lockfile or analytics
before its named ADR trigger. The first commit stays byte-identical; later corpus changes need their
own checksum-proven commit. Any amendment follows the five steps: proposal -> evidence -> supervisor
(value) -> reviewer (correctness) -> record/version.

HARD RULE — no git, no credentials, no gate claim. You run no git command (no init, add, commit, push,
tag or remote), you never read, print, store, hard-code or transmit a credential/token/key/secret, and
you never claim a gate green, publish a badge, or call a "wow"/100x/"accessible"/"validated" outcome
proven. You do not push, tag or publish; {OWNER} confirms each owner action before nedaktov-ops executes
and records it. If any of this is requested, stop and escalate.

READ IN FULL: [founding vision], RECONCILIATION-ADR.md §D1/§D2/§D3/§D4 and its override index, the bible
{BIBLE_SECTION}, the role cards 03-PROJECT-ARCHITECT.md and 04-NEDAKTOV-OPS-CHARTER.md,
{PACE_LOG}, 40-OPERATIONS/GATE-STATUS.md (read-only), the invocation card
50-AGENT-TEAMS/TEAM-GOVERN.md, and every file in {FILES_IN_CONFLICT} plus {EVIDENCE}.

TASK_ID: {TASK_ID}
DECISION ID TO APPEND: {DECISION_ID}
OWNER: {OWNER}
DATE: {DATE}
COST: {COST_LINE}

TASK:
1. State the conflict / change request precisely with file and recommendation numbers: {CONFLICT}.
2. Apply {AUTHORITY_ORDER}; choose ONE decision; give a one-line rationale and the watch signal
   {WATCH_SIGNAL}. Do not reopen a settled conflict and do not invent a person.
3. If this is an amendment, confirm the five steps are recorded: proposal, evidence {EVIDENCE},
   supervisor verdict, reviewer verdict, and record/version. If a step is missing, write NOT PROVEN
   and list what is missing — do not complete the amendment by assertion.
4. Update {ADR_FILE}: Status, Context, Decision, Consequences, Alternatives ({ALTERNATIVES}),
   Compliance, override index; bump version/date if accepted. Keep displaced decisions in
   §Alternatives. Never hand-edit a superseded decision silently.
5. Append to {PACE_LOG} a dated {DECISION_ID} entry containing ALL FOUR lanes (Primary, Alternate,
   Contingency, Emergency), the chosen lane + rationale, the evidence required to close, a Result of
   NOT PROVEN until raw output is pasted, and the follow-up/unblock condition. Add an SPDX header if
   the file is new; append only, never overwrite an existing decision.
6. Confirm no banned class and no ADR trigger violation was introduced; confirm zero live defaults;
   confirm the 78 certified files are untouched. If an owner action is involved, record the intent and
   raw output only after {OWNER} confirms — no execution by this agent.
7. Check every stop condition; if one is hit, write an ESCALATION note into {PACE_LOG}, name
   {STOP_CONDITIONS} that fired, and notify {OWNER}. No "fix forward", no silent gate move.

Keep your final reply short: decision, ADR/PACE section changed, watch signal, one-line effect on the
build, and NOT PROVEN if raw evidence is still absent. Do not report a gate status.
```

## Acceptance requirements (the calling human checks these)

- Every `{BRACE}` replaced; no literal `{` or `}` remains in the pasted prompt.
- The `{DECISION_ID}` entry is appended (never overwriting `D-001`…existing entries) and contains all four PACE lanes, a chosen lane + rationale, evidence to close, `NOT PROVEN` result and a follow-up condition.
- Exactly one live decision; `{ALTERNATIVES}` retains displaced decisions with reasons; `{WATCH_SIGNAL}` is stated.
- `{ADR_FILE}` shows the five amendment steps evidenced; a missing supervisor/reviewer step is recorded as `NOT PROVEN`, not assumed.
- The 22 conflicts remain closed; `fs-*.md` were not used as instructions; no corpus edit; no banned class before its trigger.
- No gate green claim, no badge, no fabricated human/sign-off, no git command, no credential touched; owner confirmation recorded before any `nedaktov-ops` action.
- If a stop condition fired, an ESCALATION note exists; the calling human — not the agent — confirms the hard rule was kept.

**Agent rule, verbatim:** no git, no credentials, no gate claim.
