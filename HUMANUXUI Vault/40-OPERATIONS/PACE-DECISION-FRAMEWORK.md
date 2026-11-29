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

---

## 7. Final build-session decision — D-003

### D-003 — Push a public GitHub repo; stop before Wave 2 because GATE-1 is not green

- **Date / actor:** 2026-11-29 / FINAL RECORD AGENT F-4 (*provenance recorder* — this entry records executed decisions from dated files; this recorder ran no git command, no gate and no approval).
- **Context (file-backed):** `SUPERVISOR-FINAL-BUILD.md` §2 row 2 records the live public forge: `curl https://api.github.com/repos/nedaktov-ops/HUMANUXUI` → `http_code=200`, `private=False`, `default_branch=main`, and `git ls-remote origin HEAD` → `b660630f…` = local HEAD; §2 row 1 records five DCO-signed commits `01c1f8e`, `5b415a2`, `1f83d58`, `854330d`, `b660630` (`REVIEWER-FINAL-BUILD.md` §2.1–2.2). `SUPERVISOR-FINAL-BUILD.md` §3 records **GATE-0 NOT GREEN (6/8 provable, #4 Codeberg + #7 IA sign-off missing)** and **GATE-1 NOT GREEN (4 PASS / 2 PARTIAL / 4 NOT PROVEN)**; §6 says "Wave 2 stays closed". `REVIEWER-FINAL-BUILD.md` §4 records GATE-1 "NOT GREEN … 1 of 10 fully provable here", GATE-2 "NOT GREEN … All 6 blocked", and "Wave 2 **may not start**". Board order `Wave 0 → GATE-0 → Wave 1 → GATE-1 → Wave 2 → GATE-2` is hard (`DECISION-FREEZE.md:17`, `PM-EXECUTION-BOARD.md:17`). Open governance items: IA = `[NAMED HUMAN — to be confirmed]` (`DECISION-FREEZE.md` §3/§5); Codeberg mirror absent; user test `RESULT: NOT PROVEN`; REUSE scan **pending F-3** (`REVIEWER-FINAL-BUILD.md` §3 REUSE-1); three untracked resolver/proof files (supervisor F-1, reviewer UNTRACKED-1); stale public text (F-2); D2-R scope decision open (reviewer §3).
- **Primary:** ADR-governed, evidence-first path. (a) The GitHub push is kept as the recorded open-source action it is — V2, executed by `nedaktov-ops` under `PM-EXECUTION-BOARD.md` §6 with raw API/remote/`ls-remote` output preserved and all five commits DCO-signed; the 78-file baseline and zero-rewrite diff are preserved. (b) **Stop before Wave 2:** do not release `W2-A12`/`W2-A13`; keep `invention/` and `tools/` absent; close the blockers in the exact order of `SUPERVISOR-FINAL-BUILD.md` §4 items 1–9 and `REVIEWER-FINAL-BUILD.md` §5 items 1–5, each with pasted raw output and a named non-author human sign-off, before any gate is called green.
- **Alternate:** Same outcomes, different mechanism, no integrity trade-off; reversible and logged. If publication state must be paused (stale text F-2, untracked resolver F-1, unresolved D2-R scope), keep the GitHub repo but mark its state provisional in the vault and **quarantine** the three untracked proof files rather than silently committing them. The Codeberg `git push --mirror` may be performed later by `nedaktov-ops` after human confirmation, or an explicit dated human-authorised deferral recorded; a deferral never advances GATE-0 #4. Holding Wave 2 is unchanged by this lane.
- **Contingency:** Degraded but safe: keep the vault as the authoritative record; freeze all corpus edits; publish `NOT PROVEN` for GATE-0 #4/#7 and every unclosed GATE-1 check; keep certification strips honest (score + date + sample + "unsampled rows not re-audited", failed 71.0%/93.2% visible); do not start Wave 2; never upgrade an inherited sampled certification to a census; publish no "accessible", "validated", "wow"/100× claim and no new certification badge.
- **Emergency:** Freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `VAULT/40-OPERATIONS/`, and notify the human owner; never self-resolve. Triggers: manifest ≠ 78 lines or before/after `diff` fails; any of the 78 files modified; a check reported PASS without pasted raw output; a credential touched; framework/generator/backend/database/CI workflow/analytics before its named ADR trigger; a licence red-line or data egress; or an unauthorised push. No "fix forward"; resumption requires a recorded plan authorised by the human.
- **Chosen lane + rationale:** **PRIMARY for the already-executed public GitHub push** (V2-open-source, on-vision, raw output preserved, DCO-signed, reversible — recorded, not newly executed by this recorder) and **CONTINGENCY (hold) for Wave 2**: because GATE-1 is not green, the outcome is deferred without degradation and no gate is advanced. Rationale: provenance before claims; the gate order is hard; a "fix applied" or a live-resolver `PASS` is never gate evidence. Any lane change must be logged here with date, reason and evidence.
- **Evidence required to close:** For the push — the raw GitHub API response (`http_code=200`, `private=False`, `default_branch=main`) and `git ls-remote origin HEAD = b660630f…`, already pasted in `SUPERVISOR-FINAL-BUILD.md` §2 row 2 and `REVIEWER-FINAL-BUILD.md` §2.1. To release Wave 2 — GATE-0 #4 closed (Codeberg mirror or dated human-authorised deferral) and #7 closed (IA named human distinct from every author + 10 signed correction annotations, 0 misses); **and** all ten GATE-1 checks pasted with raw output, including a fresh ≥0.80 recomputation, non-author re-auditor sign-off, five paid real-AT session logs, `reuse==6.3.0` `lint-file` output (**pending F-3**), a real watch `--dry-run` paste with the two LINK-001 misses triaged, and a backlog-cleared artefact; plus a dated `REVIEWER-WAVE1-RECERT.md`, disposal of the three untracked files, and a recorded D2-R scope decision.
- **Result:**
  - **PROVEN (exactly what is PROVEN):** (1) a public GitHub repository exists at `github.com/nedaktov-ops/HUMANUXUI`, `private=False`, `default_branch=main`, remote HEAD `b660630f…`, with `origin` configured — `SUPERVISOR-FINAL-BUILD.md` §2 row 2, `REVIEWER-FINAL-BUILD.md` §2.1. (2) Five commits `01c1f8e`/`5b415a2`/`1f83d58`/`854330d`/`b660630` exist and carry DCO self-sign-off — `REVIEWER-FINAL-BUILD.md` §2.1–2.2. (3) A 78-line baseline (`evidence/baseline-current.sha256`) and a fresh manifest diff exit 0 — `REVIEWER-FINAL-BUILD.md` §2.6. (4) `mkdocs build --strict` exit 0 with a zero-rewrite diff (`evidence/build-strict.md`; `REVIEWER-FINAL-BUILD.md` §2.9–2.10). (5) D1 strips and the scoped D2 headers are landed and independently reopened — `REVIEWER-FINAL-BUILD.md` §2.11–2.12. (6) The recorded gate status itself is documented: GATE-0 **6/8 provable**, GATE-1 **4 PASS / 2 PARTIAL / 4 NOT PROVEN** (`SUPERVISOR-FINAL-BUILD.md` §3); neither gate is green.
  - **NOT PROVEN (exactly what is NOT PROVEN):** Codeberg mirror; IA named human and IA-signed correction annotations; named non-author sign-off (all reviewers/supervisors are advisory AI and DCO is self-sign-off only); user test — **NOT RUN**, `RESULT: NOT PROVEN`; REUSE/SPDX scan — **pending F-3**, no `reuse lint-file` output artefact; live registry resolver governance (untracked, no PACE entry/handoff/certification); fresh ≥0.80 recomputation; ≥36-finding persisted spot-check log; real watch first report with LINK-001 misses triaged; research §8 backlog cleared; V1–V9 ratification in ADR-0001; D2-R programme-wide scope decision; standalone dated `F-D1`/`F-D2` fleet records and a `REVIEWER-WAVE1-RECERT.md`; GATE-0 green; GATE-1 green; GATE-2; Wave 2; any "accessible"/"validated"/new-certification badge; and the "wow"/100× claim (deferred to GATE-2 with measurement).
  - **No certification is claimed by this entry.** "CERTIFIED" in the referenced records applies only to the three inherited, sampled, dated corpora (research 1,566 @ 96.4%; psychology 627 / 154-of-154; future stack 457 recs / 315 HIGH / 22 conflicts closed) and to the Wave 0 **written packets** — never to a gate pass, a named-human approval, a census, or a new badge.
- **Follow-up / unblock condition:** Execute `SUPERVISOR-FINAL-BUILD.md` §4 items 1–9 and `REVIEWER-FINAL-BUILD.md` §5 items 1–5 in order with pasted raw output; name the IA (distinct from every author) and supply all `[NAMED HUMAN — to be confirmed]` values without inventing a person; dispose of the three untracked files; close REUSE-1 (**pending F-3**) and D2-R; re-certify D1/D2 by reopening files; then have `nedaktov-ops` run GATE-0 and GATE-1 and paste the raw output. **Wave 2 may NOT start until GATE-1 is green with pasted raw output and a named, non-author human sign-off.**

---

## 8. Zero-budget packet decisions — D-015 … D-020

> **Recorder:** FIX AGENT ZB-F2 (*provenance recorder with a long memory* — records decisions from dated files; ran no gate, no git command and no approval; claims no gate green).
> **Authority:** `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md` §5.1 template and §5.2 register (D-015…D-020); `40-OPERATIONS/ZERO-BUDGET-PROOF.md` §2 (acceptance commands and raw-output locations); gate truth copied verbatim from `40-OPERATIONS/GATE-STATUS.md` (GATE-0 / GATE-1 / GATE-2 all **NOT GREEN**). Lane definitions and invariants in §1–§2 are unchanged; the existing D-001…D-003 entries above are not altered by this append.
> **Rule:** a pointer is not pasted output. Every Result below is **NOT PROVEN — Cost: 0** until nedaktov-ops pastes raw output after human confirmation. No person is invented: PM/LM/IA remain `[NAMED HUMAN — to be confirmed]`.

### D-015 — ZB-A01: real stdlib canon ETL

- **Date / actor:** 2026-11-29 / code agent ZB-A01 (*Stdlib canon fundamentalist* — writes files only; recorded by FIX AGENT ZB-F2, provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** packet ZB-A01 (`ZERO-BUDGET-PM-PLAN.md` §3.2, §5.2 D-015); acceptance command and raw-output location in `ZERO-BUDGET-PROOF.md` §2. Deliverables: `scripts/canon_etl.py`, `canon/data/findings.jsonl`, `canon/data/repos.jsonl`, `canon/canon.sqlite`, `evidence/canon_manifest.sha256`; corpus read-only; §0 `fs-23.md` hash conflict recorded as `BLOCKED — PM disposition required`.
- **Primary:** Write `scripts/canon_etl.py` + `canon/data/*` + `canon/canon.sqlite`; read-only over 78 files; `Cost: 0`.
- **Alternate:** Emit JSONL only and defer SQLite if `sqlite3` version cannot be proven; state the deferral, no gate advance.
- **Contingency:** Vault-only record with `BLOCKED — PM disposition required` on the §0 corpus-hash conflict; no rebuild; never advances a gate.
- **Emergency:** Any corpus byte changed, any hash claimed without paste, any pip/network use → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001; Alternate is the documented reversible fallback; Contingency/Emergency defined above. No lane change has been recorded.
- **Evidence required to close (acceptance command pointer):** `python3 $ROOT/scripts/canon_etl.py --root $ROOT --build && python3 $ROOT/scripts/canon_etl.py --root $ROOT --check`; plus byte-identical double rebuild and current manifest printed; raw output into `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A01-handoff.md`.
- **Result:** **NOT PROVEN — Cost: 0** — decision and files recorded only; no raw output pasted and no gate advanced.
- **Follow-up / unblock condition:** supervisor value/zero-cost verdict, reviewer correctness verdict, named non-author human confirmation, then `nedaktov-ops` runs the check and pastes raw output.

### D-016 — ZB-A02: `verify:live` fail-closed

- **Date / actor:** 2026-11-29 / code agent ZB-A02 (*Fail-closed entry-point maintainer* — writes files only; recorded by FIX AGENT ZB-F2, provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** packet ZB-A02 (`ZERO-BUDGET-PM-PLAN.md` §3.2, §5.2 D-016); acceptance command and raw-output location in `ZERO-BUDGET-PROOF.md` §2. Deliverables: `ROOT/justfile` (`verify-live` + `_guard-live`), `ROOT/tests/verify_meta.bats`; offline `verify` stays authoritative; UNTRACKED-1 disposal remains `nedaktov-ops`; contact from owner env `HUX_CONTACT` (empty ⇒ fail closed).
- **Primary:** Add `verify-live` + `_guard-live` + extended Bats; offline `verify` unchanged; `Cost: 0`.
- **Alternate:** Keep live path as a standalone documented command if just grammar conflicts; no hidden workflow.
- **Contingency:** Leave resolver untracked/quarantined; publish `NOT PROVEN`, do not touch GATE-1.
- **Emergency:** Missing contact treated as skip, 429 cached as success, `--skip` introduced, or credential printed → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001; Alternate is the documented reversible fallback; Contingency/Emergency defined above. No lane change has been recorded.
- **Evidence required to close (acceptance command pointer):** `just --justfile $ROOT/justfile verify` ; `env -u HUX_CONTACT just --justfile $ROOT/justfile verify-live` ; `bats $ROOT/tests/verify_meta.bats` — raw output into `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A02-handoff.md`.
- **Result:** **NOT PROVEN — Cost: 0** — decision and files recorded only; no raw output pasted and no gate advanced.
- **Follow-up / unblock condition:** supervisor value/zero-cost verdict, reviewer correctness verdict, named non-author human confirmation, then `nedaktov-ops` runs the checks and pastes raw output.

### D-017 — ZB-A03: free axe-core smoke

- **Date / actor:** 2026-11-29 / code agent ZB-A03 (*Local smoke auditor* — writes files only; recorded by FIX AGENT ZB-F2, provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** packet ZB-A03 (`ZERO-BUDGET-PM-PLAN.md` §3.2, §5.2 D-017); acceptance command and raw-output location in `ZERO-BUDGET-PROOF.md` §2. Deliverables: `ROOT/scripts/axe_smoke.mjs`, `ROOT/evidence/axe-smoke.md` (template with `Result: NOT PROVEN (smoke only)`); axe-core 4.14.1 installed with `--no-save` to a temp dir; smoke only, never a conformance result.
- **Primary:** Temp npm install + local Node runner + evidence template; `Cost: 0`.
- **Alternate:** jsdom fallback if no browser binary; still `NOT PROVEN (smoke only)`.
- **Contingency:** Report template only with no run; no "accessible" claim; never advances a gate.
- **Emergency:** Hosted audit service, paid tier, lockfile or badge endpoint appears → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001; Alternate is the documented reversible fallback; Contingency/Emergency defined above. No lane change has been recorded.
- **Evidence required to close (acceptance command pointer):** `npm install --no-save --prefix /tmp/opencode/hux-axe axe-core@4.14.1` ; `node $ROOT/scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1` — raw output into `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A03-handoff.md`.
- **Result:** **NOT PROVEN — Cost: 0** — smoke only; no raw output pasted and no gate advanced.
- **Follow-up / unblock condition:** supervisor value/zero-cost verdict, reviewer correctness verdict, named non-author human confirmation, then `nedaktov-ops` runs the smoke test and pastes raw output.

### D-018 — ZB-A04: zero-budget volunteer protocol

- **Date / actor:** 2026-11-29 / code agent ZB-A04 (*Reciprocity realist* — writes files only; recorded by FIX AGENT ZB-F2, provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** packet ZB-A04 (`ZERO-BUDGET-PM-PLAN.md` §3.2, §5.2 D-018); acceptance command and raw-output location in `ZERO-BUDGET-PROOF.md` §2. Deliverables: `ROOT/docs/user-test/protocol.md`, `round-1-record.md`, `volunteer-call.md`, `consent.md`, `reciprocity.md`; protocol identical to bible §6 action 1.8; **five volunteer sessions, unpaid, not yet run (RESULT: NOT PROVEN)**; GATE-1 #8 stays open.
- **Primary:** Reassign the two W1-A09 files + three new volunteer/consent/reciprocity files; identical fixed tasks and AT; `Cost: 0`.
- **Alternate:** Run a paper dry-run of the protocol with no sessions booked, labelled `NOT PROVEN`.
- **Contingency:** Keep blank session tables; no booking, no gate #8 claim; never advances a gate.
- **Emergency:** Any payment, gift, voucher, paid recruitment, invented participant name, or dropped AT control → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001; Alternate is the documented reversible fallback; Contingency/Emergency defined above. No lane change has been recorded.
- **Evidence required to close (acceptance command pointer):** `grep -Rin 'remuneration' $ROOT/docs/user-test/ && grep -Fq 'RESULT:' $ROOT/docs/user-test/round-1-record.md` (full banned-string and marker greps in plan §3.2) — raw output into `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A04-handoff.md`.
- **Result:** **NOT PROVEN — Cost: 0** — sessions 0/5 run; no raw output pasted and no gate advanced.
- **Follow-up / unblock condition:** supervisor value/zero-cost verdict, reviewer correctness verdict, named non-author human confirmation, then five volunteer sessions run and `nedaktov-ops` pastes raw logs.

### D-019 — ZB-A05: Codeberg mirror preparation

- **Date / actor:** 2026-11-29 / code agent ZB-A05 (*Credential-free mirror preparer* — writes files only; recorded by FIX AGENT ZB-F2, provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** packet ZB-A05 (`ZERO-BUDGET-PM-PLAN.md` §3.2, §5.2 D-019); acceptance command and raw-output location in `ZERO-BUDGET-PROOF.md` §2. Deliverables: `ROOT/scripts/mirror_codeberg.sh`, `ROOT/evidence/codeberg-mirror-template.md`; remote URL only from owner-supplied `CODEBERG_REMOTE`; GATE-0 #4 stays open; no agent performs a push.
- **Primary:** Write script + proof template; owner supplies `CODEBERG_REMOTE`; `Cost: 0`.
- **Alternate:** Script generates a paste-ready command block only if bash guard cannot be tested.
- **Contingency:** Owner records a dated deferral; GATE-0 #4 stays open; never advances a gate.
- **Emergency:** Agent runs a push, reads/prints a credential, or hard-codes a URL/token → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001; Alternate is the documented reversible fallback; Contingency/Emergency defined above. No lane change has been recorded.
- **Evidence required to close (acceptance command pointer):** `bash -n $ROOT/scripts/mirror_codeberg.sh` ; `env -u CODEBERG_REMOTE bash $ROOT/scripts/mirror_codeberg.sh --dry-run` — raw output into `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A05-handoff.md`.
- **Result:** **NOT PROVEN — Cost: 0** — push not run; no raw output pasted and no gate advanced.
- **Follow-up / unblock condition:** supervisor value/zero-cost verdict, reviewer correctness verdict, owner supplies `CODEBERG_REMOTE` after human confirmation, then `nedaktov-ops` performs the push and pastes raw output.

### D-020 — ZB-A06: consolidated proof + README

- **Date / actor:** 2026-11-29 / code agent ZB-A06 (*Consolidated proof keeper* — writes files only; recorded by FIX AGENT ZB-F2, provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** packet ZB-A06 (`ZERO-BUDGET-PM-PLAN.md` §3.2, §5.2 D-020); acceptance command and raw-output location in `ZERO-BUDGET-PROOF.md` §2. Deliverables: `VAULT/40-OPERATIONS/ZERO-BUDGET-PROOF.md`; `ROOT/README.md`; `ROOT/docs/start-here.md`; exact authority sentence preserved byte-for-byte: `The ADR is the sole build plan and \`fs-*.md\` are evidence.`
- **Primary:** Write proof record + amend README/start-here stale lines only; `Cost: 0`.
- **Alternate:** Proof record alone if README ownership disputed; log the dispute, no silent edit.
- **Contingency:** Keep stale text flagged in the defect register; no gate claim; never advances a gate.
- **Emergency:** Any green gate claim, invented name, `wow`/`accessible`/`validated` claim, or corpus edit → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001; Alternate is the documented reversible fallback; Contingency/Emergency defined above. No lane change has been recorded.
- **Evidence required to close (acceptance command pointer):** `grep -Fq 'sole build plan' $ROOT/README.md && grep -Fq 'fs-*.md are evidence' $ROOT/README.md` — raw output into `VAULT/30-EVIDENCE/reviews/handoffs/ZB-A06-handoff.md` and `ZERO-BUDGET-PROOF.md`.
- **Result:** **NOT PROVEN — Cost: 0** — proof record and stale-text corrections recorded only; no raw output pasted and no gate advanced.
- **Follow-up / unblock condition:** supervisor value/zero-cost verdict, reviewer correctness verdict, named non-author human confirmation, then `nedaktov-ops` pastes the raw greps.

---

**End of append.** D-015…D-020 contribute evidence only; none advances a gate. Gate status is unchanged and copied verbatim: GATE-0 **NOT GREEN**, GATE-1 **NOT GREEN**, GATE-2 **NOT GREEN — 0/6**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 9. Owner decisions 2026-11-29 — D-021 … D-025

> **Recorder:** RECORD AGENT R-1 (*provenance recorder* — an owner decision without a dated, file-backed record did not happen; never inflate a gate, never hide a failed push — no gate, no git write, no credential, no invented person, no green claim).
> **Authority:** `40-OPERATIONS/OWNER-DECISIONS.md` §1/§2 and `40-OPERATIONS/GATE-STATUS.md` §5 (owner decisions dated 2026-11-29); gate truth copied verbatim from `GATE-STATUS.md` §0/§5 (GATE-0 / GATE-1 NOT GREEN, GATE-2 0/6 blocked). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-020 above are not altered by this append.
> **Rule:** every Result below is a **recording of an owner decision (Cost: 0)**, not a gate pass. No gate is advanced. No person is invented: "Ned Aktov" is the owner-supplied principal name; the operating agent's git author identity is `nedaktov-ops`.

### D-021 — Independent Auditor appointed (Ned Aktov), independence caveat pending

- **Date / actor:** 2026-11-29 / owner Ned Aktov (decision); recorded by RECORD AGENT R-1 (provenance recorder — no gate, no git write, no credential, no green claim, no person invented).
- **Context (file-backed):** `OWNER-DECISIONS.md` §1 row 1; `GATE-STATUS.md` §5 and §3 constraint 1; GATE-0 #7 and GATE-1 #5. Owner wording: "Independent Auditor = Ned Aktov, the owner." Recorded as: **"IA appointed: Ned Aktov (owner); independence caveat: owner is the project principal, not the author of the agent-written artefacts; must be explicitly accepted at GATE sign-off."** Read-only `git config` → `user.name=nedaktov-ops`, `user.email=nedaktov@gmail.com`.
- **Primary:** Name the IA as Ned Aktov (owner) and record the caveat; seek explicit acceptance at GATE sign-off plus pasted 10 signed annotations (0 misses) and a named non-author sign-off; `Cost: 0`.
- **Alternate:** Keep the role holder named but defer the independence acceptance, logging it explicitly as pending; no gate advance.
- **Contingency:** Record the appointment only; retain `[NAMED HUMAN — to be confirmed]` for the acceptance/sign-off slots; no gate claim and no assertion that independence is satisfied.
- **Emergency:** Any claim that independence is fully satisfied without acceptance, or any author named as IA of their own artefact → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — owner decision dated and recorded; the caveat keeps acceptance pending by construction. Alternate/Contingency/Emergency defined above. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** explicit independence acceptance at GATE sign-off + 10 signed correction annotations with 0 misses + named non-author sign-off; pointer to `OWNER-DECISIONS.md` §1 row 1 and `GATE-STATUS.md` §5.
- **Result:** **RECORDED — Cost: 0** — IA named; independence caveat **not** accepted; GATE-0 #7 / GATE-1 #5 remain **NOT PROVEN**; no gate advanced.
- **Follow-up / unblock condition:** owner explicitly accepts the caveat at GATE sign-off; paste the signed artefacts and non-author sign-off; then `nedaktov-ops` runs the formal gate check.

### D-022 — Public registry contact approved; live gate PASS (evidence only)

- **Date / actor:** 2026-11-29 / owner Ned Aktov (decision); recorded by RECORD AGENT R-1 (provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §1 row 2; `GATE-STATUS.md` §5; `evidence/live-report.md` (`checked_at 2026-11-29T02:36:53Z`, label "LIVE REGISTRY COMPARISON (not a certification gate)", `gate: PASS`). Owner approved contact `nedaktov@gmail.com` (typed `nedaktov"gmail.com`, interpreted as the git-config email). Live gate: 4 MATCH, 8 requests, RESOLVER_ERROR=0, exit 0.
- **Primary:** Pin the contact value and record the live-registry PASS as evidence only; `Cost: 0`.
- **Alternate:** Keep the contact exactly as typed and log the interpretation as an open note; no gate advance.
- **Contingency:** Record the contact only; flag the live result "not a certification gate"; make no GATE-1 #4 recomputation claim.
- **Emergency:** Any 429/5xx cached as success, `--skip` introduced, credential printed, or live PASS claimed as a certification gate → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — owner approved the contact and the live gate was run; result is recorded strictly as evidence. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** `evidence/live-report.md` raw output (MATCH 4, requests 8, RESOLVER_ERROR 0, exit 0); explicitly marked **not a certification gate**.
- **Result:** **RECORDED — Cost: 0** — contact approved, live gate PASS as evidence only; **not a certification gate**; GATE-1 #4 remains **NOT PROVEN**; no gate advanced.
- **Follow-up / unblock condition:** still requires a fresh GATE-1 #4 `(PASS + 0.5×WEAK)/total` recomputation and human ratification; the live PASS does not substitute.

### D-023 — Codeberg mirror repo created; push FAILED (GATE-0 #4 open)

- **Date / actor:** 2026-11-29 / owner Ned Aktov (repo/push decision); recorded by RECORD AGENT R-1 (provenance recorder — records the failed push; no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §1 row 3 and §2; `GATE-STATUS.md` §5 and GATE-0 #4; `evidence/codeberg-mirror-template.md` (still `Result: NOT PROVEN`). Repo created at `https://codeberg.org/NedAktov/HUMANUXUI`; `git ls-remote` succeeded (public read); `git push --mirror codeberg` **FAILED** ("could not read Username for 'https://codeberg.org'"); SSH test failed (`Permission denied (publickey)`).
- **Primary:** Record the repo creation and the failed push verbatim; owner configures a Codeberg HTTPS credential/token via git credential helper in their own session, then runs `git push --mirror https://codeberg.org/NedAktov/HUMANUXUI.git`; `Cost: 0`.
- **Alternate:** Owner adds an authorised SSH key to the Codeberg account and pushes over SSH instead; still owner-run, still paste raw output; no agent push.
- **Contingency:** Owner records a dated deferral; GATE-0 #4 stays open; no mirror claimed.
- **Emergency:** Any agent-run push, any credential read/printed, any mirror claimed without raw push-success output, or any hiding of the failure → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** (HTTPS credential helper then push) is the owner handoff; Alternate is the owner's SSH option; Contingency/Emergency defined above. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** paste raw `git ls-remote` and `git push --mirror https://codeberg.org/NedAktov/HUMANUXUI.git` output with exit codes, date, actor and mirrored commit SHA matching the source into `evidence/codeberg-mirror-template.md`. **Do NOT paste tokens into chat.**
- **Result:** **RECORDED — Cost: 0** — repo exists, `git ls-remote` OK, `git push --mirror` **FAILED**, SSH denied; **no mirror pushed**; GATE-0 #4 remains **NOT PROVEN**; no gate advanced.
- **Follow-up / unblock condition:** owner configures the credential and pushes in their own session; paste both raw outputs; named non-author sign-off; then `nedaktov-ops` runs the formal check.

### D-024 — Volunteer recruitment deferred ("recruit later, keep building")

- **Date / actor:** 2026-11-29 / owner Ned Aktov (decision); recorded by RECORD AGENT R-1 (provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §1 row 4; `GATE-STATUS.md` §5 and GATE-1 #8; `docs/user-test/round-1-record.md` (`RESULT: NOT PROVEN`, sessions 0/5); `evidence/axe-smoke.md` (`NOT PROVEN (smoke only)`). Owner wording (verbatim): "recruit later, keep building".
- **Primary:** Record the deferral verbatim; user test stays **NOT RUN** (0/5 sessions), **Cost: 0**; building continues; Wave 2 stays closed.
- **Alternate:** Run a paper dry-run of the protocol with no sessions booked, labelled `NOT PROVEN`.
- **Contingency:** Keep blank session tables; no booking, no GATE-1 #8 claim; no accessibility/conformance claim.
- **Emergency:** Any payment, gift, voucher, paid recruitment, invented participant name, or dropped AT control → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — owner explicitly deferred recruitment; no sessions booked, zero cost. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** five real AT sessions (NVDA/Orca/VoiceOver) with raw logs pasted into `docs/user-test/round-1-record.md`; pointer to `docs/user-test/protocol.md`.
- **Result:** **RECORDED — Cost: 0** — recruitment deferred, user test **NOT RUN** (0/5); GATE-1 #8 remains **NOT PROVEN**; no gate advanced. Axe-core smoke is not conformance.
- **Follow-up / unblock condition:** owner re-commissions recruitment; five AT sessions run; `nedaktov-ops` pastes raw logs; then GATE-1 #8 may be re-evaluated.

### D-025 — GitHub Pages published (hosting fact, not a gate)

- **Date / actor:** 2026-11-29 / owner Ned Aktov (publication confirmation); recorded by RECORD AGENT R-1 (provenance recorder — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §1 row 5; `GATE-STATUS.md` §5. Owner confirmation: site live at `https://nedaktov-ops.github.io/HUMANUXUI/`, HTTP 200 verified, 92 pages, `gh-pages` branch contains only site files (142 files, no code/tests/sidecars); Pages source `gh-pages:/`, `build_type: legacy`, `status: built`. No separate pasted raw HTTP/tree artefact in `evidence/`.
- **Primary:** Record the owner-confirmed publication as a hosting fact (HTTP 200, 92 pages, clean `gh-pages` tree, source/legacy/built); `Cost: 0`.
- **Alternate:** Record the publication without the page-count/tree details if the confirmation is partial; flag unknown fields; no gate advance.
- **Contingency:** Record the owner statement only, with no separate raw artefact; make no certification claim.
- **Emergency:** Any "validated"/"accessible"/"wow"/certification claim, or code/tests/sidecars found on `gh-pages` → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — owner confirmation included full details; recorded as hosting fact only. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** no gate acceptance command — publication is a hosting fact; optional owner-supplied raw HTTP 200/tree output into `evidence/` if desired. `evidence/build-strict.md` is the earlier strict-build result, not a Pages check.
- **Result:** **RECORDED — Cost: 0** — Pages live (HTTP 200), 92 pages, `gh-pages` clean (142 files); **no gate advanced**; no certification claim.
- **Follow-up / unblock condition:** none for gates; optional file-backed HTTP artefact if the owner wants one.

---

**End of append.** D-015…D-025 contribute evidence/owner-decision records only; none advances a gate. Gate status is unchanged and copied verbatim: GATE-0 **NOT GREEN** (Codeberg push + IA acceptance outstanding), GATE-1 **NOT GREEN** (no volunteer sessions; axe smoke only), GATE-2 **NOT GREEN — 0/6 / blocked**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 10. Mirror verification and IA acceptance — D-026 … D-027 (dated 2026-11-29)

> **Recorder:** RECORD AGENT R-2 (*evidence-gated record keeper* — a gate closes only on pasted raw output, never on assertion; an ambiguous item is reported as ambiguous, never forced green — no gate, no git write, no credential, no invented person, no green claim). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-025 above are not altered by this append.
> **Rule:** each Result below is a recording of a verified observation or an owner decision (**Cost: 0**), not a gate pass. Gate truth copied from `GATE-STATUS.md` §6: GATE-0 **NOT GREEN — single open item #8**, GATE-1 **NOT GREEN**, GATE-2 **NOT GREEN — 0/6 / blocked**; Wave 2 stays closed.

### D-026 — Codeberg mirror verified (three equal hashes); GATE-0 #4 PASS

- **Date / actor:** 2026-11-29 / owner Ned Aktov ("Codeberg pushed"); verified read-only by RECORD AGENT R-2 (no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §3 addendum; `GATE-STATUS.md` §6.1 #4 and §6.2; `GATE-0-SIGNOFF.md`. Supersedes the earlier failed-push record at `OWNER-DECISIONS.md` §1 row 3 / §2 and PACE D-023 (which recorded the failure, correctly, at that time).
- **Primary:** Verify the mirror with read-only `git rev-parse` / `git ls-remote` against local, GitHub origin and Codeberg, paste all three raw outputs, then record GATE-0 #4 PASS; `Cost: 0`.
- **Alternate:** Owner pastes their own raw `git push --mirror` success output into `evidence/codeberg-mirror-template.md`; same PASS outcome, no integrity trade-off, reversible.
- **Contingency:** If any hash differs or a remote is unreachable, record the mismatch verbatim and hold #4 at NOT PROVEN; never infer a mirror from a repo's mere existence.
- **Emergency:** Any agent-run push, credential read/print, or mirror claim without matching raw hashes → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — the verification was performed read-only and all raw outputs are pasted; no integrity trade-off and no credential handling. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** `git rev-parse main` → `79a5f96c811c5ce853578cd440f4c8dc87079679`; `git ls-remote origin main` → `79a5f96c811c5ce853578cd440f4c8dc87079679 refs/heads/main`; `git ls-remote codeberg main` → `79a5f96c811c5ce853578cd440f4c8dc87079679 refs/heads/main` and `… refs/remotes/origin/main`. Raw block in `GATE-STATUS.md` §6.2 and `OWNER-DECISIONS.md` §3 addendum.
- **Result:** **RECORDED — Cost: 0** — three hashes identical; GATE-0 #4 = **PASS**; no credential handled, no push performed by this recorder; GATE-0 overall still **NOT GREEN** (#8 open).
- **Follow-up / unblock condition:** none for #4; the reviewer's ruling on #8 is the only remaining GATE-0 question.

### D-027 — IA acceptance with recorded independence caveat

- **Date / actor:** 2026-11-29 / owner Ned Aktov (acceptance); recorded by RECORD AGENT R-2 (no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §3 addendum; `GATE-STATUS.md` §6.1 #7; `GATE-0-SIGNOFF.md`; earlier caveat at `OWNER-DECISIONS.md` §1 row 1 and PACE D-021. Owner wording (verbatim): "Codeberg pushed. Also, I accept Ned Aktov as IA with the recorded independence caveat." Accepted **with** the caveat already recorded — owner is the project principal, not the author of the agent-written artefacts; operating git identity `nedaktov-ops` / `nedaktov@gmail.com`. The quote does **not** supply 10 signed annotations or a named non-author sign-off.
- **Primary:** Record the verbatim acceptance, mark the IA item **PASS WITH CAVEAT**, and explicitly scope out the annotation/sign-off artefacts; `Cost: 0`.
- **Alternate:** Record the acceptance as pending until the signed annotations are pasted; same outcome, no integrity trade-off.
- **Contingency:** Keep the caveat text recorded verbatim and make no claim that independence was waived or that GATE-0 is green; no gate advance.
- **Emergency:** Any claim that the caveat is removed, any author named as IA of their own artefact, or any GREEN claim built on the quote alone → freeze all writes and pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — owner acceptance is dated and pasted verbatim; recorded with the caveat intact and the supporting-artefact limit stated. No lane change recorded.
- **Evidence required to close (acceptance command pointer):** owner verbatim quote in `OWNER-DECISIONS.md` §3 addendum and `GATE-0-SIGNOFF.md` signature block `IA: Ned Aktov (owner) — accepted with recorded caveat, 2026-11-29`; read-only `git config user.name/user.email` → `nedaktov-ops` / `nedaktov@gmail.com`.
- **Result:** **RECORDED — Cost: 0** — IA item = **PASS WITH CAVEAT**; caveat accepted, not waived; 10 signed annotations and named non-author sign-off **not** supplied by this quote; GATE-0 overall still **NOT GREEN** (#8 open).
- **Follow-up / unblock condition:** if the full original #7 wording is to be closed, paste the 10 signed annotations (0 misses) and a named non-author sign-off; GATE-1 #5 remains governed by its own unblock condition.

---

**End of append.** D-026…D-027 are evidence/owner-decision records only; neither advances a gate to GREEN. Gate status from `GATE-STATUS.md` §6: GATE-0 **NOT GREEN — single open item #8 (reviewer ruling requested)**, GATE-1 **NOT GREEN**, GATE-2 **NOT GREEN — 0/6 / blocked**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 11. Decision to keep building without volunteers — D-028 (dated 2026-11-29)

> **Recorder:** RECORD AGENT L-3 (*gate bookkeeper* — every gate check points to a pasted raw artefact or is marked NOT PROVEN; no inference, no green by proximity — no gate, no git write, no credential, no invented person, no green claim). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-027 above are not altered by this append.
> **Rule:** this Result is a **recording of an owner decision (Cost: 0)**, not a gate pass. Gate truth copied verbatim from `GATE-STATUS.md` §2/§6 and the ten-check index `40-OPERATIONS/GATE-1-EVIDENCE-BUNDLE.md`: GATE-1 **NOT GREEN** (3 PASS / 3 PARTIAL / 4 NOT PROVEN); five volunteer sessions **NOT RUN**; axe **SMOKE ONLY**; Wave 2 stays closed.

### D-028 — Keep building without volunteer sessions ("recruit later")

- **Date / actor:** 2026-11-29 / owner Ned Aktov (decision); recorded by RECORD AGENT L-3 (gate bookkeeper — no gate, no git write, no credential, no green claim).
- **Context (file-backed):** `OWNER-DECISIONS.md` §1 row 4 and `GATE-STATUS.md` §5 — owner wording (verbatim): **"recruit later, keep building"**. `docs/user-test/round-1-record.md:17` `Sessions run: 0 of 5. Raw logs pasted: 0 of 5. Issues confirmed by two reviewers: 0.`; seats S1–S5 at lines 31–35 are all `NOT RUN` and `RESULT: NOT PROVEN`. `evidence/axe-smoke.md:3` `Result: NOT PROVEN (smoke only)`, line 90 `result=SMOKE ONLY (not a certification result)` at `violations=0`. Earlier recording of the same deferral at PACE D-024; this entry re-records it against the ten-check evidence bundle and states all four lanes. GATE-1 #8 stays **NOT PROVEN**; no "accessible" / conformance claim may be published.
- **Primary (P):** ADR-governed, evidence-first path — keep the protocol, consent, reciprocity and blank session register as the authoritative record; continue non-gate building; leave GATE-1 #8 **NOT RUN / NOT PROVEN** and Wave 2 closed; `Cost: 0`.
- **Alternate (A):** Same outcome, different mechanism, no integrity trade-off — run a **paper dry-run** of the protocol with no sessions booked, labelled `NOT PROVEN`, and keep the five seats `NOT RUN`; reversible and logged; no gate advance.
- **Contingency (C):** Degraded but safe — keep the blank session tables and the axe result as smoke-only data only; publish no accessibility, conformance or "validated" claim; never upgrade a shallow fallback scan or a deferred recruitment to a gate pass; never advances a gate.
- **Emergency (E):** Freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `40-OPERATIONS/`, notify the human owner; never self-resolve. Triggers: any payment, gift card, voucher, paid recruitment, invented participant name, dropped AT control, or any "accessible"/conformance/"wow" claim built on zero volunteer sessions.
- **Chosen lane + rationale:** **PRIMARY** — the owner explicitly deferred recruitment ("recruit later, keep building"), so building continues at zero cost while the session register stays `NOT RUN` and GATE-1 #8 stays NOT PROVEN. Alternate/Contingency/Emergency are defined above. No lane change recorded.
- **Evidence required to close:** five real volunteer AT sessions (NVDA/Orca/VoiceOver) with raw logs pasted into `docs/user-test/round-1-record.md`, issues filed and triaged with regression checks and two-reviewer confirmation; pointer to `docs/user-test/protocol.md`. `evidence/axe-smoke.md` remains smoke-only and does not substitute.
- **Result:** **NOT PROVEN — Cost: 0** — recruitment deferred, user test **NOT RUN** (0/5 sessions), axe **SMOKE ONLY**; no gate advanced.
- **Follow-up / unblock condition:** owner re-commissions recruitment; five sessions run; `nedaktov-ops` pastes raw logs; only then may GATE-1 #8 be re-evaluated. **Wave 2 may NOT start until GATE-1 is green with pasted raw output and a named, non-author human sign-off.**

---

**End of append.** D-028 is an owner-decision record only; it advances no gate. Gate status is unchanged and copied verbatim from `GATE-STATUS.md` §2/§6 and `40-OPERATIONS/GATE-1-EVIDENCE-BUNDLE.md`: GATE-0 **NOT GREEN**, GATE-1 **NOT GREEN** (3 PASS / 3 PARTIAL / 4 NOT PROVEN), GATE-2 **NOT GREEN — 0/6 / blocked**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 12. Comparator fix and sampled re-audit — D-029 (dated 2026-11-29)

> **Recorder:** RECORD AGENT R-3 (*gate bookkeeper* — a stale NOT PROVEN does not stand once raw evidence lands; a green claim never outruns its scope — no GATE-0/1/2 gate, no git write, no credential, no corpus edit, no invented person, no gate-level green claim; only read-only offline control/Bats checks were re-run). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-028 above are not altered by this append.
> **Rule:** the Result below is **PROVEN only for the 40/40 sampled re-audit and the comparator repair**. It is **NOT a certification gate** and advances no gate.

### D-029 — Comparator fix: eliminate the 10 false failures; re-audit 40/40

- **Date / actor:** 2026-11-29 / recorded by RECORD AGENT R-3 (gate bookkeeper — no gate run, no git write, no credential, no corpus edit). Repair performed by the fix agent I-3 (`evidence/comparator-fix.md`); root causes established by investigation agents I-1 (`40-OPERATIONS/INVESTIGATION-MISMATCH.md`) and I-2 (`40-OPERATIONS/INVESTIGATION-RESOLVER-ERRORS.md`). Cost: 0.
- **Context (file-backed):** the pre-fix sampled re-audit logged `findings=40 MATCH=30 MISMATCH=2 RESOLVER_ERROR=8` / `AUDIT-INCOMPLETE` (`evidence/comparator-fix.md`, "Before" block). I-1 found the 2 `MISMATCH` rows were `et al.` author-set equality and quoted-title-harvest false positives, `There is no CORPUS_ERROR`. I-2 found the 8 `RESOLVER_ERROR` rows were `COMPARE_BUG` **8** / `CORPUS_ERROR` **0**, `zero corpus errors, zero network/rate-limit errors` — strict `a.year == b.year` corroboration and incomplete diacritic/particle surname normalisation. No corpus file was edited by any of these agents. `evidence/live-audit-36.md` / `.json` and `evidence/comparator-fix.md` now exist with the post-fix result.
- **Primary (P):** ADR-governed, evidence-first path — keep the comparator repair narrow and each relaxation paired with a negative regression; persist the sampled re-audit as raw evidence; leave the four-verdict vocabulary, the Jaccard 0.80 threshold and the fail-closed `RESOLVER_ERROR` class intact; no bypass flag; record the result as scoped PROVEN and advance no gate.
- **Alternate (A):** Same outcome, different mechanism, no integrity trade-off — replay the fix against offline fixtures only (`python3 scripts/controls.py`, `bats tests/verify_meta.bats`) and label it `NOT PROVEN (offline fixtures)`; reversible and logged; never a substitute for the live sampled re-audit or a gate pass.
- **Contingency (C):** Degraded but safe — preserve the pre-fix `AUDIT-INCOMPLETE` investigations and the raw before/after blocks unchanged, defer the outcome, and keep GATE-1 check 6 at its recorded status; never upgrade a verifier repair into corpus certification, human sign-off or a Wave 2 pass; never advances a gate.
- **Emergency (E):** Freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `40-OPERATIONS/`, and notify the human owner; never self-resolve. Triggers: a corpus edit made to satisfy the comparator, a `--skip` / fail-open path, a fabricated negative control going green, or a certification/accessibility claim built on the sampled 40/40 audit.
- **Chosen lane + rationale:** **PRIMARY** — the two investigations proved zero corpus errors and the fix agent repaired the verifier with bounded changes plus paired negatives; the post-fix sampled re-audit landed as a persisted raw artefact with `MATCH=40 MISMATCH=0 RESOLVER_ERROR=0` and `EXIT=0`. Alternate/Contingency/Emergency are defined above; no lane change recorded.
- **Evidence required to close:** persisted `evidence/live-audit-36.md` / `.json` with zero `MISMATCH` and zero `RESOLVER_ERROR`; `evidence/comparator-fix.md` with raw before/after output and negative-control proof; the two investigation notes establishing zero corpus errors; read-only re-run of `python3 scripts/controls.py` and `bats tests/verify_meta.bats`.
- **Result:** **PROVEN — scoped to the 40/40 sampled re-audit and the comparator repair only.** `evidence/live-audit-36.md`/`.json`: `sample_size 40`, `findings=40 MATCH=40 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=0`, all 40 rows `gate=PASS`, `AUDIT-COMPLETE`, `EXIT=0`; controls re-run 2026-11-29 → `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT`, `controls=4 corrected_match=4/4`, EXIT 0; `bats tests/verify_meta.bats` → `1..11`, `ok 1` … `ok 11`, EXIT 0; negative-control DOI still `NOT_FOUND` / EXIT 1. **This PROVEN result is NOT a certification gate**: the artefact's own caveat is `sampled re-audit; unsampled rows not verified; not a certification gate` and its label is `LIVE REGISTRY COMPARISON (not a certification gate)`. It certifies neither the corpus nor GATE-1, does not satisfy checks 4/5/8, and advances no gate.
- **Follow-up / unblock condition:** GATE-1 remains **NOT GREEN** because the five volunteer sessions are **NOT RUN** (`docs/user-test/round-1-record.md:17`, seats S1–S5 `NOT RUN`) and axe is **SMOKE ONLY** (`evidence/axe-smoke.md:3`, line 90). Checks 1/4/5/9/10 stay as recorded; PM owns any authoritative row update in `GATE-STATUS.md` §2. **Wave 2 may NOT start until GATE-1 is green with pasted raw output and a named, non-author human sign-off.**

---

**End of append.** D-029 is a scoped evidence/recording decision only; it advances no gate. The 40/40 re-audit is **PROVEN** for what it measures and **NOT a certification gate**. Gate status: GATE-1 **NOT GREEN** (five volunteer sessions `NOT RUN`, axe `SMOKE ONLY`), GATE-2 **NOT GREEN — 0/6 / blocked**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 13. Durable auto-mirror decision — D-030 (dated 2026-11-29)

> **Recorder:** RECORD AGENT R-4 (*gate bookkeeper* — a gate that regressed must be explicitly restored with raw evidence, never silently assumed; no GATE-0/1/2 gate was run by this recorder, no git write, no credential, no corpus edit, no invented person, no green claim beyond GATE-0). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-029 above are not altered by this append.
> **Rule:** the Result below is **PROVEN only for the mirror run**. It is **NOT a certification gate** and advances no gate.

### D-030 — Durable auto-mirror to Codeberg via GitHub repository secret (replaces repeated manual pushes)

- **Date / actor:** 2026-11-29 / owner decision (added GitHub repository secret `CODEBERG_TOKEN`, chose durable auto-mirror), recorded by RECORD AGENT R-4 (gate bookkeeper — no gate run, no git write, no credential, no corpus edit). Cost: 0.
- **Context (file-backed):** `OWNER-DECISIONS.md` §4; `GATE-STATUS.md` §9 (freshness regression: GitHub main `99c4cd2`, Codeberg main `79a5f96`, push failing `could not read Username for 'https://codeberg.org'`) and §10 (restoration). Earlier manual-handoff state at `OWNER-DECISIONS.md` §1 row 3 / §2 and PACE D-023; earlier verified manual mirror at PACE D-026. The workflow `.github/workflows/mirror-codeberg.yml` was pushed at commit `02e1bf2`, HEAD `02e1bf21f01725c96c181c42d554b5db53666c34`.
- **Primary (P):** ADR-governed, evidence-first path — keep the mirror credential solely in the GitHub repository secret `CODEBERG_TOKEN`, reference it only as `${{ secrets.CODEBERG_TOKEN }}` in a trigger-gated workflow, paste the raw run log and both `git ls-remote` hashes into the record, restore the regressed GATE-0 #4 on that evidence, label the result scoped PROVEN, and advance no gate.
- **Alternate (A):** Same outcome, different mechanism, no integrity trade-off — the owner's one-off manual `git push --mirror https://codeberg.org/NedAktov/HUMANUXUI.git` from an authenticated session; reversible and logged, but it must be repeated after every push and cannot restore freshness durably. Not chosen.
- **Contingency (C):** Degraded but safe — keep §9's honest regression record intact, leave GATE-0 #4 marked NOT PROVEN until raw mirrored hashes land, and defer the outcome; never assume a push succeeded, never advance a gate on an unproven mirror.
- **Emergency (E):** Freeze all writes and pushes, quarantine the workflow, open a dated incident note in `40-OPERATIONS/`, and notify the human owner; never self-resolve. Triggers: a credential committed or echoed in the workflow/log, an unmasked token in pasted output, or a "green" claim built on an unproven mirror.
- **Chosen lane + rationale:** **PRIMARY** — the owner added the repository secret and chose the durable auto-mirror; run `46222059923` completed `success` with `mirror_push=ok attempt=1` and equal GitHub/Codeberg main hashes, and the token was masked in the log. Alternate/Contingency/Emergency are defined above; no lane change recorded.
- **Evidence required to close:** persisted workflow at commit `02e1bf2` referencing the secret only; the completed successful run ID with raw `mirror_push` / `github_main` / `codeberg_main` lines; equal read-only `git ls-remote` hashes on both forges; run log showing the token masked.
- **Result:** **PROVEN — scoped to the mirror run only.** Run `46222059923` → `status completed`, `conclusion success`, `headSha 02e1bf21f01725c96c181c42d554b5db53666c34`, 8s; log `mirror_push=ok attempt=1`, `github_main=02e1bf21f01725c96c181c42d554b5db53666c34`, `codeberg_main=02e1bf21f01725c96c181c42d554b5db53666c34`, token masked (`MIRROR_URL: ***codeberg.org/NedAktov/HUMANUXUI.git`); read-only `git ls-remote origin` and `git ls-remote codeberg` both `02e1bf21f01725c96c181c42d554b5db53666c34	refs/heads/main`; `reuse lint` exit 0, 204/204. **This PROVEN result is NOT a certification gate**: it restores GATE-0 item #4 only, is trigger-gated CI wiring sanctioned as Stage 1 after GATE-0, and certifies no corpus, no GATE-1 check, and no Wave 2 pass.
- **Follow-up / unblock condition:** GATE-0 is **GREEN (caveated)** per §7 with #4 restored; item #1 stays **PARTIAL** and #7 **PASS WITH CAVEAT**. GATE-1 remains **NOT GREEN** (five volunteer sessions `NOT RUN`, axe `SMOKE ONLY`); GATE-2 **blocked (0/6)**; Wave 2 stays closed until GATE-1 is green with pasted raw output and a named, non-author human sign-off.

---

**End of append.** D-030 is a scoped evidence/recording decision only; it advances no gate. The mirror run is **PROVEN** for what it measures and **NOT a certification gate**. No gate was run or claimed green beyond GATE-0 by this recorder.

---

## 14. Volunteer commitment refusal — D-031 (dated 2026-11-29)

> **Recorder:** RECORD AGENT R-5 (*provenance recorder* — a refusal is a decision, not a defect to be worked around; never fabricate participation, never coerce, never mark a session complete without raw logs; no gate, no git write, no credential, no corpus edit, no invented person, no green claim). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-030 above are not altered by this append.
> **Rule:** the Result below is a **recording of an owner decision (Cost: 0)**, not a gate pass. It records a refusal; it does not work around it. Gate truth copied verbatim from `GATE-STATUS.md` §2/§11: GATE-1 **NOT GREEN** (check 8 NOT PROVEN); five volunteer sessions **NOT RUN**; axe **SMOKE ONLY**; Wave 2 stays closed.

### D-031 — Owner refuses the designated volunteer commitment

- **Date / actor:** 2026-11-29 / owner Ned Aktov (refusal); recorded by RECORD AGENT R-5 (provenance recorder — no gate, no git write, no credential, no green claim). Cost: 0.
- **Context (file-backed):** `OWNER-DECISIONS.md` §5; `GATE-STATUS.md` §11; earlier deferral "recruit later, keep building" at `OWNER-DECISIONS.md` §1 row 4 / PACE D-024 / D-028, now clarified as a refusal of this specific commitment. **Owner statement (verbatim): "Refuse to attend the designated volunteer commitment."** `docs/user-test/round-1-record.md:17` `Sessions run: 0 of 5. Raw logs pasted: 0 of 5.`; seats S1–S5 (lines 31–35) all `NOT RUN`; `RESULT: NOT PROVEN`. No session is booked. The owner will not attend or participate as a volunteer; no coercion or substitution is authorised.
- **Primary (P):** ADR-governed, evidence-first path — **keep the gate blocked**: leave GATE-1 check 8 **NOT RUN / NOT PROVEN**, the five seats `NOT RUN` and the raw-log count at 0/5; **continue non-volunteer work** only; record the refusal verbatim as a decision, never as a defect to be worked around; `Cost: 0`.
- **Alternate (A):** Recruit **other** volunteers (re-open the volunteer call to new participants) **only if the owner explicitly authorises publishing the call** — an explicit owner instruction is required; absent it, no call is published and no recruitment begins. Any sessions run must be real and consented with raw logs pasted; this lane never substitutes the owner or any agent/synthetic participant. Reversible and logged; no gate advance by the act of authorisation alone.
- **Contingency (C):** Degraded but safe — **documentation-only progress**: keep the protocol, consent, reciprocity and blank session register as the authoritative record and record this refusal and the blocked gate, but make **no human-validity claim** (no "accessible" / "validated" / conformance / "wow"); never upgrade documentation, the axe smoke, or a deferred/refused recruitment into a gate pass; never advances a gate.
- **Emergency (E):** Freeze all writes and pushes, open a dated **incident note** in `40-OPERATIONS/`, notify the human owner and **freeze the gate** — never self-resolve. **Triggers:** any fabricated session, invented participant name, synthetic/agent/simulated participant used as a substitute, or any coerced participation. Fabrication/coercion is an incident, not a workaround.
- **Chosen lane + rationale:** **PRIMARY** — the owner explicitly refused the designated volunteer commitment; with no session booked and no authorisation to publish a call, the gate stays blocked and non-volunteer work continues at zero cost. Alternate/Contingency/Emergency are defined above; no lane change recorded, no call published.
- **Evidence required to close:** five real, consented volunteer sessions with raw logs pasted into `docs/user-test/round-1-record.md`, issues filed and triaged with regression checks and two-reviewer confirmation — and, if the participants are not the owner, an explicit owner authorisation to publish the call (Alternate). `evidence/axe-smoke.md` remains smoke-only and does not substitute.
- **Result:** **RECORDED — NOT PROVEN. Cost: 0.** The refusal is recorded as an owner decision; GATE-1 check 8 stays **NOT PROVEN** (0/5 sessions), **GATE-1 NOT GREEN**, Wave 2 blocked; no gate advanced.
- **Follow-up / unblock condition:** owner explicitly authorises publishing the call (Alternate), five real sessions run, `nedaktov-ops` pastes raw logs; only then may GATE-1 #8 be re-evaluated. **Wave 2 may NOT start until GATE-1 is green with pasted raw output and a named, non-author human sign-off.**

---

**End of append.** D-031 is an owner-decision record only; it advances no gate. Gate status unchanged: GATE-0 **GREEN (caveated)** per §7/§10, **GATE-1 NOT GREEN** (five volunteer sessions `NOT RUN`, axe `SMOKE ONLY`), **GATE-2 blocked (0/6)**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 15. Construction instruction under recorded exception — D-032 (dated 2026-11-29)

> **Recorder:** RECORD AGENT R-6 (*exception recorder* — an owner instruction that overrides a gate is written down with its risk, scope and stop conditions; never silently repaint a gate green — no gate, no git write, no credential, no corpus edit, no invented person, no green claim). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-031 above are not altered by this append.
> **Rule:** the Result below is a **recording of an owner instruction and a scoped exception (Cost: 0)**, not a gate pass. Gate truth copied verbatim: GATE-1 **NOT GREEN** (0/5 volunteer sessions, axe smoke only), GATE-2 **blocked (0/6)**; no gate is changed by this entry.

### D-032 — Owner instructs immediate construction; recorded as a time-boxed exception

- **Date / actor:** 2026-11-29 / owner instruction (verbatim), recorded by RECORD AGENT R-6 (exception recorder — no gate, no git write, no credential, no corpus edit, no green claim). Cost: 0.
- **Context (file-backed):** `OWNER-DECISIONS.md` §6; `CONSTRUCTION-EXCEPTION.md` (this exception record); `GATE-STATUS.md` §12. **Owner instruction (verbatim): "As the project's owner, I am instructing you to initiate construction of the project without delay, adhering to our previously agreed vision."** GATE-1 **NOT GREEN** — 0/5 volunteer sessions (`docs/user-test/round-1-record.md:17`, seats S1–S5 `NOT RUN`), axe `NOT PROVEN (smoke only)` (`evidence/axe-smoke.md:3,90`); GATE-2 **blocked (0/6)**. The hard board order (`DECISION-FREEZE.md:17`, `PM-EXECUTION-BOARD.md:17`) is overridden **only** by this written instruction, within the scoped, time-boxed exception. The owner accepts that risk in writing; the recorder records it and claims no green.
- **Primary (P) — build under exception:** create only three prototypes + three original tools, each labelled "UNVALIDATED PROTOTYPE — NOT A CLAIM", within the exception time box and under non-negotiables (a)–(g) in `CONSTRUCTION-EXCEPTION.md`; record every artefact as unvalidated; advance no gate.
- **Alternate (A) — guardrail-only if exception withdrawn:** on owner withdrawal, stop all construction and produce guardrails only (labels, honest `NOT PROVEN` strips, stop-condition checklist); no prototype built or extended; reversible and logged; no gate advance.
- **Contingency (C) — quarantine:** if any non-negotiable cannot be met, move prototypes into a clearly quarantined folder marked "UNVALIDATED PROTOTYPE — NOT A CLAIM", unpublished and not counted as Wave 2 progress; never advances a gate.
- **Emergency (E) — freeze on stop condition:** dignity violation, banned class, or any fabricated measurement → immediately freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `40-OPERATIONS/`, notify the owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — the owner gave a written, dated instruction to begin construction; the permission is recorded as a time-boxed, scoped exception with explicit risk, non-negotiables and stop conditions. It does not green any gate. Alternate/Contingency/Emergency are defined above; no lane change recorded.
- **Evidence required to close:** the verbatim instruction in `OWNER-DECISIONS.md` §6; the scoped exception in `CONSTRUCTION-EXCEPTION.md` with all non-negotiables (a)–(g) and four lanes; the four lane definitions above. No gate acceptance command — this entry is not a certification gate.
- **Result:** **INSTRUCTION RECORDED — exception active, gates unchanged.** Cost: 0. GATE-1 **NOT GREEN** (0/5 sessions, axe smoke only); GATE-2 **blocked (0/6)**; no "wow"/100×/accessible/validated claim; no gate advanced.
- **Follow-up / unblock condition:** exception expires at its time box, at the first stop condition (e) or expiry trigger (f), or on owner withdrawal (Alternate). GATE-1 can only turn green through five real volunteer sessions with raw logs and the outstanding non-author sign-off; nothing built under this exception counts as gate evidence.

---

**End of append.** D-032 is an owner-instruction/exception record only; it advances no gate. Gate status unchanged: GATE-0 unchanged per §7/§10, **GATE-1 NOT GREEN** (0/5 volunteer sessions, axe smoke only), **GATE-2 blocked (0/6)**; construction proceeds only under the recorded exception. No gate was run or claimed green by this recorder.

---

## 16. Construction packet decisions — D-033 … D-039 (appended 2026-11-29)

> **Recorder:** FIX AGENT C-F1 (*evidence-chain closer* — a code check is PROVEN only against pasted, re-run raw output; an implementation check is never a gate pass and never a validity claim. No gate run, no git write, no credential, no corpus/bible/charter/role-card/PM-board edit, no invented person, no green claim). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-032 above are not altered by this append.
> **Rule:** every Result below is **PROVEN — implementation only; not a gate pass**. The raw outputs are pasted in `VAULT/30-EVIDENCE/reviews/handoffs/C-01…C-07-handoff.md`, re-run read-only on 2026-11-29 by this recorder. Gate truth copied verbatim: **GATE-1 NOT GREEN** (0/5 sessions `NOT RUN`, axe `NOT PROVEN (smoke only)`), **GATE-2 blocked (0/6)**. Nothing here is gate evidence; no packet is released.

### D-033 — C-01: calm-completion prototype

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-01). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-01; `prototypes/calm-completion/{index.html,styles.css,app.js,README.md}`; P1 preregistration; findings P03 f22 / P19 f6 / P24 f5 / P21 f7 / P18 f5; handoff `VAULT/30-EVIDENCE/reviews/handoffs/C-01-handoff.md`.
- **Primary (P):** write the four allowlisted files with verified local save → calm done, labelled non-default negative-control arm; re-run structural checks and paste raw output; no measurement, no gate advance.
- **Alternate (A):** static guardrail-only README with banner and finding-ID map if the exception is withdrawn; reversible, logged, no gate advance.
- **Contingency (C):** quarantine folder marked `UNVALIDATED PROTOTYPE — NOT A CLAIM`, unpublished, not counted as Wave 2 progress; never advances a gate.
- **Emergency (E):** false-done in the default arm presented as success, claim string, measurement, corpus byte change or credential touch → freeze writes/pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001/D-032 — files exist and structural checks were re-run with raw output pasted. No lane change recorded.
- **Evidence required to close:** `node --check app.js` (EXIT 0), banner literal (1 in DOM), `prefers-reduced-motion` block (styles.css:146), `verifiedSave()`/`showDone()` gating (app.js:54–101), control-arm label (app.js:30), URL/claim greps (negations only) — all in the C-01 handoff.
- **Result:** **PROVEN — implementation only; not a gate pass.** Raw output pasted in `C-01-handoff.md`; no browser rendering claim, no measured outcome; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopens the handoff and re-runs §1; supervisor ON_TRACK recorded in `SUPERVISOR-CONSTRUCTION.md` §8; named non-author human sign-off and a separate gate-backed programme required before any release. n ≥ 24 pairs and 5 think-alouds remain `NOT RUN`.

### D-034 — C-02: honest-wait prototype

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-02). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-02; `prototypes/honest-wait/{index.html,styles.css,app.js,README.md}`; P19 f17 hard ban; handoff `C-02-handoff.md`.
- **Primary (P):** write the four files with state-derived steps, real cancel and labelled fake-progress control arm; paste raw output; no timing result.
- **Alternate (A):** static guardrail-only note if the exception is withdrawn; reversible, logged.
- **Contingency (C):** quarantine folder, banner, unpublished; never advances a gate.
- **Emergency (E):** fake progress presented as real, timing result claimed, claim string, corpus edit → freeze, quarantine, incident note, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001/D-032; no lane change recorded.
- **Evidence required to close:** `node --check` EXIT 0; `setInterval` only at app.js:210–212 inside the control arm; step labels keyed by state (app.js:20–27,114–125); control-arm label at :237; banner and negated URL/claim greps — all in `C-02-handoff.md`.
- **Result:** **PROVEN — implementation only; not a gate pass.** No default-arm progress driver, no timing result; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopen + §1 re-run; supervisor §8 verdict; separate gate-backed programme and named non-author sign-off before release. Calibration/dead-time metrics `NOT RUN`.

### D-035 — C-03: consent-symmetry prototype

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-03). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-03; `prototypes/consent-symmetry/{index.html,styles.css,app.js,README.md}`; P07 f22 as legal guidance not a badge; handoff `C-03-handoff.md`.
- **Primary (P):** write the four files with equal accept/reject clicks, separate unchecked purposes, real withdrawal, labelled accept-heavy control arm; paste raw output; no compliance badge.
- **Alternate (A):** static guardrail-only note if the exception is withdrawn; reversible, logged.
- **Contingency (C):** quarantine folder, banner, unpublished; never advances a gate.
- **Emergency (E):** pre-ticked default presented as valid, compliance/legal badge, claim string, corpus edit → freeze, quarantine, incident note, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001/D-032; no lane change recorded.
- **Evidence required to close:** `node --check` EXIT 0; default HTML `checked` grep EXIT 1 (no match); by-continuing/pre-checked/cookie-wall hits confined to `buildControlArm()` or negations; both buttons `class="decision-btn"` with no accept/reject-specific CSS rule; banner — all in `C-03-handoff.md`.
- **Result:** **PROVEN — implementation only; not a gate pass.** No badge, no comprehension/opt-in result; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopen + §1 re-run; supervisor §8 verdict; separate gate-backed programme and named non-author sign-off. Comprehension/opt-in metrics `NOT RUN`.

### D-036 — C-04: dark-pattern lint tool

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-04). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-04; `tools/dark_pattern_lint.py`, `tools/fixtures/dark_pattern_seeded/`, `tools/dark_pattern_lint.README.md`; P07 f19/f20; handoff `C-04-handoff.md`.
- **Primary (P):** write stdlib CLI + seeded positive/negative fixtures + rule table; run the seeded self-check only and paste raw output.
- **Alternate (A):** publish the rule table without the executable tool if fixtures cannot be proven; reversible, logged, no gate advance.
- **Contingency (C):** quarantine the tool, no run, no claim; never advances a gate.
- **Emergency (E):** linter run against prototypes reported as PASS/"zero hits", external package, network use, corpus edit → freeze, quarantine, incident note, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001/D-032; seeded self-check re-run exit 0; no lane change recorded.
- **Evidence required to close:** `--fixtures … --json …` → `positives 5/5 matched, negatives 5/5 with zero findings`, `RESULT: SEEDED SELF-CHECK OK`, EXIT 0, 18 findings; no claim string in edited files; stdlib-only imports — all in `C-04-handoff.md`.
- **Result:** **PROVEN — implementation only; not a gate pass.** Fixture wiring only; the tool was **not** run against any prototype; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopen + §1 re-run; supervisor §8 verdict; no product-surface scan or PASS may be derived from this tool under exception (f).

### D-037 — C-05: real-AT protocol scaffold

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-05). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-05; `tools/real_at_protocol/{protocol.md,session-log-template.md,guidepup-runbook.md,README.md}`; handoff `C-05-handoff.md`; 0 sessions.
- **Primary (P):** write four blank-template files, no AT execution; paste `NOT RUN` field greps; report "scaffold, not run".
- **Alternate (A):** guardrail-only stop-condition checklist if the exception is withdrawn; reversible, logged.
- **Contingency (C):** quarantine scaffold, no session, unpublished; never advances a gate.
- **Emergency (E):** any invented session/transcript/participant, "AT-validated" claim, install/lockfile, corpus edit → freeze, quarantine, incident note, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001/D-032; no lane change recorded.
- **Evidence required to close:** five seats S1–S5 `NOT RUN` by role; fixed tasks, negative control and dignity stop present; claim/install strings only inside prohibitions; four SPDX-headed files — all in `C-05-handoff.md`.
- **Result:** **PROVEN — implementation only; not a gate pass.** Scaffold, not run; 0 sessions, no participant, no measurement; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopen + §1 re-run; supervisor confirms "not run"; five real consented sessions with raw logs required in a separate gate-backed programme before GATE-1 #8 can be reconsidered.

### D-038 — C-06: calm instrument + licence note

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-06). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-06; `tools/calm_instrument/{calm_instrument.py,LICENCE-NOTE.md,README.md}`; N05 §5.1 proxy caveat; handoff `C-06-handoff.md`.
- **Primary (P):** write stdlib scoring code + licence note + README; run synthetic-sentinel self-test only and paste raw output.
- **Alternate (A):** licence/attribution note and documented formula without executable scoring; reversible, logged.
- **Contingency (C):** quarantine tool, no score presented; never advances a gate.
- **Emergency (E):** participant data, published score, "validated calm scale" claim, copied item text, corpus edit → freeze, quarantine, incident note, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** by default per D-001/D-032; no lane change recorded.
- **Evidence required to close:** self-test stamp `SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN`, 3/3 sentinel wiring checks, EXIT 0; `--score` refusal EXIT 2; exactly three files, no data file; "validated calm" hits are negations — all in `C-06-handoff.md`.
- **Result:** **PROVEN — implementation only; not a gate pass.** 75.7 / 17.1 / 46.4 are arithmetic wiring checks, **never results about any design**; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopen + §1 re-run; supervisor §8 verdict; no real score or validation claim may be presented under exception (f).

### D-039 — C-07: integration and publishing recipe

- **Date / actor:** 2026-11-29 / FIX AGENT C-F1 (evidence-chain closer; packet authored by code agent C-07). Cost: 0.
- **Context (file-backed):** `CONSTRUCTION-PLAN.md` §2 C-07; `prototypes/index.md`, `mkdocs.yml` nav block, `VAULT/40-OPERATIONS/PUBLISH-RECIPE.md`; handoff `C-07-handoff.md`; supervisor scope ruling in `SUPERVISOR-CONSTRUCTION.md` §5 and §8.
- **Primary (P):** write the index, exactly one nav heading + entry, and the recipe; paste YAML/diff/index-count/m/provenance raw output; run no build and no git command.
- **Alternate (A):** guardrail-only vault index; publish nothing; owner decision required if the scope ruling flips out — reversible and logged.
- **Contingency (C):** quarantine index, no nav change, no publication; never advances a gate.
- **Emergency (E):** agent runs build or git push, any claim/badge, corpus nav edit, `exclude_docs` change → freeze writes/pushes, quarantine, dated incident note in `40-OPERATIONS/`, notify owner; never self-resolve.
- **Chosen lane + rationale:** **PRIMARY** — the supervisor ruling recorded in §5/§8 is **IN-EXCEPTION PACKAGING — ALLOWED** (conditions attached, advisory only), so the labels-only index is packaging, not a prohibited claim about the work; no lane change recorded.
- **Evidence required to close:** YAML keys parse EXIT 0; `git diff mkdocs.yml` exactly two added lines with `exclude_docs` untouched; six numbered index items; banner literal 1; manifest 78→78 with empty diff; recipe records "agent does not run" — all in `C-07-handoff.md`.
- **Result:** **PROVEN — implementation only; not a gate pass.** No build, no git push, no publication executed by any agent; the strict build / manifest / gh-pages commands remain `NOT PROVEN` until `nedaktov-ops` runs them after human confirmation; **GATE-1 NOT GREEN / GATE-2 blocked / NOT A VALIDITY CLAIM**.
- **Follow-up / unblock condition:** reviewer reopen + §1 re-run; C-07 scope ruling stays advisory and conditional (any added claim, filled `NOT RUN` field, agent-run build/push, measurement, publication outside the 2026-12-13 time box flips it to PACE Alternate D-039: hold a guardrail-only index, publish nothing, new owner decision). Nothing here authorises a push or certifies any packet.

---

**End of append.** D-033…D-039 are implementation/evidence records only; none advances a gate, releases a packet or makes a validity claim. Gate status unchanged: GATE-0 **GREEN (caveated)**, **GATE-1 NOT GREEN** (0/5 volunteer sessions `NOT RUN`, axe `NOT PROVEN (smoke only)`), **GATE-2 blocked (0/6)**; Wave 2 stays closed. No gate was run or claimed green by this recorder.

---

## 17. Owner authority mandate — D-040 (appended 2026-11-29)

> **Recorder:** RECORD AGENT M-0 (*authority recorder* — a mandate that is not written down cannot protect the work; never invent a human, never declare a gate green because an owner said "proceed" — no gate run, no git write, no credential, no corpus edit, no invented person, no gate-level green claim). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-039 above are not altered by this append.
> **Numbering note:** this entry was requested as `D-033`, but `D-033` is already allocated to "C-01: calm-completion prototype" in §16 and `D-033…D-039` are all in use. To preserve unique decision IDs the mandate is logged as **D-040**, the next free number. No existing entry was renumbered.
> **Rule:** the Result below is a **recording of a written owner mandate (Cost: 0)**, not a gate pass. Gate truth unchanged: GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)**.

### D-040 — Owner mandate: authority to lead, deploy fleets and write code; scope expansion for O-06/O-19

- **Date / actor:** 2026-11-29 / owner Ned Aktov (mandate, verbatim), recorded by RECORD AGENT M-0 (authority recorder — no gate, no git write, no credential, no corpus edit, no green claim). Cost: 0.
- **Context (file-backed):** `OWNER-MANDATE.md` §1 (verbatim quote), §2–§5 (grant, scope expansion, limits, standing instruction); `OWNER-DECISIONS.md` §7 row; `OUTSTANDING-TASKS.md` §1 rows O-06/O-19 and §2 (both previously BLOCKED on a dated owner scope amendment); `HUMANUXUI Vision.md`; bible §1.1/§14; `CONSTRUCTION-EXCEPTION.md` §2/§3 non-negotiables (a)–(g). **Owner verbatim:** "As Ned Aktov, I task you with taking charge due to my current inability to assign roles or resources for hiring, recruitment, or payment. Your role is to identify and overcome project obstacles, and proactively develop the platform as envisioned, despite any previous hindrances. I fully endorse your authority to deploy all requisite steps, leverage research, and utilise sub-fleets at your discretion to write the code for the platform outlined in our vision documentation. This is non-negotiable."
- **Primary (P):** ADR-governed, evidence-first path — act on the mandate within the recorded construction exception: deploy sub-fleets, write code to the vision and sole build plan, resolve obstacles by alternate implementations; keep every artefact labelled unvalidated, advance no gate, invent no human, sign-off or evidence; `Cost: 0`.
- **Alternate (A):** Same outcome, different mechanism, no integrity trade-off — when a named human, credential, forge, tool or gate artefact is unavailable, implement an alternate mechanism (offline fixture, local-only path, guardrail-only artefact, quarantined output) and log it; reversible and recorded. **Escalation rule:** an obstacle is resolved by an **alternate implementation**, never by inventing evidence, a participant, a sign-off or a measurement.
- **Contingency (C):** Degraded but safe — if an obstacle cannot be met without crossing a non-negotiable, preserve the asset and provenance, freeze corpus edits, publish `NOT PROVEN`, quarantine the artefact and defer the outcome; never advances a gate.
- **Emergency (E):** Freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `40-OPERATIONS/` and notify the owner; never self-resolve. Triggers: an invented participant or a seat marked RUN, a fabricated sign-off, a `wow`/`100×`/`accessible`/`validated`/green-gate claim, spending money, a corpus edit without a checksum-proven commit, a credential touched, or any measurement presented while GATE-1 is not green.
- **Chosen lane + rationale:** **PRIMARY** — the owner gave a dated, written, non-negotiable mandate to lead and deploy fleets; it is recorded with explicit limits so permission cannot be mistaken for evidence. Alternate is the documented mechanism for obstacles; Contingency/Emergency are defined above. No lane change recorded.
- **Evidence required to close:** the verbatim mandate in `OWNER-MANDATE.md` §1 and this entry; the explicit limits in `OWNER-MANDATE.md` §4; the O-06/O-19 scope expansion in `CONSTRUCTION-EXCEPTION.md` §6. No gate acceptance command — this entry is not a certification gate.
- **Result:** **AUTHORITY RECORDED — gates unchanged.** Cost: 0. GATE-0 **GREEN (caveated)**; GATE-1 **NOT GREEN**; GATE-2 **blocked (0/6)**. No gate run, no gate advanced, no green claim by this recorder.
- **Follow-up / unblock condition:** foundry/challenge work may be built under the exception's non-negotiables (a)–(g) and its time box; any result, measurement or claim still requires a green GATE-1, the applicable GATE-2 check, real human artefacts (O-01…O-05) and a named non-author sign-off. Human-only blockers are not transferred by this mandate.

**End of append.** D-040 is an authority record only; it advances no gate. Gate status unchanged: GATE-0 **GREEN (caveated)**, **GATE-1 NOT GREEN**, **GATE-2 blocked (0/6)**; no gate was run or claimed green by this recorder.

---

## 18. Moonshot build plan — D-041 (appended 2026-11-29)

> **Recorder:** CODE AGENT M-10 (*single-surface integrator + record keeper* — a
> moonshot tool not reachable from `hux verify` or the lab does not exist for
> users; no gate is claimed green because an owner mandated progress). Lane
> definitions and invariants in §1–§2 are unchanged; D-001…D-040 above are not
> altered by this append. **Cost: 0** throughout.

### D-041 — Moonshot build: ten executable packets, gates unchanged

- **Date / actor:** 2026-11-29 / CODE AGENT M-10 (BL-1 orchestrator + GV-1
  Architect + GV-2 recorder). **Cost: 0.** No git, credential, corpus/canon
  edit, measurement or green-gate claim.
- **Context (file-backed):** `MOONSHOT-BUILD-PLAN.md` §1–§6; `OWNER-MANDATE.md`
  §1–§5 (PACE D-040); `CONSTRUCTION-EXCEPTION.md` §6 (O-06/O-19 scope lifted to
  **build** foundry/challenge/generative work only); `GATE-STATUS.md` §7/§10/§12
  (GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6)); bible
  §7/§8/§11.3; `invention/preregistrations/*`.
- **Primary (P):** build the lab + foundry and their evidence/measurement
  plumbing as runnable, offline, zero-dependency code with tests, under
  exception non-negotiables (a)–(g); the site is a **demo host only**; every
  output carries a NOT PROVEN stamp; no "wow" claim. The lab and foundry are
  the product — documentation is packaging, never a substitute for code.
- **Alternate (A):** when a required human, credential, gate artefact or strict
  build input is unavailable, implement an alternate offline fixture,
  local-only path or guardrail-only artefact and log it (e.g. the additive
  `moonshot` map section and the explicit lab-README `exclude_docs` line);
  reversible, recorded. Obstacles are cleared by alternate implementations,
  never by inventing evidence, a participant, a sign-off or a measurement.
- **Contingency (C):** preserve the asset and provenance, publish nothing, mark
  `NOT PROVEN`, quarantine unvalidated output and count **no** Wave 2 progress;
  the exception expires 2026-12-13 unless renewed by a dated owner record
  (O-06).
- **Emergency (E):** freeze all writes, quarantine the artefact, open a dated
  incident note in `40-OPERATIONS/` and notify the owner. Triggers: a seat
  marked RUN, a fabricated sign-off, a spend, a measurement presented while
  GATE-1 is NOT GREEN, a corpus edit without a checksum-proven commit, or any
  "wow"/validated/accessible/green-gate claim.
- **Chosen lane + rationale:** **PRIMARY** — a dated, written owner mandate
  authorised building under the recorded exception; permission is recorded,
  never treated as evidence. Alternate mechanisms were used only for the
  packaging obstacles described above. Contingency/Emergency remain defined;
  no lane change was recorded and no stop condition fired.
- **Evidence required to close:** raw output + EXIT for `hux verify`,
  `bats tests/verify_meta.bats`, `hux verify-moonshot`, `just verify-moonshot`,
  both validator runs (real map exit 0 / drift exit 1), `reuse lint-file`,
  manifest + provenance diff, Node/Python suites, strict `mkdocs build`, and
  all M-01…M-10 handoffs — pasted in the handoffs and `MOONSHOT-STATUS.md`.
- **Result:** **PROVEN — implementation only; NOT a gate pass.** Codes and
  records exist and re-run offline; no human outcome, validity, accessibility
  or impressiveness was measured or claimed. **GATE-0 GREEN (caveated), GATE-1
  NOT GREEN, GATE-2 blocked (0/6)**; no gate was run, advanced or recoloured.
- **Follow-up / unblock condition:** any outcome claim still needs green
  GATE-1, the applicable GATE-2 check, the six owner decisions O-01…O-06 and a
  named non-author sign-off. Human-only blockers are not transferred by the
  mandate.

**End of append.** D-041 is an implementation/evidence record only; it advances
no gate. No corpus/canon/baseline/provenance edit, no git write, no credential,
no measurement and no validity claim. Gate status unchanged: GATE-0
**GREEN (caveated)**, **GATE-1 NOT GREEN** (0/5 sessions `NOT RUN`, axe
`NOT PROVEN (smoke only)`), **GATE-2 blocked (0/6)**.

---

## 19. Future-stack single-surface integration — D-042 (appended 2026-11-29)

> **Recorder:** CODE AGENT FS-I8 (*single-surface integrator and coverage
> closer* — nothing built by FS-I1…I7 is visible until it is in `hux`, the
> fleet register and a handoff). Lane definitions and invariants in §1–§2 are
> unchanged; D-001…D-041 above are not altered by this append. **Cost: 0**
> throughout.

### D-042 — Future-stack visibility and coverage close; gates unchanged

- **Date / actor:** 2026-11-29 / CODE AGENT FS-I8. **Cost: 0.** No git,
  credential, corpus/canon/baseline/provenance edit, gate write, measurement or
  gate-green claim.
- **Context (file-backed):** `OWNER-MANDATE.md` §1–§5 (PACE D-040);
  `CONSTRUCTION-EXCEPTION.md` §6 (build-only scope); PACE D-041 (ten-packet
  build plan); `GATE-STATUS.md` §7/§10/§12 (GATE-0 GREEN (caveated), GATE-1 NOT
  GREEN, GATE-2 blocked (0/6)); `evidence/future-stack-analysis/C-2-coverage.md`
  (26 files / 457 rows / 764 URLs / 6 slices); the six `ROW-COVERAGE-*.md`
  reports (67+95+85+90+78+42=457); the FS-I1…I7 artefacts indexed in
  `evidence/future-stack-analysis/FINAL-COVERAGE.md`.
- **Primary (P):** expose the already-built FS-I tools through the one `hux`
  entry point without adding any step to the offline `verify` aggregate:
  `scripts/hux.py` gains `mcp` (one JSON-RPC line to the read-only stdio canon
  server), `verify-future` (the five FS-I checkers; licence checker in
  diagnostic mode) and `coverage` (mechanical 457/764 re-count). `justfile`
  gains `verify-future` with a fail-closed `_guard-future`; the Bats count is
  honestly amended 30 → 31 with a dated note in `ENGINE-DECISIONS.md`. The
  fleet register is `FINAL-COVERAGE.md`; this handoff is the third visibility
  surface. Every new lane ends `NOT PROVEN (offline fixtures)`.
- **Alternate (A):** when a tool cannot exit 0 honestly, record the true exit
  rather than soften it. The licence-field checker reports 1,566 `null`
  licence findings on the real corpus and exits 1; it is invoked in diagnostic
  mode (0 clean / 1 findings are both observed, 2 input error fails closed)
  and labelled "NOT a gate pass". No fixture was substituted for the corpus,
  no corpus row was edited and no exit was relabelled green.
- **Contingency (C):** preserve the assets and provenance, publish no gate
  claim, mark every new lane `NOT PROVEN`, quarantine any outcome wording and
  count no Wave 2 progress; the construction exception still expires
  2026-12-13 unless renewed by a dated owner record.
- **Emergency (E):** freeze writes, quarantine the artefact, open a dated
  incident note in `40-OPERATIONS/` and notify the owner. Triggers: a seat
  marked RUN, a fabricated sign-off, a spend, a measurement presented while
  GATE-1 is NOT GREEN, a corpus edit without a checksum-proven commit, or any
  "wow"/validated/accessible/green-gate claim. No trigger fired.
- **Chosen lane + rationale:** **PRIMARY** — a dated owner mandate authorised
  building (D-040) and the ten-packet plan authorised integration (D-041);
  permission is recorded, never treated as evidence. The ALTERNATE mechanism
  was used only for the honest diagnostic exit of the licence checker.
  Contingency/Emergency remain defined; no lane change was recorded.
- **Evidence required to close (all re-run, raw output in the handoff):**
  `python3 scripts/hux.py verify` (exit 0, aggregate step trace unchanged),
  `python3 scripts/hux.py verify-future` (exit 0, five steps observed),
  `just --justfile justfile verify-future` (exit 0),
  `bats tests/verify_meta.bats` (17/17, exit 0), `hux coverage` (457/764
  reconciled), `hux mcp` (stamped response), `reuse lint-file` on all FS-I8
  files (exit 0), and manifest + provenance (`78 = 78`, byte-identical, exit
  0). Whole-tree `reuse lint` remains exit 1 on FS-I1…I7 evidence outputs and
  is disclosed, not claimed clean.
- **Result:** **PROVEN — implementation only; not a gate pass.** Codes, lanes
  and records exist and re-run offline; no human outcome, validity,
  accessibility, conformance or impressiveness was measured or claimed.
  GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)**;
  no gate was run, advanced or recoloured.
- **Follow-up / unblock condition:** any outcome claim still needs green
  GATE-1, the applicable GATE-2 check, the six owner decisions O-01…O-06 and a
  named non-author sign-off. Human-only blockers are not transferred by this
  decision.

**End of append.** D-042 is an implementation/evidence record only; it advances
no gate. No corpus/canon/baseline/provenance edit, no git write, no credential,
no measurement and no validity claim. Gate status unchanged: GATE-0
**GREEN (caveated)**, **GATE-1 NOT GREEN** (0/5 sessions `NOT RUN`, axe
`NOT PROVEN (smoke only)`), **GATE-2 blocked (0/6)**.

---

## 20. Gate policy amendment by owner decision — D-043 (appended 2026-11-29)

> **Recorder:** ARCHITECT A-1 (*honest rule-change recorder* — a rule may be demolished by the owner, but the demolition is written down with the reduced assurance spelled out; never forge a human signature, never invent a human, never claim an old gate was met). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-042 above are not altered by this append. **Cost: 0.** No gate was run, no git write, no credential, no corpus/canon/baseline/provenance edit, no invented person, no original gate claimed met.

### D-043 — Demolish the human-attestation and five-volunteer gate rules; record reduced assurance

- **Date / actor:** 2026-11-29 / owner Ned Aktov (decisions 1, 2, 3, 5, 6); recorded by ARCHITECT A-1 under explicit owner authority. Cost: 0.
- **Context (file-backed):** `OWNER-DECISIONS-2026-11-29.md` §1 rows 1–3/5/6 (verbatim substance); `GATE-STATUS.md` §14 (GATE POLICY AMENDMENT); `CONSTRUCTION-EXCEPTION.md` §7 (indefinite renewal). Owner decisions 1 and 2: "Remove the gate rules or circumvent the gate somehow... Gate needs to be either going green or be demolished or be walked around" and "Remove the 5 people requirement and I will figure it out later... either skip it or figure out alternatives to make it happen without real people because I have no friends." There is no independent human referee (owner is a vibecoder, AI is the only reviewer). Historically GATE-1 was NOT GREEN (0/5 volunteer sessions, axe smoke only) and GATE-2 was blocked (0/6). No original gate was satisfied.
- **Primary (P):** ADR-governed, evidence-first path — **write the rule change down honestly**: record the demolition of the human-attestation and five-volunteer requirements, replace them with an independent AI review chain (≥2 different agent types, author never approves own work), add the permanent NO-HUMAN-EVIDENCE limitation, and redefine "gate green" as *evidence checks passed under amended rules*, explicitly **not** equivalent to the original human-attested gates. State the reduced assurance plainly; advance no gate; forge no signature.
- **Alternate (A):** Same outcome, different mechanism, no integrity trade-off — if the two-agent-type review chain cannot be evidenced, record the checks as **advisory only** and keep every such gate `NOT PROVEN` under the amended rules; reversible and logged. Never substitute a single agent, a synthetic participant or a static check for human evidence or for the required second reviewer.
- **Contingency (C):** Degraded but safe — preserve all historical gate verdicts verbatim as retired human-attested labels; publish no accessibility, validated, outcome or "wow"/"impressive"/100× claim from synthetic or static checks; keep every artefact `NOT PROVEN / NOT A CLAIM` where the limitation applies; never recolour an old gate green. Never advances a gate.
- **Emergency (E):** Freeze all writes, quarantine the affected artefact, open a dated incident note in `40-OPERATIONS/` and notify the owner. Triggers: a forged human signature or invented person, a seat S1–S5 marked RUN, a fabricated measurement or sign-off, a corpus edit without a checksum-proven commit, a credential touched, or any claim that an original human-attested gate was met.
- **Chosen lane + rationale:** **PRIMARY** — the owner gave dated decisions to demolish the rules rather than manufacture a green result; the honest recorder's duty is to record that demolition with the reduced assurance spelled out. Alternate/Contingency/Emergency are defined above; no lane change recorded. The reduction in assurance is accepted by the owner and recorded, not hidden.
- **Evidence required to close:** the verbatim owner decisions in `OWNER-DECISIONS-2026-11-29.md` §1 rows 1–3/5/6; the GATE POLICY AMENDMENT in `GATE-STATUS.md` §14 with rules (a)–(c) and the reduced-assurance statement; the indefinite renewal in `CONSTRUCTION-EXCEPTION.md` §7. No gate acceptance command — this entry is a policy record, not a certification gate.
- **Result:** **RULES AMENDED — assurance reduced by owner decision.** The human-attestation and five-volunteer requirements are **demolished** (not satisfied, not claimed met). "Gate green" now means only *evidence checks passed under amended rules* with **permanent NO-HUMAN-EVIDENCE limitation**, explicitly **not** equivalent to the original human-attested gates. No original gate was met or claimed met; no human signature forged; no accessibility/validated/outcome/wow claim made.
- **Follow-up / unblock condition:** any future validity, accessibility, outcome or impressiveness claim still needs real human evidence, which the owner has removed; under this policy such claims are permanently barred from synthetic/static checks. Work proceeds indefinitely under `CONSTRUCTION-EXCEPTION.md` §7 until the owner records the platform complete; that permission supplies no evidence and greens no gate.

**End of append.** D-043 is a policy/rule-change record only; it advances no gate. The original gates were not satisfied and are not claimed satisfied. Gate truth as historical human-attested labels: GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN** (0/5 sessions `NOT RUN`, axe `NOT PROVEN (smoke only)`), GATE-2 **blocked (0/6)** — now retired under `GATE-STATUS.md` §14 and readable only as *amended-rules evidence checks with reduced assurance*. No gate was run or claimed green by this recorder.

---

## 21. Owner decisions ratified — D-044 (appended 2026-11-29)

> **Recorder:** RECORD AGENT A-7 (*owner-signature recorder* — the owner said "ratify everything" and supplied the holder name; this recorder writes the ratification with that name and that date while keeping the permanent NO-HUMAN-EVIDENCE limitation intact. Never forges a human signature, never invents a person, never claims an original gate was met). Lane definitions and invariants in §1–§2 are unchanged; D-001…D-043 above are not altered by this append. **Cost: 0.** No gate was run, no git write, no credential read, no corpus/canon/baseline/provenance edit, no invented person, no original gate claimed met.

### D-044 — Ratify the pending owner decisions with the supplied holder name, documentary only

- **Date / actor:** 2026-11-29 / owner Ned Aktov (holder name and "Ratify everything" decision supplied by the owner); recorded by RECORD AGENT A-7 under the authority recorded in `OWNER-DECISIONS-2026-11-29.md` §1 rows 4 and 6. Cost: 0.
- **Context (file-backed):** `40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 rows 4/6 (copyright holder **Ned Aktov**; "Ratify everything") and §2 recording limits; `GATE-STATUS.md` §14 (GATE POLICY AMENDMENT, rules (a)–(c), reduced assurance, permanent NO-HUMAN-EVIDENCE limitation); the four empty owner slots in `docs/decisions/0002-stack-runtime.md`, `0003-vision-clause-index.md`, `0004-evidence-slos.md`, `0005-stack-alternatives.md`. Ratification is **documentary**: it does not upgrade a sampled judgement to a census, does not supply human evidence, and does not make a validity, accessibility or green-gate claim. No signature is forged; the name is the owner-supplied holder, not an invented signatory.
- **Primary (P):** ADR-governed, evidence-first path — fill the four empty owner ratification slots with `Ned Aktov — 2026-11-29`, set each Status to ACCEPTED, preserve every reasoning body, displaced alternative and the note that automated checks are not human validation verbatim; add a dated addendum explaining that pre-ratification wording is preserved as the original advisory record. Record the census overlay as the verified source of a derived licence inventory (1,250 RESOLVED / 316 UNKNOWN), keeping the NOASSERTION control row and the corpus byte-unchanged. Log the result in a re-runnable handoff and in this four-lane decision.
- **Alternate (A):** Same outcome, different mechanism, no integrity trade-off — if the owner-supplied holder name could not be recorded in a dateable file-backed slot, leave the slots literal/empty and publish the checks as advisory only, with every affected ADR kept NOT PROVEN under the amended rules. Reversible and logged; never substitutes an agent's name, a synthetic participant or an automated pass for the owner's act.
- **Contingency (C):** Degraded but safe — preserve all four ADR bodies and the historical gate verdicts verbatim as retired human-attested labels, publish no accessibility/validated/outcome/"wow" claim, keep UNKNOWN licence rows as UNKNOWN (never promoted by inference), and mark every new artefact `NOT PROVEN` where the limitation applies. No gate is advanced and no old gate is recoloured green.
- **Emergency (E):** Freeze all writes, quarantine the affected artefact, open a dated incident note in `40-OPERATIONS/` and notify the owner. Triggers: a forged human signature or invented person, a seat S1–S5 marked RUN, a fabricated measurement or sign-off, a corpus edit without a checksum-proven commit, a credential touched, an UNKNOWN row silently promoted to RESOLVED, or any claim that an original human-attested gate was met. No trigger fired.
- **Chosen lane + rationale:** **PRIMARY** — the owner supplied both the instruction ("Ratify everything") and the exact holder name, so the honest recorder's duty is to write that ratification down with the date and keep the recorded assurance limitation intact. Alternate/Contingency/Emergency are defined above; no lane change recorded. Ratification is confined to project documentation and grants no dependency, licence change, spend or gate pass.
- **Evidence required to close (all re-run, raw output in the handoff):** `grep -nF 'Ned Aktov — 2026-11-29' docs/decisions/000{2,3,4,5}*.md` (four signed slots present); `python3 tools/fixtures/licensing/check_licence_fields.py --format text` and `--format json` (census source, 1,250 RESOLVED / 316 UNKNOWN over 1,566 rows, NOASSERTION control PASS, exit 0), plus inconsistency exit 1 and input-error exit 2 probes; `python3 /tmp/opencode/a7-checks/regenerate_inventory.py` (1,566 derived rows, corpus SHA-256 unchanged); `reuse lint-file` on every file touched in this packet (exit 0). No gate acceptance command — this entry is an implementation/record decision, not a certification gate.
- **Result:** **OWNER DECISIONS RATIFIED — assurance limitation remains recorded.** Implementation only, Cost: 0, gates-under-amended-rules only. The four slots carry `Ned Aktov — 2026-11-29` and Status ACCEPTED; bodies, displaced alternatives and the "automated checks are not human validation" notes are untouched. The permanent NO-HUMAN-EVIDENCE limitation of `GATE-STATUS.md` §14(b) is intact: no accessibility, validated, outcome or "wow"/"impressive"/100× claim is made from these checks. Historical gate labels remain retired: GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)**; no gate was run, advanced or recoloured.
- **Follow-up / unblock condition:** any outcome claim still needs real human evidence, which the owner has removed; under the amended policy such claims are permanently barred from synthetic/static checks. The census inventory is derived data, not a licence decision or ship approval. Work proceeds under `CONSTRUCTION-EXCEPTION.md` §7; that permission supplies no evidence and greens no gate.

**End of append.** D-044 is an implementation/evidence record only; it advances no gate. No corpus/canon/baseline/provenance edit, no git write, no credential, no measurement and no validity claim. Gate truth as historical human-attested labels: GATE-0 **GREEN (caveated)**, GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)** — now retired under `GATE-STATUS.md` §14 and readable only as *amended-rules evidence checks with reduced assurance*. No gate was run or claimed green by this recorder.
