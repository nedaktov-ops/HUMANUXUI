# Decision Freeze — HUMANUXUI build programme

> **Date:** 2026-11-29 · **Version:** 1.0 · **Status:** AUTHORITATIVE / planned, not executed.
> **Recorded by:** code agent W0-A02 (*provenance recorder* — "an action without a dated, file-backed record did not happen; assertion is not evidence"). Code agents write files only; they do not run git, commits, pushes, tags or gates.
> **Source of actions:** `governance/ACTION-ROADMAP.md` §2 (20-action single ordered list). **Authority:** `HUMANUXUI Vision.md` → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 → `governance/JOHARI-ANALYSIS.md` P0/P1/P2 → `governance/ACTION-ROADMAP.md` §2–§4.
> **Vault:** `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/`.
> **Honesty:** every field below is an *assignment and a definition of done*, not a report of completion. A check that cannot run is `NOT PROVEN`, never `PASS`. AI review is advisory only and is never an approval.

---

## 1. Written authority declaration

1. **Sole build plan.** `future-stack/reviews/RECONCILIATION-ADR.md` **v1.0** is declared the **sole build plan** for HUMANUXUI. No competing stack, framework, generator, backend, database, CI workflow, lockfile or analytics choice is authorised by this board or by any code packet. The 26 `fs-*.md` files are **evidence, not instructions**.
2. **Conflicts closed.** **C-01, C-02 and C-03** and **all 22 conflicts** are **CLOSED** as of 2026-11-29 and are **not reopened** by any action, packet or gate in this programme. The precedence for all future questions is: founding vision → ADR v1.0 → Johari P0 before P1 before P2 → best-evidenced specialist plan.
3. **Authority order (binding).** vision → ADR v1.0 §D1/§D2/§D3/§D4 → Johari P0/P1/P2 → `ACTION-ROADMAP.md` §2–§4 → named specialist plans.
4. **Execution boundary.** The PM orchestrates and records only. `nedaktov-ops` performs git owner actions and formal gates **only after the responsible human confirms the specific action** and raw output is pasted into the vault. No agent may run git or claim "done" in place of pasted evidence.
5. **Gates are hard.** Wave 0 → GATE-0 → Wave 1 → GATE-1 → Wave 2 → GATE-2. No gate is advanced to recover schedule; if a wave slips, later waves slip.

**Declaration signed (record):** this declaration is recorded in writing on 2026-11-29 in this file; see §5 for the signature block. It is a provenance record, not an executed act.

---

## 2. Signed task board — one row per roadmap action (1–20)

Status vocabulary is exactly `ASSIGNED / NOT STARTED`. Owner roles are the codes defined in `ACTION-ROADMAP.md` §2 (PM, LM, EE, IA, DP, RC, UL/AT, LEG, statistician, engineer). **No real human names are known to this recorder; none are invented.** Each role therefore carries the literal placeholder `[NAMED HUMAN — to be confirmed]` and must be replaced with a real name by the PM upon human confirmation before the corresponding gate is called green.

