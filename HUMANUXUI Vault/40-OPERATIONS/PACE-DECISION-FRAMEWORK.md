# PACE Decision Framework — Primary · Alternate · Contingency · Emergency

> **Owner:** [[04-NEDAKTOV-OPS-CHARTER|nedaktov-ops]] · **Applies to:** every subsequent action on HUMANUXUI.
> **Rule:** no material step is executed until all four lanes are written down and logged here with a chosen lane and rationale.

## 1. Lane definitions

| Lane | Meaning | Trigger to move to next lane |
| --- | --- | --- |
| **Primary (P)** | The ADR-governed, evidence-first path. Preserves provenance and record-keeping. | Primary blocked by a verified external condition (forge unavailable, tool missing, human unavailable). |
| **Alternate (A)** | Same outcome, different mechanism, no integrity trade-off. Must be reversible and logged. | Alternate blocked or would weaken the evidence gate. |
| **Contingency (C)** | Degraded but safe: preserve the asset and provenance; defer the outcome. Never advances a gate. | Emergency condition appears (integrity failure, licence red-line, data egress). |
| **Emergency (E)** | Freeze all writes/pushes, quarantine the affected artefacts, open an incident note, notify the human. Never self-resolve. | Human owner authorises a recorded recovery plan. |

## 2. Non-negotiable invariants (apply to all lanes)

1. The 78 certified files stay byte-identical in the first commit; sha256 manifest has 78 lines; before/after `diff` exits 0.
2. No check is ever reported as pass without raw output pasted into the log.
3. No credentials are read, printed or stored by the operating identity.
4. No framework, site generator, backend, database, CI workflow or analytics before its named ADR trigger.
5. All 22 conflicts stay closed; `RECONCILIATION-ADR.md` v1.0 is the sole build plan.
6. Every lane change is recorded here with date, reason and evidence.

## 3. Decision log template

```
### D-NNN — [decision title]
- Date / actor:
- Context (file-backed):
- Primary:
- Alternate:
- Contingency:
- Emergency:
- Chosen lane + rationale:
- Evidence required to close:
- Result (paste raw output; "NOT PROVEN" until then):
- Follow-up / unblock condition:
```

## 4. Initial logged decision — D-001: next material step

### D-001 — Execute Wave 0 before any build work