| # | Action (verbatim label from roadmap §2) | Owner role(s) | Named human owner(s) | Status | Gate before next |
|---:|---|---|---|---|---|
| 1 | Decision freeze: assign every task a named human, record C-01/C-02/C-03 and 22 conflicts closed, declare ADR v1.0 sole build plan, name IA distinct from all authors. | PM + LM | PM `[NAMED HUMAN — to be confirmed]`; LM `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | PM sign-off on board |
| 2 | `git init -b main` + first commit: 78 corpus files byte-for-byte unchanged + 11 governance files; DCO sign-off; sha256 before/after proof; no framework/generator/backend/database/CI/lockfile/analytics/SPDX tag on the 78. | LM + LEG | LM `[NAMED HUMAN — to be confirmed]`; LEG `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Raw sha256 diff + DCO log + README sentence pasted to board |
| 3 | Filename normalisation + cross-ref rewrite + `MASTER-RESEARCH-TABLE.md` generator, as a separate reviewed commit after action 2; old→new `filename_map` committed. | LM + EE | LM `[NAMED HUMAN — to be confirmed]`; EE `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Link-check 0 + two identical generator hashes |
| 4 | Mechanical correction fleet: ADR §Correction instructions, SUPERSEDED notes, banner clarifications, D3 substitutions; fs-23 trailing meta-paragraph removed. | RC (IA checks) | RC `[NAMED HUMAN — to be confirmed]`; IA check by `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | IA sign-off recorded |
| 5 | Forge + portable CI skeleton after action 2's proof: GitHub primary, Codeberg `git push --mirror`, DCO check, branch protection, plain-script + `just` entry; Forgejo exit recorded; watch C-02. | LM | LM `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Both forge URLs + `just` log |
| 6 | **GATE-0 — hard stop.** All 8 evidence items pasted, not asserted; no P1 task starts until green. | PM + IA | PM `[NAMED HUMAN — to be confirmed]`; IA `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | GATE-0 green |
| 7 | Canon T1.1: JSON Schema 2020-12 contracts, frozen UUIDv5 namespace, `content_hash` rule, `VOCABULARY.md` ratified against V1–V9, ~15 owned duplicate pairs, archive rows 627/1,566. | EE | EE `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Schema validation + rebuild manifest |
| 8 | Evidence-gate core: offline MVP then live; `just verify` = structure + comparator + controls + Bats meta-tests; ratify 0.80 and `MISMATCH ⇒ FAIL`; E1/E2/E3 regressions. | EE | EE `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Raw gate output + controls output |
| 9 | Independence + CI wiring T1.4/T1.5: CODEOWNERS, ≥2 non-author approvals, no admin bypass/auto-merge, pinned actions, Dependabot only, self-approval rejected in a live drill. | IA + LM | IA `[NAMED HUMAN — to be confirmed]`; LM `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Signed protocol + CI log + drill output |
| 10 | Licensing architecture + catalogue audit after first commit: three lanes, 1,566 repos / 332 tools, SPDX scan with controls, `BLOCKED` for fauxpen, instrument permissions, separate checksum-gated Stage-1 header commit. | LEG + IA | LEG `[NAMED HUMAN — to be confirmed]`; IA `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Scan report + instrument table + checksum diff |
| 11 | MkDocs NG site skeleton (T1.6), corpus unchanged: `mkdocs build --strict`, offline search, `/llms.txt` labelled informal proposal, robots.txt RFC 9309, Atom 1.0, WCAG 2.2 AA floor, axe-core smoke only, Hugo escape hatch. | DP | DP `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Build log + zero-rewrite diff |
| 12 | Generated views + hand-written surface: Diátaxis nav, 50-path / 25-domain / 332-tool finders, folklore register, certification strips, `MASTER-RESEARCH-TABLE.md`, failed audits 71.0%/93.2% visible. | DP | DP `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Parity check + zero internal-link errors |
| 13 | Human-validity gate round 1 (T1.7): 5 paid participants, real-AT protocol (NVDA/Orca/VoiceOver), axe-core smoke; no analytics/cookies; no "accessible" claim. | DP + UL/AT | DP `[NAMED HUMAN — to be confirmed]`; UL/AT `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Test record + fix list |
| 14 | Watch-signal cron + evidence freshness (T1.9): pin versions/ToS, link-rot resolver, claim register, SLO-3 89% → ≥95% → ≥99%, proposals watch-only, two consecutive misses alert. | LM | LM `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | First report |
| 15 | Re-audit roll (T1.10) + challenge-the-premise: ≥36 findings/cycle, research §8 backlog cleared, 112 WEAK + 47 short tables as open challenges, premise published even if it weakens the narrative. | IA + EE + RC | IA `[NAMED HUMAN — to be confirmed]`; EE `[NAMED HUMAN — to be confirmed]`; RC `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | IA sign-off + backlog diff |
| 16 | **GATE-1 — hard stop.** All ten P1 items pasted with raw output; no "accessible"/"validated"/new certification badge published. | PM + IA | PM `[NAMED HUMAN — to be confirmed]`; IA `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | GATE-1 green |
| 17 | Commission four HIGH psychology gaps (G1–G4): preregistration, 4-hour scan cap, finding IDs + confidence, clinician review for G3, five paid AT co-designers for G4, IA certificate per domain. | RC (per domain) + IA | RC `[NAMED HUMAN — to be confirmed]`; IA `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | IA certificate per domain |
| 18 | Invention sprint: three patterns (calm completion, honest wait, consent symmetry), n ≥ 24, 5 think-alouds each, negative control, PASS/KILL with raw logs, 100× publication line, dignity-violation stops. | UL + statistician + IA | UL `[NAMED HUMAN — to be confirmed]`; statistician `[NAMED HUMAN — to be confirmed]`; IA `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | IA check of every claimed number |
| 19 | Three original tools: dark-pattern lint (zero FP), real-AT protocol (Guidepup, three logs), calm instrument (reliability note, clear licence); no relabelling. | UL/AT + engineer | UL/AT `[NAMED HUMAN — to be confirmed]`; engineer `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | Three evidence artefacts pasted |
| 20 | **GATE-2 + quarterly review + programme exit**: re-check every phase, retire/downgrade failed claims, badge with date + sample size, ADR amendment via five-step procedure; "wow" addressed only now, with measurement. | LM + IA + RC | LM `[NAMED HUMAN — to be confirmed]`; IA `[NAMED HUMAN — to be confirmed]`; RC `[NAMED HUMAN — to be confirmed]` | ASSIGNED / NOT STARTED | GATE-2 signed |

**Row count check:** 20 rows (actions 1–20), exactly one row per `ACTION-ROADMAP.md` §2 action. Every row status = `ASSIGNED / NOT STARTED`.

---

## 3. Independent Auditor (IA) assignment

- **Role code:** **IA** (independent auditor — never the author of what is audited).
- **Named human:** **`[NAMED HUMAN — to be confirmed]`**. No real name is available in the bible, role cards, charter, roadmap or board; none is invented. The PM must replace this placeholder with a named human who is **distinct from every author** of the artefacts the IA audits (code agents W0-A01…W2-A13, and the PM/LM/EE/DP/RC/UL/LEG authors of audited artefacts), before the IA's first sign-off (actions 4, 6, 9, 10, 15, 16, 17, 18, 20).
- **Independence rule:** the IA never authors a packet, a correction, a badge or a gate result they certify. AI review is advisory only; it is never the IA and never an approval.
- **Status:** ASSIGNED / NOT STARTED — assignment recorded; named human pending human confirmation.

---

## 4. V1–V9 ratify-or-defer line

The working V1–V9 vision-clause index (`HUMANUXUI-STRATEGY-BIBLE.md` §1.3) is recorded, with decision, as **DEFERRED (not yet ratified)** — ratification is due at **ADR-0001 / roadmap action 7** (`VOCABULARY.md`), consistent with bible §5 step 5 ("Ratify or explicitly defer the working V1–V9 clause index") and ADR v1.0 §148 (integration pass ratifies the index at ADR-0001). Until then the working mapping below is used and is a **ratification item, not a settled fact**:

| Clause | Working mapping (bible §1.3) | Decision |
|---|---|---|
| V1 | Humans first; technology is the servant | DEFER → ADR-0001 / action 7 |
| V2 | Open-source GitHub repo for designers | DEFER → ADR-0001 / action 7 |
| V3 | Newest technology and tools, genuinely open | DEFER → ADR-0001 / action 7 |
| V4 | Out-of-the-box; no recycled recipes | DEFER → ADR-0001 / action 7 |
| V5 | "Holy shit this is impressive" | DEFER → ADR-0001 / action 7 |
| V6 | Re-imagine interaction; make the impossible magical | DEFER → ADR-0001 / action 7 |
| V7 | 100x improve what was good | DEFER → ADR-0001 / action 7 |
| V8 | Never repeat what was bad; learn from it | DEFER → ADR-0001 / action 7 |
| V9 | Understand disliked experience; challenge dogma | DEFER → ADR-0001 / action 7 |

**Ratify-or-defer line (verbatim record):** `V1–V9 = DEFERRED to ADR-0001 / action 7; working index used as recorded; no clause treated as settled until ratified.`

Companion ratification items also deferred, not settled: similarity threshold **0.80** (not 0.85); `MISMATCH ⇒ FAIL`; quarantine ⇒ zero numerator; six-verb vocabulary; SLO-3 **89% → ≥95% → ≥99%**.

---

## 5. Signature block (provenance record)

| Field | Value |
|---|---|
| Recorded on | 2026-11-29 |
| Recorded by | Code agent W0-A02 (*provenance recorder*) — file-writing only |
| PM sign-off | PM `[NAMED HUMAN — to be confirmed]` — **PENDING** (placeholder; not a human approval) |
| LM counter-sign | LM `[NAMED HUMAN — to be confirmed]` — **PENDING** |
| IA (independent) | IA `[NAMED HUMAN — to be confirmed]` — **PENDING** (distinct from every author) |
| Authority recorded | ADR v1.0 sole build plan; C-01/C-02/C-03 + 22 conflicts CLOSED |
| Result | **NOT PROVEN** — assignments recorded only; no gate run, no git, no human approval pasted |

> **Provenance rule:** this file is a dated, file-backed record of decisions, not proof of execution. It becomes evidence-backed only when the PM pastes the named humans and the raw gate output into this record. Until then, every status is `ASSIGNED / NOT STARTED` and every result is `NOT PROVEN`.