- **Date / actor:** 2026-11-29 / nedaktov-ops (strategy recorded; no execution performed)
- **Context:** [[HUMANUXUI-STRATEGY-BIBLE#5. Wave 0 — Provenance| bible §5]] actions 0.1–0.6; no git repository, code or CI exists; 78 certified files are the sole asset.
- **Primary:** Action 0.1 decision freeze, then action 0.2 `git init -b main` + first DCO-signed commit with all 78 files byte-unchanged and the 11 minimal governance files, with before/after sha256 proof; then 0.3–0.5 and GATE-0.
- **Alternate:** If local git identity/config is not yet set by the human, do a **local-only** `git init` and manifest proof first, defer DCO identity and remotes until the human supplies them — no push, no CI, no framework. Same provenance outcome, reversible.
- **Contingency:** If git cannot be installed or the manifest cannot be produced, keep the vault as the authoritative record, freeze all corpus edits, and publish `NOT PROVEN` in the gate log. Do not start Wave 1.
- **Emergency:** If the before/after sha256 diff fails, or any corpus file was modified, immediately freeze writes and pushes, quarantine the affected files, open an incident note in `40-OPERATIONS/`, and notify the human. Do not commit, do not "fix forward".
- **Chosen lane + rationale:** **Primary**, with Alternate as the documented fallback — it is the only lane that establishes provenance before any other claim, matching ADR §D1 Stage 0 and the owner's integrity-first mandate. Execution awaits explicit human confirmation.
- **Evidence required to close:** 78-line manifest; `diff -u` before/after exit 0; `Signed-off-by:` in commit log; README authority sentence; both forge URLs + one `just` log; IA correction sign-off.
- **Result:** **NOT PROVEN** — decision recorded only; no git command has been run.
- **Follow-up:** human confirms action 0.1/0.2; then paste raw outputs here.

## 5. Standing recommendation (PACE view of the whole programme)

| Wave | Primary | Alternate | Contingency | Emergency |
| --- | --- | --- | --- | --- |
| Wave 0 | Proven first commit + GATE-0 | Local-only init, defer remotes | Vault-only record, freeze edits | sha256 mismatch → freeze + incident |
| Wave 1 | Evidence gate + canon + MkDocs + user test | Offline `just verify` MVP first, live resolver later | Ship docs skeleton with `NOT PROVEN` strips; no certification | Licence red-line / data egress → freeze publication |
| Wave 2 | Four domains + three patterns + three tools + GATE-2 | Measure one pattern at a time | Publish kills honestly; demand remains open | Dignity violation → stop experiment, record, notify |

**The single most appropriate next step:** execute **D-001 Primary** (decision freeze → proven first commit), because every later claim — including the founder's "impressive" bar — rests on that provenance proof.

---

## 6. Packet release decisions (one D-NNN per packet)

### D-002 — W0-A02: record the Wave 0 decision freeze before any build work

- **Date / actor:** 2026-11-29 / nedaktov-ops (PM orchestration; code agent W0-A02 writes files only — no git, no gates).
- **Context (file-backed):** packet W0-A02 (`PM-EXECUTION-BOARD.md` §2), roadmap action 1 (`governance/ACTION-ROADMAP.md` §2), ADR §D1 Stage 0 / §D2. Exact deliverables: `VAULT/40-OPERATIONS/DECISION-FREEZE.md` (new — signed 20-action task board, written authority declaration, IA assignment, V1–V9 ratify-or-defer line); `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (this `D-002` append); `VAULT/30-EVIDENCE/SOURCE-INDEX.md` (provenance pointer only). Authority recorded: ADR v1.0 sole build plan; C-01/C-02/C-03 and all 22 conflicts CLOSED; IA = role `IA`, named human `[NAMED HUMAN — to be confirmed]` (never an author; no person invented).
- **Primary:** ADR-governed, evidence-first path — write only the three allowlisted vault files with dated, file-backed records; record every roadmap action 1–20 as `ASSIGNED / NOT STARTED` with a named human role; no corpus, bible, role-card, charter or root-governance edits; run only the structural acceptance check and paste its raw output. No git, no credentials, no gate execution.
- **Alternate:** same outcome, different mechanism, no integrity trade-off — if named humans are not yet supplied, keep role codes plus the literal placeholder `[NAMED HUMAN — to be confirmed]` in the board and IA line, and have the PM replace them on human confirmation; reversible and logged. Provenance outcome is identical; no gate is advanced.
- **Contingency:** degraded but safe — if any owner name or authority item cannot be confirmed, keep the vault as the authoritative record, freeze all corpus edits, publish `NOT PROVEN` in the board and in this entry, and do NOT advance GATE-0 or start Wave 1.
- **Emergency:** freeze all writes/pushes, quarantine the affected artefacts, open a dated incident note in `VAULT/40-OPERATIONS/`, notify the human owner; never self-resolve. Triggers per the §5 freeze rule (sha256 manifest ≠ 78 lines or before/after `diff` fails, corpus file modified, PASS without raw output, credential touched, framework/generator/backend/database/CI workflow/analytics before its trigger, licence red-line or data egress).
- **Chosen lane + rationale:** **PRIMARY** by default per D-001 — the ADR-governed, evidence-first path is the only one that establishes a dated, file-backed decision record before any build claim. Alternate (role-code placeholder, confirmed later) is documented as fallback; Contingency/Emergency are defined above. Any lane change must be recorded here with date, reason and evidence.
- **Evidence required to close:** `test -f VAULT/40-OPERATIONS/DECISION-FREEZE.md && grep -Fq 'D-002' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md && grep -Fq 'NOT PROVEN' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md`; board must contain 20 action rows (one per roadmap action 1–20), each with a named human owner role and status `ASSIGNED / NOT STARTED`; plus PM/LM/IA named human sign-off pasted into `DECISION-FREEZE.md` §5 and V1–V9 ratified at ADR-0001 / action 7.
- **Result:** **NOT PROVEN** — decision and files recorded only; no git command, no formal gate and no human approval has been pasted. (Raw structural check output to be appended here by nedaktov-ops.)
- **Follow-up / unblock condition:** PM confirms the named human for every owner role and for the IA (distinct from every author); supervisor value check and reviewer consistency gate artefacts pasted per board §4.4; then nedaktov-ops runs GATE-0 and pastes raw output before any Wave 1 packet is released.
